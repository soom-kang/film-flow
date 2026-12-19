"""Summarize token, call, image and compaction usage for one Film Flow Run.

Reads local Codex rollouts (~/.codex/sessions) and Claude Code session logs
(~/.claude/projects) and reports counts only. Message text, tool input and
tool output are never printed.

An owner-verified session map can pin normalized JSON with receipt and
receipt_sha256. Match run_id, dispatch_id, agent and model. attempts lists
unique id, timeout and retry booleans, optional integer cost_usd_micros.
Count repeated analysis in full. Timeout and retry subtotals can overlap.
Antigravity uses this receipt instead of a native log and also needs cwd,
start, end, effort and tokens. A digest binds bytes only. Verify the source
independently before mapping. No native Antigravity discovery is attempted.

    python3 scripts/run_usage.py --cwd ~/work/vlog-you \
        --since 2026-11-30T10:50 --until 2026-11-30T19:40
"""
import argparse
import collections
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

CODEX_ROOT = Path.home() / ".codex" / "sessions"
CLAUDE_ROOT = Path.home() / ".claude" / "projects"


def parse_time(text):
    """ISO time; a value without an offset is local time."""
    value = datetime.fromisoformat(text.replace("Z", "+00:00"))
    if value.tzinfo is None:
        value = value.astimezone()
    return value


def read_lines(path):
    if path.name.endswith(".zst"):
        result = subprocess.run(["zstd", "-dcq", str(path)], capture_output=True, check=True)
        text = result.stdout.decode("utf-8", "replace")
    else:
        text = path.read_text("utf-8", "replace")
    for line in text.splitlines():
        try:
            yield json.loads(line)
        except ValueError:
            continue


def has_image(value):
    if isinstance(value, list):
        return any(has_image(item) for item in value)
    if isinstance(value, dict):
        kind = value.get("type") or ""
        return "image" in kind or any(has_image(item) for item in value.values()
                                      if isinstance(item, (list, dict)))
    if isinstance(value, str):
        return value.startswith("data:image") or '"input_image"' in value
    return False


def empty(agent, path):
    return {"agent": agent, "file": path.name, "cwd": None, "models": collections.Counter(),
            "efforts": collections.Counter(), "start": None, "end": None, "calls": 0,
            "image_outputs": 0, "compactions": 0, "tokens": 0, "cached": 0,
            "output": 0, "max_input": 0}


def stamp(session, text):
    if not text:
        return
    moment = parse_time(text)
    session["start"] = min(session["start"] or moment, moment)
    session["end"] = max(session["end"] or moment, moment)


def codex_session(path):
    session = empty("codex", path)
    total = {}
    seen = set()
    for record in read_lines(path):
        stamp(session, record.get("timestamp"))
        kind = record.get("type")
        payload = record.get("payload") if isinstance(record.get("payload"), dict) else {}
        item = payload.get("type")
        if payload.get("call_id"):
            key = (item, payload["call_id"])
            if key in seen:
                continue
            seen.add(key)
        if kind == "session_meta":
            session["cwd"] = payload.get("cwd")
        elif kind == "turn_context":
            session["models"][payload.get("model")] += 1
            session["efforts"][payload.get("effort")] += 1
        elif kind == "compacted":
            session["compactions"] += 1
        elif item in ("custom_tool_call", "function_call"):
            session["calls"] += 1
        elif item in ("custom_tool_call_output", "function_call_output"):
            session["image_outputs"] += has_image(payload.get("output"))
        elif item == "token_count" and payload.get("info"):
            info = payload["info"]
            total = info.get("total_token_usage") or total
            last = (info.get("last_token_usage") or {}).get("input_tokens", 0)
            session["max_input"] = max(session["max_input"], last)
    session["tokens"] = total.get("total_tokens")
    session["cached"] = total.get("cached_input_tokens", 0)
    session["output"] = total.get("output_tokens", 0)
    return session


def claude_session(path):
    session = empty("claude", path)
    seen = set()
    observed = False
    for record in read_lines(path):
        stamp(session, record.get("timestamp"))
        session["cwd"] = session["cwd"] or record.get("cwd")
        if record.get("isCompactSummary") or record.get("subtype") == "compact_boundary":
            session["compactions"] += 1
        message = record.get("message")
        if not isinstance(message, dict):
            continue
        usage = message.get("usage")
        if usage and message.get("id") not in seen:
            observed = True
            seen.add(message.get("id"))
            session["models"][message.get("model")] += 1
            prompt = sum(usage.get(key) or 0 for key in
                         ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
            session["tokens"] += prompt + (usage.get("output_tokens") or 0)
            session["cached"] += usage.get("cache_read_input_tokens") or 0
            session["output"] += usage.get("output_tokens") or 0
            session["max_input"] = max(session["max_input"], prompt)
        for block in message.get("content") if isinstance(message.get("content"), list) else []:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use" and block.get("id") not in seen:
                seen.add(block.get("id"))  # one block can be logged on several lines
                session["calls"] += 1
            elif block.get("type") == "tool_result":
                session["image_outputs"] += has_image(block.get("content"))
    session["models"].pop("<synthetic>", None)
    if not observed:
        session["tokens"] = None
    return session


def candidates(codex_root, claude_root, since, until):
    """Files that may hold records in the window, judged by folder date and mtime."""
    day = (since - timedelta(days=1)).date()
    while day <= (until + timedelta(days=1)).date():
        folder = codex_root / f"{day:%Y}" / f"{day:%m}" / f"{day:%d}"
        if folder.is_dir():
            for path in sorted(folder.glob("rollout-*.jsonl*")):
                yield "codex", path
        day += timedelta(days=1)
    for path in sorted(claude_root.rglob("*.jsonl")) if claude_root.is_dir() else []:
        if datetime.fromtimestamp(path.stat().st_mtime, timezone.utc) >= since:
            yield "claude", path


COST_FIELDS = ("cost_usd_micros", "timeout_cost_usd_micros", "retry_cost_usd_micros",
               "timeouts", "retries")


def measured_sum(rows, field):
    if rows and all(row.get(field) is not None for row in rows):
        return sum(row[field] for row in rows)
    return None


def unique_fields(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate usage field")
    return obj


def mapped_session(link, path, session):
    """Only normalized owner-pinned receipts may supply costs or antigravity counts."""
    if not link.get("receipt") or not link.get("receipt_sha256"):
        return session
    try:
        raw = Path(link["receipt"]).read_bytes()
    except OSError:
        return session
    if hashlib.sha256(raw).hexdigest() != link["receipt_sha256"]:
        return session
    row = json.loads(raw, object_pairs_hook=unique_fields)
    if any(row.get(k) != link[k] for k in ("agent", "run_id", "dispatch_id")):
        raise ValueError("Receipt binding mismatch")
    attempts = row.get("attempts")
    if not isinstance(attempts, list) or not attempts or any(not isinstance(a, dict) for a in attempts):
        raise ValueError("Missing usage attempts")
    seen = set()
    for attempt in attempts:
        key = attempt.get("id")
        cost = attempt.get("cost_usd_micros")
        if (not isinstance(key, str) or not key.strip() or key in seen
                or any(type(attempt.get(k)) is not bool for k in ("retry", "timeout"))
                or cost is not None and (type(cost) is not int or cost < 0)):
            raise ValueError("Invalid usage attempt")
        seen.add(key)
    if link["agent"] == "antigravity":
        if (row.get("model") not in ("gemini-4-hydrogen", "gemini-4-neon", "gemini-4-carbon")
                or row.get("effort") != "high" or not isinstance(row.get("cwd"), str)
                or not Path(row["cwd"]).is_absolute() or type(row.get("tokens")) is not int
                or row["tokens"] < 0 or parse_time(row["start"]) > parse_time(row["end"])):
            raise ValueError("Invalid antigravity usage")
        session = empty("antigravity", path)
        session.update(cwd=row["cwd"], tokens=row["tokens"], calls=len(attempts),
                       cached=None, output=None, image_outputs=None, compactions=None, max_input=None)
        session["models"][row["model"]] += 1
        session["efforts"][row["effort"]] += 1
        stamp(session, row["start"])
        stamp(session, row["end"])
    elif set(session["models"]) != {row.get("model")}:
        raise ValueError("Cannot attribute receipt to one session model")
    session["cost_usd_micros"] = measured_sum(attempts, "cost_usd_micros")
    for flag, count in (("timeout", "timeouts"), ("retry", "retries")):
        subset = [a for a in attempts if a[flag]]
        session[count] = len(subset)
        session[flag + "_cost_usd_micros"] = measured_sum(subset, "cost_usd_micros") if subset else 0
    return session


def collect(args):
    since, until = parse_time(args.since), parse_time(args.until)
    prefixes = [os.path.realpath(os.path.expanduser(item)) for item in args.cwd]
    sessions, skipped, late = [], 0, 0
    logs = candidates(args.codex_root, args.claude_root, since, until)
    if args.session_map:
        links = args.session_map
        if (not isinstance(links, list)
                or any(not isinstance(r, dict) or r.get("agent") not in ("codex", "claude", "antigravity")
                       or any(not isinstance(r.get(k), str) or not r[k].strip()
                              for k in ("dispatch_id", "run_id")) for r in links)
                or len({r["dispatch_id"] for r in links}) != len(links)
                or len({r["run_id"] for r in links}) != 1):
            raise ValueError("Expected distinct dispatches for one Run")
        logs = []
        for row in links:
            agent = row["agent"]
            filename = row.get("receipt") if agent == "antigravity" else row.get("log")
            if not filename and agent == "antigravity":
                continue
            if not isinstance(filename, str) or not filename:
                raise ValueError("Expected a mapped log")
            logs.append((agent, Path(filename).resolve(), row))
        if len({path for _, path, _ in logs}) != len(logs):
            raise ValueError("Expected distinct mapped logs")
    else:
        logs = ((agent, path, None) for agent, path in logs)
    for agent, path, link in logs:
        reader = {"codex": codex_session, "claude": claude_session}.get(agent)
        if link and not path.is_file():
            continue
        session = reader(path) if reader else None
        if link:
            session = mapped_session(link, path, session)
            if session is None:
                continue
        if not session["start"] or session["start"] > until or session["end"] < since:
            continue
        if prefixes and not any(session["cwd"] and Path(session["cwd"]).resolve().is_relative_to(prefix)
                                for prefix in prefixes):
            continue
        if session["start"] < since:
            skipped += 1
            continue
        if session["end"] > until:
            late += 1
            continue
        sessions.append(session)
    return sorted(sessions, key=lambda item: -(item["tokens"] or 0)), skipped, late


def label(counter):
    return "/".join(str(key) for key, _ in counter.most_common() if key) or "-"


def flat(session):
    minutes = (session["end"] - session["start"]).total_seconds() / 60
    return {"agent": session["agent"], "file": session["file"], "cwd": session["cwd"],
            "model": label(session["models"]), "effort": label(session["efforts"]),
            "start": session["start"].astimezone().isoformat(timespec="seconds"),
            "end": session["end"].astimezone().isoformat(timespec="seconds"),
            "minutes": round(minutes, 1), "tokens": session["tokens"],
            "cached": session["cached"] if session["tokens"] is not None else None,
            "output": session["output"] if session["tokens"] is not None else None,
            "calls": session["calls"],
            "image_outputs": session["image_outputs"], "compactions": session["compactions"],
            "max_input": session["max_input"], **{k: session.get(k) for k in COST_FIELDS}}


def summary(rows):
    groups = collections.OrderedDict()
    for row in rows:
        key = (row["agent"], row["model"], row["effort"])
        group = groups.setdefault(key, {"sessions": 0})
        group["sessions"] += 1
        for field in ("tokens", "calls", "image_outputs", "compactions", *COST_FIELDS):
            group.setdefault(field, 0)
            if row.get(field) is None:
                group[field] = None
            elif group[field] is not None:
                group[field] += row[field]
    total = (sum(row["tokens"] for row in rows)
             if rows and all(r["tokens"] is not None for r in rows) else None)
    span = None
    if rows:
        start = min(parse_time(row["start"]) for row in rows)
        end = max(parse_time(row["end"]) for row in rows)
        span = {"start": start.isoformat(timespec="seconds"), "end": end.isoformat(timespec="seconds"),
                "minutes": round((end - start).total_seconds() / 60, 1)}
    return {"total_tokens": total, "sessions": len(rows), "span": span,
            "by_role": [dict(zip(("agent", "model", "effort"), key), **value,
                             share=round(value["tokens"] / total, 3) if total else None)
                        for key, value in sorted(groups.items(), key=lambda kv: -(kv[1]["tokens"] or 0))]}


def millions(value):
    if value is None:
        return "unavailable"
    return f"{value / 1e6:.1f}M"


def markdown(rows, totals):
    lines = [f"Total {millions(totals['total_tokens'])} tokens, {totals['sessions']} sessions"]
    if totals["span"]:
        lines[0] += f", {totals['span']['minutes']:.0f} min session span"
    lines.append(totals["attribution"])
    if totals.get("partial"):
        lines.append(f"Partial coverage, {millions(totals['partial_tokens'])} observed tokens")
    for provider, data in totals.get("by_provider", {}).items():
        lines.append(f"{provider} {data['observed']}/{data['mapped']} sessions, "
                     f"{millions(data['tokens'])} tokens, {data['image_outputs']} image outputs")
    if totals["skipped_ended_after"]:
        lines.append(f"Excluded {totals['skipped_ended_after']} session(s) ending after --until.")
    if totals.get("skipped_started_before"):
        lines.append(f"Skipped {totals['skipped_started_before']} session(s) that began before --since.")
    lines += ["", "| Agent | Model | Effort | Sessions | Tokens | Share | Calls | Image outputs | Compactions |",
              "|---|---|---|---:|---:|---:|---:|---:|---:|"]
    for group in totals["by_role"]:
        share = format(group["share"], ".0%") if group["share"] is not None else "-"
        lines.append(f"| {group['agent']} | {group['model']} | {group['effort']} | {group['sessions']} | "
                     f"{millions(group['tokens'])} | {share} | {group['calls']} | "
                     f"{group['image_outputs']} | {group['compactions']} |")
    lines += ["", "| Session | Model | Effort | Start | Minutes | Tokens | Calls | Image outputs | Compactions | Max input |",
              "|---|---|---|---|---:|---:|---:|---:|---:|---:|"]
    for row in rows:
        lines.append(f"| {row['file'][:48]} | {row['model']} | {row['effort']} | {row['start'][:16]} | "
                     f"{row['minutes']:.0f} | {millions(row['tokens'])} | {row['calls']} | "
                     f"{row['image_outputs']} | {row['compactions']} | {row['max_input']} |")
    if totals.get("by_provider"):
        lines += ["", "Measured costs in USD micros. Timeout and retry costs may overlap.",
                  "| Provider / model | Cost | Timeouts | Timeout cost | Retries | Retry cost |",
                  "|---|---:|---:|---:|---:|---:|"]
        for item in [dict(agent=k, model="all", **v) for k, v in totals["by_provider"].items()] + totals["by_role"]:
            cells = [item["agent"] + " / " + item["model"]]
            for field in ("cost_usd_micros", "timeouts", "timeout_cost_usd_micros", "retries", "retry_cost_usd_micros"):
                cells.append(str(item[field]) if item[field] is not None else "unavailable")
            lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--since", required=True, help="Run start, ISO time (local if no offset)")
    parser.add_argument("--until", required=True, help="Run end, ISO time (local if no offset)")
    parser.add_argument("--cwd", action="append", default=[],
                        help="Keep this directory and descendants (repeatable)")
    parser.add_argument("--session-map", type=Path, help="Map run_id, dispatch_id, agent and log. For antigravity use receipt and receipt_sha256.")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of Markdown")
    parser.add_argument("--codex-root", type=Path, default=CODEX_ROOT)
    parser.add_argument("--claude-root", type=Path, default=CLAUDE_ROOT)
    args = parser.parse_args(argv)
    if args.session_map:
        args.session_map = json.loads(args.session_map.read_text(), object_pairs_hook=unique_fields)
        if not args.session_map:
            parser.error("Empty session map")
    sessions, skipped, late = collect(args)
    rows = [flat(session) for session in sessions]
    totals = summary(rows)
    totals["skipped_started_before"] = skipped
    totals["skipped_ended_after"] = late
    if args.session_map:
        expected = collections.Counter(link["agent"] for link in args.session_map)
        totals["by_provider"] = {}
        for provider, count in expected.items():
            subset = [row for row in rows if row["agent"] == provider]
            complete = len(subset) == count
            totals["by_provider"][provider] = dict(
                mapped=count, observed=len(subset),
                status="measured" if complete and measured_sum(subset, "tokens") is not None else "unavailable",
                **{k: measured_sum(subset, k) if complete else None
                   for k in ("tokens", "cached", "output", "calls", "image_outputs", *COST_FIELDS)})
        totals["partial"] = len(rows) != sum(expected.values()) or totals["total_tokens"] is None
        totals["partial_tokens"] = measured_sum([r for r in rows if r["tokens"] is not None], "tokens")
        if totals["partial"]:
            totals["total_tokens"] = None
            for group in totals["by_role"]:
                group["share"] = None
    totals["attribution"] = "Mapped session totals" if args.session_map else "Candidate sessions only"
    if args.json:
        json.dump({"summary": totals, "sessions": rows}, sys.stdout, indent=2, ensure_ascii=False)
        print()
    else:
        print(markdown(rows, totals))


if __name__ == "__main__":
    main()

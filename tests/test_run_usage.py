"""Check run_usage.py against small synthetic Codex and Claude Code logs."""
import hashlib
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import run_usage  # noqa: E402


def write(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(json.dumps(record) for record in records) + "\nnot json\n")


class RunUsageTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.codex, self.claude = root / "codex", root / "claude"
        day = self.codex / "2026" / "11" / "30"

        def usage(total, cached, last):
            return {"type": "event_msg", "payload": {"type": "token_count", "info": {
                "total_token_usage": {"total_tokens": total, "cached_input_tokens": cached,
                                      "output_tokens": 10},
                "last_token_usage": {"input_tokens": last}}}}

        write(day / "rollout-a.jsonl", [
            {"timestamp": "2026-11-30T02:00:00Z", "type": "session_meta",
             "payload": {"cwd": "/work/vlog"}},
            {"timestamp": "2026-11-30T02:00:01Z", "type": "turn_context",
             "payload": {"model": "gpt-6.2-astra", "effort": "xhigh"}},
            {"type": "response_item", "payload": {"type": "custom_tool_call", "input": "ffmpeg"}},
            {"type": "response_item", "payload": {"type": "custom_tool_call_output",
                                                  "output": [{"type": "input_image"}]}},
            {"type": "response_item", "payload": {"type": "function_call"}},
            {"type": "response_item", "payload": {"type": "function_call_output", "output": "ok"}},
            {"type": "compacted", "payload": {}},
            usage(500, 400, 120),
            {"timestamp": "2026-11-30T03:00:00Z", **usage(900, 800, 200)},
        ])
        write(day / "rollout-other.jsonl", [
            {"timestamp": "2026-11-30T02:00:00Z", "type": "session_meta",
             "payload": {"cwd": "/elsewhere"}},
            usage(5000, 0, 1),
        ])
        write(day / "rollout-early.jsonl", [
            {"timestamp": "2026-11-29T20:00:00Z", "type": "session_meta",
             "payload": {"cwd": "/work/vlog"}},
            {"timestamp": "2026-11-30T02:30:00Z", **usage(7000, 0, 1)},
        ])
        message = {"id": "m1", "model": "claude-opus-5-5", "usage": {
            "input_tokens": 5, "cache_read_input_tokens": 100,
            "cache_creation_input_tokens": 20, "output_tokens": 7},
            "content": [{"type": "tool_use", "id": "t1"}]}
        write(self.claude / "project" / "s.jsonl", [
            {"timestamp": "2026-11-30T02:10:00Z", "cwd": "/work/vlog/worktree",
             "message": message},
            {"timestamp": "2026-11-30T02:10:01Z", "message": message},  # streamed duplicate
            {"timestamp": "2026-11-30T02:20:00Z", "message": {"content": [
                {"type": "tool_result", "content": [{"type": "image"}]}]}},
            {"timestamp": "2026-11-30T02:30:00Z", "type": "system", "subtype": "compact_boundary"},
        ])

    def run_tool(self, *extra):
        out = io.StringIO()
        with redirect_stdout(out):
            run_usage.main(["--json", "--cwd", "/work/vlog",
                            "--since", "2026-11-30T01:00:00+00:00",
                            "--until", "2026-11-30T05:00:00+00:00",
                            "--codex-root", str(self.codex), "--claude-root", str(self.claude), *extra])
        return json.loads(out.getvalue())

    def test_mapped_usage(self):
        path = self.codex/"links.json"
        rows = [dict(run_id="r", agent="codex", dispatch_id="owner",
                     log=str(self.codex/"2026/11/30/rollout-a.jsonl")),
                dict(run_id="r", agent="claude", dispatch_id="planner",
                     log=str(self.claude/"project/s.jsonl"))]
        path.write_text(json.dumps(rows))
        data = self.run_tool("--session-map", str(path))["summary"]["by_provider"]
        self.assertEqual(data["codex"]["tokens"], 900)
        self.assertEqual(data["claude"]["image_outputs"], 1)
        rows[0]["log"] = str(self.codex/"2026/11/30/rollout-early.jsonl")
        path.write_text(json.dumps(rows))
        report = self.run_tool("--session-map", str(path))
        self.assertIsNone(report["summary"]["total_tokens"])
        self.assertIsNone(report["summary"]["by_provider"]["codex"]["tokens"])

    def test_mapped_provider_receipts(self):
        path = self.codex/"links.json"
        receipt = self.codex/"usage.json"
        links = [dict(run_id="r", agent="codex", dispatch_id="owner",
                      log=str(self.codex/"2026/11/30/rollout-a.jsonl")),
                 dict(run_id="r", agent="claude", dispatch_id="plan",
                      log=str(self.claude/"project/s.jsonl")),
                 dict(run_id="r", agent="antigravity", dispatch_id="analysis")]

        def report():
            path.write_text(json.dumps(links))
            return self.run_tool("--session-map", str(path))["summary"]

        partial = report()
        self.assertTrue(partial["partial"])
        self.assertEqual(partial["partial_tokens"], 1032)
        self.assertIsNone(partial["total_tokens"])
        self.assertEqual(partial["by_provider"]["antigravity"]["status"], "unavailable")
        self.assertEqual(partial["by_provider"]["claude"]["tokens"], 132)
        for change in (dict(agent="unknown"), dict(run_id="other"), dict(dispatch_id="owner")):
            original = links[-1]
            links[-1] = dict(original, **change)
            with self.assertRaises(ValueError):
                report()
            links[-1] = original

        data = dict(links[-1], model="gemini-4-neon", effort="high", cwd="/work/vlog",
                    start="2026-11-30T02:10:00Z", end="2026-11-30T02:15:00Z", tokens=140,
                    attempts=[dict(id="a", timeout=True, retry=False, cost_usd_micros=120),
                              dict(id="b", timeout=False, retry=True, cost_usd_micros=150)])

        def pin():
            receipt.write_text(json.dumps(data))
            links[-1].update(receipt=str(receipt), receipt_sha256=hashlib.sha256(receipt.read_bytes()).hexdigest())

        pin()
        full = report()
        result = self.run_tool("--session-map", str(path))
        self.assertIn("gemini-4-neon | 270 | 1 | 120 | 1 | 150",
                      run_usage.markdown(result["sessions"], full))
        self.assertFalse(full["partial"])
        self.assertEqual(full["total_tokens"], 1172)
        provider = full["by_provider"]["antigravity"]
        self.assertEqual(provider["cost_usd_micros"], 270)
        self.assertEqual(provider["timeout_cost_usd_micros"], 120)
        self.assertEqual(provider["retry_cost_usd_micros"], 150)
        self.assertEqual(provider["calls"], 2)
        model = next(g for g in full["by_role"] if g["model"] == "gemini-4-neon")
        self.assertEqual(model["cost_usd_micros"], 270)
        self.assertIsNone(full["by_provider"]["codex"]["cost_usd_micros"])
        data["attempts"][1]["id"] = "a"
        pin()
        with self.assertRaises(ValueError):
            report()
        data["attempts"][1]["id"] = "b"
        data["attempts"][0]["cost_usd_micros"] = None
        pin()
        self.assertIsNone(report()["by_provider"]["antigravity"]["cost_usd_micros"])
        receipt.write_text("{}")
        self.assertTrue(report()["partial"])
        data["run_id"] = "other"
        pin()
        with self.assertRaises(ValueError):
            report()

    def test_counts_one_run(self):
        report = self.run_tool()
        rows = {row["agent"]: row for row in report["sessions"]}
        self.assertEqual(set(rows), {"codex", "claude"})
        codex = rows["codex"]
        self.assertEqual((codex["model"], codex["effort"]), ("gpt-6.2-astra", "xhigh"))
        self.assertEqual((codex["tokens"], codex["cached"], codex["max_input"]), (900, 800, 200))
        self.assertEqual((codex["calls"], codex["image_outputs"], codex["compactions"]), (2, 1, 1))
        self.assertEqual(codex["minutes"], 60.0)
        claude = rows["claude"]
        self.assertEqual((claude["tokens"], claude["cached"], claude["max_input"]), (132, 100, 125))
        self.assertEqual((claude["calls"], claude["image_outputs"], claude["compactions"]), (1, 1, 1))
        summary = report["summary"]
        self.assertEqual(summary["total_tokens"], 1032)
        self.assertEqual(summary["skipped_started_before"], 1)
        self.assertEqual(summary["by_role"][0]["agent"], "codex")

    def test_folder_boundary_and_unknown_counts(self):
        day = self.codex / "2026/11/30"
        for name, cwd in [("child", "/work/vlog/cut"), ("sibling", "/work/vlog-old")]:
            call = {"type": "response_item", "payload": {"type": "function_call", "call_id": "x"}}
            write(day / f"rollout-{name}.jsonl", [
                {"timestamp": "2026-11-30T02:10:00Z", "type": "session_meta",
                 "payload": {"cwd": cwd}}, call, call])
        result = self.run_tool()
        self.assertEqual(len(result["sessions"]), 3)
        row = next(r for r in result["sessions"] if "child" in r["file"])
        self.assertIsNone(row["tokens"])
        self.assertEqual(row["calls"], 1)
        self.assertIsNone(result["summary"]["total_tokens"])

    def test_cross_end(self):
        path = self.codex / "2026/11/30/rollout-a.jsonl"
        with path.open("a") as f:
            f.write('{"timestamp":"2026-11-30T06:00:00Z","type":"compacted"}\n')
        report = self.run_tool()
        self.assertEqual(report["summary"]["skipped_ended_after"], 1)
        self.assertEqual(report["summary"]["total_tokens"], 132)

    def test_prints_counts_not_content(self):
        text = json.dumps(self.run_tool())
        self.assertNotIn("ffmpeg", text)


if __name__ == "__main__":
    unittest.main()

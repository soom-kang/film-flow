"""Check run_usage.py against small synthetic Codex and Claude Code logs."""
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

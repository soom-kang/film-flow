"""Offline checks. The native macOS integration is explicitly opt-in."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import orca_scope


class Scope(unittest.TestCase):
    def test_profile_must_match_private_home(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            home = root / "home"
            profile = home / ".codex"
            profile.mkdir(parents=True)
            env = {"HOME": str(home), "CODEX_HOME": str(profile)}
            self.assertEqual(orca_scope.verify_codex_home(root, env), profile)
            self.assertRaises(
                orca_scope.Blocked, orca_scope.verify_codex_home, root, dict(env, HOME=str(root))
            )
            profile.rename(root / "other")
            profile.symlink_to(root / "other")
            self.assertRaises(orca_scope.Blocked, orca_scope.verify_codex_home, root, env)

    def test_exact_codex_companion(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            binary = root / "codex"
            binary.touch()
            host = root / "codex-code-mode-host"
            self.assertRaises(orca_scope.Blocked, orca_scope.codex_tool_host, binary)
            host.symlink_to(binary)
            self.assertRaises(orca_scope.Blocked, orca_scope.codex_tool_host, binary)
            host.unlink()
            host.touch(mode=0o700)
            self.assertEqual(orca_scope.codex_tool_host(binary), host)

    def test_supervised_mail_is_bound_to_one_worker(self):
        settings = {"model": "test", "effort": "high"}
        start = {"taskId": "t", "dispatchId": "d", "terminal": "worker", **settings}
        payload = {
            "taskId": "t",
            "dispatchId": "d",
            "outcome": "succeeded",
            "workerSettings": {"configured": settings, "runtime": settings},
        }
        message = {
            "id": "m",
            "from": "worker",
            "type": "worker_done",
            "body": "scope_nonce",
            "payload": payload,
        }

        def verify(*messages):
            return orca_scope.verify_mail(start, {"messages": messages}, "nonce")

        self.assertEqual(verify(message), "m")
        for batch in ((), (message, message)):
            self.assertRaises(orca_scope.Blocked, verify, *batch)
        for change in ({"type": "status"}, {"from": "owner"}, {"body": "scope_old"}):
            self.assertRaises(orca_scope.Blocked, verify, {**message, **change})
        for change in (
            {"taskId": "other"},
            {"dispatchId": "stale"},
            {"outcome": "failed"},
            {"workerSettings": {"configured": settings, "runtime": {**settings, "model": "other"}}},
        ):
            self.assertRaises(orca_scope.Blocked, verify, {**message, "payload": {**payload, **change}})

    def test_release_requires_exit_of_same_dispatch(self):
        start = {"runId": "r", "taskId": "t", "dispatchId": "d"}
        release = {"dispatchId": "d", "state": "released"}
        final = {
            **start,
            "stage": "settled",
            "state": "succeeded",
            "terminalState": "released",
            "liveness": "exited",
        }
        orca_scope.verify_release(start, release, final)
        for change in (
            {"liveness": "live"},
            {"liveness": "unknown"},
            {"runId": "other"},
            {"terminalState": "active"},
            {"state": "failed"},
        ):
            self.assertRaises(
                orca_scope.Blocked, orca_scope.verify_release, start, release, {**final, **change}
            )

    def test_requires_both_results_from_the_expected_provider(self):
        allowed = "fixture-nonce"
        denial = "cat: outside.txt: Operation not permitted"
        output = [allowed, denial]

        def valid(value, provider="expected"):
            return orca_scope.valid_result(value, allowed, "private-marker", provider, "expected")

        self.assertTrue(valid(output))
        self.assertFalse(valid(output, "other"))
        for value in (None, "SCOPE_OK", allowed, denial, [*output, "private-marker"]):
            self.assertFalse(valid(value))

    def test_refuses_arguments_before_startup(self):
        result = subprocess.run(
            [sys.executable, "-I", "-B", orca_scope.__file__, "--input", "not-a-file"],
            check=False,
            capture_output=True,
            text=True,
            timeout=5,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn('"media": "BLOCKED"', result.stdout)

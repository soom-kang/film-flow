import concurrent.futures
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
import grant_ledger as ledger

G = dict(
    ref="g",
    version=6,
    mode="balanced",
    target="demo",
    budget_ref="b",
    policy_sha256="a" * 64,
    issued_by="owner",
    issued_at="2020-01-01T00:00:00Z",
    expires_at="2099-01-01T00:00:00Z",
    max_uses=1,
)


def compete(path, req):
    try:
        return ledger.reserve(path, G, req, {"name": req})
    except ValueError:
        return None


class Grants(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.path = Path(d.name) / "ledger.db"
        ledger.register(self.path, G)

    def test_race(self):
        with concurrent.futures.ProcessPoolExecutor(2) as pool:
            a, b = pool.map(compete, [self.path] * 2, ["a", "b"])
        self.assertEqual(bool(a) + bool(b), 1)
        req = "a" if a else "b"
        ref = a or b
        self.assertEqual(compete(self.path, req), ref)
        with self.assertRaises(ValueError):
            ledger.reserve(self.path, G, req, {"name": "changed"})
        self.assertFalse(ledger.check(self.path, ref, "run"))
        for _ in range(2):
            ledger.settle(self.path, ref, "run")
        self.assertTrue(ledger.check(self.path, ref, "run"))
        from unittest.mock import patch

        with patch("socket.gethostname", return_value="foreign"):
            self.assertFalse(ledger.check(self.path, ref, "run"))
        self.assertFalse(ledger.check(self.path, ref, "other"))
        with self.assertRaises(ValueError):
            ledger.release(self.path, ref, "NOT_CREATED")
        ledger.revoke(self.path, "g")
        self.assertFalse(ledger.check(self.path, ref, "run"))

    def test_unknown_expired_tamper_unavailable(self):
        ref = compete(self.path, "a")
        with self.assertRaises(ValueError):
            ledger.release(self.path, ref, "UNKNOWN")
        self.assertIsNone(compete(self.path, "b"))
        ledger.release(self.path, ref, "NOT_CREATED")
        with self.assertRaises(ValueError):
            ledger.reserve(self.path, dict(G, target="else"), "b", {})
        with self.assertRaises(ValueError):
            ledger.register(self.path, dict(G, ref="other", expires_at="2022-01-01T00:00:00Z"))
        self.assertTrue(compete(self.path, "b"))
        self.path.write_bytes(b"bad")
        with self.assertRaises(sqlite3.DatabaseError):
            ledger.reserve(self.path, G, "c", {})

    def test_scope_and_record_tampering(self):
        ref = compete(self.path, "request")
        ledger.settle(self.path, ref, "run")
        self.assertTrue(ledger.check(self.path, ref, "run", G))
        self.assertFalse(ledger.check(self.path, ref, "run", dict(G, version=6.0)))
        self.assertFalse(ledger.check(self.path, ref, "run", dict(G, run_id="other")))
        self.assertFalse(ledger.check(self.path, ref, "run", dict(G, grant_reservation_ref="other")))
        with ledger.transaction(self.path) as db:
            db.execute(
                "UPDATE grants SET body=?", (ledger.encoded(dict(G, expires_at="2098-01-01T00:00:00Z")),)
            )
        self.assertFalse(ledger.check(self.path, ref, "run", G))

    def test_conflicting_reservation_scope(self):
        for change in (
            dict(target="other"),
            dict(mode="quality-first"),
            dict(budget_ref="other"),
            dict(policy_sha256="b" * 64),
            dict(version=6.0),
        ):
            with self.assertRaises(ValueError):
                ledger.reserve(self.path, G, "request", change)
        self.assertTrue(ledger.reserve(self.path, G, "request", {"target": "demo"}))

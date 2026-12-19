import hashlib
import stat
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
from delivery_manifest import verify_delivery
from media import sha
from v6_state import digest


def hashed(data):
    return hashlib.sha256(data).hexdigest()


class Delivery(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.paths = dict(movie="movie.mp4", mac="handoff.zip", project="draft")
        (self.root / "movie.mp4").write_bytes(b"accepted")
        (self.root / "draft").mkdir()
        (self.root / "draft/draft.json").write_bytes(b"{}")
        self.inventory = dict(project={"draft.json": hashed(b"{}")})
        self.state = dict(
            stage="ACCEPTED",
            lock=dict(lock_id="l", timeline_digest="a" * 64),
            verified=dict(x_sha256=hashed(b"comparison"), y_sha256=hashed(b"other")),
            run=dict(deliverables=list(self.paths)),
        )
        self.results = dict.fromkeys(self.paths, "PASS")
        self.prepare({"folder/draft.json": b"{}"})

    def prepare(self, files):
        path = self.root / "handoff.zip"
        with zipfile.ZipFile(path, "w") as z:
            for name, data in files.items():
                z.writestr(name, data)
        self.inventory["mac"] = {getattr(k, "filename", k): hashed(v) for k, v in files.items()}
        outputs = dict(movie=hashed(b"accepted"), mac=sha(path), project=digest(self.inventory["project"]))
        self.state["candidate"] = dict(
            self.state["lock"],
            outputs=outputs,
            file_set_digest=digest(outputs),
            render_sha256=outputs["movie"],
            candidate_id="c",
            rendered_check_digest="c" * 64,
        )

    def check(self):
        return verify_delivery(
            self.root, self.state, self.paths, self.inventory, [hashed(b"temp")], self.results
        )

    def test_alias_or_unreviewed_subtitle(self):
        for key in ("video", "srt"):
            c = self.state["candidate"]
            c["outputs"][key] = c["outputs"]["movie"]
            c["file_set_digest"] = digest(c["outputs"])
            self.state["run"]["deliverables"] = list(c["outputs"])
            self.paths[key] = "alt." + ("mp4" if key == "video" else "srt")
            (self.root / self.paths[key]).write_bytes(b"accepted")
            self.results[key] = "PASS"
            self.assertRaises(ValueError, self.check)
            (self.root / self.paths.pop(key)).unlink()
            self.results.pop(key)
            c["outputs"].pop(key)

    def test_delivery(self):
        self.assertEqual(self.check()["manifest"], "PASS")
        self.state["stage"] = "FROZEN"
        self.assertRaises(ValueError, self.check)
        self.state["stage"] = "ACCEPTED"
        self.state["lock"]["timeline_digest"] = "f" * 64
        self.assertRaises(ValueError, self.check)

    def test_excluded_or_traversal_even_if_listed(self):
        link = zipfile.ZipInfo("link")
        link.external_attr = stat.S_IFLNK << 16
        for items in (
            {"renamed.mp4": b"comparison"},
            {"other.dat": b"temp"},
            {link: b"outside"},
            {"../outside": b"oops"},
            {"a": b"", "A": b""},
            {"x\\y": b""},
        ):
            self.prepare(items)
            self.assertRaises(ValueError, self.check)

    def test_extra_files_or_stale_outputs(self):
        (self.root / "extra").symlink_to("movie.mp4")
        self.assertRaises(ValueError, self.check)
        (self.root / "extra").unlink()
        self.inventory["mac"] = {}
        self.assertRaises(ValueError, self.check)
        self.prepare({"draft.json": b"{}"})
        (self.root / "movie.mp4").write_bytes(b"replacement")
        self.assertRaises(ValueError, self.check)

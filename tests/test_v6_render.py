import copy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
from check_render_v6 import verify
from scene_render import file_sha, render


def fixture(root, fps="24/1"):
    source = root / "src.mp4"
    subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-f",
            "lavfi",
            "-i",
            "testsrc2=s=96x64:r=" + fps + ":d=1",
            "-f",
            "lavfi",
            "-i",
            "sine=d=1:r=48000",
            "-c:v",
            "libx264",
            "-c:a",
            "alac",
            str(source),
        ],
        check=True,
    )
    return source, dict(
        fps=fps,
        source_sha256=file_sha(source),
        cuts=[[0, 4, True], [8, 4, True]],
        cues=[[0, ".1", "Hello"]],
        protection=[],
    )


class Render(unittest.TestCase):
    def test_ntsc_and_audio(self):
        for fps in ["24/1", "30000/1001", "60000/1001"]:
            with tempfile.TemporaryDirectory() as d:
                root = Path(d)
                src, plan = fixture(root, fps)
                path = root / "out.mp4"
                receipt = render(src, plan, path)
                self.assertEqual(verify(path, plan, receipt)["status"], "PASS")
                self.assertTrue(receipt["audio"]["signals"])
                self.assertEqual(receipt["source_frame_map"][4]["pts"], receipt["source_pts"][8])
                changed = copy.deepcopy(receipt)
                changed["source_frame_map"][3]["pts"] += 1
                self.assertNotEqual(verify(path, plan, changed)["status"], "PASS")
                path.with_suffix(".srt").write_text("invalid")
                self.assertNotEqual(verify(path, plan, receipt)["status"], "PASS")

    def test_protection_and_silence(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            src, plan = fixture(root)
            path = root / "out.mp4"
            plan.update(protection=[[0, ".01"]], cuts=[[0, 8, False]])
            receipt = render(src, plan, path)
            self.assertFalse(receipt["audio"]["signals"])
            self.assertNotEqual(verify(path, plan, receipt)["status"], "PASS")
            checked = {str(i): dict(exposed=False, overmasked=False) for i in [0, 1]}
            self.assertEqual(verify(path, plan, receipt, checked)["status"], "PASS")
            with self.assertRaises(ValueError):
                render(src, dict(plan, cuts=[[23, 5, True]]), root / "bad.mp4")

    def test_editor_effects_and_handle(self):
        from check_render_v6 import editor_receipt
        from v6_state import digest

        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            src, plan = fixture(root)
            path = root / "approved.mp4"
            r = render(src, plan, path)
            effect = dict(
                track="dissolve",
                span=[1, 5],
                handle=[2, 6],
                keyframes=[0, 1],
                source_digest=plan["source_sha256"],
                audio_samples=[2000, 10000],
            )
            export = dict(plan, editor_effects=[effect])
            evidence = dict(
                render_sha256=r["render_sha256"],
                edl_sha256=digest(export),
                source_frame_map=r["source_frame_map"],
                rgb_sha256=r["rgb_sha256"],
                audio=r["audio"],
                effects=[effect],
                provenance="editor-export",
            )
            bound = editor_receipt(src, export, evidence)
            self.assertEqual(verify(path, export, bound)["status"], "PASS")
            bad = dict(effect, handle=[2, 99])
            export["editor_effects"] = [bad]
            with self.assertRaises(ValueError):
                editor_receipt(src, export, dict(evidence, edl_sha256=digest(export), effects=[bad]))
            with self.assertRaises(ValueError):
                render(src, export, root / "unsupported.mp4")


class BetaMedia(unittest.TestCase):
    def test_mixed_sources(self):
        from scene_render import digest

        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            a, plan = fixture(root)
            b = root / "rotated.mp4"
            subprocess.run(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-display_rotation:v:0",
                    "90",
                    "-i",
                    str(a),
                    "-c",
                    "copy",
                    str(b),
                ],
                check=True,
            )
            sources = {"a": file_sha(a), "b": file_sha(b)}
            plan.update(
                sources=sources,
                source_sha256=digest(sources),
                cuts=[["a", 0, 4, True], ["b", 2, 4, True], ["a", 5, 3, False]],
            )
            path = root / "final.mp4"
            receipt = render({"a": a, "b": b}, plan, path)
            self.assertEqual(receipt["sources"]["b"]["size"], [64, 96])
            self.assertEqual(
                [r["source_digest"] for r in receipt["source_frame_map"]],
                [sources[k] for k in "aaaabbbbaaa"],
            )
            self.assertEqual(verify(path, plan, receipt)["status"], "PASS")
            with self.assertRaises(ValueError):
                render({"a": b, "b": a}, plan, root / "bad.mp4")

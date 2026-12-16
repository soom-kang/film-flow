from unittest.mock import patch
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
import media


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
class Video(unittest.TestCase):
    def test_real_decode(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            src = root/"source.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            "testsrc2=size=160x90:rate=30:duration=1", "-vf",
                            "select=not(eq(n\\,4)),setpts=PTS+0.2/TB", "-fps_mode", "vfr",
                            "-c:v", "libx264", str(src)], check=True)
            source_hash = media.sha(src)
            spec = {"permission": "test", "width": 160, "height": 90, "fps": 30,
                    "audio": "silent", "cuts": [{"source": src.name, "start": 0, "end": 12}]}
            cache = root/"cache"
            a = media.render(root, spec, cache, root/"one.mp4")
            self.assertEqual(a["frames"], 13)
            self.assertGreater(a["map"][0]["source_pts"][0], 0)
            self.assertEqual(a["map"][0]["source_pts"][1]-a["map"][0]["source_pts"][0], 13*512)
            b = media.render(root, spec, cache, root/"two.mp4")
            self.assertEqual(a["decoded"], b["decoded"])
            self.assertTrue(b["reuse"])
            self.assertEqual(a["decoded"], media.check(root/"two.mp4", 13, 30))
            with patch.object(media, "probe", wraps=media.probe) as probe:
                changed = dict(spec, cuts=[dict(spec["cuts"][0], end=10)])
                media.render(root, changed, cache, root/"short.mp4")
                probe.assert_not_called()
                media.render(root, dict(changed, permission="other"), cache, root/"other.mp4")
                probe.assert_called_once()
            (cache/a["key"]/"edit.mp4").write_bytes(b"corrupt")
            with self.assertRaisesRegex(ValueError, "cache mismatch"):
                media.render(root, spec, cache, root/"third.mp4")
            self.assertFalse((root/"third.mp4").exists())
            self.assertEqual(a["digest"], media.sha(root/"two.mp4"))
            with self.assertRaises(FileExistsError):
                media.render(root, spec, cache, src)
            self.assertEqual(media.sha(src), source_hash)
            spec["cuts"][0]["end"] = 999
            with self.assertRaises(ValueError):
                media.render(root, spec, cache, root/"bad.mp4")
            self.assertFalse((root/"bad.mp4").exists())
            self.assertRaises(ValueError, media.check, root/"one.mp4", 11, 30)
            self.assertRaises(ValueError, media.check_srt, "1\n00:00:00,000 --> 00:00:01,000\nx", .5)

    def test_audio_and_coverage(self):
        import check_render
        with tempfile.TemporaryDirectory() as d:
            movie = Path(d)/"audio.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            "testsrc2=size=160x90:rate=30:duration=1", "-f", "lavfi", "-i",
                            "sine=duration=1", "-c:v", "libx264", "-c:a", "aac", str(movie)], check=True)
            spec = dict(digest=media.sha(movie), frames=30, fps=30, audio="required",
                        cues="", ranges=[[0, 2], [28, 30]], observations={
                            str(i): dict(exposed=i == 0, overmasked=i == 28)
                            for i in (0, 1, 2, 27, 28)})
            report = check_render.measure(movie, spec)
            self.assertEqual(report["status"], "BLOCKED")
            self.assertEqual(report["audio"]["channels"], 1)
            self.assertEqual(report["protection"], dict(exposed=[0], overmasked=[28], unchecked=[29]))
            self.assertRaises(ValueError, check_render.measure, movie, dict(spec, audio="silent"))

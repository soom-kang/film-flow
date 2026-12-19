import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1]/"skills/film-flow/scripts"
sys.path.insert(0, str(SCRIPTS))
import check_render
import edit_plan
import media
import select_refs


class Editing(unittest.TestCase):
    def test_picture_scope(self):
        self.assertEqual(check_render.changed_ranges("abcde", "abcde"), [])
        self.assertEqual(check_render.changed_ranges("abcde", "abXde"), [[1, 4]])
        self.assertEqual(check_render.changed_ranges("abcde", "abc"), [[0, 3]])
        images = [dict(sha256=k*64, frame=n) for n, k in enumerate("abb")]
        packet = select_refs.packet(dict(role="creative", images=images, image_budget=1))
        self.assertEqual(packet["image_status"], "SPLIT_REQUIRED")
        self.assertEqual(packet["images"]["b"*64], [1, 2])
        self.assertEqual(packet["unique_images"], 2)

    @unittest.skipUnless(shutil.which("ruby"), "Ruby YAML reader required")
    def test_dispatch(self):
        def check(packet, code=0, *flags):
            with tempfile.TemporaryDirectory() as d:
                file = Path(d)/"request.json"
                file.write_text(json.dumps(packet))
                proc = subprocess.run(["ruby", SCRIPTS/"dispatch_check.rb", file, *flags],
                                      capture_output=True, text=True)
                self.assertEqual(proc.returncode, code, proc.stderr + proc.stdout)
                return json.loads(proc.stdout)
        settings = dict(provider="codex", model="gpt-6.2-sol", effort="high")
        packet = dict(version=4, role="source_preparation", requested=settings)
        self.assertFalse(check(packet)["runtime_checked"])
        check(packet, 2, "--confined")
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            task = root/"review"
            task.mkdir()
            scratch = task/"scratch"
            scratch.mkdir(mode=0o700)
            scope = dict(root=str(root), task=str(task), scratch=str(scratch))
            scoped = dict(packet, write_scope=scope)
            diagnostic = check(scoped)
            pin = diagnostic["scope_pin"]
            self.assertEqual(diagnostic["media"], "BLOCKED")
            for request in (scoped, dict(scoped, probe="PASS", native_worker="verified")):
                blocked = check(request, 2, "--confined")
                self.assertEqual(blocked["paths"], "MATCH")
                self.assertEqual(blocked["scope_pin"], pin)
                self.assertEqual(blocked["media"], "BLOCKED")
            check(scoped, 2, "--confine")
            (scratch/"observation").write_text("seen")
            check(scoped, 2)
            returned = dict(scoped, actual=settings)
            check(returned, 2)
            scope.update(pin=pin, status="confined")
            self.assertEqual(check(returned)["scope_pin"], pin)
            self.assertEqual(check(returned, 2, "--confined")["media"], "BLOCKED")
            for status in ("unknown", "violated"):
                check(dict(returned, write_scope=dict(scope, status=status)), 2)
            check(dict(returned, write_scope=dict(scope, pin="wrong")), 2)
            alias = task/"alias"
            alias.symlink_to(scratch)
            for bad in (alias, root, task/"..", task.parent/"peer"):
                check(dict(scoped, write_scope=dict(scope, scratch=str(bad))), 2)
            scratch.chmod(0o755)
            check(returned, 2)

        exp = dict(packet, version="v5-experiment", arm="2", target="clips",
                   approval=dict(ref="ok", target="clips", arm="2"))
        self.assertEqual(check(exp)["expected"], settings)
        check(dict(exp, actual=settings))
        check(dict(exp, target="other"), 2)
        check(dict(exp, requested=dict(settings, model="gpt-6.3-astra")), 2)
        check(dict(exp, actual=dict(settings, effort="medium")), 2)
        check(dict(exp, arm="3", approval=dict(ref="ok", target="clips", arm="3")), 2)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
    def test_reuse_timing_and_protection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root/"shot.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            "testsrc2=size=160x90:rate=30:duration=1", "-c:v", "libx264", src],
                           check=True)
            asset = dict(sha256=media.sha(src), inspection_ref="source", protected=[[12, 16]])
            cut = dict(source=src.name, source_frames=[0, 20])
            plan = dict(fps=30, permission="fixture", sources={src.name: asset},
                        segments=[cut, dict(cut, source_frames=[20, 30], crop=[0, 0, 80, 45])])
            def inspect():
                return edit_plan.inspect_plan(root, plan, root/"cache")
            with patch.object(edit_plan, "analyze", wraps=edit_plan.analyze) as analyze:
                report = inspect()
                plan["segments"][1]["dissolve_frames"] = 3
                second = inspect()
                self.assertEqual(second["frames"], 27)
                self.assertNotEqual(report["plan_digest"], second["plan_digest"])
                self.assertEqual(analyze.call_count, 1)
                plan["permission"] = "separate"
                inspect()
                self.assertEqual(analyze.call_count, 2)
            self.assertTrue({"short_opening", "short_shot", "check_detail"}.issubset(
                {f["kind"] for f in report["flags"]}))
            self.assertEqual(report["ranges"], [[12, 16]])
            spec = dict(digest=asset["sha256"], frames=30, fps=30, audio="silent",
                        ranges=[], cues="", plan_digest=report["plan_digest"])
            self.assertRaises(ValueError, check_render.measure, src, spec, report)
            extra = dict(spec, ranges=[[12, 16]], observations={
                str(i): dict(exposed=False, overmasked=False) for i in range(11, 17)})
            del extra["plan_digest"]
            unbound = check_render.measure(src, extra)
            self.assertEqual(unbound["status"], "BLOCKED")
            self.assertIn("candidate_bound_protection", unbound["missing"])
            spec.update(inspection_ref="observer", inspection_digest=spec["digest"])
            result = check_render.measure(src, spec, report)
            self.assertEqual(result["protection"]["unchecked"], list(range(11, 17)))
            self.assertEqual(result["status"], "BLOCKED")
            self.assertRaises(ValueError, check_render.measure, src, spec, second)
            asset["sha256"] = "0"*64
            self.assertRaises(ValueError, inspect)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
    def test_neutral_handoff(self):
        import evidence
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            movie = root/"shot.mp4"
            media.run("ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                      "testsrc2=size=160x90:rate=30:duration=1", movie)
            req = dict(role="analyze", kind="source", run_id="r", permission="local",
                       revision="s", frames=[8, 0, 8], sha256=media.sha(movie))
            src = root/"src"
            pin = evidence.prepare(movie, req, src)["manifest_sha256"]
            asset = dict(sha256=req["sha256"], inspection_ref="native", protected=[[3, 6]])
            plan = dict(permission="local", fps=30, sources={movie.name: asset},
                        segments=[dict(source=movie.name, source_frames=[0, 30])])
            fresh = edit_plan.inspect_plan(root, plan, root/"cold")
            with patch.object(edit_plan, "analyze", side_effect=AssertionError):
                warm = edit_plan.inspect_plan(root, plan, root/"warm", run_id="r",
                                              packets=[(src, pin, "s")])
                self.assertEqual(warm, fresh)
                self.assertEqual(warm["ranges"], [[3, 6]])
                second = evidence.prepare(movie, dict(req, role="plan", frames=[8, 9]),
                                          root/"plan", (src, pin))
                self.assertEqual((second["generated"], second["reused"]), (1, 1))
                self.assertFalse((root/"plan/f00000000.png").exists())
                asset["inspection_ref"] = ""
                self.assertRaises(ValueError, edit_plan.inspect_plan, root, plan, root/"warm",
                                  run_id="r", packets=[(src, pin, "s")])
            for change in [dict(run_id="other"), dict(permission="new"), dict(revision="s2"),
                           dict(sha256="0"*64), dict(kind="candidate", role="creative"),
                           dict(frames=[30]), dict(frames=list(range(257)))]:
                self.assertRaises(ValueError, evidence.prepare, movie, dict(req, **change),
                                  root/"bad", (src, pin))
                self.assertFalse((root/"bad").exists())
            self.assertRaises(ValueError, evidence.prepare, movie, req, root/"bad", (src, "0"*64))
            target = src/"f00000008.png"
            target.chmod(0o600)
            target.write_bytes(b"broken")
            self.assertRaises(ValueError, evidence.prepare, movie, req, root/"bad", (src, pin))

            req.update(role="technical", kind="candidate", revision="lock1")
            neutral = root/"review"
            key = evidence.prepare(movie, req, neutral)["manifest_sha256"]
            self.assertFalse((neutral/"signals.json").exists())
            task = dict(req, packet=[neutral, key], session="a", image_budget=1)
            first = select_refs.packet(task)
            self.assertEqual(first["image_status"], "SPLIT_REQUIRED")
            self.assertEqual(sum(map(len, first["images"].values())), 3)
            loaded = {r["path"]: r["version"] for r in first["references"]}
            task.update(loaded=loaded, viewed=dict(binding=first["binding"], loaded=loaded,
                                                    digests=first["load_images"][:1]))
            self.assertEqual(select_refs.packet(task)["image_status"], "READY")
            self.assertFalse(select_refs.packet(task)["references"][0]["load"])
            for change in [dict(session="b"), dict(role="creative")]:
                other = select_refs.packet(dict(task, **change))
                self.assertEqual(other["load_images"], first["load_images"])
                self.assertTrue(other["references"][0]["load"])
            self.assertRaises(ValueError, select_refs.packet, dict(task, frames=[1]))
            self.assertRaises(ValueError, select_refs.packet, dict(task, revision="lock2"))

    def test_rotated_evidence_blocked(self):
        info = dict(streams=[dict(side_data_list=[dict(rotation=90)])])
        with patch.object(media, "run", return_value=json.dumps(info)):
            self.assertRaisesRegex(ValueError, "orientation", edit_plan.check_orientation, Path("."))

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
    def test_first_cut_comparison(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            movie = root/"test.mp4"
            media.run("ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                      "testsrc2=size=160x90:rate=30:duration=2", movie)
            digest = media.sha(movie)
            asset = dict(sha256=digest, inspection_ref="native", protected=[[28, 35]])
            def cut(a, b, **extra):
                return dict(source=movie.name, source_frames=[a, b], **extra)
            plan = dict(fps=30, permission="scope", sources={movie.name: asset},
                        segments=[cut(0, 30), cut(30, 53, dissolve_frames=8)])
            notes = dict(marks={"29": ["left", 25], "30": ["right", 44]},
                         subject=[0, 6], settle=[51, 57], unresolved_tail=[45, 53],
                         tilt={"52": 2.4},
                         keep=[dict(span=[56, 60], box=[0, 20, 10, 5])])
            options = dict(alternative=[cut(0, 24), cut(30, 60)], bounds=[45, 55],
                           required=[movie.name], observations={digest: notes})
            def compare():
                return edit_plan.compare_plans(root, plan, root/"cache", options)
            with patch.object(edit_plan, "analyze", wraps=edit_plan.analyze) as calls:
                result = compare()
                self.assertEqual(calls.call_count, 1)
            a, b = result["A"], result["B"]
            self.assertTrue({"opposing_dissolve", "horizon_jump", "opening_tail",
                             "ending_unresolved", "brief_read", "cut_on_action", "terminal_tilt"} <= {f["kind"] for f in a["flags"]})
            self.assertEqual(a["frames"], 45)
            self.assertEqual(b["frames"], 54)
            self.assertEqual(b["ranges"], [[24, 29]])
            self.assertEqual(b["blockers"], [])
            self.assertIn("inspect_join", {f["kind"] for f in b["flags"]})
            self.assertIn("inspect_terminal_tilt", {f["kind"] for f in b["flags"]})
            notes["marks"] = {"29": ["left", 27], "30": ["right", 36]}
            self.assertNotIn("horizon_jump", {f["kind"] for f in compare()["A"]["flags"]})
            options["alternative"][1]["crop"] = [8, 0, 152, 90]
            self.assertIn("edge_loss", {f["kind"] for f in compare()["B"]["blockers"]})
            notes.pop("keep")
            self.assertIn("inspect_edges", {f["kind"] for f in compare()["B"]["blockers"]})
            options["alternative"] = [cut(0, 30), cut(30, 53)]
            self.assertIn("pan_reversal", {f["kind"] for f in compare()["B"]["flags"]})
            options["alternative"] = [cut(0, 30)]
            self.assertEqual(compare()["B"]["blockers"][0]["kind"], "duration")
            options["alternative"] = plan["segments"]
            self.assertRaises(ValueError, compare)
            options["alternative"] = [cut(0, 60)]
            options["alternative"] = [cut(0, 30), cut(0, 30, dissolve_frames=20),
                                      cut(0, 30, dissolve_frames=20)]
            self.assertRaisesRegex(ValueError, "overlapping dissolves", compare)
            options["alternative"] = [cut(0, 60)]
            notes["marks"]["29"] = ["left", 100]
            self.assertRaises(ValueError, compare)

    def test_clear_beats_and_final_fade(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            movie = root/"coast.mp4"
            movie.write_bytes(b"indexed fixture")
            digest = media.sha(movie)
            asset = dict(sha256=digest, inspection_ref="native", protected=[[54, 60]])
            cuts = [dict(source=movie.name, source_frames=[0, 30]),
                    dict(source=movie.name, source_frames=[30, 60], dissolve_frames=6,
                         fade_out_frames=5)]
            plan = dict(fps=30, permission="scope", sources={movie.name: asset}, segments=cuts)
            stream = dict(pts=list(range(61)), time_base="1/30", width=160, height=90,
                          YAVG=[30]*24+[60]*12+[90]*24, SATAVG=[50]*60)
            notes = dict(subject=[30, 41], settle=[51, 58], unresolved_tail=[55, 59],
                         marks={"23": ["left", 20], "36": ["right", 40]},
                         tilt={"54": 2}, keep=[])
            opts = dict(bounds=[54, 54], required=[movie.name], observations={digest: notes})
            def check():
                with patch.object(media, "source_index", return_value=stream):
                    return edit_plan.focus_plan(root, plan, root/"cache", opts)["A"]
            result = check()
            flags = {f["kind"]: f for f in result["flags"]}
            self.assertEqual(result["clear_frames"], [24, 19])
            self.assertEqual(result["ranges"], [[48, 54]])
            self.assertEqual(flags["partial_read"]["shown"], 5)
            self.assertEqual(flags["check_color"]["luma_delta"], 60)
            self.assertTrue(flags["horizon_jump"]["color_shift"])
            self.assertEqual(flags["horizon_jump"]["clear_pair"], [23, 30])
            self.assertEqual(result["ending_window"]["lead_in_clear"], [24])
            self.assertEqual(result["ending_window"]["timeline_room"], 0)
            self.assertEqual(flags["terminal_tilt"]["frame"], 48)
            self.assertEqual(flags["fade_on_action"]["frame"], 49)
            self.assertEqual(flags["fade_over_ending"]["obscured_risk_frames"], 3)
            self.assertTrue({"opposing_dissolve", "horizon_jump"} <= flags.keys())
            self.assertNotIn("clear_after_settle", result)
            notes["settle"] = [48, 50]
            self.assertEqual(check()["clear_after_settle"], 5)
            cuts[1]["crop"] = [0, 45, 80, 45]
            self.assertIn("horizon_cropped", {f["kind"] for f in check()["flags"]})
            del cuts[1]["crop"]
            cuts[1]["fade_out_frames"] = 24
            self.assertIn("no_clear_ending", {f["kind"] for f in check()["flags"]})
            for invalid in (25, -1, True, 0.5):
                cuts[1]["fade_out_frames"] = invalid
                self.assertRaisesRegex(ValueError, "invalid final fade", check)
            cuts[1]["fade_out_frames"] = 0
            self.assertNotEqual(check()["plan_digest"], result["plan_digest"])
            cuts.insert(1, dict(source=movie.name, source_frames=[0, 30]))
            opts["bounds"] = [84, 84]
            notes["subject"] = [0, 9]
            hold = next(f for f in check()["flags"] if f["kind"] == "hold_after_subject")
            self.assertEqual((hold["frame"], hold["frames"]), (39, 15))
            cuts[0]["fade_out_frames"] = 1
            self.assertRaisesRegex(ValueError, "invalid final fade", check)

    def test_arc_review_keeps_preferences_separate(self):
        from review_cut import route
        note = dict(kind="recommended", span=[0, 5], evidence="brief hold")
        cut = dict(candidate="C1", lock="L1", digest="a"*64, frames=20, evidence="review",
                   technical="PASS", protection="PASS", direction="PASS_WITH_NOTES",
                   results=dict(arc=dict(note, kind="met"), pacing=note, continuity=note))
        packet = dict(run_id="R", criteria=dict(arc="build", pacing="read", continuity="gaze"),
                      current=cut)
        self.assertEqual(route(packet)["action"], "OWNER_REVIEW")
        cut["results"]["arc"] = dict(kind="required", span=[0, 20], evidence="ordered playback",
                                     impact="opening and fade hide the build",
                                     outcome="show the shift into motion")
        self.assertEqual(route(packet)["action"], "CHECKPOINT")
        cut["direction"] = "REVISE"
        self.assertEqual(route(packet)["action"], "REPAIR_REQUIRED")
        cut["results"]["arc"] = dict(kind="missing")
        self.assertEqual(route(packet)["action"], "CHECKPOINT")

    def test_format_and_pinned_rough_handoff(self):
        self.assertIn("editing/profiles.md", select_refs.select(dict(role="plan", format="travel_opening")))
        self.assertNotIn("editing/profiles.md", select_refs.select(dict(role="creative", format="travel_opening")))
        import hashlib
        with tempfile.TemporaryDirectory() as d:
            pins = {}
            def pin(name, value):
                path = Path(d)/name
                path.write_text(json.dumps(value))
                pins[name] = [str(path), media.sha(path)]
            plan = dict(fps=30, segments=[])
            pin("plan", plan)
            key = hashlib.sha256(json.dumps(plan, sort_keys=True).encode()).hexdigest()
            base = dict(plan_digest=key, frames=90, fps=30, shots=[], ranges=[[10, 20]], status="REVIEW")
            pin("picture", base)
            choice = dict(base, flags=[], clear_frames=[90], ending_window={}, limits=[], blockers=[],
                          clear_after_settle=0)
            alternatives = dict(A=dict(plan_digest="other", private_note="hidden"), B=choice)
            pin("comparison", alternatives)
            req = dict(role="rough", rough_inputs=pins)
            packet = select_refs.packet(req)
            self.assertIn("editing/protection.md", [r["path"] for r in packet["references"]])
            summary = packet["cut"]
            self.assertEqual(summary["clear_after_settle"], 0)
            self.assertEqual(summary["ranges"], base["ranges"])
            self.assertNotIn("hidden", json.dumps(summary))
            self.assertRaises(ValueError, select_refs.packet, dict(req, role="creative"))
            pin("picture", dict(base, ranges=[]))
            self.assertRaises(ValueError, select_refs.packet, req)
            pin("picture", base)
            choice["blockers"] = ["edge_loss"]
            pin("comparison", alternatives)
            self.assertRaises(ValueError, select_refs.packet, req)
            pins["comparison"][1] = "0"*64
            self.assertRaisesRegex(ValueError, "stale", select_refs.packet, req)

    def test_color_targets(self):
        stream = dict(codec_type="video", color_space="bt709", color_range="tv")
        tags = check_render.color_signaling([stream], {})
        self.assertEqual(tags["unspecified"], ["color_primaries", "color_transfer"])
        self.assertFalse(tags["failed"])
        target = dict(color_transfer="bt709", color_primaries="bt709")
        self.assertEqual(set(check_render.color_signaling([stream], target)["failed"]), set(target))
        stream.update(target)
        self.assertFalse(check_render.color_signaling([stream], target)["failed"])
        self.assertRaises(ValueError, check_render.color_signaling, [stream], dict(color_range="unknown"))
        self.assertRaises(ValueError, check_render.color_signaling, [stream], dict(typo="bt709"))

    def test_review_decisions(self):
        from review_cut import route
        def finding(kind):
            return dict(kind=kind, span=[3, 8], evidence="sequence", impact="lost payoff",
                        outcome="show the crest before fading")
        a = dict(candidate="C1", lock="L1", digest="a"*64, frames=10, evidence="receipt",
                 technical="PASS", protection="PASS", direction="REVISE",
                 results=dict(arc=finding("met"), ending=finding("required")))
        packet = dict(run_id="R", criteria=dict(arc="rise", ending="resolve"), current=a)
        self.assertEqual(route(packet)["action"], "REPAIR_REQUIRED")
        packet["source_limits"] = dict(ending="verified source ends before the required beat")
        self.assertEqual(route(packet)["action"], "CHECKPOINT")
        del packet["source_limits"]
        b = dict(a, candidate="C2", lock="L2", digest="b"*64,
                 results=dict(arc=finding("required"), ending=finding("met")))
        packet.update(previous=a, current=b, comparison=dict(before=a["digest"], after=b["digest"],
                                                            evidence="paired playback", regressions=[]))
        self.assertEqual(route(packet)["action"], "KEEP_PREVIOUS")
        self.assertEqual(route(packet)["new_required"], ["arc"])
        b["results"] = dict(arc=finding("recommended"), ending=finding("preference"))
        self.assertEqual(route(packet)["action"], "CHECKPOINT")
        b["direction"] = "PASS_WITH_NOTES"
        self.assertEqual(route(packet)["action"], "OWNER_REVIEW")
        packet["comparison"]["regressions"] = ["arc"]
        self.assertEqual(route(packet)["action"], "KEEP_PREVIOUS")
        packet["comparison"]["regressions"] = []
        b["protection"] = "FAIL"
        self.assertEqual(route(packet)["action"], "CHECKPOINT")
        b["protection"] = "PASS"
        del b["results"]["arc"]
        self.assertEqual(route(packet)["action"], "CHECKPOINT")
        packet["comparison"]["after"] = "c"*64
        self.assertRaises(ValueError, route, packet)
        b["digest"] = a["digest"]
        self.assertRaises(ValueError, route, packet)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
    def test_local_alternative(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            movie = root/"shot.mp4"
            media.run("ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                      "testsrc2=size=160x90:rate=30:duration=2", movie)
            h = media.sha(movie)
            asset = dict(sha256=h, inspection_ref="native", protected=[[48, 54]])
            plan = dict(fps=30, permission="local", sources={movie.name: asset},
                        segments=[dict(source=movie.name, source_frames=[0, 30]),
                                  dict(source=movie.name, source_frames=[30, 60])])
            opts = dict(bounds=[50, 60], required=[movie.name],
                        observations={h: dict(unresolved_tail=[55, 60])})
            def focus():
                return edit_plan.focus_plan(root, plan, root/"cache", opts)
            self.assertEqual(focus()["A"]["limits"][0]["kind"], "no_postroll")
            opts["patch"] = dict(at=1, replace=[dict(source=movie.name, source_frames=[30, 57])])
            result = focus()
            self.assertEqual(result["B"]["limits"], [])
            self.assertEqual(result["B"]["ranges"], [[48, 54]])
            self.assertIn("cut_on_action", [s["kind"] for s in result["shared"]])
            self.assertEqual(plan["segments"][1]["source_frames"], [30, 60])
            opts["patch"]["at"] = -1
            self.assertRaises(ValueError, focus)

    def test_ending_window_preserves_scope_and_fade_only_choices(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            movie = root/"ending.mp4"
            media.run("ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                      "testsrc2=size=160x90:rate=30:duration=3", movie)
            h = media.sha(movie)
            asset = dict(sha256=h, inspection_ref="native", protected=[[76, 82]])
            cut = dict(source=movie.name, source_frames=[0, 75], fade_out_frames=4)
            plan = dict(fps=30, permission="local", sources={movie.name: asset}, segments=[cut])
            obs = dict(settle=[60, 71])
            opts = dict(bounds=[60, 80], required=[movie.name], observations={h: obs})
            def focus():
                return edit_plan.focus_plan(root, plan, root/"cache", opts)
            with patch.object(edit_plan, "analyze", wraps=edit_plan.analyze) as calls:
                a = focus()["A"]
                self.assertIn("inspect_release", [f["kind"] for f in a["flags"]])
                obs["release"] = [70, 76]
                opts["patch"] = dict(at=0, replace=[dict(cut, source_frames=[0, 80])])
                result = focus()
                window = result["A"]["ending_window"]
                self.assertEqual((window["shown"], window["earliest_end"]), (1, 80))
                self.assertEqual(result["B"]["ending_window"]["fit"], "visible")
                self.assertEqual(result["B"]["ranges"], [[76, 80]])
                self.assertEqual(result["A"]["ranges"], [])
                opts["bounds"][1] = 75
                obs["release"] = [70, 74]
                opts["patch"]["replace"] = [dict(cut, fade_out_frames=1)]
                result = focus()
                self.assertEqual(result["A"]["ending_window"]["max_fade"], 1)
                self.assertEqual(result["B"]["ending_window"]["shown"], 4)
                self.assertNotEqual(result["A"]["plan_digest"], result["B"]["plan_digest"])
                obs["release"] = [71, 85]
                self.assertEqual(focus()["A"]["ending_window"]["fit"], "outside_duration")
                obs["release"] = [80, 91]
                self.assertRaisesRegex(ValueError, "exceeds source", focus)
                self.assertEqual(calls.call_count, 1)
            self.assertEqual(cut["source_frames"], [0, 75])

    def test_ending_priority_requires_coverage_not_a_specific_style(self):
        from review_cut import route
        finding = dict(kind="met", span=[70, 90], evidence="ordered sequence")
        cut = dict(candidate="A", lock="L", digest="a"*64, frames=90, evidence="receipt",
                   technical="PASS", protection="PASS", direction="PASS", results=dict(coda=finding))
        packet = dict(run_id="R", criteria=dict(coda="resonance"), current=cut)
        self.assertEqual(route(packet)["action"], "OWNER_REVIEW")
        packet["ending_criterion"] = "coda"
        self.assertEqual(route(packet)["missing"], ["coda"])
        closing = dict(attention="foam", motion="pan continues", effect="ride remains legible")
        finding["closing"] = closing
        for boundary in [None, True, 70, 91]:
            closing["clear_until"] = boundary
            self.assertEqual(route(packet)["action"], "CHECKPOINT")
        closing["clear_until"] = 82
        self.assertEqual(route(packet)["action"], "OWNER_REVIEW")
        finding["span"] = [70, 88]
        self.assertEqual(route(packet)["action"], "CHECKPOINT")
        finding["span"] = [70, 90]
        cut["protection"] = "FAIL"
        self.assertEqual(route(packet)["action"], "CHECKPOINT")
        packet["ending_criterion"] = "absent"
        self.assertRaisesRegex(ValueError, "unknown ending", route, packet)

    def test_recheck_scope(self):
        old = dict(fps=30, hashes=list("abcdefghij"))
        spec = dict(fps=30, impact="bounded", unchanged_ref="mapped", dependencies=[[4, 5]],
                    ranges=[[8, 10]])
        self.assertEqual(check_render.recheck_scope(old, list("abXdefghij"), spec, None),
                         [[1, 6], [7, 10]])
        self.assertEqual(check_render.recheck_scope(old, old["hashes"], spec,
                                                     dict(ranges=[[0, 1]])), [[0, 2], [3, 6], [7, 10]])
        spec["impact"] = "material"
        self.assertEqual(check_render.recheck_scope(old, old["hashes"], spec, None), [[0, 10]])
        spec.pop("impact")
        self.assertEqual(check_render.recheck_scope(old, old["hashes"], spec, None), [[0, 10]])

    @unittest.skipUnless(shutil.which("ruby"), "Ruby required")
    def test_v6_dispatch(self):
        import v6_policy
        import snapshot_v6

        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            packet = root/"packet.json"

            def dispatch(data, code=0, *flags):
                packet.write_text(data if isinstance(data, str) else json.dumps(data))
                proc = subprocess.run(["ruby", SCRIPTS/"dispatch_check.rb", packet, *flags],
                                      capture_output=True, text=True)
                self.assertEqual(proc.returncode, code, proc.stderr + proc.stdout)
                result = json.loads(proc.stdout)
                self.assertEqual(result["status"], "MATCH" if not code else "BLOCKED")
                return result

            policy, digest = v6_policy.load_policy()
            for mode, terra in (("balanced", False), ("quality-first", True)):
                snap = root/mode
                pin = snapshot_v6.create(SCRIPTS.parent, snap, mode, terra)
                settings = v6_policy.roles(policy, mode, terra, True)
                for role, row in settings.items():
                    data = dict(version=6, snapshot_root=str(snap), snapshot_sha256=pin,
                                policy_sha256=digest, mode=mode, terra_enabled=terra, complex=True,
                                role=role, requested=row)
                    result = dispatch(data)
                    self.assertFalse(result["runtime_checked"])
                    self.assertEqual(result["workflow_sha256"], digest)
                self.assertTrue(dispatch(dict(data, actual=row))["runtime_checked"])
                dispatch(data, 2, "--confined")
                for changes in (dict(role="unknown"), dict(mode="other"), dict(complex=1),
                                dict(version=True), dict(policy_sha256="0"*64), dict(extra=1),
                                dict(snapshot_sha256="0"*64), dict(terra_enabled=not terra),
                                dict(requested=dict(row, effort="low")), dict(actual=dict(row, model="x"))):
                    dispatch(dict(data, **changes), 2)
                dispatch('{"version":4,' + json.dumps(data)[1:], 2)
                dispatch('{"version":6,"version":4,"role":"source_preparation",'
                         '"requested":{"provider":"codex","model":"gpt-6.2-sol","effort":"high"}}', 2)
                dispatch(json.dumps(dict(data, complex=float("nan"))), 2)
                dispatch("version: &version 6\nrole: *version", 2)
                policy_file = snap/"workflow-v6.json"
                policy_file.write_bytes(policy_file.read_bytes() + b" ")
                dispatch(data, 2)

            import hashlib
            source = root/"fixture"
            (source/"scripts").mkdir(parents=True)
            (source/"scripts/dispatch_check.rb").touch()
            original = (SCRIPTS.parent/"workflow-v6.json").read_text()
            for n, raw in enumerate(('{"version":6,' + original[1:], 'version: &v 6\nother: *v',
                                     original.replace('"version": 6', '"version": true'),
                                     original.replace('"version": 6', '"version": NaN'),
                                     original.replace('"high"', '"unknown"'),
                                     '{"unexpected":0,' + original[1:])):
                path = source/"workflow-v6.json"
                path.write_text(raw)
                with self.assertRaises(ValueError):
                    v6_policy.load_policy(path)
                snap = root/str(n)
                pin = snapshot_v6.create(source, snap, mode, terra)
                dispatch(dict(data, snapshot_root=str(snap), snapshot_sha256=pin,
                              policy_sha256=hashlib.sha256(path.read_bytes()).hexdigest()), 2)

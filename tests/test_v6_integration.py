"""Real local lossless media and synthetic owner decisions. No worker or user claims."""

import tempfile
import unittest
from pathlib import Path

import test_v6_state as journal
from coordinator_v6 import lock_event, pair_event, render_check
from delivery_manifest import verify_delivery
from scene_pair import prepare_blind, select_scene
from scene_render import render
from test_v6_pair import observations, pair_fixture
from v6_state import digest


class Integration(unittest.TestCase):
    def test_quality_to_delivery(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p = pair_fixture(root)
            p["run_id"] = "r"
            p["sessions"] += ["a", "b", "terra"]
            owner = journal.State()
            owner.setUp()
            send = owner.send
            send("PREPARED", **journal.initial(True, deliverables=["movie", "srt"]))
            h = "a" * 64
            source = p["arms"]["A"]["plan"]["source_sha256"]
            send(
                "PLANNED",
                planner_session="planner",
                plan_digest=h,
                source_sha256=source,
                protection_digest=digest([]),
                cues_digest=digest([[0, ".1", "Hello"]]),
                motion_digest=h,
                boundary_digest=h,
                analysis="PASS",
                scan="PASS",
                samples="PASS",
                criteria_digest=digest(p["criteria"]),
                secondary="PASS",
                visual_required=True,
                visual_session="terra",
            )
            send(
                "PAIR_RENDERING",
                scene_id="scene",
                constraints_sha256=digest(
                    {k: p[k] for k in ("context", "length", "allow_silence", "audio_criterion")}
                ),
                context_range=[0, 8],
                core_range=[2, 6],
                timebase=[24, 1],
                edls={k: v["edl_sha256"] for k, v in p["arms"].items()},
            )
            for k, arm in p["arms"].items():
                opts = {} if k == "A" else dict(a_sha256=p["arms"]["A"]["render_sha256"])
                owner.reserve(k.lower(), "scene_renderer", arm=k, **opts)
                owner.finish(
                    k.lower(),
                    render_sha256=arm["render_sha256"],
                    qc="PASS",
                    duration_frames=8,
                    edl_sha256=arm["edl_sha256"],
                )
            p["blind"] = prepare_blind(p, root / "private")
            send("PAIR_VERIFIED", **pair_event(owner.s, p))
            send("WAIT_HUMAN", selector="NOT_RUN")
            o = observations(p)
            send("OBSERVED", **o)
            d = select_scene(p, o, p["criteria"])
            send("SELECTED", **d)
            send("EDITING")
            owner.reserve("rough", "rough_editor")
            folder = root / "delivery"
            folder.mkdir()
            path = folder / "final.mp4"
            plan = dict(
                p["arms"]["A"]["plan"],
                cues=[[0, ".1", "Hello"]],
                cuts=[[0, 2, True], [2, 4, True], [10, 4, True]],
            )
            r = render(root / "src.mp4", plan, path)
            rows = r["source_frame_map"]
            timeline = dict(
                render_plan_digest=digest(plan),
                core_range=[2, 6],
                effects=[],
                source_frame_map=rows,
                lock_id="lock",
                decision_digest=d["digest"],
            )
            owner.finish("rough", timeline_digest=digest(timeline))
            with self.assertRaises(ValueError):
                lock_event(owner.s, rows[::-1], timeline, "24/1", [], render_plan=plan)
            for key in ("protection_digest", "cues_digest"):
                changed = dict(owner.s, plan=dict(owner.s["plan"], **{key: h}))
                with self.assertRaises(ValueError):
                    lock_event(changed, rows, timeline, "24/1", [], render_plan=plan)
            send("LOCKED", **lock_event(owner.s, rows, timeline, "24/1", [], render_plan=plan))
            from media import sha

            files = dict(movie=r["render_sha256"], srt=sha(path.with_suffix(".srt")))
            send(
                "FROZEN",
                lock_id="lock",
                candidate_id="c",
                revision=1,
                duration_ms=417,
                render_sha256=files["movie"],
                outputs=files,
                file_set_digest=digest(files),
                review_refs=[],
                timeline_digest=digest(timeline),
                mapping="PASS",
                source_frame_map=digest(rows),
                open_checks=[],
            )
            stale = dict(owner.s, candidate=dict(owner.s["candidate"], outputs=dict(files, srt=h)))
            with self.assertRaises(ValueError):
                render_check(stale, timeline, path, plan, r, {}, "fresh", [])
            check = render_check(owner.s, timeline, path, plan, r, {}, "fresh", [])
            send(
                "TECH_OK",
                **owner.subject(),
                **check,
                visual="PASS",
                visual_session="terra2",
                review_ref="qc",
            )
            send("WAIT_PLAYBACK", **owner.opus())
            send("DIRECTION_OK", **owner.human())
            send("ACCEPTED", **owner.subject(), signature="owner")
            send(
                "DELIVERED",
                **verify_delivery(
                    folder,
                    owner.s,
                    {"movie": path.name, "srt": "final.srt"},
                    {},
                    [],
                    {"movie": "PASS", "srt": "PASS"},
                ),
            )
            self.assertEqual(owner.s["stage"], "DELIVERED")

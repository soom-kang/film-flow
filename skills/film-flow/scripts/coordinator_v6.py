"""Bridge trusted owner inputs and local verification reports to v6 journal payloads."""

from fractions import Fraction
from pathlib import Path

from boundary_v6 import verify_render, verify_timeline
from check_render_v6 import verify
from scene_pair import check_blind, verify_applied, verify_pair
from timebase_v6 import q, srt_ms
from v6_state import digest, matches, passed, require


def pair_event(state, pair):
    saved = state["pair"]
    matches(pair, saved, "revision run_id")
    report = verify_pair(pair)
    passed(report, "status")
    require(set(state["sessions"]) <= set(pair["sessions"]))
    require(saved["criteria_digest"] == digest(pair["criteria"]))
    require(
        saved["constraints_sha256"]
        == digest({k: pair[k] for k in ("context", "length", "allow_silence", "audio_criterion")})
    )
    a, b = saved["context_range"]
    x, y = saved["core_range"]
    require(pair["context"] == [x - a, b - y])
    for k in "AB":
        arm = pair["arms"][k]
        matches(arm, saved["arms"][k], "render_sha256 edl_sha256")
        require(
            arm["plan"]["source_sha256"] == saved["source_sha256"]
            and q(arm["plan"]["fps"]) == Fraction(*saved["timebase"])
            and report["reports"][k]["frames"] == saved["arms"][k]["duration_frames"]
        )
    blind = pair["blind"]
    check_blind(blind, report)
    return dict(
        status="PASS",
        inputs_digest=digest(saved),
        digest=report["digest"],
        private_mapping_ref=digest(blind),
        pair_digest=report["pair_digest"],
        audio_applicable=report["audio_applicable"],
        x_sha256=blind["x_sha256"],
        y_sha256=blind["y_sha256"],
    )


def render_binding(state, timeline, render_plan):
    approved = state["plan"]
    require(render_plan["source_sha256"] == approved["source_sha256"], "source mismatch")
    pins = dict(
        render_plan_digest=digest(render_plan),
        protection_digest=digest(render_plan["protection"]),
        cues_digest=digest(render_plan["cues"]),
    )
    matches(pins, approved, "protection_digest cues_digest")
    matches(timeline, pins, "render_plan_digest")
    return pins


def lock_event(state, planned_rows, timeline, fps, unresolved, single=None, *, render_plan):
    plan = state["plan"]
    data = {k: plan[k] for k in ("motion_digest", "boundary_digest", "plan_digest")}
    data.update(render_binding(state, timeline, render_plan))
    require(q(render_plan["fps"]) == q(fps), "timeline fps")
    verifier = state["completed"]["writer_session"]
    data.update(lock_id=timeline["lock_id"], timeline_digest=digest(timeline))
    mode = state["run"]["mode"]
    evidence = dict(data, verifier=verifier, unresolved=unresolved)
    if mode == "quality-first":
        decision = state["decision"] or single
        require(decision)
        if state["exception_ref"]:
            matches(decision, state, "exception_ref")
            data["exception_ref"] = state["exception_ref"]
        applied = verify_applied(decision, timeline, fps)
        passed(applied, "status")
        data.update(
            applied="PASS",
            decision_digest=decision["digest"],
            applied_edl_digest=applied["applied_edl_digest"],
        )
        evidence["applied"] = applied
    expected = dict(data, mode=mode, source_frame_map=planned_rows)
    data["check"] = verify_timeline(expected, timeline, evidence)
    passed(data["check"], "status")
    return data


def render_check(state, timeline, path, plan, receipt, observations, verifier, unresolved):
    c = state["candidate"]
    require(digest(timeline) == state["lock"]["timeline_digest"] == c["timeline_digest"])
    pins = render_binding(state, timeline, plan)
    matches(pins, state["lock"], "render_plan_digest protection_digest cues_digest")
    decoded = verify(Path(path), plan, receipt, observations)
    passed(decoded, "status")
    require(decoded["subtitle_sha256"] == c["outputs"].get("srt"), "subtitle identity")
    require(
        decoded["render_sha256"] == c["render_sha256"]
        and srt_ms(decoded["frames"] / q(plan["fps"])) == c["duration_ms"]
    )
    ev = {k: c[k] for k in ("render_sha256", "candidate_id", "lock_id", "file_set_digest")}
    ev.update(
        verifier=verifier,
        unresolved=unresolved,
        decoded=decoded,
        source_frame_map=receipt["source_frame_map"],
    )
    lock = dict(timeline, verifier=state["lock"]["check"]["verifier"])
    check = verify_render(lock, c, ev)
    passed(check, "status")
    return dict(
        check=check,
        technical="PASS",
        render_plan_digest=pins["render_plan_digest"],
        subtitle_sha256=decoded["subtitle_sha256"],
        protection="PASS",
        audio_required=bool(decoded["audio"]["signals"]),
        audio_digest=digest(decoded["audio"]),
    )


def assignments(
    mode,
    terra_enabled,
    frames,
    risks,
    grants,
    *,
    complex=False,
    uncertain=False,
    unresolved_story=False,
    precision=False,
):
    """Validate owner-vetted role readiness before scheduling. Does not grant access."""
    from capabilities_v6 import SAMPLES, route
    from v6_policy import load_policy, roles, visual_ranges

    cfg = roles(load_policy()[0], mode, terra_enabled, complex)
    visual = visual_ranges(mode, risks, frames, terra_enabled)
    qf = mode == "quality-first"
    selected = {}
    selector = "NOT_RUN"
    for key, settings in cfg.items():
        if key == "scene_selector":
            record = grants.get(key, {})
            selector = "WAIT_HUMAN"
            if (
                record.get("settings") == settings
                and record.get("scope") == "PASS"
                and record.get("budget") == "PASS"
                and record.get("receipt_ref")
                and route(key, direct=record.get("direct"), audio_required=True) == "PASS"
                and record["direct"].get("requested") == record["direct"]["environment"]
                and record["direct"]["environment"]["model"] == settings["model"]
                and record["direct"]["environment"]["effective_effort"] == settings["effort"]
            ):
                selector = "PASS"
                selected[key] = settings
            continue
        if (
            (key.startswith("visual_") and not visual)
            or (key == "precision_editor" and not precision)
            or (key == "narrative_analysis" and not unresolved_story)
            or (key == "secondary_analysis" and not (qf or uncertain))
        ):
            continue
        record = grants.get(key, {})
        require(record.get("settings") == settings and record.get("receipt_ref"), key)
        passed(record, "scope budget")
        if key in SAMPLES:
            sample = record.get("sample")
            require(route(key, sample=sample) in ("PASS", "WAIT_PLAYBACK"), key)
            env = sample["environment"]
            require(
                sample["requested"] == env
                and env["model"] == settings["model"]
                and env["effective_effort"] == settings["effort"],
                key,
            )
        selected[key] = settings
    return dict(
        roles=selected,
        visual=visual,
        selector=selector,
        comparison_renders=2 if qf else 0,
        sol_protection=True,
    )

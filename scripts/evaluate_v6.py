"""Deterministic synthetic T7 diagnostic. No media input, transfers, approvals or release writes."""

import json
import re
import sys
import time
from collections import Counter
from hashlib import sha256
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/film-flow/scripts"))
from boundary_v6 import cut_alerts, detect_candidates, shadow_jumps, shadow_local_continuity
from metrics_v6 import evaluate
from motion_v6 import digest, estimate_pairs, summarize_motion
from sampling import model_samples, select_frames

# Predeclared before the holdout run. Exclude these seeds and derivatives from future validation.
N = 90
FPS = 30
INSERTS = [(7, 8), (17, 20), (31, 36), (47, 55), (68, 80)]
PROTECTED = (26, 31)
CRITERIA = dict(
    exact_boundary_frames=0,
    max_protected_missing=0,
    short_scene_both=1,
    reversal_error_frames=0,
    required_unknown_on_flat=True,
    calibration_rule="max(0.075, 2*max background block residual)",
    phases=[0, 2],
    reversal_arrival=46,
    spans=INSERTS,
    protected=PROTECTED,
    rates=[1, 2, 5, 10],
    fps=FPS,
    frames_per_clip=N,
)


def _policy(seed):
    return dict(
        seed=seed,
        timebase="1/30",
        end_pts=N,
        stream=0,
        calibration=f"synthetic-{seed}",
        min_points=8,
        min_coverage=0.22,
        min_inlier=0.6,
        max_roundtrip=0.01,
        max_residual=0.01,
        neutral=dict(dx=0.02, dy=0.02, rotation=0.02, log_scale=0.02),
        min_duration="1/10",
        max_gap="1/30",
        threshold_version="diagnostic-1",
        window=3,
        thresholds=dict(global_change=0.24, loss=0.7, cumulative=0.54),
    )


def _texture(rng):
    import cv2
    import numpy as np

    return cv2.GaussianBlur(rng.integers(0, 256, (120, 160), np.uint8), (5, 5), 1)


def _clips(seed):
    import numpy as np

    rng = np.random.default_rng(seed)
    for phase in CRITERIA["phases"]:
        base = _texture(rng)
        patch = base.copy()
        patch[:30, :40] = 255 - patch[:30, :40]
        spans = [(a + phase, b + phase) for a, b in INSERTS]
        frames = [patch if any(a <= i < b for a, b in spans) else base for i in range(N)]
        yield f"similar_{phase}", frames, None, spans

    base = _texture(rng)
    frames, masks = [], []
    for i in range(N):
        frame = np.roll(base, min(i, N - i), axis=1)
        mask = np.zeros_like(base, bool)
        left = (i * 2) % 120
        mask[24:96, left : left + 40] = True
        frame[mask] = 240
        frames.append(frame)
        masks.append(mask)
    yield "occluded_pan", frames, masks, []

    # No corners. Small luminance changes must never be reported as stationary VALID motion.
    horizon = rng.integers(45, 75)
    flat = np.full_like(base, 182)
    flat[horizon:] = 110
    yield "water_sky", [flat + i % 3 for i in range(N)], None, []


def run(
    calibration_seed=1021,
    validation_seed=9059,
    *,
    texture_guard=True,
    temporal_guard=True,
    tracking_guard=True,
    tracking_stage2=True,
    trajectory_prediction=True,
    local_continuity_basic=True,
    moving_local=True,
    motion_discontinuity=True,
    fine_motion=True,
):
    import numpy as np

    if calibration_seed == validation_seed:
        raise ValueError("shared capture group")
    p = dict(
        _policy(calibration_seed),
        texture_guard=texture_guard,
        temporal_guard=temporal_guard,
        tracking_guard=tracking_guard,
        tracking_stage2=tracking_stage2,
        trajectory_prediction=trajectory_prediction,
        local_continuity_basic=local_continuity_basic,
        moving_local=moving_local,
        motion_discontinuity=motion_discontinuity,
        fine_motion=fine_motion,
    )
    registration = digest([CRITERIA, p, calibration_seed, validation_seed])
    rng = np.random.default_rng(calibration_seed)
    base = _texture(rng)
    frames = [np.clip(base + rng.integers(-4, 5, base.shape), 0, 255).astype("uint8") for _ in range(12)]
    calibration = estimate_pairs(frames, range(12), None, p)
    p["thresholds"]["local"] = max(0.075, 2 * max(row["local"] for row in calibration))
    snapshot = digest(p)

    samples = {
        str(rate): Counter(frames=0, scenes=0, both=0, protected_missing=0)
        for rate in [*CRITERIA["rates"], "adaptive"]
    }
    strata, truth, hits, scenes, reversals = {}, [], [], [], []
    review = []
    planned = 0
    scan_seconds = 0.0
    for clip, (name, frames, masks, spans) in enumerate(_clips(validation_seed)):
        hashes = [sha256(frame.tobytes()).hexdigest() for frame in frames]
        policy = dict(p, source_digest=digest(hashes))
        start = time.monotonic()
        pairs = estimate_pairs(frames, range(N), masks, policy)
        candidates = detect_candidates(pairs, {}, policy)
        indices = [row["index"] for row in candidates]
        motion = summarize_motion(pairs, [], "dx", None, dict(policy, cuts=indices))
        scan_seconds += time.monotonic() - start
        if name == "occluded_pan":
            observed = motion["reversals"]
            reversals.append((46 / FPS, observed[0] / FPS if len(observed) == 1 else None))
        offset = clip * N
        truth.extend(offset + i for span in spans for i in span)
        scenes.extend((offset + a, offset + b) for a, b in spans)
        review.extend(offset + i for i in indices)
        hits.extend(offset + c["index"] for c in cut_alerts(candidates))
        strata[name] = dict(
            unknown=sum(row["status"] == "UNKNOWN" for row in pairs),
            pairs=len(pairs),
            candidates=len(indices),
            alerts=len(cut_alerts(candidates)),
            jump_shadow_proposals=shadow_jumps(pairs, candidates, policy),
            local_continuity_shadow=shadow_local_continuity(pairs, candidates, policy),
            reversals=motion["reversals"],
        )
        for method, counts in samples.items():
            config = dict(policy, hashes=hashes)
            if method != "adaptive":
                config["fixed_fps"] = int(method)
            rows = select_frames(range(N), candidates, motion, [(*PROTECTED, "protected")], config)
            if method == "adaptive":
                planned += len(
                    model_samples(range(N), candidates, rows, [(*PROTECTED, "protected")], config)
                )
            ids = {row["frame_index"] for row in rows}
            counts["frames"] += len(ids)
            counts["scenes"] += sum(bool(ids.intersection(range(a, b))) for a, b in spans)
            counts["both"] += sum({a - 1, a, b - 1, b} <= ids for a, b in spans)
            counts["protected_missing"] += len(set(range(*PROTECTED)) - ids)

    def metrics(indices):
        return evaluate(
            [calibration_seed],
            [validation_seed],
            truth,
            indices,
            seconds=len(strata) * N / FPS,
            scenes=scenes,
            unknown=sum(row["unknown"] for row in strata.values()),
            pairs=len(strata) * (N - 1),
            reversals=reversals,
            scan_seconds=scan_seconds,
            transmitted=0,
        )

    stats = metrics(hits)
    checks = dict(
        boundaries=stats["both"] == 1 and stats["precision"] == 1,
        protection=samples["adaptive"]["protected_missing"] == 0,
        samples=samples["adaptive"]["both"] == len(scenes),
        reversal=stats["mae"] == 0 and stats["missed_reversals"] == 0,
        low_texture=strata["water_sky"]["unknown"] == N - 1,
    )
    return dict(
        status="DIAGNOSTIC_ONLY",
        release="BLOCKED",
        criteria=CRITERIA,
        checks=checks,
        registration=registration,
        snapshot=snapshot,
        policy=p,
        validation_seed=validation_seed,
        strata=strata,
        samples=samples,
        detector=stats,
        model_plan_frames=planned,
        review_detector=metrics(review),
        scene_count=len(scenes),
    )


def experiment_summary(controls, rows):
    """Account for coordinator-vetted trials only. No capability or authorization decisions."""
    repetitions = controls.get("repetitions")
    if (
        not controls.get("approval_ref")
        or not controls.get("budget_ref")
        or not re.fullmatch("[a-f0-9]{64}", controls.get("criteria_digest", ""))
        or controls.get("terra_enabled") is not False
        or type(repetitions) is not int
        or repetitions <= 0
        or len(rows) != repetitions
    ):
        return {"status": "BLOCKED"}
    missing, observers, outcomes = Counter(), Counter(), Counter()
    for i, row in enumerate(rows):
        if row.get("order") != ("XY" if i % 2 == 0 else "YX"):
            return {"status": "BLOCKED"}
        if row.get("missing_reason"):
            missing[row["missing_reason"]] += 1
            continue
        if (
            row.get("observer") not in ("human", "model")
            or row.get("winner") not in ("A", "B", "tie")
            or row.get("playback") != "PASS"
            or row.get("listening") != "PASS"
        ):
            return {"status": "BLOCKED"}
        observers[row["observer"]] += 1
        outcomes[row["winner"]] += 1
    n = sum(outcomes.values())
    return dict(
        status="ACCOUNTING_ONLY",
        completed=n,
        observers=observers,
        missing=missing,
        outcomes=outcomes,
        tie_rate=outcomes["tie"] / n if n else "NOT_RUN",
        default_rate=(outcomes["tie"] + outcomes["A"]) / n if n else "NOT_RUN",
    )


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2, allow_nan=False))

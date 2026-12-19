"""Diagnostic boundary union, original-frame adjudication and exact coordinator mapping checks."""

import math
import re
from collections import deque
from fractions import Fraction

from motion_v6 import digest


def cut_alerts(candidates):
    """Detector predictions only. Always pass the full candidates to QC and sampling."""
    return [hit for hit in candidates if not hit.get("review_only")]


def _quiet_texture(pair, hit, recent, thresholds):
    # Never downgrade explicit boundaries, a discontinuity, or a failed runtime.
    if not set(hit["reasons"]) <= {"unknown", "unmeasured", "loss", "local", "cumulative"}:
        return False
    if pair.get("reason") not in ("no features", "insufficient tracks", "low confidence", "tracked"):
        return False
    if any(
        type(thresholds.get(k)) not in (int, float) or not 0 <= thresholds[k] < math.inf
        for k in ("global_change", "loss", "local", "cumulative")
    ):
        return False
    if any(
        type(pair.get(k)) not in (float, int) or not 0 <= pair[k] <= 1
        for k in ("flat_fraction", "raw_peak", "global_change")
    ):
        return False
    if pair["reason"] in ("tracked", "low confidence") and any(
        type(pair.get(k)) not in (float, int) or not 0 <= pair[k] <= 1 for k in ("loss", "local")
    ):
        return False
    if pair["flat_fraction"] < 0.5 and pair.get("reason") not in ("no features", "insufficient tracks"):
        return False
    change, peak = pair["global_change"], pair["raw_peak"]
    # Keep even small, abrupt local inserts. Compare against preceding pairs only,
    # never join neighboring detections by distance.
    if change >= 0.04 or peak >= 0.1:
        return False
    if recent:
        levels = sorted(v[0] for v in recent)
        peaks = sorted(v[1] for v in recent)
        mid = (len(recent) - 1) // 2
        if change > max(0.01, 2 * levels[mid]) or peak > max(0.025, 2 * peaks[mid]):
            return False
    elif change > 0.01 or peak > 0.025:
        return False
    return True


def _tracking_decision(row, hit, current):
    """Only reached after both residual spike checks and temporal filtering."""
    if "unmeasured" in hit["reasons"] or not (
        0 <= row.get("loss", 1) < 0.5
        and 0 <= row.get("global_change", 1) < 0.15
        and abs(current["brightness"]) < 0.025
        and 0.65 <= current["correlation"] <= 1
    ):
        return
    if row["reason"] == "tracked" and row["status"] == "VALID":
        hit.update(review_only=True, filter_version="tracking-1", continuity_reason="tracked")
    elif (
        row["reason"] == "low confidence"
        and row.get("coverage", 0) >= 0.30
        and row.get("points", 0) >= 30
        and row.get("inlier", 0) >= 0.40
        and current["correlation"] >= 0.85
    ):
        # Defer stage 2 until independent jump and explicit boundary checks finish.
        hit["shadow_review_only"] = "tracking-2"


def _secondary(scan, hits, first, tracking):
    """Use three pairs on each side without merging adjacent alerts."""
    from statistics import median

    for i, hit in hits.items():
        j = i - first - 1
        if hit.get("review_only") or j < 1 or j >= len(scan) - 1:
            continue
        row = scan[j]
        if row.get("reason") not in ("tracked", "low confidence", "insufficient tracks", "no features"):
            continue
        current = row.get("continuity")
        if not current:
            continue
        sides = [scan[max(0, j - 3) : j], scan[j + 1 : j + 4]]
        neighbors = sides[0] + sides[1]
        if any(not r.get("continuity") or r["reason"] == "discontinuity" for r in neighbors):
            continue

        def context(key):
            return min(median(r["continuity"][key] for r in side) for side in sides)

        err, peak = current["error"], current["peak"]
        typical = context("error")
        local = context("peak")
        corr = current["correlation"]
        # Reject isolated structural changes, including very short inserts.
        if err > max(0.018, typical * 2.4) or peak > max(0.045, local * 2.4):
            continue
        shift = current["shift"]
        support = sum(
            abs(u - shift[0]) + abs(v - shift[1]) < max(3, 0.5 * sum(map(abs, shift)))
            for r in neighbors
            for u, v in [r["continuity"]["shift"]]
        )
        comparable = err <= max(0.012, typical * 1.8) and peak <= max(0.035, local * 1.9)
        if abs(current["brightness"]) > 0.025 and corr > 0.94 and current["contrast"] > 6 and err < 0.04:
            reason = "exposure"
        elif sum(map(abs, shift)) >= 2 and support >= 2 and corr > 0.65 and comparable:
            reason = "pan"
        elif current["level"] < 0.32 and abs(current["brightness"]) < 0.025 and comparable and err < 0.035:
            reason = "dark_noise"
        elif (
            comparable
            and (corr > 0.83 or (corr > 0.58 and err < 0.04))
            and abs(current["brightness"]) < 0.04
        ):
            reason = "continuous"
        else:
            if (
                tracking
                and len(neighbors) == 6
                and all(
                    math.isfinite(r["continuity"][key])
                    for r in [row, *neighbors]
                    for key in ("error", "peak")
                )
            ):
                _tracking_decision(row, hit, current)
            continue
        hit.update(
            review_only=True,
            filter_version="temporal-1",
            continuity_reason=reason,
            context_error=typical,
            context_peak=local,
        )


def _motion_jumps(scan):
    """Find isolated translation impulses between two compatible velocities."""
    from statistics import median

    for j in range(3, len(scan) - 3):
        window = scan[j - 3 : j + 4]
        if any(
            not r.get("continuity")
            or r.get("reason") == "discontinuity"
            or not r.get("shape")
            or r.get("global_change") is None
            for r in window
        ):
            continue
        signals = [r["continuity"] for r in window]
        if any(c["contrast"] < 6 for c in signals):
            continue
        dt = [r["pts"] - r["previous_pts"] for r in window]
        if min(dt) <= 0 or max(dt) > 2 * min(dt):
            continue
        # Express velocities in pixels per typical frame, including VFR inputs.
        tick = median(dt)
        height, width = window[3]["shape"][:2]
        diagonal = math.hypot(height, width)
        # A continuous pan can fool phase correlation. For natural scenes require
        # a photometric impulse and use the independently tracked affine center.
        change = window[3]["global_change"]
        background = max(median(r["global_change"] for r in side) for side in (window[:3], window[4:]))
        if change >= max(0.015, 3 * background) and all(r["status"] == "VALID" for r in window):
            shifts = [(r["dx"] * width, r["dy"] * height) for r in window]
            threshold = max(1.5, 0.009 * diagonal)
        elif all(c["correlation"] >= 0.97 and c["error"] <= 0.005 for c in signals):
            # Nearly exact translations can exceed the optical flow search radius.
            shifts = [c["shift"] for c in signals]
            threshold = max(4, 0.03 * diagonal)
        else:
            continue
        vectors = [tuple(v * tick / t for v in shift) for shift, t in zip(shifts, dt)]
        tolerance = max(1, 0.006 * diagonal)
        centers = []
        for side in (vectors[:3], vectors[4:]):
            center = tuple(map(median, zip(*side)))
            if sum(math.dist(v, center) <= tolerance for v in side) < 2:
                break
            centers.append(center)
        if len(centers) != 2 or math.dist(*centers) > tolerance:
            continue
        impulse = min(math.dist(vectors[3], center) for center in centers)
        if impulse >= threshold:
            yield window[3]["index"], impulse


def _fine_jumps(scan):
    """Require coincident edge and displacement spikes at two spatial scales."""
    from statistics import median

    for j in range(3, len(scan) - 3):
        window = scan[j - 3 : j + 4]
        if any(not r.get("fine_motion") or r["reason"] == "discontinuity" for r in window):
            continue
        dt = [r["pts"] - r["previous_pts"] for r in window]
        if min(dt) <= 0 or max(dt) > 2 * min(dt):
            continue
        tick = median(dt)
        details = [r["fine_motion"] for r in window]
        # The median vector can cancel for local or opposing motion. Include
        # the median distance from it, using only cross-scale inliers.
        speeds = [math.hypot(*r["vector"], r["spread"]) * tick / t for r, t in zip(details, dt)]
        edges = [r["edge"] * tick / t for r, t in zip(details, dt)]

        def typical(values):
            return max(median(values[:3]), median(values[4:]))

        speed, edge = speeds[3], edges[3]
        if speed < max(0.65, 3 * typical(speeds)) or edge < max(0.002, 1.5 * typical(edges)):
            continue
        yield (
            window[3]["index"],
            dict(
                motion_px=speed,
                edge=edge,
                background_motion_px=typical(speeds),
                background_edge=typical(edges),
                support=details[3]["support"],
            ),
        )


def _forecast(samples):
    """Extrapolate a locally linear velocity to time zero, one side at a time."""
    times, vectors = zip(*samples)
    center = sum(times) / len(times)
    variance = sum((t - center) ** 2 for t in times)
    return tuple(
        sum(axis) / len(times) - center * sum((t - center) * v for t, v in zip(times, axis)) / variance
        for axis in zip(*vectors)
    )


def shadow_jumps(scan, candidates, policy):
    """Dense flow is observational only."""

    enabled = policy.get("jump_shadow", True)
    if type(enabled) is not bool:
        raise ValueError("invalid jump_shadow")
    if not enabled or not all(
        policy.get(k, True) for k in ("temporal_guard", "motion_discontinuity", "fine_motion")
    ):
        return []
    return _jump_signals(scan, candidates, dense_only=True)


def _jump_signals(scan, candidates, *, dense_only):
    from statistics import median

    existing = {h["index"] for h in cut_alerts(candidates)}
    proposals = []
    for j in range(3, len(scan) - 3):
        row = scan[j]
        if row["index"] in existing or bool(row.get("dense_shadow")) != dense_only:
            continue
        window = scan[j - 3 : j + 4]
        if any(
            r["reason"] == "discontinuity" or not (r.get("fine_motion") or r.get("dense_shadow"))
            for r in window
        ):
            continue
        dt = [r["pts"] - r["previous_pts"] for r in window]
        if min(dt) <= 0 or max(dt) > 2 * min(dt):
            continue
        step = median(dt)
        changes = [r["global_change"] * step / t for r, t in zip(window, dt)]
        background = max(median(changes[:3]), median(changes[4:]), 0.00025)
        ratio = changes[3] / background
        if changes[3] < 0.001 or ratio < 1.6:
            continue
        evidence = dict(index=row["index"], change_ratio=ratio)
        dense = row.get("dense_shadow")
        if dense:
            magnitude = dense["p95"] * step / dt[3]
            # A large displacement followed by sustained slower flow can still
            # be informative when the change in average brightness is modest.
            neighbors = [
                r["dense_shadow"]["p95"] * step / t
                for r, t in zip(window[4:], dt[4:])
                if r.get("dense_shadow")
            ]
            slowdown = (
                len(neighbors) >= 2 and magnitude >= max(2, 3 * max(neighbors)) and changes[3] >= 0.01
            )
            if magnitude >= 0.5 and (ratio >= 2.5 or slowdown):
                proposals.append(
                    dict(evidence, method="dense", flow_px=magnitude, coverage=dense["coverage"])
                )
            continue
        if changes[3] < 0.01 or not all(r.get("fine_motion") for r in window):
            continue
        origin = row["previous_pts"] + row["pts"]
        samples = [
            (
                (r["previous_pts"] + r["pts"] - origin) / (2 * step),
                tuple(x * step / t for x in r["fine_motion"]["vector"]),
            )
            for r, t in zip(window, dt)
        ]
        predictions = [_forecast(side) for side in (samples[:3], samples[4:])]
        error = min(math.dist(v, samples[3][1]) for v in predictions)
        edges = [r["fine_motion"]["edge"] * step / t for r, t in zip(window, dt)]
        edge_ratio = edges[3] / max(0.001, median(edges[:3]), median(edges[4:]))

        # Measure reliability on the two prediction windows, not the center
        # whose motion may itself be incoherent at a cut.
        def deviation(side):
            (a, u), (b, v), (c, w) = side
            predicted = [x + (z - x) * (b - a) / (c - a) for x, z in zip(u, w)]
            return math.dist(v, predicted)

        noise = max(deviation(samples[:3]), deviation(samples[4:]))
        if noise > max(0.15, error * 0.5):
            continue
        if (error >= 0.15 and edge_ratio >= 2.5 and ratio >= 3) or (error >= 0.5 and edge_ratio >= 1.2):
            proposals.append(
                dict(
                    evidence,
                    method="trajectory",
                    error_px=error,
                    edge_ratio=edge_ratio,
                    context_error_px=noise,
                )
            )
    return proposals


def shadow_local_continuity(scan, candidates, policy):
    """Nested review-only proposals. Never edit the candidate or sampling inputs."""
    enabled = policy.get("local_continuity_shadow", True)
    if type(enabled) is not bool:
        raise ValueError("invalid local_continuity_shadow")
    if not enabled:
        return dict(basic=[], expanded=[])
    return _local_continuity(scan, candidates, policy)


def _local_continuity(scan, candidates, policy):
    from statistics import median

    basic, expanded = [], []
    result = dict(basic=basic, expanded=expanded)
    if not all(policy.get(key, True) for key in ("temporal_guard", "motion_discontinuity", "fine_motion")):
        return result

    # Recheck trajectory on existing alerts too. Live trajectory only adds new alerts.
    protected = {r["index"] for r in _jump_signals(scan, [], dense_only=False)}
    first = policy.get("first_index", 0)
    for hit in cut_alerts(candidates):
        i = hit["index"]
        j = i - first - 1
        if (
            i in protected
            or j < 3
            or j + 3 >= len(scan)
            or not hit["reasons"]
            or not set(hit["reasons"]) <= {"local", "unknown", "cumulative"}
        ):
            continue
        window = scan[j - 3 : j + 4]
        if any(
            r["index"] != i + offset
            or r["reason"] == "discontinuity"
            or not r.get("fine_motion")
            or not r.get("continuity")
            for offset, r in enumerate(window, -3)
        ):
            continue
        row = window[3]
        c = row["continuity"]
        tracked = row["reason"] == "tracked" and row["status"] == "VALID"
        if not (tracked or row["reason"] == "low confidence"):
            continue
        if not (
            row["fine_motion"]["support"] >= 20
            and row.get("loss", 1) < 0.4
            and c["correlation"] >= 0.85
            and row.get("coverage", 0) >= 0.25
        ):
            continue

        def typical(value):
            return min(median(value(r) for r in side) for side in (window[:3], window[4:]))

        if not (
            c["error"] <= max(0.018, 2.4 * typical(lambda r: r["continuity"]["error"]))
            and row["global_change"] <= 1.6 * typical(lambda r: r["global_change"])
            and row["fine_motion"]["edge"] <= 1.6 * typical(lambda r: r["fine_motion"]["edge"])
        ):
            continue
        # A single-frame insert can support its opposite edge. Require both neighbors.
        if all(
            neighbor["continuity"]["peak"] >= 0.5 * c["peak"]
            and neighbor["continuity"]["correlation"] - c["correlation"] <= 0.05
            for neighbor in (window[2], window[4])
        ):
            if tracked:
                basic.append(i)
            expanded.append(i)
    return result


def _moving_changes(scan):
    """Recover local match collapses and short, paired residual impulses."""
    from statistics import median

    def usable(rows):
        if not all(
            "local_match" in r
            and r.get("continuity")
            and r.get("reason") != "discontinuity"
            and r.get("global_change") is not None
            for r in rows
        ):
            return False
        dt = [r["pts"] - r["previous_pts"] for r in rows]
        return min(dt) > 0 and max(dt) <= 2 * min(dt)

    def moving(rows):
        return (
            sum(
                bool(
                    r["local_match"]
                    and r["local_match"]["similarity"] >= 0.85
                    and r["local_match"]["displacement"] >= 1
                )
                for r in rows
            )
            >= 2
        )

    for j in range(4, len(scan) - 4):
        row = scan[j]
        left = scan[j - 4 : j]
        if not usable(left + [row]):
            continue
        match = row["local_match"]
        right = scan[j + 1 : j + 4]
        if (
            match
            and match["similarity"] < 0.5
            and usable(scan[j - 3 : j + 4])
            and moving(left[-3:])
            and moving(right)
        ):
            yield row["index"], dict(method="block_match", **match)
        change = row["global_change"]
        if change < 1.5 * median(r["global_change"] for r in left):
            continue
        for k in range(j + 1, min(j + 7, len(scan) - 4)):
            if not usable(scan[j - 4 : k + 5]):
                break
            end = scan[k]
            low = min(change, end["global_change"])
            outer = left + scan[k + 1 : k + 5]
            if (
                low <= 0
                or low < 0.5 * max(change, end["global_change"])
                or low < 1.7 * median(r["global_change"] for r in outer)
                or low < 1.15 * max(r["global_change"] for r in [left[-1], *scan[j + 1 : k], scan[k + 1]])
            ):
                continue
            peak = min(r["continuity"]["peak"] for r in (row, end))
            if peak >= 2.4 * max(0.01, median(r["continuity"]["peak"] for r in outer)):
                for a, z in ((row, end), (end, row)):
                    yield a["index"], dict(method="paired_peak", partner=z["index"], peak=peak)


def detect_candidates(scan, motion_report, policy):
    if type(policy.get("texture_guard", True)) is not bool:
        raise ValueError("texture_guard must be boolean")
    if type(policy.get("temporal_guard", True)) is not bool:
        raise ValueError("invalid temporal_guard")
    fine = policy.get("fine_motion", True)
    if type(fine) is not bool:
        raise ValueError("invalid fine_motion")
    jumps = policy.get("motion_discontinuity", True)
    if type(jumps) is not bool:
        raise ValueError("invalid motion_discontinuity")
    tracking = policy.get("tracking_guard", True)
    if type(tracking) is not bool:
        raise ValueError("invalid tracking_guard")
    for option in ("tracking_stage2", "trajectory_prediction", "local_continuity_basic", "moving_local"):
        if type(policy.get(option, True)) is not bool:
            raise ValueError(f"invalid {option}")
    scan = list(scan)
    hits = {}
    recent = deque(maxlen=policy["window"])
    if not recent.maxlen:
        raise ValueError("empty scan window")

    def add(i, reason, scores=None):
        hit = hits.setdefault(
            i, dict(index=i, reasons=[], scores=scores or {}, version=policy["threshold_version"])
        )
        if reason not in hit["reasons"]:
            hit["reasons"].append(reason)

    history = deque(maxlen=5)
    first = policy.get("first_index", 0)
    for i, pair in enumerate(scan, first + 1):
        if pair["index"] != i:
            raise ValueError("incomplete source scan")
        recent.append(pair.get("global_change"))
        scores = {k: pair.get(k) for k in ("global_change", "loss", "local")}
        scores["cumulative"] = sum(recent) if None not in recent else None
        for name, value in scores.items():
            threshold = policy.get("thresholds", {}).get(name)
            if (
                type(threshold) not in (int, float)
                or not 0 <= threshold < math.inf
                or value is None
                or not math.isfinite(value)
            ):
                add(i, "unmeasured", scores)
            elif value >= threshold:
                add(i, name, scores)
        if pair.get("status") != "VALID":
            add(i, "unknown", scores)
        if policy.get("texture_guard", True):
            if i in hits:
                scores.update(flat_fraction=pair.get("flat_fraction"), raw_peak=pair.get("raw_peak"))
                if _quiet_texture(pair, hits[i], history, policy.get("thresholds", {})):
                    hits[i].update(review_only=True, filter_version="texture-1")
            values = (pair.get("global_change"), pair.get("raw_peak"))
            if all(type(x) in (int, float) and 0 <= x <= 1 for x in values):
                history.append(values)
            else:
                history.clear()
    if policy.get("temporal_guard", True):
        _secondary(scan, hits, first, tracking)
        if jumps:
            detectors = [("motion_discontinuity", "motion_impulse_px", _motion_jumps)]
            if fine:
                detectors.append(("fine_motion", "fine_motion", _fine_jumps))
            for reason, field, detector in detectors:
                for i, evidence in detector(scan):
                    add(i, reason)
                    hits[i][field] = evidence
                    for key in ("review_only", "filter_version", "continuity_reason", "shadow_review_only"):
                        hits[i].pop(key, None)
    for a, b in motion_report.get("uncertain", []):
        for i in range(a + 1, b):
            add(i, "uncertain")
    for key in ("cuts", "discontinuities", "edl", "speed", "reverse", "protected", "model"):
        for i in policy.get(key, []):
            add(i, key)
            hits[i].pop("shadow_review_only", None)
            hits[i].pop("review_only", None)
            hits[i].pop("filter_version", None)
            hits[i].pop("continuity_reason", None)
    # Use the pre-stage-2 alert set, as in the independent combined evaluation.
    if fine and jumps and policy.get("temporal_guard", True) and policy.get("trajectory_prediction", True):
        for signal in _jump_signals(scan, hits.values(), dense_only=False):
            i = signal["index"]
            add(i, "trajectory")
            hits[i]["trajectory"] = signal
            for key in ("review_only", "filter_version", "continuity_reason"):
                hits[i].pop(key, None)
    if policy.get("tracking_stage2", True):
        for hit in hits.values():
            if hit.pop("shadow_review_only", None) == "tracking-2":
                hit.update(
                    review_only=True, filter_version="tracking-2", continuity_reason="low_confidence"
                )
    if policy.get("local_continuity_basic", True):
        for i in _local_continuity(scan, list(hits.values()), policy)["basic"]:
            hits[i].update(review_only=True, filter_version="bilateral-1", continuity_reason="bilateral")
    if fine and jumps and policy.get("temporal_guard", True) and policy.get("moving_local", True):
        for i, evidence in _moving_changes(scan):
            add(i, "moving_local")
            hits[i].setdefault("moving_local", evidence)
            for key in ("review_only", "filter_version", "continuity_reason", "shadow_review_only"):
                hits[i].pop(key, None)
    return [hits[i] for i in sorted(hits)]


def _span(span, limit=math.inf):
    return (
        isinstance(span, list)
        and len(span) == 2
        and all(type(i) is int for i in span)
        and 0 <= span[0] < span[1] <= limit
    )


def resolve_boundaries(candidates, source_map, evidence):
    n = source_map["frames"]
    rows, blocked, cuts = [], [], []
    if n <= 0 or not source_map.get("source_digest"):
        raise ValueError("missing source mapping")
    observations = evidence.get("observations", {})
    for candidate in candidates:
        i = candidate["index"]
        if not 0 <= i <= n:
            raise ValueError("boundary outside source")
        obs = observations.get(i, observations.get(str(i), {}))
        kind = obs.get("kind", "unresolved")
        span = [max(0, i - 1), min(n, i + 1)]
        ok = kind in ("hard_cut", "non_cut")
        if kind in ("dissolve", "wipe", "fade"):
            handles, audio = obs.get("handles", []), obs.get("audio", {})
            effect = obs.get("span", [])
            ok = (
                _span(effect, n)
                and effect[0] <= i <= effect[1]
                and len(handles) == 2
                and all(_span(h, n) for h in handles)
                and handles[0][1] == effect[0]
                and handles[1][0] == effect[1]
                and audio
                and all(_span(track) for track in audio.values())
            )
            if ok:
                span = [handles[0][0], handles[1][1]]
        ok = (
            ok
            and evidence.get("verifier")
            and set(range(*span)) <= set(obs.get("originals", []))
            and (not obs.get("ambiguous") or obs.get("provenance"))
        )
        if not ok:
            kind = "unresolved"
            if not (obs.get("excluded_reason") and obs.get("required") is False):
                blocked.append(span)
        if kind != "non_cut":
            cuts.extend(range(*span)[1:] if kind != "hard_cut" else [i])
        rows.append(dict(candidate, kind=kind, affected_range=span, observation=obs))
    report = dict(
        coordinates="source",
        source_map=source_map,
        rows=rows,
        verifier=evidence.get("verifier"),
        unresolved=blocked,
        cuts=sorted(set(cuts)),
        status="BLOCKED" if blocked else "PASS",
    )
    return dict(report, boundary_digest=digest(report))


def _hash(value):
    return isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value)


def validate_source_frame_map(rows):
    """One row per output frame. Keep additional blend, track and provenance fields verbatim."""
    if not isinstance(rows, list) or not rows:
        raise ValueError("missing source frame map")
    for row in rows:
        if (
            not isinstance(row, dict)
            or not _hash(row.get("source_digest"))
            or type(row.get("stream")) is not int
            or row["stream"] < 0
            or type(row.get("pts")) is not int
            or not isinstance(row.get("speed"), str)
            or not isinstance(row.get("effects"), list)
            or not _span(row.get("audio_samples"))
        ):
            raise ValueError("invalid source frame row")
        try:
            Fraction(row["speed"])
        except ZeroDivisionError as exc:
            raise ValueError("invalid speed") from exc
    digest(rows)


def _compare(expected, actual, evidence, rendered):
    binding = dict(verifier=evidence.get("verifier"), lock_id=actual.get("lock_id"))
    if rendered:
        binding.update(candidate_id=actual.get("candidate_id"), render_sha256=actual.get("render_sha256"))
        if "file_set_digest" in actual:
            binding["file_set_digest"] = actual["file_set_digest"]

    def result(status, reason, ranges=()):
        report = dict(binding, status=status, reason=reason, affected_ranges=list(ranges))
        return dict(report, digest=digest([expected, actual, evidence, report]))

    if not all(binding.values()) or evidence.get("unresolved") != []:
        return result(
            "BLOCKED", "missing identity or unresolved boundary", evidence.get("unresolved") or []
        )
    if rendered:
        if (
            not expected.get("verifier")
            or expected["verifier"] == binding["verifier"]
            or expected.get("lock_id") != binding["lock_id"]
            or not _hash(binding["render_sha256"])
            or any(evidence.get(k) != v for k, v in binding.items())
        ):
            return result("BLOCKED", "independent frozen candidate check required")
        checks = ["decoded"]
    else:
        if expected.get("mode") not in ("balanced", "quality-first") or not all(
            _hash(evidence.get(k)) for k in ("motion_digest", "boundary_digest")
        ):
            return result("BLOCKED", "missing mode or analysis")
        checks = ["applied"] if expected["mode"] == "quality-first" else []
    for name in checks:
        check = evidence.get(name) or {}
        if any(k in check and check[k] != v for k, v in binding.items()):
            return result("BLOCKED", "stale check binding")
        if check.get("status") != "PASS" or not _hash(check.get("digest")):
            return result("FAIL" if check.get("status") == "FAIL" else "BLOCKED", name)
    left = expected.get("source_frame_map")
    right = (evidence if rendered else actual).get("source_frame_map")
    try:
        validate_source_frame_map(left)
        validate_source_frame_map(right)
    except ValueError as exc:
        return result("BLOCKED", str(exc))
    if rendered and "source_frame_map" in actual and actual["source_frame_map"] != digest(left):
        return result("FAIL", "frozen mapping differs", [[0, len(left)]])
    if not rendered and any(
        k in expected and expected[k] != evidence[k] for k in ("motion_digest", "boundary_digest")
    ):
        return result("BLOCKED", "stale analysis")
    mismatches = []
    for i in range(max(len(left), len(right))):
        if i >= min(len(left), len(right)) or digest(left[i]) != digest(right[i]):
            mismatches.append([i, i + 1])
        elif right[i].get("ambiguous") and not right[i].get("provenance"):
            return result("BLOCKED", "render provenance required", [[i, i + 1]])
    if mismatches:
        return result("FAIL", "mapping mismatch", mismatches)
    return result("PASS", "matched")


def verify_timeline(plan, timeline, evidence):
    return _compare(plan, timeline, evidence, False)


def verify_render(lock, candidate, evidence):
    return _compare(lock, candidate, evidence, True)

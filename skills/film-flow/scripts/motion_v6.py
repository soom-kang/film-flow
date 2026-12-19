"""Local diagnostic analysis. PTS are integer stream ticks, masks are True for exclusions."""

import json
import math
from fractions import Fraction
from hashlib import sha256

AXES = ("dx", "dy", "rotation", "log_scale")


def digest(data):
    return sha256(
        json.dumps(data, sort_keys=True, allow_nan=False, separators=(",", ":")).encode()
    ).hexdigest()


def clock(pts, policy):
    tick = Fraction(policy["timebase"])
    if (
        tick <= 0
        or not pts
        or any(type(x) is not int for x in pts)
        or any(a >= b for a, b in zip(pts, pts[1:]))
    ):
        raise ValueError("missing or unordered source timestamps")
    return tick


def calibrated(p):
    try:
        return (
            bool(p["calibration"])
            and type(p["seed"]) is int
            and type(p["min_points"]) is int
            and p["min_points"] >= 2
            and 0 <= p["min_inlier"] <= 1
            and 0 <= p["min_coverage"] <= 1
            and all(
                type(v) in (int, float) and 0 <= v < math.inf
                for v in [p["max_roundtrip"], p["max_residual"], *(p["neutral"][a] for a in AXES)]
            )
            and Fraction(p["min_duration"]) > 0
            and Fraction(p["max_gap"]) >= 0
        )
    except (KeyError, ValueError, TypeError, ZeroDivisionError):
        return False


def _continuity(x, y):
    """Adjacent low-pass structure after translation and exposure compensation."""
    import cv2 as cv
    import numpy as np

    height, width = x.shape
    if min(height, width) < 24:
        return None
    a, b = (cv.GaussianBlur(z, (5, 5), 1.2).astype("float32") for z in (x, y))
    (dx, dy), response = cv.phaseCorrelate(a - a.mean(), b - b.mean())
    shifts = [(0, 0)]
    if response > 0.12 and abs(dx) < width * 0.4 and abs(dy) < height * 0.4:
        shifts.append((round(dx), round(dy)))
    best = None
    for u, v in shifts:
        left = a[max(-v, 0) : height - max(v, 0), max(-u, 0) : width - max(u, 0)]
        right = b[max(v, 0) : height - max(-v, 0), max(u, 0) : width - max(-u, 0)]
        mx, my = float(left.mean()), float(right.mean())
        sx, sy = float(left.std()), float(right.std())
        corr = float(((left - mx) * (right - my)).mean()) / max(1, sx * sy)
        error = np.abs((left - mx) * min(2, max(0.5, sy / max(1, sx))) - (right - my))
        row = dict(
            correlation=corr,
            error=float(error.mean() / 255),
            peak=float(cv.resize(error, (8, 8), interpolation=cv.INTER_AREA).max() / 255),
            shift=[u, v],
            brightness=(my - mx) / 255,
            level=(mx + my) / 510,
            contrast=min(sx, sy),
        )
        if best is None or row["error"] < best["error"]:
            best = row
    return best


def _fine_motion(x, y, src, dst):
    """Cross-check full-resolution tracks at half scale and measure fine edge changes."""
    import cv2 as cv
    import numpy as np

    if min(x.shape) < 48 or len(src) < 8:
        return None
    small, target = cv.pyrDown(x), cv.pyrDown(y)
    # Compare displacements at the same physical points, including subpixel motion.
    a = (src / 2).reshape(-1, 1, 2)
    b, f, _ = cv.calcOpticalFlowPyrLK(small, target, a, None, winSize=(11, 11), maxLevel=1)
    back, r, _ = cv.calcOpticalFlowPyrLK(target, small, b, None, winSize=(11, 11), maxLevel=1)
    flow = dst - src
    coarse = (b - a)[:, 0] * 2
    good = (f & r).ravel().astype(bool)
    good &= np.linalg.norm((back - a)[:, 0], axis=1) <= 0.5
    good &= np.linalg.norm(flow - coarse, axis=1) <= 0.75
    if good.sum() < max(8, len(src) * 0.5):
        return None
    delta = (flow[good] + coarse[good]) / 2
    center = np.median(delta, axis=0)

    def detail(z):
        return cv.subtract(z, cv.GaussianBlur(z, (5, 5), 1.2), dtype=cv.CV_16S)

    edge = cv.absdiff(detail(x), detail(y))
    return dict(
        vector=center.tolist(),
        spread=float(np.median(np.linalg.norm(delta - center, axis=1))),
        edge=float(edge.mean() / 255),
        support=int(good.sum()),
    )


def _local_matches(x, y):
    """Measure local appearance continuity under independent block translation."""
    import cv2 as cv
    import numpy as np

    h, w = x.shape
    if min(h, w) < 48 or min(h, w) * 240 / max(h, w) < 48:
        return None
    if max(h, w) > 240:
        scale = 240 / max(h, w)
        x, y = (cv.resize(im, None, fx=scale, fy=scale, interpolation=cv.INTER_AREA) for im in (x, y))
        h, w = x.shape
    size = max(8, min(h, w) // 6)
    radius = size
    changes = cv.blur(cv.absdiff(x, y), (size, size))
    margin = size // 2
    score = changes[margin : h - size + margin + 1, margin : w - size + margin + 1].copy()
    matches = []
    for _ in range(4):
        _, change, _, (u, v) = cv.minMaxLoc(score)
        if change < 15:
            break
        score[max(0, v - size) : v + size, max(0, u - size) : u + size] = 0
        tile = x[v : v + size, u : u + size]
        if tile.std() < 10:
            continue
        left, top = max(0, u - radius), max(0, v - radius)
        area = y[top : v + size + radius, left : u + size + radius]
        _, corr, _, (a, b) = cv.minMaxLoc(cv.matchTemplate(area, tile, cv.TM_CCOEFF_NORMED))
        matches.append((corr, math.hypot(a + left - u, b + top - v)))
    if len(matches) < 2:
        return None
    return dict(
        similarity=float(np.median([r[0] for r in matches])),
        displacement=float(np.median([r[1] for r in matches])),
    )


def _measure(a, b, exclude, p, row):
    import cv2 as cv
    import numpy as np

    h, w = a.shape[:2]
    diag = math.hypot(h, w)
    delta = cv.absdiff(a, b)
    row["global_change"] = float(delta.mean() / 255)
    if not calibrated(p):
        return "uncalibrated"

    def gray(x):
        return x if x.ndim == 2 else cv.cvtColor(x, cv.COLOR_BGR2GRAY)

    x, y = gray(a), gray(b)
    if p.get("temporal_guard", True):
        row["continuity"] = _continuity(x, y)
    if p.get("texture_guard", True):
        # An unwarped, per-channel check also works when optical flow is unavailable.
        # Local variance avoids treating a smooth horizon as a textured frame.
        def tiles(z):
            return cv.resize(z, (8, 8), interpolation=cv.INTER_AREA)

        luminance = x.astype("float32")
        variance = tiles(luminance * luminance) - tiles(luminance) ** 2
        row["flat_fraction"] = float((variance <= 12**2).mean())
        row["raw_peak"] = float(tiles(delta.astype("float32")).max() / 255)
    # Exclude full-resolution LK window support, including bilinear interpolation,
    # on both sides. A center outside the mask can still track its moving edge.
    masked = exclude.any()
    if not masked and p.get("moving_local", True) and row.get("continuity"):
        row["local_match"] = _local_matches(x, y)
    window = (21, 21)
    if masked:
        kernel = cv.getStructuringElement(cv.MORPH_RECT, tuple(size + 2 for size in window))
        exclude = cv.dilate(exclude.astype("uint8"), kernel).astype(bool)
    corners = cv.goodFeaturesToTrack(x, 500, 0.01, 5, mask=(~exclude).astype("uint8"))
    if corners is None:
        return "no features"
    nxt, f, _ = cv.calcOpticalFlowPyrLK(x, y, corners, None, winSize=window)
    back, r, _ = cv.calcOpticalFlowPyrLK(y, x, nxt, None, winSize=window)
    src, dst = corners[:, 0], nxt[:, 0]
    fb = np.linalg.norm(src - back[:, 0], axis=1) / diag
    good = (f[:, 0] & r[:, 0]).astype(bool) & (fb <= p["max_roundtrip"])
    for i, (u, v) in enumerate(dst):
        if not (0 <= u < w and 0 <= v < h) or exclude[int(v), int(u)]:
            good[i] = False
    src, dst = src[good], dst[good]
    row.update(points=len(src), loss=1 - len(src) / len(corners))
    if len(src) < p["min_points"]:
        return "insufficient tracks"
    if (
        not masked
        and row.get("continuity")
        and p.get("motion_discontinuity", True)
        and p.get("fine_motion", True)
    ):
        row["fine_motion"] = _fine_motion(x, y, src, dst)
    cv.setRNGSeed(p["seed"])
    mat, keep = cv.estimateAffinePartial2D(
        src, dst, method=cv.RANSAC, ransacReprojThreshold=max(1e-6, diag * p["max_residual"])
    )
    if mat is None or not np.isfinite(mat).all():
        return "invalid transform"
    keep = keep.ravel().astype(bool)
    pts = src[keep]
    if not len(pts):
        return "no inliers"
    residual = np.linalg.norm(pts @ mat[:, :2].T + mat[:, 2] - dst[keep], axis=1)
    row.update(
        inlier=len(pts) / len(src),
        coverage=cv.contourArea(cv.convexHull(pts)) / (w * h),
        roundtrip=float(fb[good][keep].max()),
        residual=float(residual.max() / diag),
    )
    warped = cv.warpAffine(a, mat, (w, h), borderMode=cv.BORDER_REPLICATE)
    diff = cv.absdiff(warped, b)
    if diff.ndim == 3:
        diff = diff.mean(axis=2)
    row["local"] = float(cv.resize(diff, (4, 4), interpolation=cv.INTER_AREA).max() / 255)
    scale = math.hypot(*mat[:, 0])
    if (
        not scale
        or len(pts) < p["min_points"]
        or row["inlier"] < p["min_inlier"]
        or row["coverage"] < p["min_coverage"]
        or row["residual"] > p["max_residual"]
    ):
        return "low confidence"
    dx, dy = (mat @ [w / 2, h / 2, 1] - [w / 2, h / 2]) / [w, h]
    row.update(dx=float(dx), dy=float(dy), rotation=math.atan2(*mat[::-1, 0]), log_scale=math.log(scale))
    return None


def _dense_fallback(a, b):
    """Shadow-only flow magnitude on forward/backward consistent pixels."""
    import cv2 as cv
    import numpy as np

    if min(a.shape[:2]) < 48:
        return None
    x, y = (cv.cvtColor(z, cv.COLOR_BGR2GRAY) if z.ndim == 3 else z for z in (a, b))

    def flow(u, v):
        return cv.calcOpticalFlowFarneback(u, v, None, 0.5, 3, 15, 3, 5, 1.2, 0)

    forward, backward = flow(x, y), flow(y, x)
    yy, xx = np.indices(x.shape, dtype=np.float32)
    u, v = xx + forward[:, :, 0], yy + forward[:, :, 1]
    reverse = cv.remap(backward, u, v, cv.INTER_LINEAR)
    valid = (u >= 0) & (v >= 0) & (u < x.shape[1] - 1) & (v < x.shape[0] - 1)
    valid &= np.linalg.norm(forward + reverse, axis=2) <= 0.75
    if valid.mean() < 0.5:
        return None
    return dict(
        p95=float(np.percentile(np.linalg.norm(forward[valid], axis=1), 95)), coverage=float(valid.mean())
    )


def estimate_pairs(frames, pts, masks, policy):
    import numpy as np

    tick = clock(pts, policy)
    if type(policy.get("moving_local", True)) is not bool:
        raise ValueError("invalid moving_local")
    shadow = policy.get("jump_shadow", True)
    if type(shadow) is not bool:
        raise ValueError("invalid jump_shadow")
    rows = []
    prev = old_mask = None
    masks_seen = sha256()
    for i, (frame, stamp, mask) in enumerate(
        zip(frames, pts, masks if masks is not None else (None for _ in pts), strict=True)
    ):
        excluded = np.zeros(frame.shape[:2], bool) if mask is None else np.asarray(mask, bool)
        if excluded.shape != frame.shape[:2] or frame.dtype != np.uint8:
            raise ValueError("invalid display frame or mask")
        masks_seen.update(excluded.tobytes())
        if prev is not None:
            if frame.shape != prev.shape:
                raise ValueError("display geometry changed")
            index = policy.get("first_index", 0) + i
            row = dict(
                index=index,
                previous=index - 1,
                pts=stamp,
                previous_pts=pts[i - 1],
                masks_digest=masks_seen.hexdigest(),
                shape=list(frame.shape),
            )
            reason = _measure(prev, frame, old_mask | excluded, policy, row)
            if index in policy.get("cuts", []) or index in policy.get("discontinuities", []):
                reason = "discontinuity"
            if (
                shadow
                and policy.get("fine_motion", True)
                and policy.get("motion_discontinuity", True)
                and row.get("continuity")
                and not row.get("fine_motion")
                and reason != "discontinuity"
                and not (old_mask | excluded).any()
            ):
                row["dense_shadow"] = _dense_fallback(prev, frame)
            row.update(status="UNKNOWN" if reason else "VALID", reason=reason or "tracked")
            if not reason:
                row["velocity"] = {a: row[a] / float((stamp - pts[i - 1]) * tick) for a in AXES}
            rows.append(row)
        prev, old_mask = frame.copy(), excluded.copy()
    return rows


def summarize_motion(pairs, ranges, axis, sign, policy):
    tick = Fraction(policy["timebase"])
    breaks = set(policy.get("cuts", [])) | set(policy.get("discontinuities", []))
    uncertain, runs, valid = [], [], {}
    segment = 0
    previous = None
    enabled = calibrated(policy)
    for row in pairs:
        i = row["index"]
        a, b = row["previous_pts"], row["pts"]
        if (
            not enabled
            or row["status"] != "VALID"
            or i in breaks
            or b <= a
            or previous is not None
            and previous != (i - 1, a)
        ):
            uncertain.append([i - 1, i + 1])
            segment += 1
        else:
            if axis not in AXES:
                previous = (i, b)
                continue
            valid[i] = row
            v = row["velocity"][axis]
            if abs(v) > policy["neutral"][axis]:
                direction = 1 if v > 0 else -1
                if runs and runs[-1][:3] == [segment, direction, i - 1]:
                    runs[-1][2:4] = i, b
                else:
                    runs.append([segment, direction, i, b, i, a])
        previous = (i, b)
    reversals = []
    for left, right in zip(runs, runs[1:]):
        if (
            left[0] == right[0]
            and left[1] != right[1]
            and min(r[3] - r[5] for r in (left, right)) * tick >= Fraction(policy["min_duration"])
            and (right[5] - left[3]) * tick <= Fraction(policy["max_gap"])
        ):
            reversals.append(right[4])
    comparisons = []
    if type(sign) is int and sign in (-1, 1):
        for a, b in ranges:
            if b - a < 2 or any(i not in valid for i in range(a + 1, b)):
                comparisons = []
                break
            seconds = (valid[b - 1]["pts"] - valid[a + 1]["previous_pts"]) * tick
            opposite = sum(max(0.0, -sign * valid[i][axis]) for i in range(a + 1, b))
            comparisons.append(
                dict(
                    span=[a, b],
                    opposite=opposite,
                    seconds=str(seconds),
                    per_second=opposite / float(seconds),
                )
            )
    report = dict(
        source_digest=policy["source_digest"],
        stream=policy["stream"],
        axis=axis,
        sign=sign,
        policy_digest=digest(policy),
        # Exclude shadow measurements from authoritative motion evidence.
        pairs=[
            {k: v for k, v in row.items() if k != "dense_shadow"} if "dense_shadow" in row else row
            for row in pairs
        ],
        uncertain=uncertain,
        reversals=reversals,
        comparisons=comparisons or "NOT_RUN",
    )
    return dict(report, motion_digest=digest(report))

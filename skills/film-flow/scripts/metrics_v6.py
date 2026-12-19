"""Diagnostic metrics. Split IDs refer to capture roots, including all derivatives."""

from collections import Counter


def evaluate(
    calibration,
    validation,
    truth,
    detections,
    *,
    seconds,
    scenes=(),
    transitions=(),
    reversals=(),
    unknown=0,
    pairs=0,
    scan_seconds=None,
    transmitted=None,
):
    """Supply pre-associated transition/reversal pairs with None for each missed event."""
    if not calibration or not validation or set(calibration) & set(validation):
        raise ValueError("independent capture groups required")
    if not 0 <= unknown <= pairs or seconds < 0:
        raise ValueError("invalid scan counters")

    def ratio(a, b):
        return a / b if b else "NOT_RUN"

    matched = Counter(truth) & Counter(detections)
    tp = sum(matched.values())
    fp = len(detections) - tp
    overlaps = []
    for (a, b), observed in transitions:
        if observed is None:
            overlaps.append(0)
            continue
        x, y = observed
        if a >= b or x >= y:
            raise ValueError("invalid effect span")
        overlaps.append(max(0, min(b, y) - max(a, x)) / (max(b, y) - min(a, x)))
    errors = [abs(a - b) for a, b in reversals if b is not None]
    return dict(
        precision=ratio(tp, len(detections)),
        recall=ratio(tp, len(truth)),
        missed=len(truth) - tp,
        fp_per_minute=ratio(60 * fp, seconds),
        both=ratio(sum(a in matched and b in matched for a, b in scenes), len(scenes)),
        iou=ratio(sum(overlaps), len(overlaps)),
        mae=ratio(sum(errors), len(errors)),
        missed_reversals=len(reversals) - len(errors),
        unknown_rate=ratio(unknown, pairs),
        scan_seconds="NOT_RUN" if scan_seconds is None else scan_seconds,
        transmitted="NOT_RUN" if transmitted is None else transmitted,
    )

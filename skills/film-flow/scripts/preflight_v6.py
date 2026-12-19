"""Offline runtime checks. Wheel bytes are verified by the hash-locked installer."""

import hashlib
import importlib.metadata as metadata
import json
import platform
import subprocess
import sys
from pathlib import Path

LOCK = Path(__file__).resolve().parents[1] / "runtime/macos-arm64-cp314.lock"
PIN = "4b11c3fbf1f25b6509b4ab1d54c029a48037b7ed9d5daa59d724e9055b592dfe"


def smoke():
    import cv2
    import numpy as np

    a = np.random.default_rng(42).integers(0, 256, (96, 128), dtype=np.uint8)
    p = cv2.goodFeaturesToTrack(a, 50, 0.01, 6)
    q, valid, _ = cv2.calcOpticalFlowPyrLK(a, np.roll(a, 2, axis=1), p, None)
    sel = valid[:, 0] > 0
    matrix, _ = cv2.estimateAffinePartial2D(p[sel], q[sel], method=cv2.RANSAC)
    if matrix is None or not np.allclose(matrix[:, 2], [2, 0], atol=0.25):
        raise RuntimeError("LK/RANSAC smoke failed")


def check(pin=PIN):
    try:
        if (
            sys.prefix == sys.base_prefix
            or sys.version_info[:2] != (3, 14)
            or platform.system() != "Darwin"
            or platform.machine() != "arm64"
        ):
            raise ValueError("Unsupported v6 environment")
        if hashlib.sha256(LOCK.read_bytes()).hexdigest() != PIN or pin != PIN:
            raise ValueError("Lock mismatch")
        for row in LOCK.read_text().splitlines():
            name, version = row.split()[0].split("==")
            if metadata.version(name) != version:
                raise ValueError("Version mismatch: " + name)
        smoke()
        tools = {
            k: subprocess.check_output([k, "-version"], text=True, timeout=10).splitlines()[0]
            for k in ("ffmpeg", "ffprobe")
        }
        return dict(status="PASS", tools=tools, lock=pin, python=platform.python_version())
    except Exception as e:
        return dict(status="BLOCKED", reason=type(e).__name__ + ": " + str(e))


if __name__ == "__main__":
    result = check()
    print(json.dumps(result))
    sys.exit(0 if result["status"] == "PASS" else 2)

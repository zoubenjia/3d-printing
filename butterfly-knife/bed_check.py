#!/usr/bin/env python3
"""
Check if the print bed is clear before starting a new print.
Compares current snapshot with a clean bed baseline.
Returns: True if bed is clear, False if objects detected.
"""
import numpy as np
import requests
from PIL import Image, ImageFilter
import io
import sys

SNAPSHOT_URL = "http://192.168.4.43:5001/snapshot"
BASELINE_PATH = "/tmp/bed_clean_rotated.jpg"
# Threshold: if more than this % of pixels differ significantly, bed is not clear
DIFF_THRESHOLD_PERCENT = 5.0
PIXEL_DIFF_THRESHOLD = 40  # per-channel difference to count as "changed"


def capture_and_rotate():
    """Capture snapshot and rotate 90 degrees."""
    r = requests.get(SNAPSHOT_URL, timeout=10)
    img = Image.open(io.BytesIO(r.content))
    img = img.rotate(90, expand=True)
    return img


def check_bed_clear(save_debug=True):
    """
    Compare current bed photo with baseline.
    Returns (is_clear: bool, diff_percent: float, debug_path: str)
    """
    baseline = Image.open(BASELINE_PATH)
    current = capture_and_rotate()

    # Resize to same dimensions if needed
    if current.size != baseline.size:
        current = current.resize(baseline.size)

    # Convert to numpy arrays
    base_arr = np.array(baseline).astype(float)
    curr_arr = np.array(current).astype(float)

    # Compute per-pixel difference
    diff = np.abs(curr_arr - base_arr)
    mean_diff = diff.mean(axis=2)  # average across RGB channels

    # Count significantly different pixels
    changed_pixels = (mean_diff > PIXEL_DIFF_THRESHOLD).sum()
    total_pixels = mean_diff.size
    diff_percent = (changed_pixels / total_pixels) * 100

    is_clear = diff_percent < DIFF_THRESHOLD_PERCENT

    debug_path = None
    if save_debug:
        # Save difference visualization
        diff_vis = np.clip(mean_diff * 3, 0, 255).astype(np.uint8)
        diff_img = Image.fromarray(diff_vis)
        debug_path = "/tmp/bed_diff_debug.jpg"
        diff_img.save(debug_path)

        # Save current photo
        current.save("/tmp/bed_current.jpg")

    return is_clear, diff_percent, debug_path


if __name__ == "__main__":
    is_clear, diff_pct, debug = check_bed_clear()
    status = "CLEAR" if is_clear else "NOT CLEAR - objects detected!"
    print(f"Bed status: {status}")
    print(f"Difference: {diff_pct:.1f}% (threshold: {DIFF_THRESHOLD_PERCENT}%)")
    if debug:
        print(f"Debug image: {debug}")
    sys.exit(0 if is_clear else 1)

#!/usr/bin/env python3
"""Motion measurements for render-judge: is the world moving the way it claims to?

Usage:
  python3 motion.py FRAME1 FRAME2 [FRAME3 ...] --dt SECONDS
                    [--roi x0,x1,y0,y1] [--px-per-m N] [--loop]

Frames must be in time order and equally spaced (--dt seconds apart).
--roi limits the particle measurement to a region (fractions of width/height),
for example the sky, where falling snow or rain is easy to see.
--px-per-m converts screen speed to metres per second at the depth of that region.
--loop also compares the last frame with the first to find a loop seam.

What it reports:
  particle_motion   dominant displacement of small bright details (rain, snow, sparks)
                    between consecutive frames, in px per frame and px per second, and
                    how strongly the frames agree on it. "travelling" means the details
                    move as a group; "in place" means they change but do not travel,
                    which is what jittering or blinking particles look like.
  flicker           frame-to-frame change of mean brightness. Steady scenes stay near 0.
  loop_seam         last-to-first change compared with a normal frame-to-frame change.

Needs: Python 3, numpy, scipy, pillow.
"""
import argparse
import json

import numpy as np
from PIL import Image
from scipy import ndimage

WIDTH = 960


def load(path, roi):
    im = Image.open(path).convert("L")
    h = max(1, round(im.height * WIDTH / im.width))
    a = np.asarray(im.resize((WIDTH, h), Image.LANCZOS), dtype=np.float32) / 255.0
    if roi:
        x0, x1, y0, y1 = roi
        H, W = a.shape
        a = a[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]
    return a


def details(a):
    """Small bright details only: subtract a local background, keep what sticks out."""
    hp = a - ndimage.median_filter(a, size=9)
    hp = np.clip(hp, 0, None)
    return hp - hp.mean()


def shift_between(a, b):
    """Phase correlation: the shift (dx, dy) that best maps a onto b, and its peak strength,
    plus the strength at zero shift for comparison."""
    win = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1]))
    fa, fb = np.fft.fft2(a * win), np.fft.fft2(b * win)
    r = fb * np.conj(fa)
    r /= np.abs(r) + 1e-9
    c = np.real(np.fft.ifft2(r))
    peak = np.unravel_index(np.argmax(c), c.shape)
    dy, dx = peak
    if dy > a.shape[0] // 2:
        dy -= a.shape[0]
    if dx > a.shape[1] // 2:
        dx -= a.shape[1]
    return int(dx), int(dy), float(c.max()), float(c[0, 0])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("frames", nargs="+")
    ap.add_argument("--dt", type=float, required=True, help="seconds between frames")
    ap.add_argument("--roi", help="x0,x1,y0,y1 as fractions")
    ap.add_argument("--px-per-m", type=float, help="scene scale at the region's depth")
    ap.add_argument("--loop", action="store_true")
    a = ap.parse_args()
    if len(a.frames) < 2:
        ap.error("need at least 2 frames")
    roi = tuple(float(v) for v in a.roi.split(",")) if a.roi else None
    full = [load(p, None) for p in a.frames]
    part = [details(load(p, roi)) for p in a.frames]
    if len(part) >= 3:
        # remove details that stay put in every frame (windows, edges), keep what moves
        static = np.median(np.stack(part), axis=0)
        part = [p - static for p in part]

    shifts = [shift_between(part[i], part[i + 1]) for i in range(len(part) - 1)]
    dxs = np.array([s[0] for s in shifts], float)
    dys = np.array([s[1] for s in shifts], float)
    COHERENT = 0.15  # correlation peak below this: no shared displacement between the frames
    coherent = [s for s in shifts if s[2] >= COHERENT]
    moving = [s for s in coherent if (s[0], s[1]) != (0, 0)]
    consistent = len(coherent) == len(shifts) and len(set((s[0], s[1]) for s in shifts)) <= max(1, len(shifts) // 2)
    change = float(np.mean([np.abs(part[i + 1] - part[i]).mean() for i in range(len(part) - 1)]))

    if not coherent and change > 0.002:
        verdict = "in place: details change between frames but do not travel together (jitter or blink)"
    elif len(moving) == 0 and change > 0.002:
        verdict = "in place: details change between frames but do not travel (jitter or blink)"
    elif len(moving) == 0:
        verdict = "static: details neither change nor travel"
    elif consistent:
        verdict = "travelling: details move as a group"
    else:
        verdict = "inconsistent: displacement changes direction or size between frame pairs"

    out = {
        "frames": len(a.frames),
        "dt_s": a.dt,
        "note": "pixel values refer to the image resized to 960 px wide; multiply by (original width / 960) for original pixels",
        "particle_motion": {
            "region": a.roi or "full frame",
            "per_pair_dx_dy_px": [[int(x), int(y)] for x, y in zip(dxs, dys)],
            "median_dx_px_per_frame": float(np.median(dxs)),
            "median_dy_px_per_frame": float(np.median(dys)),
            "median_speed_px_per_s": round(float(np.hypot(np.median(dxs), np.median(dys)) / a.dt), 1),
            "direction": ("down" if np.median(dys) > 0 else "up" if np.median(dys) < 0 else "none")
                         + (", sideways share %.0f%%" % (100 * abs(np.median(dxs)) / (abs(np.median(dxs)) + abs(np.median(dys)) + 1e-9))),
            "detail_change_per_frame": round(change, 4),
            "match_strength_per_pair": [round(x[2], 3) for x in shifts],
            "verdict": verdict,
        },
    }
    if a.px_per_m:
        out["particle_motion"]["median_speed_m_per_s"] = round(
            out["particle_motion"]["median_speed_px_per_s"] / a.px_per_m, 2)

    means = np.array([f.mean() for f in full])
    steps = np.abs(np.diff(means))
    out["flicker"] = {"mean_brightness_per_frame": [round(float(m), 4) for m in means],
                      "max_step": round(float(steps.max()), 4),
                      "verdict": "steady" if steps.max() < 0.01 else "flickers"}

    if a.loop:
        # the step from the last frame back to the first should look like any other step
        sdx, sdy, sstr, _ = shift_between(part[-1], part[0])
        same_step = sstr >= COHERENT and abs(sdx - np.median(dxs)) <= 1 and abs(sdy - np.median(dys)) <= 1
        normal = np.mean([np.abs(full[i + 1] - full[i]).mean() for i in range(len(full) - 1)])
        seam = np.abs(full[0] - full[-1]).mean()
        out["loop_seam"] = {"last_to_first_shift_px": [sdx, sdy],
                            "normal_shift_px": [float(np.median(dxs)), float(np.median(dys))],
                            "brightness_change_ratio": round(float(seam / (normal + 1e-9)), 2),
                            "verdict": "seamless" if same_step and seam <= 1.5 * normal else "visible jump",
                            "note": "give frames that end one step before the loop point, so last-to-first is one normal step"}
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()

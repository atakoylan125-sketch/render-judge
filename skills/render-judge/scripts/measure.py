#!/usr/bin/env python3
"""Objective measurements for render-judge. Numbers support the judge's eyes, never replace them.

Usage:
  python3 measure.py OUTPUT [OUTPUT2 ...] [--ref REFERENCE]
                     [--roi name:x0,x1,y0,y1 ...]
                     [--near x0,x1,y0,y1] [--far x0,x1,y0,y1]

Regions are fractions of width/height, origin top-left. Example: the upper middle of the
frame is --roi hero:0.40,0.50,0.00,0.35

Needs: Python 3, numpy, scipy, pillow.
"""
import argparse
import json

import numpy as np
from PIL import Image
from scipy import ndimage

WIDTH = 960  # all images resized to this width so numbers compare across sizes


def load(path):
    im = Image.open(path).convert("RGB")
    h = max(1, round(im.height * WIDTH / im.width))
    rgb = np.asarray(im.resize((WIDTH, h), Image.LANCZOS), dtype=np.float32) / 255.0
    lum = 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]
    return rgb, lum


def box(spec):
    x0, x1, y0, y1 = (float(v) for v in spec.split(","))
    return x0, x1, y0, y1


def crop(a, b):
    x0, x1, y0, y1 = b
    h, w = a.shape[:2]
    return a[int(y0 * h):max(int(y0 * h) + 1, int(y1 * h)),
             int(x0 * w):max(int(x0 * w) + 1, int(x1 * w))]


def r(v, n=3):
    return round(float(v), n)


def tone(lum):
    p1, p5, p50, p95, p99 = np.percentile(lum, [1, 5, 50, 95, 99])
    return {"mean": r(lum.mean()), "p5": r(p5), "median": r(p50), "p95": r(p95),
            "dynamic_range": r(p99 - p1),
            "pct_near_black": r((lum < 0.02).mean() * 100, 2),
            "pct_clipped": r((lum > 0.98).mean() * 100, 2)}


def detail(lum):
    """Small-scale surface detail. A 3x3 median filter first, so thin rain or noise
    speckle does not count as surface detail."""
    clean = ndimage.median_filter(lum, size=3)
    lap = ndimage.laplace(clean)
    t = 16
    h, w = clean.shape
    stds = np.array([clean[y:y + t, x:x + t].std()
                     for y in range(0, max(1, h - t), t) for x in range(0, max(1, w - t), t)])
    if stds.size == 0:
        stds = np.array([clean.std()])
    return {"laplacian_var_x1e4": r(lap.var() * 1e4, 2),
            "median_tile_std": r(np.median(stds), 4),
            "pct_flat_tiles": r((stds < 0.01).mean() * 100, 1)}


def edges(lum):
    clean = ndimage.median_filter(lum, size=3)
    gx = np.abs(ndimage.sobel(clean, axis=1))
    gy = np.abs(ndimage.sobel(clean, axis=0))
    return {"vertical_edge_sharpness": r(gx.mean()), "horizontal_edge_sharpness": r(gy.mean())}


def depth(rgb, lum, near, far):
    n, f = crop(lum, near), crop(lum, far)
    nr, fr = crop(rgb, near), crop(rgb, far)

    def cool(c):
        return c[..., 2].mean() / (c[..., 0].mean() + 1e-4)

    return {"contrast_near": r(n.std(), 4), "contrast_far": r(f.std(), 4),
            "near_over_far_contrast": r(n.std() / (f.std() + 1e-4), 2),
            "blue_over_red_near": r(cool(nr), 2), "blue_over_red_far": r(cool(fr), 2)}


def lines(lum, b=(0.0, 1.0, 0.5, 1.0)):
    """Share of strong edge energy that is horizontal, diagonal or vertical.
    High horizontal share in the lower frame often means subjects sit parallel to the frame."""
    low = ndimage.median_filter(crop(lum, b), size=3)
    gx, gy = ndimage.sobel(low, axis=1), ndimage.sobel(low, axis=0)
    mag = np.hypot(gx, gy)
    strong = mag > np.percentile(mag, 90)
    ang = (np.degrees(np.arctan2(gy, gx)) + 90.0) % 180.0
    a, m = ang[strong], mag[strong]
    d = np.minimum(a, 180.0 - a)
    tot = m.sum() + 1e-6
    return {"pct_horizontal": r(m[d < 8].sum() / tot * 100, 1),
            "pct_diagonal": r(m[(d >= 8) & (d < 70)].sum() / tot * 100, 1),
            "pct_vertical": r(m[d >= 70].sum() / tot * 100, 1)}


def colorfulness(rgb):
    rg = rgb[..., 0] - rgb[..., 1]
    yb = 0.5 * (rgb[..., 0] + rgb[..., 1]) - rgb[..., 2]
    return r(np.hypot(rg.std(), yb.std()) + 0.3 * np.hypot(rg.mean(), yb.mean()))


def measure(path, rois, near, far):
    rgb, lum = load(path)
    out = {"tone": tone(lum), "detail": detail(lum), "depth": depth(rgb, lum, near, far),
           "lines_lower_half": lines(lum), "colorfulness": colorfulness(rgb), "regions": {}}
    for name, b in rois.items():
        c = crop(lum, b)
        out["regions"][name] = {"brightness": r(c.mean()), "contrast": r(c.std()),
                                **edges(c), **detail(c)}
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("outputs", nargs="+")
    ap.add_argument("--ref")
    ap.add_argument("--roi", action="append", default=[], help="name:x0,x1,y0,y1")
    ap.add_argument("--near", default="0,1,0.6,1", help="near region, default lower 40%%")
    ap.add_argument("--far", default="0.25,0.75,0,0.4", help="far region, default upper center")
    a = ap.parse_args()
    rois = {s.split(":", 1)[0]: box(s.split(":", 1)[1]) for s in a.roi}
    near, far = box(a.near), box(a.far)
    report = {}
    if a.ref:
        report["reference: " + a.ref.split("/")[-1]] = measure(a.ref, rois, near, far)
    for p in a.outputs:
        report[p.split("/")[-1]] = measure(p, rois, near, far)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

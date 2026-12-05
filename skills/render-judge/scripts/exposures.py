#!/usr/bin/env python3
"""Exposure sweep for render-judge: makes the UNREADABLE verdict a checked fact, not a guess.

For each region it writes one image with three panels side by side:
NORMAL | LIFTED (shadows pulled up) | DARKENED (highlights stretched) | LOCAL CONTRAST
(edges a few levels from their surroundings),
upscaled so small details can be seen. It also prints the region's luminance
percentiles so you can say how dark or bright the area really is.

Usage:
  python3 exposures.py FRAME --roi name:x0,x1,y0,y1 [--roi ...] [--out DIR] [--scale 3]
  python3 exposures.py FRAME --grid 3x3 [--out DIR]

Regions are fractions of width/height, origin top-left.
Example: the upper right of the frame is --roi crane_area:0.60,1.00,0.00,0.45

Needs: Python 3, numpy, scipy, pillow.
"""
import argparse
import json
import os

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage


def parse_roi(spec):
    name, nums = spec.split(":", 1)
    x0, x1, y0, y1 = (float(v) for v in nums.split(","))
    return name, (x0, x1, y0, y1)


def crop(rgb, box):
    h, w = rgb.shape[:2]
    x0, x1, y0, y1 = box
    return rgb[int(y0 * h):max(int(y0 * h) + 1, int(y1 * h)),
               int(x0 * w):max(int(x0 * w) + 1, int(x1 * w))]


def lifted(a):
    # Auto-stretch: map the region's 1st..99th percentile to 0..1, then a gamma that lifts shadows.
    lo, hi = np.percentile(a, 1), np.percentile(a, 99)
    s = np.clip((a - lo) / max(hi - lo, 1e-4), 0, 1)
    return s ** 0.45


def darkened(a):
    # Stretch only the bright half so glow and bloom stop hiding shapes inside bright areas.
    lo, hi = np.percentile(a, 50), np.percentile(a, 99.9)
    return np.clip((a - lo) / max(hi - lo, 1e-4), 0, 1) ** 1.2


def local(a):
    # Local contrast: subtract a blurred copy and amplify what is left. Shows edges only a few
    # levels away from their surroundings (an unlit object against a sky of almost the same tone).
    lum = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    blur = ndimage.gaussian_filter(lum, sigma=max(2, min(a.shape[0], a.shape[1]) // 60))
    d = lum - blur
    g = 0.5 / max(np.percentile(np.abs(d), 90) * 3, 1e-4)
    v = np.clip(0.5 + d * g, 0, 1)
    return np.repeat(v[..., None], 3, axis=2)


def panel(arr, scale):
    im = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8))
    return im.resize((im.width * scale, im.height * scale), Image.NEAREST if scale >= 4 else Image.LANCZOS)


def sheet(region, scale):
    panels = [("NORMAL", region), ("LIFTED", lifted(region)), ("DARKENED", darkened(region)),
              ("LOCAL CONTRAST", local(region))]
    ims = [panel(a, scale) for _, a in panels]
    w, h = ims[0].size
    out = Image.new("RGB", (w * 4 + 30, h + 28), (20, 20, 20))
    d = ImageDraw.Draw(out)
    for i, ((label, _), im) in enumerate(zip(panels, ims)):
        out.paste(im, (i * (w + 10), 28))
        d.text((i * (w + 10) + 6, 6), label, fill=(240, 240, 240))
    return out


def stats(region):
    lum = 0.2126 * region[..., 0] + 0.7152 * region[..., 1] + 0.0722 * region[..., 2]
    p = np.percentile(lum, [1, 5, 50, 95, 99])
    return {"p1": round(float(p[0]), 3), "p5": round(float(p[1]), 3), "p50": round(float(p[2]), 3),
            "p95": round(float(p[3]), 3), "p99": round(float(p[4]), 3),
            "spread_p5_p95": round(float(p[3] - p[1]), 3)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frame")
    ap.add_argument("--roi", action="append", default=[], help="name:x0,x1,y0,y1")
    ap.add_argument("--grid", help="e.g. 3x3: sweep the whole frame in tiles")
    ap.add_argument("--out", default="exposures")
    ap.add_argument("--scale", type=int, default=0, help="upscale factor; 0 = auto")
    a = ap.parse_args()

    rgb = np.asarray(Image.open(a.frame).convert("RGB"), dtype=np.float32) / 255.0
    rois = [parse_roi(s) for s in a.roi]
    if a.grid:
        nx, ny = (int(v) for v in a.grid.lower().split("x"))
        for j in range(ny):
            for i in range(nx):
                rois.append((f"tile_r{j}c{i}", (i / nx, (i + 1) / nx, j / ny, (j + 1) / ny)))
    if not rois:
        ap.error("give at least one --roi or --grid")

    os.makedirs(a.out, exist_ok=True)
    report = {}
    for name, box in rois:
        region = crop(rgb, box)
        scale = a.scale or max(1, min(6, 700 // max(region.shape[1], 1)))
        path = os.path.join(a.out, f"{name}.png")
        sheet(region, scale).save(path)
        report[name] = {"box": box, "file": path, "scale": scale, "luminance": stats(region)}
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

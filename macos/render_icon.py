#!/usr/bin/env python3
"""Build the Blood Money macOS icon from the coin-heap source artwork."""

from __future__ import annotations

import os
import shutil
import subprocess
import tempfile

from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(ROOT, "icon-source.jpg")
ICONSET_SIZES = {
    "icon_16x16.png": 16,
    "icon_16x16@2x.png": 32,
    "icon_32x32.png": 32,
    "icon_32x32@2x.png": 64,
    "icon_128x128.png": 128,
    "icon_128x128@2x.png": 256,
    "icon_256x256.png": 256,
    "icon_256x256@2x.png": 512,
    "icon_512x512.png": 512,
    "icon_512x512@2x.png": 1024,
}


def squircle_mask(size: tuple[int, int], box: tuple[int, int, int, int], n: float = 4.7) -> Image.Image:
    w, h = size
    left, top, right, bottom = box
    cx = (left + right) / 2.0
    cy = (top + bottom) / 2.0
    rx = (right - left) / 2.0
    ry = (bottom - top) / 2.0
    mask = Image.new("L", (w, h), 0)
    px = mask.load()
    for y in range(h):
        ny = abs((y - cy) / ry)
        if ny > 1.08:
            continue
        for x in range(w):
            nx = abs((x - cx) / rx)
            v = nx**n + ny**n
            if v <= 0.992:
                px[x, y] = 255
            elif v < 1.02:
                px[x, y] = int(255 * (1.02 - v) / 0.028)
    return mask.filter(ImageFilter.GaussianBlur(radius=0.8))


def render() -> Image.Image:
    source = Image.open(SOURCE).convert("RGB")
    w, h = source.size
    mask = squircle_mask((w, h), (18, 19, w - 19, h - 23))
    artwork = source.convert("RGBA")
    artwork.putalpha(mask)
    body = artwork.crop(mask.getbbox()).resize((824, 824), Image.Resampling.LANCZOS)

    canvas = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    shadow_alpha = body.split()[-1].point(lambda a: int(a * 0.40))
    shadow_layer = Image.new("RGBA", (824, 824), (0, 0, 0, 170))
    shadow_layer.putalpha(shadow_alpha)
    shadow.paste(shadow_layer, (100, 112), shadow_layer)
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=14))
    canvas = Image.alpha_composite(canvas, shadow)
    canvas.paste(body, (100, 100), body)
    return canvas


def write_icns(master_png: str, icns_path: str) -> None:
    tmpdir = tempfile.mkdtemp(prefix="blood-money-icon-")
    try:
        iconset = os.path.join(tmpdir, "AppIcon.iconset")
        os.makedirs(iconset)
        for name, size in ICONSET_SIZES.items():
            dest = os.path.join(iconset, name)
            subprocess.check_call(
                ["sips", "-z", str(size), str(size), master_png, "--out", dest],
                stdout=subprocess.DEVNULL,
            )
        subprocess.check_call(["iconutil", "-c", "icns", iconset, "-o", icns_path])
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def main() -> None:
    png_path = os.path.join(ROOT, "AppIcon.png")
    icns_path = os.path.join(ROOT, "AppIcon.icns")
    render().save(png_path)
    write_icns(png_path, icns_path)
    print(icns_path)


if __name__ == "__main__":
    main()

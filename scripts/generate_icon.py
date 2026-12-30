#!/usr/bin/env python3
"""Generate the 1024x1024 app icon (sun being sprayed) as a PNG.

Pure standard library so it runs on the GitHub macOS runner without PIL.
The icon PNG is binary, so it is generated during CI instead of being
pushed through the GitHub connector (which only carries UTF-8 files).
"""
import math
import os
import struct
import zlib

SIZE = 1024
OUT = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "ios", "App", "Assets.xcassets", "AppIcon.appiconset",
    "AppIcon-1024.png",
)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def pixel(x, y):
    # Background: deep space purple at top to ember red at bottom.
    t = y / SIZE
    color = lerp((43, 16, 66), (122, 31, 24), t)

    cx, cy = SIZE * 0.5, SIZE * 0.46
    dx, dy = x - cx, y - cy
    dist = math.hypot(dx, dy)
    radius = SIZE * 0.30

    # Sun glow.
    if dist < radius * 1.9:
        glow = max(0.0, 1.0 - dist / (radius * 1.9))
        color = lerp(color, (255, 122, 26), glow * 0.55)

    # Sun body with a hot centre and darker cooling bottom half.
    if dist < radius:
        heat = 1.0 - dist / radius
        color = lerp((214, 74, 18), (255, 214, 92), heat)
        if dy > radius * 0.25:  # cooled dark crust creeping up
            crust = min(1.0, (dy - radius * 0.25) / (radius * 0.6))
            crack = abs(math.sin(x * 0.045) * math.cos(y * 0.038))
            crust_color = lerp((38, 30, 34), (255, 110, 30), max(0.0, crack - 0.82) * 4)
            color = lerp(color, crust_color, crust * 0.9)

    # Water spray arcs from bottom-left and bottom-right corners.
    for sx, sy in ((SIZE * 0.08, SIZE * 0.98), (SIZE * 0.92, SIZE * 0.98)):
        # Distance from point to the line toward the sun centre.
        vx, vy = cx - sx, cy - sy
        wx, wy = x - sx, y - sy
        proj = max(0.0, min(1.0, (wx * vx + wy * vy) / (vx * vx + vy * vy)))
        px, py = sx + vx * proj, sy + vy * proj
        d = math.hypot(x - px, y - py)
        width = 10 + proj * 46
        if d < width and proj > 0.08:
            alpha = (1.0 - d / width) * 0.75
            color = lerp(color, (96, 205, 255), alpha)

    # Steam puffs where water meets the sun.
    for px, py, pr in ((0.38, 0.30, 0.075), (0.55, 0.24, 0.06), (0.64, 0.34, 0.055)):
        d = math.hypot(x - SIZE * px, y - SIZE * py)
        if d < SIZE * pr:
            alpha = (1.0 - d / (SIZE * pr)) * 0.5
            color = lerp(color, (240, 248, 255), alpha)

    return color


def main():
    rows = []
    for y in range(SIZE):
        row = bytearray(b"\x00")
        for x in range(SIZE):
            row.extend(pixel(x, y))
        rows.append(bytes(row))
    raw = b"".join(rows)

    def chunk(tag, data):
        return (
            struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", SIZE, SIZE, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 6))
        + chunk(b"IEND", b"")
    )
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(png)
    print(f"Wrote {os.path.normpath(OUT)} ({len(png)} bytes)")


if __name__ == "__main__":
    main()

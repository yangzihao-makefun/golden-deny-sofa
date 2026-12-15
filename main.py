#!/usr/bin/env python3
"""Deny Everything: the golden retriever sofa cartoon.

One picture, pure-stdlib PNG, no dependencies. The gag
must read at thumbnail size: a sofa cushion has burst
like a firework, white fluff drifts everywhere, a
spring pokes out of the wreckage, and in the exact
middle of it sits a golden retriever -- chest out,
chin up, one paw resting on the torn cushion like a
king on an armrest, wearing the calm of a dog who is
certain nothing happened. A small halo of innocence
and a single feather of fluff on his nose sell the
denial. Warm room, big shapes, editorial cartoon.
"""

import math
import os
import random
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def set_px(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i + 3] = bytes(color)


def circle(cx, cy, r, color):
    for y in range(cy - r, cy + r + 1):
        dx = int(math.sqrt(max(0, r * r - (y - cy) ** 2)))
        rect(cx - dx, y, cx + dx + 1, y + 1, color)


def ellipse(cx, cy, rx, ry, color, tilt=0.0):
    span = max(rx, ry) + 8
    for y in range(cy - span, cy + span + 1):
        for x in range(cx - span, cx + span + 1):
            dx, dy = x - cx, y - cy
            rx_ = dx * math.cos(tilt) + dy * math.sin(tilt)
            ry_ = -dx * math.sin(tilt) + dy * math.cos(tilt)
            if (rx_ / rx) ** 2 + (ry_ / ry) ** 2 <= 1:
                set_px(x, y, color)


def polygon(points, color):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        n = len(points)
        for i in range(n):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            rect(int(xs[i]), y, int(xs[i + 1]) + 1, y + 1, color)


def thick_line(x0, y0, x1, y1, width, color):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        t = s / steps
        circle(int(x0 + (x1 - x0) * t), int(y0 + (y1 - y0) * t),
               width // 2, color)


def fluff(cx, cy, r):
    for dx, dy, rr in [(0, 0, r), (-r // 2, r // 4, r * 2 // 3),
                       (r // 2, r // 4, r * 2 // 3), (0, -r // 3, r // 2)]:
        circle(cx + dx, cy + dy, rr, (255, 252, 246))


def paint():
    # Warm living-room wall and floorboards.
    rect(0, 0, W, 720, (244, 222, 190))
    rect(0, 720, W, H, (176, 128, 84))
    for x in range(0, W, 128):
        rect(x, 720, x + 4, H, (150, 106, 66))
    # A crooked picture frame, knocked by the blast.
    polygon([(120, 120), (330, 96), (344, 286), (134, 310)], (120, 84, 52))
    polygon([(142, 142), (312, 122), (322, 264), (152, 284)], (190, 216, 222))
    circle(232, 196, 34, (240, 196, 92))
    # The sofa: teal, three seats, middle one destroyed.
    rect(112, 470, 912, 760, (46, 112, 116))
    rect(112, 420, 912, 540, (56, 128, 132))
    rect(84, 520, 196, 780, (40, 100, 104))
    rect(828, 520, 940, 780, (40, 100, 104))
    rect(196, 560, 420, 730, (64, 140, 144))
    rect(604, 560, 828, 730, (64, 140, 144))
    # The exploded middle cushion: torn shell and seam.
    polygon([(420, 560), (604, 560), (640, 730), (384, 730)], (34, 88, 92))
    polygon([(452, 600), (512, 540), (572, 600), (540, 690),
             (484, 690)], (255, 252, 246))
    # A cushion spring escaping, zigzag and proud.
    pts = [(640, 700), (676, 656), (640, 624), (682, 584), (652, 544)]
    for i in range(len(pts) - 1):
        thick_line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1],
                   9, (90, 96, 104))
    # Fluff drifts: on the sofa, the floor, the air.
    random.seed(15)
    for _ in range(46):
        fluff(random.randint(90, 934), random.randint(500, 950),
              random.randint(14, 40))
    for cx, cy, r in [(250, 380, 26), (770, 340, 30), (660, 220, 20),
                      (340, 240, 18), (860, 470, 22), (170, 480, 20)]:
        fluff(cx, cy, r)
    # The retriever, enthroned in the wreckage.
    gold, gold_dark, cream = (226, 168, 84), (198, 138, 62), (250, 228, 184)
    ellipse(512, 640, 150, 128, gold)                 # body
    ellipse(512, 668, 104, 92, cream)                 # chest
    ellipse(408, 724, 62, 40, gold_dark, tilt=0.5)    # haunches
    ellipse(616, 724, 62, 40, gold_dark, tilt=-0.5)
    thick_line(616, 700, 700, 640, 46, gold)           # paw on torn cushion
    circle(706, 634, 34, gold_dark)
    thick_line(408, 700, 392, 772, 44, gold)          # front leg down
    circle(390, 780, 32, gold_dark)
    circle(512, 452, 118, gold)                       # head
    ellipse(402, 470, 44, 92, gold_dark, tilt=0.35)    # ears
    ellipse(622, 470, 44, 92, gold_dark, tilt=-0.35)
    ellipse(512, 512, 66, 48, cream)                  # muzzle
    ellipse(512, 488, 26, 18, (52, 40, 36))            # nose
    # The look: eyes half-lidded, utterly unbothered.
    for cx in (462, 562):
        circle(cx, 438, 15, (52, 40, 36))
        rect(cx - 22, 414, cx + 22, 436, gold)
        thick_line(cx - 24, 436, cx + 24, 436, 7, gold_dark)
    # A serene, closed-mouth smile.
    for a in range(205, 336, 6):
        t = math.radians(a)
        circle(int(512 + 36 * math.cos(t)), int(522 - 24 * math.sin(t)),
               6, (52, 40, 36))
    # Halo of innocence, tilted just a little.
    for a in range(0, 360, 4):
        t = math.radians(a)
        circle(int(512 + 92 * math.cos(t)), int(316 + 24 * math.sin(t)),
               9, (246, 204, 92))
    # One guilty fluff feather, on the nose.
    fluff(512, 466, 16)
    # Revision: redraw the escaped spring in front of
    # the sofa arm, where the dog cannot hide the evidence.
    pts = [(268, 716), (306, 672), (270, 640), (314, 600), (284, 560)]
    for i in range(len(pts) - 1):
        thick_line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1],
                   9, (90, 96, 104))
    # A few last drifting puffs in front.
    for cx, cy, r in [(300, 860, 34), (720, 880, 38), (512, 920, 30)]:
        fluff(cx, cy, r)


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(kind, data):
        body = kind + data
        return (struct.pack(">I", len(data)) + body
                + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def main():
    paint()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    write_png(os.path.join(out, "entry.png"))
    print("Deny everything: entry.png written to " + out)


if __name__ == "__main__":
    main()

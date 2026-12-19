"""Draw Naval's face as an original pencil sketch, in code.

Run from the repo root:  python3 scripts/draw_naval.py
Needs: pip install cairocffi pillow
Writes app/naval.jpg (512 px, cropped to the head). Change the seed for a new face.
"""
import math
import pathlib
import random
import tempfile

import cairocffi as cairo
from PIL import Image, ImageFilter

random.seed(7)
W = 1024
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, W)
cx = cairo.Context(surf)
cx.set_line_cap(cairo.LINE_CAP_ROUND)
cx.set_line_join(cairo.LINE_JOIN_ROUND)

# paper
cx.set_source_rgb(0.95, 0.93, 0.89)
cx.paint()
for _ in range(9000):  # grain
    x, y = random.random() * W, random.random() * W
    g = random.uniform(0.80, 0.97)
    cx.set_source_rgba(g * 0.98, g * 0.96, g * 0.92, random.uniform(0.05, 0.18))
    cx.rectangle(x, y, random.uniform(1, 2.5), random.uniform(1, 2.5))
    cx.fill()

INK = (0.17, 0.17, 0.18)


def jit(p, a):
    return (p[0] + random.uniform(-a, a), p[1] + random.uniform(-a, a))


def bez(p0, p1, p2, p3, n=40):
    pts = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        pts.append((u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
                    u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    return pts


def stroke(pts, width=2.2, alpha=0.75, passes=2, wobble=2.0, close=False):
    """Pencil stroke: a few jittered passes with uneven pressure."""
    for k in range(passes):
        off = (random.uniform(-wobble, wobble), random.uniform(-wobble, wobble))
        q = [jit((p[0] + off[0], p[1] + off[1]), wobble * 0.35) for p in pts]
        if close:
            q.append(q[0])
        for i in range(len(q) - 1):
            press = 0.55 + 0.45 * math.sin(math.pi * i / max(1, len(q) - 1))
            cx.set_source_rgba(*INK, alpha * press * random.uniform(0.75, 1.0) / (1 + 0.35 * k))
            cx.set_line_width(width * random.uniform(0.7, 1.15))
            cx.move_to(*q[i])
            cx.line_to(*q[i + 1])
            cx.stroke()


def line(a, b, **kw):
    stroke([(a[0] + (b[0] - a[0]) * t / 20, a[1] + (b[1] - a[1]) * t / 20) for t in range(21)], **kw)


def ellipse(c, rx, ry, a0=0, a1=2 * math.pi, n=60, **kw):
    stroke([(c[0] + rx * math.cos(a0 + (a1 - a0) * i / n), c[1] + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)], **kw)


# construction lines (light)
line((512, 150), (508, 900), width=1.2, alpha=0.22, passes=1)
line((250, 500), (776, 496), width=1.2, alpha=0.22, passes=1)
line((300, 655), (724, 652), width=1.0, alpha=0.15, passes=1)
ellipse((512, 420), 236, 236, width=1.0, alpha=0.14, passes=1)

# head outline: cranium to jaw to chin
head = (bez((512, 196), (662, 190), (752, 300), (748, 450))
        + bez((748, 450), (746, 590), (700, 700), (612, 790))[1:]
        + bez((612, 790), (570, 830), (454, 830), (412, 790))[1:]
        + bez((412, 790), (324, 700), (278, 590), (276, 450))[1:]
        + bez((276, 450), (272, 300), (362, 190), (512, 196))[1:])
stroke(head, width=3.6, alpha=0.9, passes=3, wobble=2.5)

# ears
stroke(bez((748, 470), (800, 450), (804, 600), (736, 612)), width=2.2, alpha=0.7)
stroke(bez((752, 500), (780, 500), (780, 570), (748, 580)), width=1.4, alpha=0.45, passes=1)
stroke(bez((276, 470), (224, 450), (220, 600), (288, 612)), width=2.2, alpha=0.7)
stroke(bez((272, 500), (244, 500), (244, 570), (276, 580)), width=1.4, alpha=0.45, passes=1)

# hair: strokes follow the curve of the skull, away from a side part, and stay inside it
HC, HR = (512, 432), 250
def hairline_y(x):
    if abs(x - 512) > 206:
        return 468
    return 332 + 0.00092 * (x - 524) ** 2
def in_hair(px, py):
    return math.hypot(px - HC[0], py - HC[1]) <= HR and py <= hairline_y(px)
for i in range(1400):
    ang = random.uniform(math.pi * 0.98, math.pi * 2.02)
    r = random.uniform(150, HR)
    x0, y0 = HC[0] + r * math.cos(ang), HC[1] + r * math.sin(ang)
    if not in_hair(x0, y0):
        continue
    side = -1 if x0 < 556 else 1
    L = random.uniform(34, 80) / r
    pts = []
    for k in range(10):
        a = ang + side * L * k / 9
        rr = r + random.uniform(-1.5, 1.5) + k * 0.6
        px, py = HC[0] + rr * math.cos(a), HC[1] + rr * math.sin(a)
        if not in_hair(px, py):
            break
        pts.append((px, py))
    if len(pts) < 3:
        continue
    depth = (HR - r) / HR
    stroke(pts, width=random.uniform(1.3, 2.4), alpha=0.36 + 0.46 * (1 - depth) * random.uniform(0.7, 1.0), passes=1, wobble=0.7)
xs = [306 + k * 7 for k in range(60)]
stroke([(x, hairline_y(x) + random.uniform(-2, 2)) for x in xs], width=2.0, alpha=0.45, passes=1, wobble=1.2)
stroke(bez((556, 330), (552, 290), (548, 250), (546, 196)), width=2.0, alpha=0.45, passes=1)

# eyebrows
for sx in (-1, 1):
    base = 512 + sx * 96
    for k in range(5):
        stroke(bez((base - sx * 62, 452 + k * 2), (base - sx * 20, 432 + k * 2), (base + sx * 28, 430 + k * 2), (base + sx * 62, 446 + k * 2)),
               width=3.0, alpha=0.6, passes=1, wobble=1.2)

# eyes
for sx in (-1, 1):
    c = (512 + sx * 96, 500)
    stroke(bez((c[0] - 50, c[1] + 4), (c[0] - 24, c[1] - 24), (c[0] + 26, c[1] - 24), (c[0] + 50, c[1] + 2)), width=3.4, alpha=0.9)
    stroke(bez((c[0] - 46, c[1] + 6), (c[0] - 18, c[1] + 20), (c[0] + 22, c[1] + 20), (c[0] + 48, c[1] + 4)), width=1.6, alpha=0.55)
    stroke(bez((c[0] - 44, c[1] - 14), (c[0] - 18, c[1] - 38), (c[0] + 24, c[1] - 38), (c[0] + 46, c[1] - 14)), width=1.2, alpha=0.3, passes=1)
    ellipse((c[0] + sx * 2, c[1] - 2), 17, 18, width=2.0, alpha=0.8)
    for r in range(4, 13, 2):  # dark iris
        ellipse((c[0] + sx * 2, c[1] - 2), r, r, width=2.4, alpha=0.6, passes=1, wobble=0.6)
    cx.set_source_rgba(0.96, 0.95, 0.92, 0.9)  # catch-light
    cx.arc(c[0] + sx * 2 + 6, c[1] - 8, 4, 0, 2 * math.pi)
    cx.fill()

# nose
stroke(bez((520, 520), (526, 570), (540, 610), (546, 640)), width=1.6, alpha=0.45, passes=1)
stroke(bez((478, 648), (490, 664), (534, 664), (548, 646)), width=2.2, alpha=0.75)
stroke(bez((470, 636), (462, 650), (468, 660), (482, 656)), width=2.0, alpha=0.7)
stroke(bez((556, 634), (564, 650), (558, 660), (544, 656)), width=2.0, alpha=0.7)
for k in range(9):  # side shading on the nose
    y = 560 + k * 9
    line((548 + k * 0.6, y), (566 + k, y + 10), width=1.2, alpha=0.3, passes=1, wobble=0.8)

# mouth: a quiet half smile
stroke(bez((448, 712), (484, 722), (540, 722), (580, 704)), width=3.2, alpha=0.88)
stroke(bez((470, 712), (490, 702), (510, 704), (512, 708)), width=1.6, alpha=0.45, passes=1)
stroke(bez((512, 708), (530, 700), (556, 700), (572, 706)), width=1.6, alpha=0.45, passes=1)
stroke(bez((476, 738), (500, 752), (536, 750), (560, 734)), width=1.6, alpha=0.5)
stroke(bez((580, 704), (586, 702), (590, 708), (588, 714)), width=1.4, alpha=0.5, passes=1)

# soft shading along the right cheek and jaw, inside the head
cx.save()
cx.move_to(*head[0])
for p in head[1:]:
    cx.line_to(*p)
cx.close_path()
cx.clip()
for k in range(55):
    y = 470 + k * 5.2
    xr = 748 - max(0, (y - 600)) * 0.55
    line((xr - 70 + random.uniform(-6, 6), y), (xr + 10, y + 30), width=1.3, alpha=0.10 + 0.14 * (k / 55), passes=1, wobble=0.8)
for k in range(14):
    x = 492 + k * 3.2
    line((x, 756), (x + 6, 772), width=1.1, alpha=0.22, passes=1, wobble=0.5)
cx.restore()

# neck and shoulders
stroke(bez((430, 800), (436, 860), (430, 920), (420, 980)), width=2.4, alpha=0.75)
stroke(bez((600, 796), (598, 860), (604, 920), (612, 980)), width=2.4, alpha=0.75)
for k in range(46):  # shadow under the chin
    x = 448 + k * 3.2
    line((x, 815), (x - 14, 880), width=1.2, alpha=0.28, passes=1, wobble=0.8)
stroke(bez((420, 960), (340, 990), (230, 1000), (120, 1030)), width=2.4, alpha=0.65)
stroke(bez((612, 960), (690, 990), (800, 1000), (910, 1030)), width=2.4, alpha=0.65)
stroke(bez((450, 990), (490, 1010), (540, 1010), (580, 990)), width=1.8, alpha=0.5)

ROOT = pathlib.Path(__file__).resolve().parent.parent
full = pathlib.Path(tempfile.gettempdir()) / 'naval_full.png'
surf.write_to_png(str(full))
im = Image.open(full).convert('RGB')
im = im.filter(ImageFilter.GaussianBlur(0.35))
im.crop((182, 172, 842, 832)).resize((512, 512), Image.LANCZOS).save(ROOT / 'app' / 'naval.jpg', quality=88, optimize=True)
print('wrote app/naval.jpg')

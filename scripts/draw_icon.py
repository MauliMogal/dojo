"""Dojo icon: a pencil-drawn D on warm paper. Usage: python3 draw_icon.py OUT.jpg (512 px)."""
import math
import random

import cairocffi as cairo
from PIL import Image

random.seed(11)
W = 1024
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, W)
c = cairo.Context(s)
c.set_line_cap(cairo.LINE_CAP_ROUND)

# paper with a soft light from the top
g = cairo.LinearGradient(0, 0, 0, W)
g.add_color_stop_rgb(0, 0.965, 0.955, 0.93)
g.add_color_stop_rgb(1, 0.90, 0.885, 0.85)
c.set_source(g)
c.paint()
for _ in range(14000):
    v = random.uniform(0.78, 0.96)
    c.set_source_rgba(v, v * 0.985, v * 0.95, random.uniform(0.05, 0.16))
    c.rectangle(random.random() * W, random.random() * W, random.uniform(1, 2.6), random.uniform(1, 2.6))
    c.fill()

INK = (0.16, 0.16, 0.17)


def band(a, b, width, lines, alpha):
    """Shade a pencil band from a to b with many slightly wavy strokes."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    for i in range(lines):
        o = (i / (lines - 1) - 0.5) * width + random.uniform(-3, 3)
        s0 = random.uniform(-0.01, 0.03)
        s1 = random.uniform(0.97, 1.01)
        c.set_source_rgba(*INK, alpha * random.uniform(0.55, 1.0))
        c.set_line_width(random.uniform(2.0, 3.6))
        c.move_to(a[0] + dx * s0 + nx * o, a[1] + dy * s0 + ny * o)
        n = 12
        for k in range(1, n + 1):
            t = s0 + (s1 - s0) * k / n
            w = math.sin(t * 9 + i) * 1.4
            c.line_to(a[0] + dx * t + nx * (o + w), a[1] + dy * t + ny * (o + w))
        c.stroke()


def edge(a, b, alpha, passes=2):
    for p in range(passes):
        j = [random.uniform(-2.5, 2.5) for _ in range(4)]
        c.set_source_rgba(*INK, alpha / (1 + p * 0.6))
        c.set_line_width(random.uniform(3.0, 4.2))
        c.move_to(a[0] + j[0], a[1] + j[1])
        c.line_to(b[0] + j[2], b[1] + j[3])
        c.stroke()


# a faint construction circle and guides, as in a sketchbook
c.set_source_rgba(*INK, 0.10)
c.set_line_width(2)
c.arc(W / 2, W / 2, 330, 0, 2 * math.pi)
c.stroke()
for (x0, y0, x1, y1) in [(512, 150, 512, 874), (150, 512, 874, 512)]:
    c.move_to(x0, y0)
    c.line_to(x1, y1)
    c.stroke()

# the N, drawn like a hand would: curved strokes, pressure that fades at the ends, a slight lean
def bezp(p0, p1, p2, p3, n=90):
    out = []
    for i in range(n + 1):
        u = i / n
        v = 1 - u
        out.append((v**3 * p0[0] + 3 * v * v * u * p1[0] + 3 * v * u * u * p2[0] + u**3 * p3[0],
                    v**3 * p0[1] + 3 * v * v * u * p1[1] + 3 * v * u * u * p2[1] + u**3 * p3[1]))
    return out


def lean(p):
    return (p[0] + 0.05 * (512 - p[1]), p[1])


def ribbon(pts, base, alpha, seed):
    """A filled pencil stroke whose width follows the pressure of a hand."""
    rnd = random.Random(seed)
    pts = [lean(p) for p in pts]
    n = len(pts)
    wob = [0.0] * n
    acc = 0.0
    for i in range(n):  # slow, smooth pressure changes
        acc = acc * 0.92 + rnd.uniform(-1, 1) * 0.08
        wob[i] = acc
    left, right = [], []
    for i in range(n):
        a = pts[max(0, i - 1)]
        b = pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        f = i / (n - 1)
        press = (0.35 + 0.65 * math.sin(math.pi * min(1, f * 1.15)) ** 0.7) * (1 + 0.6 * wob[i])
        w = max(0.6, base * press) / 2
        left.append((pts[i][0] + nx * w, pts[i][1] + ny * w))
        right.append((pts[i][0] - nx * w, pts[i][1] - ny * w))
    c.set_source_rgba(*INK, alpha)
    c.move_to(*left[0])
    for q in left[1:]:
        c.line_to(*q)
    for q in reversed(right):
        c.line_to(*q)
    c.close_path()
    c.fill()


stems = [
    bezp((352, 742), (346, 600), (340, 430), (344, 292)),          # stem, drawn upward
    bezp((338, 300), (520, 262), (706, 330), (708, 516)),          # top of the bowl
    bezp((708, 516), (710, 690), (540, 760), (360, 736)),          # bottom of the bowl, back to the stem
]
stems[2] += bezp((360, 736), (346, 734), (336, 728), (330, 720), n=12)[1:]  # small lift-off flick
for k, st in enumerate(stems):
    ribbon(st, 12.5, 0.72, 20 + k)
# a light second pass, like a hand going over the line once more
again = [
    bezp((358, 728), (352, 590), (348, 440), (350, 306)),
    bezp((346, 308), (522, 276), (694, 340), (696, 516)),
    bezp((696, 520), (698, 680), (540, 746), (366, 724)),
]
for k, st in enumerate(again):
    ribbon(st, 3.6, 0.22, 40 + k)

s.write_to_png('/tmp/dojo_icon_full.png')
import sys
Image.open('/tmp/dojo_icon_full.png').convert('RGB').resize((512, 512), Image.LANCZOS).save(sys.argv[1] if len(sys.argv) > 1 else 'dojo.jpg', quality=90, optimize=True)
print('ok')

"""Framework figure, one column wide: (a) shared student from on-policy distillation, (b) the four steps of local manifold approximation, (c) switching between teacher and student.
Vector PDF, Arial, text close to body size, low-saturation fills with darker same-hue edges. Usage: python make_overview_agent.py"""
import os
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon

FS = 8
plt.rcParams.update({"font.family": "Arial", "font.size": FS, "pdf.fonttype": 42, "mathtext.fontset": "custom",
                     "mathtext.it": "Arial:italic", "mathtext.rm": "Arial"})
C = {"S": ("#d4e8e3", "#5f9488"), "T": ("#e3dcef", "#7d6aa3"), "U": ("#eeeeee", "#8c8c8c"),
     "E": ("#f7e0cc", "#c27a45"), "L": ("#f4efd6", "#a8995a")}
W, H = 3.25, 2.77
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")


def box(x, y, w, h, text, kind, fs=FS - .5, ls="-", r=0.04):
    f, e = C[kind]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=f, ec=e, lw=0.8, ls=ls))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, linespacing=1.1)


def arrow(x0, y0, x1, y1):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=7, lw=0.75, color="black", shrinkA=0, shrinkB=0))


def path(pts):
    xs, ys = zip(*pts)
    ax.plot(xs[:-1], ys[:-1], color="black", lw=0.75, solid_joinstyle="miter")
    arrow(xs[-2], ys[-2], xs[-1], ys[-1])


def title(y, t):
    ax.text(0.02, y, t, ha="left", va="center", fontsize=FS)


def rule(y):
    ax.plot([0.02, W - 0.02], [y, y], color="#c8c8c8", lw=0.6)


# ---------------- (a) shared student ----------------
title(H - 0.08, "(a) Starting point: on-policy distillation")
bw, bh, g = 0.735, 0.33, 0.09
y = H - 0.18 - bh
xs = [0.02 + i * (bw + g) for i in range(4)]
for x, t, k in zip(xs, ("Teacher\nconversations", "Student $\\pi_S$\nsamples step", "Teacher $\\pi_T$\nscores tokens", "Reverse KL\nupdates $\\pi_S$"), "USTL"):
    box(x, y, bw, bh, t, k)
for a, b in zip(xs[:-1], xs[1:]):
    arrow(a + bw, y + bh / 2, b, y + bh / 2)
path([(xs[3] + bw / 2, y), (xs[3] + bw / 2, y - 0.09), (xs[1] + bw / 2, y - 0.09), (xs[1] + bw / 2, y)])
rule(y - 0.16)

# ---------------- (b) local manifold approximation ----------------
yb = y - 0.16
title(yb - 0.10, "(b) Local manifold approximation")
pw, ph = 0.74, 0.80                       # one panel
px = [0.02 + i * (pw + 0.083) for i in range(4)]
py = yb - 0.20 - ph
TF, TE = C["T"]; SF, SE = C["S"]


def blob(cx, cy, rx, ry, seed, fc="#f6f6f6", ec="#9a9a9a", lw=0.8):
    a = np.linspace(0, 2 * np.pi, 90, endpoint=False); r = np.random.default_rng(seed); q = r.uniform(-.09, .09, 3); s = r.uniform(0, 6, 3)
    d = 1 + sum(q[i] * np.cos((i + 2) * a + s[i]) for i in range(3))
    ax.add_patch(Polygon(np.c_[cx + rx * d * np.cos(a), cy + ry * d * np.sin(a)], closed=True, fc=fc, ec=ec, lw=lw))


def dot(x, y, kind, s=17, z=4):
    ax.scatter([x], [y], s=s, color=C[kind][1], edgecolors="white", linewidths=0.4, zorder=z)


def star(x, y, s=46):
    ax.scatter([x], [y], s=s, marker="*", color=TE, edgecolors="white", linewidths=0.4, zorder=6)


A = [(-.16, .05), (-.05, -.07), (.07, .06), (.17, -.03)]        # rehearsed points on the first manifold (relative)
Bp = [(-.15, -.02), (-.05, .05), (.05, -.05), (.14, .03)]       # second manifold
Cp = [(0.0, 0.0)]                                                # third manifold
for i, name in enumerate(("1. Locate", "2. Explore", "3. Find gap", "4. Fit")):
    x0 = px[i]; c1, c2, c3 = (x0 + .30, py + .62), (x0 + .44, py + .25), (x0 + .10, py + .33)
    close = i == 3
    blob(*c1, .27, .145, 3, fc=SF if close else "#f6f6f6", ec=SE if close else "#9a9a9a")
    if i:
        blob(*c2, .26, .135, 5, fc=SF if close else ("#fbeee2" if i == 2 else "#f6f6f6"), ec=SE if close else (C["E"][1] if i == 2 else "#9a9a9a"), lw=1.1 if i == 2 else 0.8)
        blob(*c3, .09, .075, 8)
        for (dx, dy) in A: dot(c1[0] + dx, c1[1] + dy, "S")
        for (dx, dy) in Bp: dot(c2[0] + dx, c2[1] + dy, "S")
        dot(c3[0], c3[1], "S")
    star(c1[0] + .01, c1[1] + .005)
    if i == 2 or i == 3: star(c2[0] + .0, c2[1] + .005)
    ax.text(x0 + pw / 2 - .02, py + .035, name, ha="center", va="center", fontsize=FS - .5)
    if i: arrow(x0 - .10, py + .46, x0 - .005, py + .46)
ax.text(px[0] + .32, py + .40, "$h$*", ha="center", va="center", fontsize=FS - .5, color=TE)
# key
yk = py - 0.11
star(0.08, yk); ax.text(0.15, yk, "teacher answer", ha="left", va="center", fontsize=FS - .5)
dot(1.02, yk, "S"); ax.text(1.08, yk, "rehearsed history", ha="left", va="center", fontsize=FS - .5)
blob(2.16, yk, .085, .05, 8); ax.text(2.28, yk, "local manifold", ha="left", va="center", fontsize=FS - .5)
rule(yk - 0.11)

# ---------------- (c) switching ----------------
yc = yk - 0.11
title(yc - 0.10, "(c) Switching at every step")
sh, sg = 0.22, 0.07
kh = 2 * sh + sg
y2 = yc - 0.20 - kh
w = 0.80
box(0.02, y2 + (kh - bh) / 2, w, bh, "Event at $h_t$:\nhigh risk", "E")
box(1.02, y2, 1.02, kh, "On a learned\nmanifold, facts and\nintent unchanged?", "U", fs=FS - 1)
X2, w2 = 2.30, W - 0.02 - 2.30
box(X2, y2 + sh + sg, w2, sh, "student $\\pi_S^{\\ g}$ serves", "S", fs=FS - 1)
box(X2, y2, w2, sh, "teacher $\\pi_T$ serves", "T", fs=FS - 1)
arrow(0.02 + w, y2 + kh / 2, 1.02, y2 + kh / 2)
arrow(2.04, y2 + sh * 1.5 + sg, X2, y2 + sh * 1.5 + sg); arrow(2.04, y2 + sh / 2, X2, y2 + sh / 2)
ax.text(2.16, y2 + sh * 1.5 + sg + 0.02, "yes", ha="center", va="bottom", fontsize=FS - 1)
ax.text(2.16, y2 + sh / 2 + 0.02, "no", ha="center", va="bottom", fontsize=FS - 1)
path([(X2 + w2 / 2, y2), (X2 + w2 / 2, y2 - 0.09), (1.0, y2 - 0.09)])
ax.text(0.97, y2 - 0.09, "new sample for step 1", ha="right", va="center", fontsize=FS - 1)
print("space left at the bottom: %.2f" % (y2 - 0.14))
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "overview_agent.pdf"))

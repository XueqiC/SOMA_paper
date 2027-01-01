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
W, H = 3.25, 2.90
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
title(yb - 0.10, "(b) Local manifold approximation in the action space")
pw, ph = 0.74, 0.80                       # one panel
px = [0.02 + i * (pw + 0.083) for i in range(4)]
py = yb - 0.20 - ph
TE, SE, GE = C["T"][1], C["S"][1], C["E"][1]
q = np.linspace(0, 1, 120)
LO, HI = .27, .84                         # the local part


def teacher(s): return .50 + .10 * np.sin(5.2 * s + .4) + .05 * np.sin(11 * s)
def gap(s): return .07 + .20 * np.exp(-((s - .62) / .10) ** 2) + .11 * np.exp(-((s - .38) / .05) ** 2) + .10 * np.exp(-((s - .06) / .09) ** 2) + .09 * np.exp(-((s - .97) / .06) ** 2)
def student(s, fit=False):
    w = 1 / (1 + np.exp(-(s - LO) / .018)) * 1 / (1 + np.exp((s - HI) / .018)) if fit else 0
    return teacher(s) - gap(s) * (1 - .9 * w)


def dot(x, y, s=15):
    ax.scatter([x], [y], s=s, color=SE, edgecolors="white", linewidths=0.4, zorder=5)


def star(x, y, s=46):
    ax.scatter([x], [y], s=s, marker="*", color=TE, edgecolors="white", linewidths=0.4, zorder=6)


REH = (.33, .38, .43, .52, .58, .63, .68, .77)      # rehearsed histories
for i, name in enumerate(("1. Locate", "2. Explore", "3. Find gap", "4. Fit")):
    x0 = px[i]; X = lambda s: x0 + s * pw; Y = lambda v: py + .03 + v * 1.03
    ax.add_patch(FancyBboxPatch((X(LO), py + .12), (HI - LO) * pw, ph - .13, boxstyle="round,pad=0,rounding_size=0.03", fc="#f1f1f1", ec="none", zorder=0))
    ax.plot(X(q), Y(teacher(q)), color=TE, lw=1.3, zorder=3); ax.plot(X(q), Y(student(q, i == 3)), color=SE, lw=1.3, zorder=3)
    if i in (1, 2):
        for s in REH: dot(X(s), Y(student(s)))
    if i == 2:
        for s in (.38, .62): ax.plot([X(s)] * 2, [Y(student(s)) + .03, Y(teacher(s)) - .03], color=GE, lw=1.4, zorder=4)
    star(X(.38), Y(teacher(.38)))
    if i >= 2: star(X(.62), Y(teacher(.62)))
    ax.text(x0 + pw / 2, py + .045, name, ha="center", va="center", fontsize=FS - .5)
ax.text(px[0] + .38 * pw, py + .03 + teacher(.38) * 1.03 + .095, "$h$*", ha="center", va="center", fontsize=FS - .5, color=TE)
# key
yk = py - 0.10
for xk, c, lab in ((0.03, TE, "teacher $\\mathcal{M}_T$"), (1.06, SE, "student $\\mathcal{M}_S$")):
    ax.plot([xk, xk + .15], [yk, yk], color=c, lw=1.3); ax.text(xk + .20, yk, lab.replace("$\\mathcal{M}_T$", "manifold").replace("$\\mathcal{M}_S$", "manifold"), ha="left", va="center", fontsize=FS - .5)
ax.add_patch(FancyBboxPatch((2.16, yk - .05), .15, .10, boxstyle="round,pad=0,rounding_size=0.02", fc="#e4e4e4", ec="none")); ax.text(2.36, yk, "local manifold", ha="left", va="center", fontsize=FS - .5)
yk -= 0.145
star(0.105, yk); ax.text(0.23, yk, "teacher answer", ha="left", va="center", fontsize=FS - .5)
dot(1.135, yk, 17); ax.text(1.26, yk, "rehearsed history", ha="left", va="center", fontsize=FS - .5)
ax.plot([2.235] * 2, [yk - .05, yk + .05], color=GE, lw=1.4); ax.text(2.36, yk, "largest gap", ha="left", va="center", fontsize=FS - .5)
rule(yk - 0.11)

# ---------------- (c) switching ----------------
yc = yk - 0.11
title(yc - 0.10, "(c) Switching at every step")
sh, sg = 0.22, 0.07
kh = 2 * sh + sg
y2 = yc - 0.20 - kh
w = 0.80
box(0.02, y2 + (kh - bh) / 2, w, bh, "Event at $h_t$:\nhigh risk", "E")
box(1.02, y2, 1.02, kh, "At a learned\npoint, facts and\nintent unchanged?", "U", fs=FS - 1)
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

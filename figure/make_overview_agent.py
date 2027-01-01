"""Framework figure, one column wide: (a) on-policy distillation, (b) event-triggered handback, (c) takeover by local manifold approximation.
Vector PDF, Arial, text close to body size, low-saturation fills with darker same-hue edges. Usage: python make_overview_agent.py"""
import os
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

FS = 8
plt.rcParams.update({"font.family": "Arial", "font.size": FS, "pdf.fonttype": 42, "mathtext.fontset": "custom",
                     "mathtext.it": "Arial:italic", "mathtext.rm": "Arial"})
C = {"S": ("#d4e8e3", "#5f9488"), "T": ("#e3dcef", "#7d6aa3"), "U": ("#eeeeee", "#8c8c8c"),
     "E": ("#f7e0cc", "#c27a45"), "L": ("#f4efd6", "#a8995a")}
W, H = 3.25, 3.06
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


# ---------------- (a) on-policy distillation ----------------
title(H - 0.08, "(a) On-policy distillation")
bw, bh, g = 0.735, 0.33, 0.09
y = H - 0.18 - bh
xs = [0.02 + i * (bw + g) for i in range(4)]
for x, t, k in zip(xs, ("Teacher\nconversations", "Student $\\pi_S$\nsamples step", "Teacher $\\pi_T$\nscores tokens", "Reverse KL\nupdates $\\pi_S$"), "USTL"):
    box(x, y, bw, bh, t, k)
for a, b in zip(xs[:-1], xs[1:]):
    arrow(a + bw, y + bh / 2, b, y + bh / 2)
path([(xs[3] + bw / 2, y), (xs[3] + bw / 2, y - 0.09), (xs[1] + bw / 2, y - 0.09), (xs[1] + bw / 2, y)])
rule(y - 0.16)

# ---------------- (b) event-triggered handback ----------------
yb = y - 0.16
title(yb - 0.10, "(b) Event-triggered handback")
cw, ch, cg = 0.225, 0.22, 0.03
yU = yb - 0.20 - ch
yA = yU - 0.17 - ch
ax.text(0.02, yU + ch / 2, "User", ha="left", va="center", fontsize=FS - .5, color="#444444")
ax.text(0.02, yA + ch / 2, "Agent", ha="left", va="center", fontsize=FS - .5, color="#444444")
x = 0.38


def seg(steps, q):
    global x
    box(x, yU, cw, ch, q, "U")
    arrow(x + cw / 2, yU, x + cw / 2, yA + ch)
    pos = []
    for i, (kind, label, ls) in enumerate(steps):
        pos.append(x + i * (cw + cg))
        box(pos[-1], yA, cw, ch, label, kind, ls=ls)
    x = pos[-1] + cw + 0.085
    return pos


def sep():
    ax.plot([x - 0.043] * 2, [yA - 0.26, yU + ch], color="#a8a8a8", lw=0.5, ls=(0, (2, 2)))


note = dict(ha="center", va="top", fontsize=FS - .5, linespacing=1.05)
seg([("S", "S", "-"), ("S", "S", "-")], "$q_1$"); sep()
p2 = seg([("S", "S", "-"), ("E", "S", "--"), ("T", "T", "-")], "$q_2$"); sep()
ax.text(p2[1] + cw / 2, yA - 0.03, "asks user\nto confirm", color="#8a4b1e", **note)
p3 = seg([("S", "S", "-"), ("T", "T", "-"), ("S", "S", "-")], "$q_3$")
ax.text(p3[0] + cw / 2 + 0.03, yA - 0.03, "tool\nerror", color="#8a4b1e", **note)
ax.text(p3[2] + cw / 2 - 0.01, yA - 0.03, "student\nagain", color="#2f6b60", **note)
box(p3[0] + cw - 0.06, yA + ch - 0.06, 0.13, 0.13, "!", "E", fs=FS - 1, r=0.03)
for i, (kind, label, ls) in enumerate((("S", "student", "-"), ("T", "teacher", "-"), ("E", "discarded", "--"))):
    yy = yU + ch - 0.11 - i * 0.17
    box(2.57, yy, 0.13, 0.11, "", kind, r=0.02, ls=ls)
    ax.text(2.74, yy + 0.05, label, ha="left", va="center", fontsize=FS - .5)
rule(yA - 0.31)

# ---------------- (c) takeover ----------------
yc = yA - 0.31
title(yc - 0.10, "(c) Takeover by local manifold approximation")
w, gap = 0.98, 0.13
X = [0.02 + i * (w + gap) for i in range(3)]
y1 = yc - 0.20 - bh
box(X[0], y1, w, bh, "Teacher decides at $h$*\nand names the facts", "T", fs=FS - 1)
box(X[1], y1, w, bh, "Student rehearses\nthe request", "S")
box(X[2], y1, w, bh, "Adapter $\\pi_S^{\\ g}$ learns\nthe decision", "L")
arrow(X[0] + w, y1 + bh / 2, X[1], y1 + bh / 2); arrow(X[1] + w, y1 + bh / 2, X[2], y1 + bh / 2)
sh, sg = 0.20, 0.07
y2 = 0.02
kh = 2 * sh + sg
box(X[0], y2 + (kh - bh) / 2, w, bh, "New event\nat history $h_t$", "E")
box(X[1], y2, w, kh, "Same intent, stage,\nand relevant facts?", "U", fs=FS - 1)
box(X[2] + 0.16, y2 + sh + sg, w - 0.16, sh, "$\\pi_S^{\\ g}$ serves", "S")
box(X[2] + 0.16, y2, w - 0.16, sh, "teacher serves", "T")
arrow(X[0] + w, y2 + kh / 2, X[1], y2 + kh / 2)
arrow(X[1] + w, y2 + sh * 1.5 + sg, X[2] + 0.16, y2 + sh * 1.5 + sg); arrow(X[1] + w, y2 + sh / 2, X[2] + 0.16, y2 + sh / 2)
ax.text(X[1] + w + 0.13, y2 + sh * 1.5 + sg + 0.02, "yes", ha="center", va="bottom", fontsize=FS - 1)
ax.text(X[1] + w + 0.13, y2 + sh / 2 + 0.02, "no", ha="center", va="bottom", fontsize=FS - 1)
ym = (y1 + y2 + kh) / 2
path([(X[0] + w / 2, y1), (X[0] + w / 2, ym), (X[1] + w / 2, ym), (X[1] + w / 2, y2 + kh)])
arrow(X[2] + 0.16 + (w - 0.16) / 2, y1, X[2] + 0.16 + (w - 0.16) / 2, y2 + kh)
print("gap between the rows of (c): %.2f in, right end of (b) %.2f" % (y1 - y2 - kh, x))
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "overview_agent.pdf"))

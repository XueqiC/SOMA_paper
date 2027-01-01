"""Framework figure: (a) on-policy distillation, (b) event-triggered handback, (c) takeover by local manifold approximation.
Vector PDF, Arial, text close to body size, low-saturation fills with darker same-hue edges."""
import sys  # usage: python make_overview_agent.py [out.pdf]
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

FS = 8
plt.rcParams.update({"font.family": "Arial", "font.size": FS, "pdf.fonttype": 42, "mathtext.fontset": "custom",
                     "mathtext.it": "Arial:italic", "mathtext.rm": "Arial"})
C = {"S": ("#d4e8e3", "#5f9488"), "T": ("#e3dcef", "#7d6aa3"), "U": ("#eeeeee", "#8c8c8c"),
     "E": ("#f7e0cc", "#c27a45"), "L": ("#f4efd6", "#a8995a")}
W, H = 6.75, 1.98
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")


def box(x, y, w, h, text, kind, fs=FS, ls="-", r=0.04):
    f, e = C[kind]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=f, ec=e, lw=0.8, ls=ls))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, linespacing=1.12)


def arrow(x0, y0, x1, y1, rad=0.0):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=7, lw=0.75, color="black",
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0))


def path(pts):
    xs, ys = zip(*pts)
    ax.plot(xs[:-1], ys[:-1], color="black", lw=0.75, solid_joinstyle="miter")
    arrow(xs[-2], ys[-2], xs[-1], ys[-1])


def title(x, t):
    ax.text(x, H - 0.09, t, ha="left", va="center", fontsize=FS + 0.3)


TOP, BOT = 1.76, 0.03
# ---------------- (a) on-policy distillation ----------------
title(0.02, "(a) On-policy distillation")
bw, bh, bx = 1.30, 0.335, 0.02
rows = [BOT + i * (TOP - BOT - bh) / 3 for i in (3, 2, 1, 0)]
box(bx, rows[0], bw, bh, "Teacher conversations\non training tasks", "U")
box(bx, rows[1], bw, bh, "Student $\\pi_S$ samples its\nown step $y$ at state $h$", "S")
box(bx, rows[2], bw, bh, "Teacher $\\pi_T$ scores\nevery token of $y$", "T")
box(bx, rows[3], bw, bh, "Per-token reverse KL\nupdates $\\pi_S$", "L")
for a, b in zip(rows[:-1], rows[1:]):
    arrow(bx + bw / 2, a, bx + bw / 2, b + bh)
xr = bx + bw + 0.08
path([(bx + bw, rows[3] + bh / 2), (xr, rows[3] + bh / 2), (xr, rows[1] + bh / 2), (bx + bw, rows[1] + bh / 2)])
ax.plot([1.46] * 2, [BOT, H - 0.03], color="#c8c8c8", lw=0.6)

# ---------------- (b) event-triggered handback ----------------
x0 = 1.53
title(x0, "(b) Event-triggered handback")
yU, yA, cw, g = 1.10, 0.60, 0.22, 0.03
ch = 0.25
ax.text(x0, yU + ch / 2, "User", ha="left", va="center", color="#444444")
ax.text(x0, yA + ch / 2, "Agent", ha="left", va="center", color="#444444")
x = x0 + 0.37


def seg(steps, q):
    global x
    box(x, yU, cw, ch, q, "U")
    arrow(x + cw / 2, yU, x + cw / 2, yA + ch)
    xs, pos = x, []
    for kind, label, ls in steps:
        box(xs, yA, cw, ch, label, kind, ls=ls)
        pos.append(xs)
        xs += cw + g
    x = xs + 0.045
    return pos


def sep():
    ax.plot([x - 0.037] * 2, [0.24, 1.40], color="#a8a8a8", lw=0.5, ls=(0, (2, 2)))


note = dict(ha="center", va="top", fontsize=FS - 0.3, linespacing=1.1)
p1 = seg([("S", "S", "-"), ("S", "S", "-")], "$q_1$"); sep()
p2 = seg([("S", "S", "-"), ("E", "S", "--"), ("T", "T", "-")], "$q_2$"); sep()
ax.text(p2[1] + cw / 2, yA - 0.05, "asks user\nto confirm", color="#8a4b1e", **note)
p3 = seg([("S", "S", "-"), ("T", "T", "-"), ("S", "S", "-")], "$q_3$")
ax.text(p3[0] + cw / 2 + 0.02, yA - 0.05, "tool\nerror", color="#8a4b1e", **note)
ax.text(p3[2] + cw / 2 - 0.03, yA - 0.05, "student\nagain", color="#2f6b60", **note)
box(p3[0] + cw - 0.07, yA + ch - 0.07, 0.14, 0.14, "!", "E", fs=FS - 1, r=0.03)
lx, ly = x0, 1.53
for kind, label, ls, wl in (("S", "student step", "-", .63), ("T", "teacher step", "-", .63), ("E", "discarded", "--", .5)):
    box(lx, ly, 0.16, 0.12, "", kind, r=0.02, ls=ls)
    ax.text(lx + 0.20, ly + 0.06, label, ha="left", va="center", fontsize=FS - 0.3)
    lx += 0.20 + wl + 0.03
xs2 = 4.05
ax.plot([xs2] * 2, [BOT, H - 0.03], color="#c8c8c8", lw=0.6)

# ---------------- (c) takeover ----------------
x0 = xs2 + 0.07
title(x0, "(c) Takeover by local approximation")
lw_, rw, gap = 1.28, 1.14, 0.17
xl, xr = x0, x0 + lw_ + gap
box(xl, rows[0], lw_, bh, "Teacher's decision\nat a handback $h$*", "T")
box(xl, rows[1], lw_, bh, "Student rehearses the\nrequest near $h$*", "S")
box(xl, rows[2], lw_, bh, "Fit $\\pi_S^g$ to the decision\non the manifold of $h$*", "L")
box(xl, rows[3], lw_, bh, "Teacher names the\nfacts that decide", "T")
arrow(xl + lw_ / 2, rows[0], xl + lw_ / 2, rows[1] + bh)
arrow(xl + lw_ / 2, rows[1], xl + lw_ / 2, rows[2] + bh)
box(xr, rows[0], rw, bh, "Event at a later\nhistory $h_t$", "E")
ky, kh = rows[2] + 0.13, rows[1] + bh - rows[2] - 0.13
box(xr, ky, rw, kh, "Same wish,\nsame stage,\nsame deciding facts?", "U")
arrow(xr + rw / 2, rows[0], xr + rw / 2, ky + kh)
half = (rw - 0.06) / 2
box(xr, rows[3], half, bh, "$\\pi_S^g$\nserves", "S")
box(xr + half + 0.06, rows[3], half, bh, "Teacher\nserves", "T")
arrow(xr + half / 2, ky, xr + half / 2, rows[3] + bh)
arrow(xr + half * 1.5 + 0.06, ky, xr + half * 1.5 + 0.06, rows[3] + bh)
ym = (ky + rows[3] + bh) / 2
ax.text(xr + half / 2 + 0.04, ym, "yes", ha="left", va="center", fontsize=FS - 0.3)
ax.text(xr + half * 1.5 + 0.10, ym, "no", ha="left", va="center", fontsize=FS - 0.3)
xm = xl + lw_ + gap / 2
path([(xl + lw_, rows[3] + bh / 2), (xm, rows[3] + bh / 2), (xm, ky + kh / 2), (xr, ky + kh / 2)])
print("right end of (c)", round(xr + rw, 2), "right end of (b)", round(x, 2), "legend", round(lx, 2))
out = sys.argv[1] if len(sys.argv) > 1 else "overview_agent.pdf"
fig.savefig(out)

"""Figure 1 (framework) for the ARR draft: (a) on-policy distillation, (b) event-triggered handback.
Vector PDF, Arial, text close to body size, low-saturation fills with darker same-hue edges (RAI A85, A93)."""
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

FS = 8.5
plt.rcParams.update({"font.family": "Arial", "font.size": FS, "pdf.fonttype": 42, "mathtext.fontset": "custom",
                     "mathtext.it": "Arial:italic", "mathtext.rm": "Arial"})
C = {"S": ("#d4e8e3", "#5f9488"), "T": ("#e3dcef", "#7d6aa3"), "U": ("#eeeeee", "#8c8c8c"),
     "E": ("#f7e0cc", "#c27a45"), "L": ("#f4efd6", "#a8995a")}
W, H = 6.3, 1.95
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")

def box(x, y, w, h, text, kind, fs=FS, ls="-", r=0.04):
    f, e = C[kind]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=f, ec=e, lw=0.8, ls=ls))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, linespacing=1.15)

def arrow(x0, y0, x1, y1, rad=0.0):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=7, lw=0.75, color="black",
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0))

# ---------------- (a) on-policy distillation ----------------
ax.text(0.02, H - 0.10, "(a) On-policy distillation", ha="left", va="center", fontsize=FS + 0.5)
bw, bh, bx = 1.50, 0.33, 0.04
rows = [1.30, 0.88, 0.46, 0.04]
box(bx, rows[0], bw, bh, "Teacher conversations\non training tasks", "U")
box(bx, rows[1], bw, bh, "Student $\\pi_S$ samples\nits own step $y$ at state $h$", "S")
box(bx, rows[2], bw, bh, "Teacher $\\pi_T$ scores\nevery token of $y$", "T")
box(bx, rows[3], bw, bh, "Per-token reverse KL,\nupdate LoRA", "L")
for a, b in zip(rows[:-1], rows[1:]):
    arrow(bx + bw / 2, a, bx + bw / 2, b + bh)
arrow(bx + bw, rows[3] + bh / 2, bx + bw, rows[1] + bh / 2, rad=0.62)

ax.plot([1.92, 1.92], [0.04, H - 0.04], color="#c8c8c8", lw=0.6)

# ---------------- (b) event-triggered handback ----------------
x0 = 2.02
ax.text(x0, H - 0.10, "(b) Event-triggered handback (serving)", ha="left", va="center", fontsize=FS + 0.5)
yU, yA, ch, cw, g = 1.16, 0.62, 0.27, 0.27, 0.055
ax.text(x0, yU + ch / 2, "User", ha="left", va="center", color="#444444")
ax.text(x0, yA + ch / 2, "Agent", ha="left", va="center", color="#444444")
x = x0 + 0.50
def seg(steps, q):
    global x
    box(x, yU, cw, ch, q, "U")
    arrow(x + cw / 2, yU, x + cw / 2, yA + ch)
    xs, pos = x, []
    for kind, label, ls in steps:
        box(xs, yA, cw, ch, label, kind, ls=ls)
        pos.append(xs)
        xs += cw + g
    x = xs + 0.09
    return pos
def sep():
    ax.plot([x - 0.065] * 2, [0.22, 1.50], color="#a8a8a8", lw=0.5, ls=(0, (2, 2)))
note = dict(ha="center", va="top", fontsize=FS - 0.5, linespacing=1.1)
p1 = seg([("S", "S", "-"), ("S", "S", "-")], "$q_1$"); sep()
p2 = seg([("S", "S", "-"), ("E", "S", "--"), ("T", "T", "-"), ("T", "T", "-")], "$q_2$"); sep()
ax.text(p2[1] + cw / 2, yA - 0.06, "write\nproposal", color="#8a4b1e", **note)
p3 = seg([("S", "S", "-"), ("T", "T", "-"), ("T", "T", "-")], "$q_3$"); sep()
ax.text(p3[0] + cw / 2, yA - 0.06, "tool\nerror", color="#8a4b1e", **note)
box(p3[0] + cw - 0.075, yA + ch - 0.075, 0.15, 0.15, "!", "E", fs=FS - 1, r=0.03)
p4 = seg([("S", "S", "-")], "$q_4$")
ax.text(p4[0] + cw / 2, yA - 0.06, "student\nagain", color="#2f6b60", **note)
# legend (one row, under the panel title)
lx, ly = x0 + 0.50, 1.57
for kind, label, ls in (("S", "student step", "-"), ("T", "teacher step", "-"), ("E", "discarded proposal", "--")):
    box(lx, ly, 0.17, 0.13, "", kind, r=0.02, ls=ls)
    t = ax.text(lx + 0.22, ly + 0.065, label, ha="left", va="center", fontsize=FS - 0.5)
    lx += 0.22 + 0.066 * len(label) + 0.12
print("x_end", round(x, 2), "legend_end", round(lx, 2))
fig.savefig("/dev/shm/soma_agent/paperwork/paper/figure/overview_agent.pdf", bbox_inches="tight", pad_inches=0.01)
fig.savefig("/dev/shm/soma_agent/paperwork/figsrc/overview_agent.png", dpi=220, bbox_inches="tight", pad_inches=0.01)

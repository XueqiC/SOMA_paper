"""Figures of the exploratory study and of the takeover results. Usage: python make_exploratory_figs.py   (reads exploratory.json, writes PDFs here)
 info_turns_a, info_turns_b: new information per turn and the three shares of a turn's information, by progress of the conversation
 usable_bits: usable information that samples of the teacher add, on and off the manifold
 takeover_a, takeover_b: conflict with the teacher at taken-over steps, teacher steps per conversation
Vector PDF, Arial, low-saturation fills with a darker edge of the same hue."""
import json, os
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "exploratory.json")))
FS = 8
plt.rcParams.update({"font.family": "Arial", "font.size": FS, "pdf.fonttype": 42, "mathtext.fontset": "stixsans", "axes.linewidth": 0.7})
# fill, edge
NEW, OWN, ANY = ("#a9c5d9", "#41708f"), ("#eabfa9", "#b0603c"), ("#e6e6e6", "#8c8c8c")
STU, ADA, TEA = ("#e6e6e6", "#8c8c8c"), ("#b5d6cd", "#4e8578"), ("#d5cbe6", "#7560a0")
INK = "#222222"


def clean(ax, grid=None):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=2.5, width=0.7, pad=2)
    if grid:
        ax.grid(axis=grid, ls="--", lw=0.4, color="#dddddd", zorder=0)
        ax.set_axisbelow(True)


def save(fig, name):
    fig.savefig(os.path.join(HERE, name + ".pdf"))
    plt.close(fig)


# ---------------------------------------------------------------- new information per turn
B = [("tau2-bench", r"$\tau^2$-bench", "#41708f", "o"), ("BFCL", "BFCL", "#b0603c", "s"), ("AppWorld", "AppWorld", "#7560a0", "D"),
     ("SWE-bench", "SWE-bench", "#a08432", "v"), ("SWE-agent", "SWE-agent", "#4a4e69", "P"), ("ALFWorld", "ALFWorld", "#4e8578", "X"),
     ("SciWorld", "ScienceWorld", "#b06a86", "<"), ("WebShop", "WebShop", "#8c8c8c", ">")]
x = D["x"]
fig, ax = plt.subplots(figsize=(3.9, 1.55), gridspec_kw=dict(left=.13, right=.67, top=.97, bottom=.225))
clean(ax, "y")
for g, lab, c, m in B:
    ax.plot(x, D["rel"][g], color=c, marker=m, ms=2.8, lw=0.9, alpha=0.75, label=lab)
mean = [sum(D["rel"][g][i] for g, *_ in B) / len(B) for i in range(len(x))]
ax.plot(x, mean, color="#111111", lw=2.2, label="Mean")
ax.set_xlim(0, 100); ax.set_ylim(0, 1.05); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_yticks([0, .5, 1])
ax.set_xlabel("Progress of the conversation (%)", labelpad=2); ax.set_ylabel("New information per turn\n(relative to the largest)", labelpad=3)
ax.legend(loc="center left", bbox_to_anchor=(1.02, .5), frameon=False, fontsize=FS - .5, handlelength=1.6, labelspacing=.14, handletextpad=.5, borderaxespad=0)
save(fig, "info_turns_a")

# ---------------------------------------------------------------- shares of a turn's information
fig, ax = plt.subplots(figsize=(2.8, 1.55), gridspec_kw=dict(left=.195, right=.955, top=.845, bottom=.225))
clean(ax)
lo, wd = [0.0] * len(x), (x[1] - x[0]) * .8
for key, (f, e), lab in (("share_new", NEW, "New"), ("share_spec", OWN, "Own earlier turns"), ("share_gen", ANY, "Any conversation")):
    v = [100 * s for s in D["shares"][key]]
    ax.bar(x, v, wd, bottom=lo, color=f, edgecolor=e, lw=.7, label=lab)
    for xi, l0, z in zip(x, lo, v):
        if z >= 9:
            ax.text(xi, l0 + z / 2, "%d" % round(z), ha="center", va="center", fontsize=FS - .5, color=INK)
    lo = [a + b for a, b in zip(lo, v)]
ax.set_xlim(0, 100); ax.set_ylim(0, 100.5); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_yticks([0, 50, 100])
ax.set_xlabel("Progress of the conversation (%)", labelpad=2); ax.set_ylabel("Share of the turn's\ninformation (%)", labelpad=2)
ax.legend(loc="lower center", bbox_to_anchor=(.46, .985), ncol=3, frameon=False, fontsize=FS - .5, handlelength=1.0, columnspacing=.8, handletextpad=.4, borderaxespad=0)
save(fig, "info_turns_b")


# ---------------------------------------------------------------- usable information
def bits(name, groups, size, left, xlim, bottom):
    fig, ax = plt.subplots(figsize=size, gridspec_kw=dict(left=left, right=.985, top=.995, bottom=bottom))
    y, ys, labs = 0.0, [], []
    for head, col, rows in groups:
        ax.text(-.02, y, head, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=FS - .5, fontweight="bold")
        y -= 1
        for t, k in rows:
            v, l, u, n = D["bits"][k]
            ax.plot([l, u], [y, y], color=col[1], lw=1.3, solid_capstyle="butt")
            ax.plot(v, y, "o", ms=4.6, mfc=col[0], mec=col[1], mew=1.0)
            ys.append(y); labs.append(t); y -= 1
        y -= .25
    ax.axvline(0, color="#111111", lw=.7)
    ax.set_yticks(ys); ax.set_yticklabels(labs, fontsize=FS - .5); ax.set_ylim(y + .8, .6)
    ax.set_xlim(*xlim); ax.set_xticks([-.5, 0, .5]); ax.set_xlabel("Usable information added (bits)", labelpad=2)
    clean(ax, "x"); ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0, pad=3)
    save(fig, name)


bits("usable_bits", [
    ("On the manifold", NEW, [("Same decision, weights", "Weights, same decision"), ("Same decision, prompt", "Prompt, same decision"),
                              ("Irrelevant change, weights", "neither changes")]),
    ("Off the manifold", OWN, [("Another decision, weights", "Weights, another decision"), ("Another decision, prompt", "Prompt, another decision"),
                               ("Deciding change, weights", "fact or wish changes")])],
     (3.25, 1.62), .44, (-.62, .72), .20)
    ("Off the manifold", OWN, [("Another decision, same request", "Another decision, same request"),
                               ("Later in the sampled conversation", "Later in the sampled conversation"),
                               ("A deciding fact changes", "A deciding fact changes"), ("The customer changes the wish", "The customer changes the wish"),
                               ("Samples of another request", "Samples of another request")])],
     (3.25, 2.2), .53, (-.66, .85), .145)

# ---------------------------------------------------------------- takeover in live conversations
fig, ax = plt.subplots(figsize=(1.72, 1.42), gridspec_kw=dict(left=.23, right=.99, top=.80, bottom=.135))
clean(ax, "y")
for j, ((f, e), lab) in enumerate(((STU, "Student"), (ADA, "Adapted"), (TEA, "Teacher"))):
    for i, k in enumerate(("N98", "RING")):
        v = 100 * D["takeover"][k][j]
        ax.bar(i + (j - 1) * .27, v, .25, color=f, edgecolor=e, lw=.7, label=lab if i == 0 else None)
        ax.text(i + (j - 1) * .27, v + .7, "%.1f" % v, ha="center", va="bottom", fontsize=FS - 1.5, color=INK)
ax.set_xticks([0, 1]); ax.set_xticklabels(["Near", "Wide"]); ax.set_xlim(-.47, 1.47); ax.set_ylim(0, 36); ax.set_yticks([0, 15, 30])
ax.set_ylabel("Conflict (%)", labelpad=2)
ax.legend(loc="lower center", bbox_to_anchor=(.40, .99), ncol=3, frameon=False, fontsize=FS - 1, handlelength=.8, columnspacing=.6, handletextpad=.3, borderaxespad=0)
save(fig, "takeover_a")

fig, ax = plt.subplots(figsize=(1.45, 1.42), gridspec_kw=dict(left=.235, right=.99, top=.80, bottom=.135))
clean(ax, "y")
for i, (k, (f, e)) in enumerate((("soma", TEA), ("take", ADA), ("take86", ADA))):
    v = D["teacher_steps"][k]
    ax.bar(i, v, .62, color=f, edgecolor=e, lw=.7)
    ax.text(i, v + .04, "%.2f" % v, ha="center", va="bottom", fontsize=FS - 1, color=INK)
ax.set_xticks([0, 1, 2]); ax.set_xticklabels(["Never", "Near", "Wide"]); ax.set_ylim(0, 2.15); ax.set_yticks([0, 1, 2]); ax.set_xlim(-.5, 2.5)
ax.set_ylabel("Teacher steps", labelpad=2)
save(fig, "takeover_b")

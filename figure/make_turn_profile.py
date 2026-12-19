"""Where the tokens of an agent conversation go (teacher, tau2-bench TRAIN tasks, 4 trials). Two panels:
(a) new tokens per turn by source over the first four turns of conversations with at least four turns (same conversations at every turn);
(b) share of agent steps against share of generated tokens by step type.
Usage: python make_turn_profile.py turn_profile_fig.json turn_profile.pdf   (data: agent/code/think_2026-12-18/turn_profile_data.py)"""
import json, sys
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
FS = 8
plt.rcParams.update({"font.family": "Arial", "font.size": FS, "pdf.fonttype": 42})
d = json.load(open(sys.argv[1]))
src = [("tool", "tool results", "#c9dbe6", "#5b87a3"), ("visible", "agent output", "#f6e6b4", "#b89a3c"), ("user", "user", "#e3b9c0", "#a5566a")]
kinds = [("read call", "Read call"), ("write call", "Write call"), ("confirm", "Confirmation"), ("other", "Other")]
fig = plt.figure(figsize=(3.05, 2.35)); gs = fig.add_gridspec(2, 2, hspace=0.95, wspace=0.22, height_ratios=[1, 1.05])
for j, dom in enumerate(("retail", "airline")):
    r = d[f"teacher|{dom}"]; ax = fig.add_subplot(gs[0, j]); b = [0.0] * 4
    for k, _, fc, ec in src:
        v = [x / 1000 for x in r["turns"][k]]; ax.bar(range(1, 5), v, bottom=b, width=0.66, color=fc, edgecolor=ec, linewidth=0.6); b = [p + q for p, q in zip(b, v)]
    ax.set_title(dom.capitalize(), fontsize=FS, pad=3); ax.set_xticks(range(1, 5)); ax.set_xlabel("Turn", fontsize=FS, labelpad=1); ax.set_ylim(0, 2.6); ax.set_yticks([0, 1, 2])
    if j == 0: ax.set_ylabel("New tokens (k)", fontsize=FS, labelpad=2); h1 = [plt.Rectangle((0, 0), 1, 1, fc=f, ec=e, lw=0.6) for _, _, f, e in src]
    else: ax.set_yticklabels([])
    ax2 = fig.add_subplot(gs[1, j])
    for i, (k, _) in enumerate(kinds):
        ax2.barh(i - 0.19, 100 * r["steps"][k], height=0.34, color="#e9ece9", edgecolor="#9aa39a", linewidth=0.6); ax2.barh(i + 0.19, 100 * r["gen"][k], height=0.34, color="#f2c9a8", edgecolor="#c27a45", linewidth=0.6)
    ax2.invert_yaxis(); ax2.set_yticks(range(4)); ax2.set_yticklabels([n for _, n in kinds] if j == 0 else []); ax2.set_xlim(0, 52); ax2.set_xticks([0, 25, 50]); ax2.set_xlabel("Share (%)", fontsize=FS, labelpad=1)
    for a in (ax, ax2):
        a.tick_params(length=2, pad=1.5)
        for sp in ("top", "right"): a.spines[sp].set_visible(False)
fig.legend(h1, [l for _, l, _, _ in src], loc="upper center", ncol=3, fontsize=FS - 1, frameon=False, bbox_to_anchor=(0.53, 1.04), handlelength=0.9, handletextpad=0.3, columnspacing=0.8)
h2 = [plt.Rectangle((0, 0), 1, 1, fc=f, ec=e, lw=0.6) for f, e in (("#e9ece9", "#9aa39a"), ("#f2c9a8", "#c27a45"))]
fig.legend(h2, ["share of steps", "share of generated tokens"], loc="center", ncol=2, fontsize=FS - 1, frameon=False, bbox_to_anchor=(0.53, 0.475), handlelength=0.9, handletextpad=0.3, columnspacing=0.8)
fig.savefig(sys.argv[2], bbox_inches="tight", pad_inches=0.01)

"""Figure 2: failure anatomy (share of conversations by outcome), teacher / student / base x retail / airline.
Input: anatomy JSON from agent/code/failure_anatomy.py (rsi). Vector PDF, Arial."""
import json, sys
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt

FS = 8
plt.rcParams.update({"font.family": "Arial", "font.size": FS, "pdf.fonttype": 42})
d = json.load(open(sys.argv[1])); stu = sys.argv[2] if len(sys.argv) > 2 else "soma_loni_v1s522"
rows = [("Teacher", "soma_loni_T31"), ("Student", stu), ("Base", "soma_loni_E2Bbase")]
cls = [("success", "success", "#e9ece9", "#9aa39a"), ("wrong_write", "wrong write", "#f2c9a8", "#c27a45"),
       ("missing_write", "missing write", "#f6e6b4", "#b89a3c"), ("error_loop", "error loop", "#e3b9c0", "#a5566a"),
       ("rest", "other", "#dedede", "#9a9a9a")]
fig, axes = plt.subplots(1, 2, figsize=(3.05, 1.42), sharey=True, gridspec_kw={"wspace": 0.22})
for ax, dom in zip(axes, ("retail", "airline")):
    for i, (name, run) in enumerate(rows):
        c = dict(d[f"{run}|{dom}"]); c["rest"] = c["other"] + c["infra"]
        left = 0.0
        for key, _, fc, ec in cls:
            v = 100.0 * c[key] / c["n"]
            ax.barh(i, v, left=left, height=0.62, color=fc, edgecolor=ec, linewidth=0.6)
            if key in ("success", "wrong_write", "missing_write") and v >= 9:
                ax.text(left + v / 2, i, f"{v:.0f}", ha="center", va="center", fontsize=FS - 1)
            left += v
    ax.set_xlim(0, 100); ax.set_xticks([0, 50, 100]); ax.set_title(dom.capitalize(), fontsize=FS, pad=3)
    ax.tick_params(length=2, pad=1.5)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    ax.set_xlabel("% of conversations", fontsize=FS, labelpad=1)
axes[0].invert_yaxis(); axes[0].set_yticks(range(len(rows))); axes[0].set_yticklabels([r[0] for r in rows])
handles = [plt.Rectangle((0, 0), 1, 1, fc=fc, ec=ec, lw=0.6) for _, _, fc, ec in cls]
fig.legend(handles, [l for _, l, _, _ in cls], loc="upper center", ncol=5, fontsize=FS - 1, frameon=False,
           bbox_to_anchor=(0.53, 1.13), handlelength=0.9, handletextpad=0.3, columnspacing=0.6)
fig.savefig(sys.argv[3], bbox_inches="tight", pad_inches=0.01)
fig.savefig(sys.argv[3].replace(".pdf", ".png"), dpi=250, bbox_inches="tight", pad_inches=0.01)

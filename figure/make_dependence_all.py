"""One line per agent benchmark (MultiWOZ, which has no tools, is in info_gain.json and reported in the appendix text): how much of an agent output's information only this conversation's earlier turns supply (mean over conversations, shaded area one std).
Usage: python make_dependence_all.py info_gain.json out.pdf [key]   key: spec (own minus swapped history, default) or own.   Data: agent/code/think_2026-12-18/info_gain_{prep,score,analyse}.py"""
import json, sys
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
FS = 8; key = sys.argv[3] if len(sys.argv) > 3 else "spec"
plt.rcParams.update({"font.family": "Arial", "font.size": FS, "pdf.fonttype": 42})
d = json.load(open(sys.argv[1])); P = [("tau2-bench", r"$\tau^2$-bench", "#2f6690", "o"), ("BFCL", "BFCL", "#c8553d", "s"), ("AppWorld", "AppWorld", "#8e6c9e", "D"), ("SWE-bench", "SWE-bench", "#b08a2e", "v"), ("SWE-agent", "SWE-agent", "#4a4e69", "P"), ("ALFWorld", "ALFWorld", "#2a9d8f", "X"), ("SciWorld", "SciWorld", "#bc6c8a", "<"), ("WebShop", "WebShop", "#8a8a8a", ">")]
fig, ax = plt.subplots(figsize=(3.05, 2.25)); x = [100 * (i + .5) / 6 for i in range(6)]
for k, t, c, mk in P:
    if k not in d: continue
    r = d[k]; J = [i for i in range(6) if r[key][i] is not None]; X = [x[i] for i in J]; m = [100 * r[key][i] for i in J]; s = [100 * r["std"][i] for i in J]
    ax.fill_between(X, [p - q for p, q in zip(m, s)], [p + q for p, q in zip(m, s)], color=c, alpha=.06, lw=0); ax.plot(X, m, color=c, lw=1.2, marker=mk, ms=3, label=t)
ax.axhline(0, color="#999999", lw=.6, zorder=0); ax.set_xlim(5, 95); ax.set_xticks([10, 30, 50, 70, 90]); ax.set_xlabel("Progress of the conversation (%)", labelpad=1); ax.set_ylabel("Information from\nearlier turns (%)", labelpad=1); ax.tick_params(length=2, pad=1.5)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
fig.legend(loc="upper center", bbox_to_anchor=(.47, 1.07), ncol=4, frameon=False, handlelength=1.2, columnspacing=.7, handletextpad=.4, labelspacing=.25)
fig.savefig(sys.argv[2], bbox_inches="tight", pad_inches=0.01)

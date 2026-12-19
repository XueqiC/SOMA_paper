"""Share of the concrete values in an agent's output that earlier turns introduced (mean and std over conversations), on the benchmarks of the paper.
Usage: python make_state_dependence.py state_dependence.json state_dependence.pdf   (data: agent/code/think_2026-12-18/state_dependence.py)"""
import json, sys
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
FS = 8
plt.rcParams.update({"font.family": "Arial", "font.size": FS, "pdf.fonttype": 42})
d = json.load(open(sys.argv[1]))
P = [("tau2-retail", "Retail", "#4f7d9c"), ("tau2-airline", "Airline", "#c27a45"), ("tau2-telecom", "Telecom", "#6f9160"), ("BFCL", "BFCL", "#a5566a")]
fig, ax = plt.subplots(2, 2, figsize=(3.05, 2.2), sharey=True, gridspec_kw={"wspace": 0.12, "hspace": 0.75})
for i, (a, (k, t, c)) in enumerate(zip(ax.flat, P)):
    r = d[k]; x = list(range(2, r["L"] + 1)); m = [100 * v for v in r["S"][1:]]; s = [100 * v for v in r["std"][1:]]
    a.fill_between(x, [max(0, p - q) for p, q in zip(m, s)], [min(100, p + q) for p, q in zip(m, s)], color=c, alpha=0.18, lw=0); a.plot(x, m, color=c, lw=1.3, marker="o", ms=2.4)
    a.set_title(t, fontsize=FS, pad=3); a.set_ylim(0, 100); a.set_yticks([0, 50, 100]); a.set_xticks(x if len(x) < 6 else x[::2]); a.tick_params(length=2, pad=1.5)
    if i >= 2: a.set_xlabel("User turn", fontsize=FS, labelpad=1)
    for sp in ("top", "right"): a.spines[sp].set_visible(False)
fig.text(-0.015, 0.5, "Values from earlier turns (%)", rotation=90, va="center", ha="center", fontsize=FS)
fig.savefig(sys.argv[2], bbox_inches="tight", pad_inches=0.01)

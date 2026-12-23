"""Serving results on the test tasks of both domains: pass^1 against teacher cost with the conversation-mixing line
(single column). Input: the JSON of agent/code/test_report.py.
Usage: python make_cost_success.py REPORT.json OUT.pdf 'route=Label;route=Label;...' [OFFSETS.json]
The final route (REPORT["final"]) is drawn as the method; the other listed routes are baselines. A baseline given as
'routeA|routeB|routeC=Label' is one rule at several settings: its points are joined by a line in order of cost (routes
that are not in the report yet are left out); 'routeA,routeB=Label' shares one marker and one legend entry without a line.
OFFSETS.json maps a
name (the final route, "student", "teacher") to [dx, dy, ha] in points for its label, and "mix" to [dx, dy, x0] for the
label of the mixing line. The vertical bar under the method is its excess over the mixing line. Baselines are in the legend."""
import json, sys
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt

FS = 8
plt.rcParams.update({"font.family": "Arial", "font.size": FS, "pdf.fonttype": 42, "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic", "mathtext.bf": "Arial:bold"})
rep = json.load(open(sys.argv[1])); L = rep["levels"]; FIN = rep["final"]
spec = [x.split("=", 1) for x in sys.argv[3].split(";") if x]; off = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else {}
p = lambda n, k=1: 100 * L[n]["pass"]["both"][f"pass{k}"]; c = lambda n: 100 * L[n]["cost"]["both"]
TEAL_F, TEAL_E, GRAY_F, GRAY_E, TAN_F, TAN_E, INK = "#cfe6e0", "#4e9588", "#e4e4e4", "#8c8c8c", "#eadcc4", "#b89a6c", "#333333"
MK = ["s", "^", "v", "D", "P", "X", "h"]
fig, a = plt.subplots(figsize=(3.03, 1.75))
mix = lambda x: p("student") + x / 100 * (p("teacher") - p("student"))
names = [n for g, _ in spec for n in g.replace(",", "|").split("|") if n in L]
a.set_xlim(-4, 104); a.set_ylim(min(p(n) for n in ["student"] + names) - 3.4, max(p(n) for n in ["teacher"] + names) + 2.6)
a.plot([0, 100], [p("student"), p("teacher")], ls=(0, (4, 2)), lw=0.9, color=GRAY_E, zorder=1)
dx, dy, x0 = off.get("mix", [0, -2.5, 50])
ang = a.transData.transform_angles([__import__("math").degrees(__import__("math").atan2(mix(100) - mix(0), 100))], [[x0, mix(x0)]])[0]
a.annotate("conversation mixing", (x0, mix(x0)), xytext=(dx, dy), textcoords="offset points", fontsize=FS - 1, color=GRAY_E, ha="left", va="top", rotation=ang, rotation_mode="anchor")
dx, dy, ha = off.get("student", [4, -11, "left"])
a.scatter([0], [p("student")], s=24, marker="o", fc=GRAY_F, ec=INK, lw=0.7, zorder=3, clip_on=False)
a.annotate("Student alone", (0, p("student")), xytext=(dx, dy), textcoords="offset points", fontsize=FS - 1, ha=ha)
dx, dy, ha = off.get("teacher", [-6, 4, "right"])
a.scatter([100], [p("teacher")], s=24, marker="o", fc=TAN_F, ec=TAN_E, lw=0.9, zorder=3, clip_on=False)
a.annotate("Teacher alone", (100, p("teacher")), xytext=(dx, dy), textcoords="offset points", fontsize=FS - 1, ha=ha)
i = 0; hs = []
for g, lab in spec:
    grp = sorted((x for x in g.replace(",", "|").split("|") if x in L), key=c); n = g
    if not grp: continue
    if n == FIN:  # the method, with its excess over the mixing line
        dx, dy, ha = off.get(n, [-5, 4, "right"])
        a.plot([c(n), c(n)], [mix(c(n)), p(n)], lw=0.8, color=TEAL_E, zorder=2)
        a.scatter([c(n)], [p(n)], s=42, marker="o", fc=TEAL_F, ec=TEAL_E, lw=1.1, zorder=4)
        a.annotate(lab, (c(n), p(n)), xytext=(dx, dy), textcoords="offset points", fontsize=FS - 1, ha=ha, color="#2f6a60", fontweight="bold")
    else:  # baselines: gray markers, named in the legend; several settings of one rule are joined by a line
        if len(grp) > 1 and "|" in g: a.plot([c(x) for x in grp], [p(x) for x in grp], lw=0.7, color=GRAY_E, zorder=2)
        hs.append(a.scatter([c(x) for x in grp], [p(x) for x in grp], s=24, marker=MK[i % len(MK)], fc=GRAY_F, ec="#6f6f6f", lw=0.8, zorder=3, label=lab)); i += 1
a.legend(handles=hs, fontsize=FS - 1, frameon=False, loc="lower right", handletextpad=0.2, labelspacing=0.25, borderaxespad=0.0, borderpad=0.1)
a.set_xticks([0, 25, 50, 75, 100]); a.set_xlabel("Teacher cost $C$ (%)", labelpad=1); a.set_ylabel("pass$^1$ (%)", labelpad=1)
a.tick_params(length=2, pad=1.5)
for sp in ("top", "right"): a.spines[sp].set_visible(False)
fig.savefig(sys.argv[2], bbox_inches="tight", pad_inches=0.01)

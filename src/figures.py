"""Render the README figures from results/model.json and data/derived/*.csv."""
import csv
import json
import os
import re
from collections import defaultdict

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
FIG = os.path.join(ROOT, "figures")

SURFACE = "#ffffff"
INK = "#191919"
INK2 = "#666666"
GRID = "#e6e6e6"
BLUE = "#257de0"
ORANGE = "#f47230"
AQUA = "#00b894"
GRAY = "#b9b9b9"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": GRID,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
})


def title(ax, t, sub):
    ax.text(0, 1.16, t, transform=ax.transAxes, fontsize=15, fontweight="bold", color=INK, va="bottom")
    ax.text(0, 1.10, sub, transform=ax.transAxes, fontsize=10.5, color=INK2, va="bottom")


def fig_estimates(m):
    c = m["capture"]
    v = c["dependence_variants"]
    rows = [
        ("Chao2, each run independent (central)", c["chao2"], BLUE),
        ("Chao2, 10-21 runs as one batch", v["v1021"], "#6aabf1"),
        ("Chao2, 10-29 Nsight batch as one", v["nsight"], "#6aabf1"),
        ("Chao2, both batches as one each", v["both"], "#6aabf1"),
        ("Uniform pool, simulated design", c["uniform"], "#6aabf1"),
        ("Uneven use, CV 1.0 (upper side)", c["gamma_cv1.0"], GRAY),
        ("Two pipelines, Chapman (upper side)", c["chapman"], GRAY),
    ]
    fig, ax = plt.subplots(figsize=(9.4, 5.0))
    y = np.arange(len(rows))[::-1]
    floor = m["floors"]["observed_uuids"]
    ax.axvspan(0, floor, color="#eef4fc", zorder=0)
    ax.axvline(floor, color=BLUE, lw=1.5, ls=(0, (4, 3)), zorder=1)
    ax.text(floor + 10, 0.5, f"{floor} distinct B300s seen\nby UUID (hard floor)",
            ha="left", va="center", fontsize=9.5, color=INK)
    for yi, (lab, e, col) in zip(y, rows):
        line = "#9a9a9a" if col == GRAY else col
        ax.plot([e["lo95"], e["hi95"]], [yi, yi], color=line, lw=2, solid_capstyle="round", zorder=2)
        ax.plot(e["point"], yi, "o", ms=9 if col == BLUE else 7.5, color="#7a7a7a" if col == GRAY else col,
                mec=SURFACE, mew=2, zorder=3)
        ax.text(e["hi95"] + 18, yi, f"{e['point']:.0f}  ({e['lo95']:.0f}–{e['hi95']:.0f})",
                va="center", fontsize=9.5, color=INK)
    ax.set_yticks(y, [r[0] for r in rows])
    ax.tick_params(axis="y", length=0)
    for t in ax.get_yticklabels():
        t.set_color(INK)
    ax.set_xlim(0, 1450)
    ax.set_xlabel("B300 GPUs in the benchmark platform's pool  (point estimate and 95% interval)")
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    title(ax, "How many B300s does the platform draw from?",
          f"Capture-recapture over {c['draws']} GPU assignments in {c['occasions']} public benchmark runs")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "pool_estimates.png"), dpi=170)
    plt.close(fig)


def fig_discovery(m):
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import model
    obs, _, _ = model.load()
    sets = list(model.occasions(obs).values())
    rng = np.random.default_rng(1)
    curves = []
    for _ in range(500):
        order = rng.permutation(len(sets))
        seen, xs, ys, d = set(), [0], [0], 0
        for i in order:
            d += len(sets[i])
            seen |= sets[i]
            xs.append(d)
            ys.append(len(seen))
        curves.append(np.interp(np.arange(d + 1), xs, ys))
    C = np.array(curves)
    x = np.arange(C.shape[1])
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.plot(x, x, color=GRAY, lw=1.2, ls=(0, (4, 3)))
    ax.text(56, 62, "every assignment a new GPU", ha="right", va="bottom", fontsize=9, color=INK2)
    ax.fill_between(x, np.percentile(C, 5, axis=0), np.percentile(C, 95, axis=0), color="#cce3fd", lw=0)
    ax.plot(x, C.mean(axis=0), color=BLUE, lw=2)
    ax.plot(x[-1], C[0, -1], "o", color=BLUE, ms=8, mec=SURFACE, mew=2)
    ax.annotate(f"{int(C[0, -1])} distinct after {x[-1]} assignments", (x[-1], C[0, -1]),
                xytext=(-330, 14), textcoords="offset points", ha="right",
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8), fontsize=9.5, color=INK)
    ax.set_xlabel("GPU assignments read (benchmarks in random order; band = 5–95% of 500 orderings)")
    ax.set_ylabel("Distinct GPU UUIDs")
    ax.grid(color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.set_xlim(0, x[-1] + 3)
    ax.set_ylim(0, x[-1] + 3)
    title(ax, "The census is nowhere near saturating",
          f"A small pool would bend this curve flat; {int(C[0, -1])} of {x[-1]} assignments landed on a GPU not seen before")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "discovery_curve.png"), dpi=170)
    plt.close(fig)


def fig_floor(m):
    fl = m["floors"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.9), gridspec_kw={"width_ratios": [1.25, 1]})
    ax = axes[0]
    buses = fl["pci_bus_counts"]
    keys = list(buses)
    ax.bar(range(len(keys)), [buses[k] for k in keys], width=0.62, color=BLUE)
    for i, k in enumerate(keys):
        ax.text(i, buses[k] + 0.15, str(buses[k]), ha="center", va="bottom", fontsize=9.5, color=INK)
    ax.set_xticks(range(len(keys)), [f"0x{k}" for k in keys])
    ax.set_ylabel("GPUs seen at this PCI bus")
    ax.set_ylim(0, max(buses.values()) + 1.6)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0)
    title(ax, "Exactly eight PCI slots", f"{fl['with_bus']} GPUs with a bus id; {max(buses.values())} share 0x68, so ≥ {max(buses.values())} servers")

    ax = axes[1]
    s = fl["observed_by_site"]
    labs = [("Ulanqab (wlcb, na130)", s.get("wlcb", 0), BLUE), ("'sh' cluster", s.get("sh", 0), AQUA),
            ("Site not named", s.get("unattributed", 0), GRAY)]
    for i, (lab, v, col) in enumerate(labs):
        ax.barh(2 - i, v, height=0.56, color=col)
        ax.text(v + 1, 2 - i, str(v), va="center", fontsize=10, color=INK)
    ax.set_yticks([2, 1, 0], [l[0] for l in labs])
    ax.tick_params(axis="y", length=0)
    for t in ax.get_yticklabels():
        t.set_color(INK)
    ax.set_xlim(0, 50)
    ax.set_xlabel("Distinct GPUs")
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    title(ax, f"Where the {sum(s.values())} sit", "From the pod host name of each UUID")
    fig.tight_layout(w_pad=3)
    fig.savefig(os.path.join(FIG, "floor_breakdown.png"), dpi=170)
    plt.close(fig)


def main():
    os.makedirs(FIG, exist_ok=True)
    m = json.load(open(os.path.join(RES, "model.json")))
    fig_estimates(m)
    fig_discovery(m)
    fig_floor(m)
    print("figures:", sorted(os.listdir(FIG)))


if __name__ == "__main__":
    main()

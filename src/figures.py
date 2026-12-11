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
    u = c["uniform_exact"]
    het = {h["cv"]: h["N"] for h in c["heterogeneity"]}
    rows = [
        ("Uniform pool (reference)", u["mle"], u["lo95"], u["hi95"], BLUE),
        ("Chao2, runs as occasions", c["chao2"]["point"], c["chao2"]["lo95"], c["chao2"]["hi95"], BLUE),
        ("Chao2, batches as single draws", c["dependence_variants"]["both"]["point"],
         c["dependence_variants"]["both"]["lo95"], c["dependence_variants"]["both"]["hi95"], "#6aabf1"),
        ("Two partly shared pools (fits best)", c["three_pools"]["N_union"], c["three_pools"]["bootstrap"]["lo95"],
         c["three_pools"]["bootstrap"]["hi95"], "#1b64be"),
        ("Uneven use across boards, CV 1", het[1.0], None, None, GRAY),
        ("Uneven use across boards, CV 2", het[2.0], None, None, GRAY),
    ]
    fig, ax = plt.subplots(figsize=(9.4, 4.8))
    y = np.arange(len(rows))[::-1]
    floor = m["floors"]["observed_uuids"]
    ax.axvspan(0, floor, color="#eef4fc", zorder=0)
    ax.axvline(floor, color=BLUE, lw=1.5, ls=(0, (4, 3)), zorder=1)
    ax.text(floor + 10, 0.5, f"{floor} boards seen\nby UUID (floor)", ha="left", va="center", fontsize=9.5, color=INK)
    for yi, (lab, pt, lo, hi, col) in zip(y, rows):
        if lo is not None and hi is None:  # interval open to the right
            ax.plot([lo, 1440], [yi, yi], color=col, lw=2, solid_capstyle="round", zorder=2)
            ax.annotate("", xy=(1448, yi), xytext=(1400, yi), arrowprops=dict(arrowstyle="->", color=col, lw=2))
            ax.plot(pt, yi, "o", ms=9, color=col, mec=SURFACE, mew=2, zorder=3)
            ax.text(pt, yi + 0.3, f"{pt:.0f}  ({lo:.0f} to no upper limit)", ha="center", va="bottom", fontsize=9.5, color=INK)
        elif lo is not None:
            ax.plot([lo, hi], [yi, yi], color=col, lw=2, solid_capstyle="round", zorder=2)
            ax.plot(pt, yi, "o", ms=9, color=col, mec=SURFACE, mew=2, zorder=3)
            ax.text(hi + 18, yi, f"{pt:.0f}  ({lo:.0f}–{hi:.0f})", va="center", fontsize=9.5, color=INK)
        else:
            ax.plot(pt, yi, "o", ms=8, mfc=SURFACE, mec="#7a7a7a", mew=2, zorder=3)
            if pt > 1000:
                ax.text(pt - 22, yi, f"scenario  {pt:,.0f}", ha="right", va="center", fontsize=9.5, color=INK2)
            else:
                ax.text(pt + 22, yi, f"{pt:,.0f}  scenario", va="center", fontsize=9.5, color=INK2)
    ax.annotate("", xy=(1440, y[-1] - 0.45), xytext=(1200, y[-1] - 0.45),
                arrowprops=dict(arrowstyle="->", color=INK2, lw=1))
    ax.text(1195, y[-1] - 0.45, "the data set no upper limit", ha="right", va="center", fontsize=9, color=INK2)
    ax.set_yticks(y, [r[0] for r in rows])
    ax.tick_params(axis="y", length=0)
    for t in ax.get_yticklabels():
        t.set_color(INK)
    ax.set_xlim(0, 1450)
    ax.set_ylim(y[-1] - 0.8, y[0] + 0.5)
    ax.set_xlabel("B300s in the pool the runs draw from  (bars: 95% interval under that model)")
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    title(ax, "How big is the pool behind the 90?",
          f"Capture-recapture over {c['draws']} run–board pairs in {c['occasions']} benchmark runs")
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
    ax.text(56, 62, "every pair a new board", ha="right", va="bottom", fontsize=9, color=INK2)
    ax.fill_between(x, np.percentile(C, 5, axis=0), np.percentile(C, 95, axis=0), color="#cce3fd", lw=0)
    ax.plot(x, C.mean(axis=0), color=BLUE, lw=2)
    ax.plot(x[-1], C[0, -1], "o", color=BLUE, ms=8, mec=SURFACE, mew=2)
    ax.annotate(f"{int(C[0, -1])} distinct after {x[-1]} run–board pairs", (x[-1], C[0, -1]),
                xytext=(-330, 14), textcoords="offset points", ha="right",
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8), fontsize=9.5, color=INK)
    ax.set_xlabel("Run–board pairs read (runs in random order; band = 5–95% of 500 orderings)")
    ax.set_ylabel("Distinct GPU UUIDs")
    ax.grid(color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.set_xlim(0, x[-1] + 3)
    ax.set_ylim(0, x[-1] + 3)
    title(ax, "The census is nowhere near saturating",
          f"A small pool would bend this curve flat; {int(C[0, -1])} of {x[-1]} run–board pairs were a board not seen before")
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

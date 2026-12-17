"""Figure for docs/13_professor_change_register.md.

Reads docs/13_professor_change_register.csv and draws the number of recorded
requests and decisions per month, stacked by area: one panel for items that came
from Prof. Vaidya (alone or together with Anusha), one panel for Anusha's decisions.

Run from the repo root:  python tools/make_change_register_figure.py
Output: figures/change_register/changes_by_month_and_area.png
"""
import csv
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "docs" / "13_professor_change_register.csv"
OUT = ROOT / "figures" / "change_register" / "changes_by_month_and_area.png"

MONTHS = [("2026-10/11", "Oct–early Nov 2026\n(day not recorded)"),
          ("2026-11", "Nov 2026"),
          ("2026-12", "Dec 2026\n(1–16 Dec)")]
# Fixed area order and fixed colours (categorical slots 1-8; the 9th area is gray).
AREAS = [
    ("Temperature model", "#257de0"),
    ("Neural network / method name", "#f47230"),
    ("Mosquito model", "#00b894"),
    ("Dengue model", "#f2a600"),
    ("Validation / statistics", "#ee7fac"),
    ("Slides / presentations / proposal", "#008a17"),
    ("Workflow / process", "#6a4ce2"),
    ("Project scope / paper plan", "#ec4647"),
    ("Data", "#9c9c9c"),
]
PANELS = [("From Prof. Vaidya (incl. joint with Anusha)", {"Professor", "Professor + Anusha"}),
          ("Decisions by Anusha", {"Anusha"})]


def main():
    with open(CSV_PATH, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    known = {a for a, _ in AREAS}
    assert all(r["area"] in known for r in rows), "unknown area in CSV"
    assert all(r["month"] in dict(MONTHS) for r in rows), "unknown month in CSV"

    fig, axes = plt.subplots(1, 2, figsize=(12, 5.6), sharey=True)
    x = list(range(len(MONTHS)))
    for ax, (title, groups) in zip(axes, PANELS):
        sub = [r for r in rows if r["group"] in groups]
        counts = Counter((r["month"], r["area"]) for r in sub)
        bottom = [0] * len(MONTHS)
        for area, colour in AREAS:
            h = [counts[(m, area)] for m, _ in MONTHS]
            if sum(h) == 0:
                continue
            ax.bar(x, h, bottom=bottom, width=0.6, color=colour, edgecolor="white",
                   linewidth=0.6, label=area)
            bottom = [b + v for b, v in zip(bottom, h)]
        for xi, total in zip(x, bottom):
            ax.text(xi, total + 1, str(total), ha="center", va="bottom", fontsize=11, color="#222222")
        ax.set_title(f"{title} (n = {len(sub)})", fontsize=12)
        ax.set_xticks(x)
        ax.set_xticklabels([lab for _, lab in MONTHS], fontsize=10)
        ax.set_xlabel("Month", fontsize=11)
        ax.spines[["top", "right"]].set_visible(False)
        ax.yaxis.grid(True, color="#e5e5e5", linewidth=0.8)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Number of recorded requests / decisions", fontsize=11)
    axes[0].set_ylim(0, max(1, max(p.get_height() + p.get_y() for p in axes[1].patches + axes[0].patches)) * 1.12)

    handles, labels = [], []
    for ax in axes:
        for h, l in zip(*ax.get_legend_handles_labels()):
            if l not in labels:
                handles.append(h)
                labels.append(l)
    order = [a for a, _ in AREAS if a in labels]
    handles = [handles[labels.index(a)] for a in order]
    fig.legend(handles, order, loc="lower center", ncol=3, frameon=False, fontsize=10,
               bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(rect=(0, 0.13, 1, 1))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=150, bbox_inches="tight")
    print(f"saved {OUT.relative_to(ROOT)} from {len(rows)} rows")


if __name__ == "__main__":
    main()

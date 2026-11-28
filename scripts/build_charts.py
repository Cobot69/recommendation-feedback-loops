"""Render the quantitative figures as clean, white, research-style charts.

Self-contained (all data lives here). Output: ../assets/charts/*.png at print DPI.

    python scripts/build_charts.py
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
CH = ROOT / "assets" / "charts"
CH.mkdir(parents=True, exist_ok=True)

# --- editorial white theme (categorical palette validated with the dataviz
#     validator: all checks pass in light mode) --------------------------------
INK, MUTE, GRID = "#1f2a37", "#6b7280", "#e9ecef"
NAVY, TEAL, CLAY, GREY = "#2b4a7a", "#109184", "#c6762e", "#6b7280"
BLUE, PLUM, RED, GREEN = "#3b6fb0", "#6d4c7d", "#b4452e", "#109184"
S1, S2, S3 = "#4f63a6", "#c6762e", "#109184"   # no-loop / broken / fixed (validated trio)

plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
    "font.family": "DejaVu Sans", "font.size": 11.5,
    "text.color": INK, "axes.labelcolor": "#374151",
    "xtick.color": MUTE, "ytick.color": MUTE,
    "axes.edgecolor": "#cfd4da", "axes.linewidth": 1.0,
    "grid.color": GRID, "grid.linewidth": 1.0,
    "figure.dpi": 220, "svg.fonttype": "none",
})


def frame(ax, fig_no, title, caption=""):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
    ax.text(0, 1.17, f"FIGURE {fig_no}", transform=ax.transAxes, fontsize=9,
            color=TEAL, fontweight="bold", va="top")
    ax.text(0, 1.11, title, transform=ax.transAxes, fontsize=14.5, color=INK,
            fontweight="bold", va="top")
    if caption:
        ax.text(0, 1.045, caption, transform=ax.transAxes, fontsize=10, color=MUTE, va="top")


def save(fig, name):
    fig.savefig(CH / name, bbox_inches="tight", pad_inches=0.28)
    plt.close(fig)
    print("  ", (CH / name).relative_to(ROOT))


STAGE_LBL = ["No loop", "Broken loop", "Fixed loop"]
STAGE_COL = [S1, S2, S3]


def scorecard():
    groups = ["CTR (%)", "Conversion (%)", "Margin / shopper (₹)"]
    vals = np.array([[11, 5.5, 14], [24, 16, 22], [29, 22, 38]], float)
    x = np.arange(len(groups)); w = 0.26
    fig, ax = plt.subplots(figsize=(8.8, 4.9))
    ax.yaxis.grid(True); ax.set_axisbelow(True)
    for i, (lbl, c) in enumerate(zip(STAGE_LBL, STAGE_COL)):
        b = ax.bar(x + (i - 1) * w, vals[i], w, label=lbl, color=c, edgecolor="white", linewidth=0.8)
        ax.bar_label(b, fmt="%g", color=INK, fontsize=9, padding=2)
    ax.set_xticks(x); ax.set_xticklabels(groups, color=INK)
    ax.legend(frameon=False, loc="upper left", fontsize=10)
    frame(ax, 1, "Each fix compounds across the three stages",
          "Click-through, conversion and retained margin all rise as the loop closes.")
    save(fig, "00_stage_scorecard.png")


def engagement():
    s = np.arange(1, 7)
    data = {"No loop": [12, 11, 11, 10, 10, 9], "Broken loop": [18, 22, 24, 24, 23, 22],
            "Fixed loop": [19, 23, 26, 28, 30, 31]}
    fig, ax = plt.subplots(figsize=(8.8, 4.9))
    ax.yaxis.grid(True); ax.set_axisbelow(True)
    for (k, v), c in zip(data.items(), STAGE_COL):
        ax.plot(s, v, color=c, lw=2.6, marker="o", ms=6, mec="white", mew=1.1, label=k, zorder=3)
        ax.text(s[-1] + 0.1, v[-1], k, color=c, fontsize=10, va="center", fontweight="bold")
    ax.set_xlim(0.85, 7.3); ax.set_ylim(0, 34)
    ax.set_xlabel("session in a shopper's journey"); ax.set_ylabel("click-through rate (%)")
    frame(ax, 2, "Engagement climbs only after the loop is fixed",
          "The broken loop rises, then sags on its own selection bias.")
    save(fig, "01_engagement_over_sessions.png")


def retention():
    s = np.arange(1, 7)
    data = {"No loop": [300, 165, 110, 78, 58, 44], "Broken loop": [300, 190, 140, 108, 86, 70],
            "Fixed loop": [300, 225, 180, 150, 128, 110]}
    fig, ax = plt.subplots(figsize=(8.8, 4.9))
    ax.yaxis.grid(True); ax.set_axisbelow(True)
    for (k, v), c in zip(data.items(), STAGE_COL):
        ax.plot(s, v, color=c, lw=2.6, marker="o", ms=6, mec="white", mew=1.1, label=k, zorder=3)
        ax.annotate(str(v[-1]), (s[-1], v[-1]), xytext=(7, 0), textcoords="offset points",
                    color=c, fontweight="bold", va="center", fontsize=10)
    ax.set_ylim(0, 320); ax.set_xlim(0.85, 6.6)
    ax.set_xlabel("session"); ax.set_ylabel("shoppers still active (of 300)")
    ax.legend(frameon=False, loc="upper right", fontsize=10)
    frame(ax, 3, "Retention: who is still opening the app by session 6",
          "The fixed loop keeps 110 of 300 returning; the baseline holds 44.")
    save(fig, "02_retention_curve.png")


def discount_profile():
    profs = ["Bargain hunter", "Cart abandoner", "Explorer", "Convenience",
             "High-intent", "Brand loyalist", "Promo-fatigued"]
    s2 = [8, 8, 7, 6, 7, 7, 7]; s3 = [13, 11, 6, 3, 3, 2, 2]
    y = np.arange(len(profs))[::-1]; h = 0.36
    fig, ax = plt.subplots(figsize=(9.0, 5.2))
    ax.xaxis.grid(True); ax.set_axisbelow(True)
    ax.barh(y + h / 2, s2, h, color=CLAY, label="Broken loop", edgecolor="white", linewidth=0.8)
    ax.barh(y - h / 2, s3, h, color=TEAL, label="Fixed loop", edgecolor="white", linewidth=0.8)
    for yi, a, b in zip(y, s2, s3):
        ax.text(a + 0.15, yi + h / 2, f"{a}%", va="center", color=MUTE, fontsize=8.8)
        ax.text(b + 0.15, yi - h / 2, f"{b}%", va="center", color=INK, fontsize=8.8, fontweight="bold")
    ax.set_yticks(y); ax.set_yticklabels(profs, color=INK)
    ax.set_xlabel("average discount offered (%)"); ax.set_xlim(0, 15)
    ax.legend(frameon=False, loc="lower right", fontsize=10)
    frame(ax, 6, "The budget moves to the shoppers a discount actually changes",
          "Bargain hunters get more; price-insensitive and promo-fatigued shoppers are left alone.")
    save(fig, "03_discount_by_profile.png")


def paradox():
    logs = ["Random\nexploration", "Broken-loop\npolicy", "Fixed-loop\npolicy"]
    auc = [0.57, 0.4949, 0.52]; cols = [BLUE, RED, TEAL]
    fig, ax = plt.subplots(figsize=(7.8, 4.9))
    ax.yaxis.grid(True); ax.set_axisbelow(True)
    b = ax.bar(logs, auc, 0.52, color=cols, edgecolor="white", linewidth=0.8)
    ax.axhline(0.5, color=MUTE, ls=(0, (5, 4)), lw=1.1)
    ax.text(2.46, 0.503, "coin flip", color=MUTE, fontsize=9, ha="right")
    for rect, v in zip(b, auc):
        ax.text(rect.get_x() + rect.get_width() / 2, v + 0.004, f"{v:.3f}", ha="center",
                color=INK, fontweight="bold", fontsize=10.5)
    ax.set_ylim(0.45, 0.60); ax.set_ylabel("AUC of the discount-only feature")
    frame(ax, 4, "The discount paradox",
          "The same feature looks worthless (≈0.50) once a policy chose where discounts went.")
    save(fig, "04_discount_paradox.png")


def ablation():
    rows = [("Aisle affinity", 300), ("Product facts", 299), ("Engagement rates", 272),
            ("Price-gap (cross)", 271), ("Product memory", 258), ("Shopping hour", 148)][::-1]
    names = [r[0] for r in rows]; vals = [r[1] for r in rows]
    cols = [PLUM if n == "Shopping hour" else NAVY for n in names]
    fig, ax = plt.subplots(figsize=(9.0, 4.9))
    ax.xaxis.grid(True); ax.set_axisbelow(True)
    ax.barh(names, vals, 0.62, color=cols, edgecolor="white", linewidth=0.8)
    for i, v in enumerate(vals):
        ax.text(v + 3, i, str(v), va="center", color=INK, fontsize=9.3, fontweight="bold")
    ax.set_xlim(0, 325); ax.set_xlabel("shoppers (of 300) whose top-6 rail changed")
    ax.set_yticklabels(names, color=INK)
    frame(ax, 5, "Remove one signal, reshuffle the rail",
          "Drop 'usual shopping hour' alone and 148 of 300 shoppers get a different top-6.")
    save(fig, "05_ablation_top6.png")


def lr_gbm():
    targets = ["P(click)", "P(purchase)"]; lo = [0.830, 0.911]; gb = [0.832, 0.912]
    x = np.arange(2); w = 0.32
    fig, ax = plt.subplots(figsize=(7.8, 4.7))
    ax.yaxis.grid(True); ax.set_axisbelow(True)
    b1 = ax.bar(x - w / 2, lo, w, label="Logistic regression", color=NAVY, edgecolor="white", linewidth=0.8)
    b2 = ax.bar(x + w / 2, gb, w, label="Gradient boosting", color=TEAL, edgecolor="white", linewidth=0.8)
    ax.bar_label(b1, fmt="%.3f", color=INK, fontsize=9, padding=2)
    ax.bar_label(b2, fmt="%.3f", color=INK, fontsize=9, padding=2)
    ax.set_xticks(x); ax.set_xticklabels(targets, color=INK); ax.set_ylim(0.5, 1.0)
    ax.set_ylabel("ROC-AUC (time-ordered holdout)")
    ax.legend(frameon=False, loc="lower right", fontsize=9.5)
    frame(ax, 7, "A linear model keeps up with the trees",
          "They tie because the world underneath is logit-shaped — a clue, not a coincidence.")
    save(fig, "06_lr_vs_gbm.png")


def customer():
    fig, axes = plt.subplots(1, 2, figsize=(10.6, 4.5))
    ax = axes[0]; ax.yaxis.grid(True); ax.set_axisbelow(True)
    b = ax.bar(["Churn (14d)", "Intent (7d)"], [0.61, 0.60], 0.5, color=[RED, BLUE],
               edgecolor="white", linewidth=0.8)
    ax.axhline(0.5, color=MUTE, ls=(0, (5, 4)), lw=1.1)
    ax.bar_label(b, fmt="%.2f", color=INK, fontsize=10, padding=2)
    ax.set_ylim(0.4, 0.8); ax.set_ylabel("ROC-AUC")
    frame(ax, 8, "Honest, not heroic", "0.95 here would mean the split had leaked.")
    ax = axes[1]; ax.yaxis.grid(True); ax.set_axisbelow(True)
    b = ax.bar(["Model", "Naive baseline"], [670, 2101], 0.5, color=[TEAL, GREY],
               edgecolor="white", linewidth=0.8)
    ax.bar_label(b, fmt="₹%d", color=INK, fontsize=10, padding=2)
    ax.set_ylabel("spend-forecast error, MAE (lower better)")
    frame(ax, "8b", "Beats the baseline, still humble",
          "3× lower error, yet negative R² — right about most, wrong about the whales.")
    save(fig, "07_customer_models.png")


def shap_global():
    rows = [("Aisle affinity (what they like)", 0.42), ("Product memory (this shopper × this SKU)", 0.38),
            ("Product facts (price, rating, delivery)", 0.33), ("Crowd behaviour (popularity)", 0.26),
            ("Price & discount behaviour", 0.19), ("Engagement rates", 0.14),
            ("History depth (who they are)", 0.11), ("Usual shopping hour", 0.09),
            ("The offer that was shown", 0.01)][::-1]
    names = [r[0] for r in rows]; vals = [r[1] for r in rows]
    fig, ax = plt.subplots(figsize=(9.6, 5.3))
    ax.xaxis.grid(True); ax.set_axisbelow(True)
    ax.barh(names, vals, 0.66, color=TEAL, edgecolor="white", linewidth=0.8)
    for i, v in enumerate(vals):
        ax.text(v + 0.006, i, f"{v:.2f}", va="center", color=INK, fontsize=9.3, fontweight="bold")
    ax.set_xlim(0, 0.47); ax.set_xlabel("mean |contribution| to the click prediction  (SHAP-style)")
    ax.set_yticklabels(names, color=INK)
    frame(ax, 9, "Which signals the ranker leans on, overall",
          "Averaged over every shopper: what you like and what you've opened before dominate; the offer barely moves it.")
    save(fig, "08_shap_global.png")


def shap_local():
    # one explanation: a bargain hunter, a discounted snack tile, 8pm
    steps = [("base rate", 0.11, None), ("aisle affinity: snacks", +0.09, "up"),
             ("evening peak hour", +0.05, "up"), ("20% off × deal-led", +0.06, "up"),
             ("seen this tile twice", +0.04, "up"), ("price above their usual", -0.03, "down"),
             ("rating a touch low", -0.01, "down")]
    labels = [s[0] for s in steps] + ["final P(click)"]
    fig, ax = plt.subplots(figsize=(9.8, 5.3))
    ax.yaxis.grid(True); ax.set_axisbelow(True)
    cum = 0.0; xs = range(len(steps) + 1)
    # base bar
    ax.bar(0, steps[0][1], 0.62, color=GREY, edgecolor="white")
    cum = steps[0][1]
    ax.text(0, cum + 0.006, f"{cum:.2f}", ha="center", color=INK, fontsize=9)
    for i, (lab, d, direc) in enumerate(steps[1:], start=1):
        c = TEAL if direc == "up" else RED
        bottom = cum if d >= 0 else cum + d
        ax.bar(i, abs(d), 0.62, bottom=bottom, color=c, edgecolor="white")
        ax.text(i, bottom + abs(d) + 0.006, f"{'+' if d>=0 else '−'}{abs(d):.2f}",
                ha="center", color=c, fontsize=9, fontweight="bold")
        # connector
        ax.plot([i - 0.69, i - 0.31], [cum, cum], color="#c7ccd4", lw=1.1, zorder=0)
        cum += d
    ax.bar(len(steps), cum, 0.62, color=NAVY, edgecolor="white")
    ax.text(len(steps), cum + 0.006, f"{cum:.2f}", ha="center", color=INK, fontsize=9.5, fontweight="bold")
    ax.set_xticks(list(xs)); ax.set_xticklabels(labels, rotation=28, ha="right", color=INK, fontsize=9)
    ax.set_ylim(0, 0.4); ax.set_ylabel("predicted P(click)")
    # legend proxies
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=TEAL, label="pushes toward a click"),
                       Patch(color=RED, label="pushes away")],
              frameon=False, loc="upper left", fontsize=9.5)
    frame(ax, 10, "Why this shopper, this tile: one prediction, opened up",
          "A bargain hunter shown a discounted snack at 8pm — each signal's push adds up to the final estimate.")
    save(fig, "09_shap_local.png")


def main():
    for f in (scorecard, engagement, retention, discount_profile, paradox,
              ablation, lr_gbm, customer, shap_global, shap_local):
        f()
    print("charts done")


if __name__ == "__main__":
    main()

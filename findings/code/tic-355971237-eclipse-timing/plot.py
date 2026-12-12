"""Plot the two timing series at their native seasonal or sector resolution."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

ink, muted, teal, orange, grid = "#132d41", "#455f71", "#047972", "#c75422", "#dce4e7"


def detrend(t, x, err):
    a = np.c_[np.ones(len(t)), t - np.mean(t)]
    return x - a @ np.linalg.lstsq(a / err[:, None], x / err, rcond=None)[0]


def draw(d, s, checks, path):
    fig = plt.figure(figsize=(13, 7), facecolor="white")
    fig.text(
        0.065,
        0.919,
        "TIC 355971237     /     CANDIDATE ECLIPSE TIMING LINK",
        color=teal,
        fontsize=11,
        weight="bold",
    )
    fig.text(
        0.065,
        0.837,
        "Eclipse times favor Gaia’s 857.52-day orbit",
        fontsize=25,
        weight="bold",
        color=ink,
    )
    fig.text(
        0.065,
        0.78,
        "Each point shows how early or late the eclipses arrived relative to a constant period. The orbit predicts the shifts in orange.",
        fontsize=12,
        color=muted,
    )
    left = fig.add_axes([0.082, 0.265, 0.485, 0.368])
    right = fig.add_axes([0.653, 0.265, 0.312, 0.368])

    def panel(ax, title, sub, x, labels, obs, pred, ylim, ticks, err=None):
        ax.text(
            0,
            1.205,
            title,
            transform=ax.transAxes,
            color=ink,
            fontsize=15,
            weight="bold",
        )
        ax.text(0, 1.085, sub, transform=ax.transAxes, color=muted, fontsize=11)
        ax.set_ylim(ylim)
        ax.set_yticks(ticks)
        ax.set_xlim(x[0] - 0.55, x[-1] + 0.55)
        ax.set_xticks(x, labels)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color=grid, lw=0.9)
        ax.axhline(0, color=muted, linestyle=(0, (4, 4)), lw=1.05)
        ax.set_ylabel("Minutes", color=muted, fontsize=11)
        ax.spines[:].set_visible(False)
        ax.tick_params(axis="both", labelsize=10.5, colors=muted, length=0, pad=7)
        ax.errorbar(
            x,
            obs,
            yerr=err,
            fmt="o",
            ms=7.3,
            mec="white",
            mew=1.2,
            capsize=3,
            elinewidth=1.6,
            color=teal,
            zorder=3,
        )
        ax.scatter(x, pred, marker="_", s=300, linewidths=3.2, color=orange, zorder=4)

    t, y, e, p = (
        d[["bjd_effective", "shift_min", "sigma68_min", "true_signed_prediction_min"]]
        .to_numpy()
        .T
    )
    ob = detrend(t, y, e)
    pred = detrend(t, p, e)
    np.testing.assert_allclose(
        np.sum(((ob - pred) / e) ** 2), checks["asas_sn_chi2"]["all"]["pair"]
    )
    panel(
        left,
        "ASAS-SN   /   11 years",
        f"Timing fit improved from χ² = {checks['asas_sn_chi2']['all']['linear']:.2f} to {checks['asas_sn_chi2']['all']['pair']:.2f}  ·  {len(d) - 2} degrees of freedom",
        np.arange(11),
        d.year,
        ob,
        pred,
        (-21.5, 14),
        [-20, -15, -10, -5, 0, 5, 10],
        e,
    )
    left.set_xlabel("Observing year", color=muted, labelpad=9)
    t, y, p = s[["bjd", "obs", "pair"]].to_numpy().T
    ob = detrend(t, y, np.ones(8))
    pred = detrend(t, p, np.ones(8))
    np.testing.assert_allclose(
        np.sqrt(np.mean((ob - pred) ** 2)),
        checks["sap_rms_minutes"]["both_all"]["pair"],
    )
    for start in (0, 2, 4, 6):
        right.axvspan(start - 0.42, start + 1.42, color="#f1f5f6", lw=0, zorder=-2)
    panel(
        right,
        "TESS   /   283 eclipses",
        f"Sector timing RMS fell from {checks['sap_rms_minutes']['both_all']['linear']:.2f} to {checks['sap_rms_minutes']['both_all']['pair']:.2f} min",
        np.arange(8),
        s.sector,
        ob,
        pred,
        (-3, 3.55),
        np.arange(-3, 4),
    )
    right.set_xlabel("Sector, grouped by observing campaign", color=muted, labelpad=9)
    handles = [
        Line2D(
            [],
            [],
            ls="none",
            marker="o",
            markersize=7,
            color=teal,
            label="Measured shift",
        ),
        Line2D(
            [],
            [],
            ls="none",
            marker="_",
            ms=17,
            mew=3,
            color=orange,
            label="Predicted shift",
        ),
        Line2D([], [], ls="--", color=muted, lw=1, label="Constant period"),
    ]
    fig.legend(
        handles=handles,
        frameon=False,
        loc="lower left",
        bbox_to_anchor=(0.051, 0.089),
        ncol=3,
        fontsize=11,
        labelcolor=ink,
    )
    fig.text(
        0.065,
        0.06,
        "Each panel removes a fitted epoch and period. ASAS-SN bars show night-bootstrap errors. TESS points average the two eclipse medians per sector.",
        color=muted,
        fontsize=10.4,
    )
    fig.text(
        0.065,
        0.023,
        "Gaia DR4  ·  ASAS-SN Sky Patrol  ·  TESS QLP      /      Selected from 40 systems. Additional survey checks remain inconclusive.",
        color=muted,
        fontsize=10.4,
    )
    kwargs = (
        {"pil_kwargs": {"lossless": True, "method": 6}}
        if path.suffix.lower() == ".webp"
        else {}
    )
    fig.savefig(path, dpi=165, **kwargs)
    plt.close(fig)

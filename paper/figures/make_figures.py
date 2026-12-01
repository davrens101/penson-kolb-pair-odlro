"""Generate schematic and quantitative figures for penson-kolb-pair-odlro."""

from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT_DIR = Path(__file__).resolve().parent

# Colorblind-safe Okabe-Ito-inspired palette
NAVY = "#1F4E78"
TEAL = "#0072B2"
GREEN = "#009E73"
ORANGE = "#D55E00"
AMBER = "#E69F00"
PURPLE = "#CC79A7"
SLATE = "#4A5568"
LIGHT_BG = "#F7FAFC"
PALE_BLUE = "#EBF4FA"
PALE_GREEN = "#EAF7F2"
PALE_ORANGE = "#FDF0E7"
PALE_RED = "#FCEAEA"
RED = "#B22222"


def set_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 9.5,
            "axes.titlesize": 10.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 9.5,
            "xtick.labelsize": 8.8,
            "ytick.labelsize": 8.8,
            "legend.fontsize": 8.0,
            "axes.edgecolor": "#94A3B8",
            "axes.linewidth": 0.9,
            "savefig.facecolor": "white",
            "figure.facecolor": "white",
        }
    )


def save_fig(fig: plt.Figure, stem: str) -> None:
    fig.savefig(OUT_DIR / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(OUT_DIR / f"{stem}.png", dpi=240, bbox_inches="tight")
    plt.close(fig)


def draw_box(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    body: str,
    fc: str,
    ec: str,
    title_color: str = "#111827",
    body_size: float = 7.7,
    title_size: float = 8.4,
    title_y: float = 0.77,
    body_y: float = 0.35,
    linespacing: float = 1.28,
) -> None:
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.012,rounding_size=0.022",
        facecolor=fc,
        edgecolor=ec,
        linewidth=1.25,
    )
    ax.add_patch(patch)
    if title and body:
        ax.text(
            x + w / 2,
            y + h * title_y,
            title,
            ha="center",
            va="center",
            fontsize=title_size,
            fontweight="bold",
            color=title_color,
        )
        ax.text(
            x + w / 2,
            y + h * body_y,
            body,
            ha="center",
            va="center",
            fontsize=body_size,
            color="#1F2937",
            linespacing=linespacing,
        )
    elif title:
        ax.text(
            x + w / 2,
            y + h / 2,
            title,
            ha="center",
            va="center",
            fontsize=title_size,
            fontweight="bold",
            color=title_color,
            linespacing=1.25,
        )


def arrow(ax: plt.Axes, x0: float, y0: float, x1: float, y1: float, color: str = SLATE, rad: float = 0.0) -> None:
    arr = FancyArrowPatch(
        (x0, y0),
        (x1, y1),
        arrowstyle="-|>,head_length=5.2,head_width=3.0",
        connectionstyle=f"arc3,rad={rad}",
        linewidth=1.35,
        color=color,
    )
    ax.add_patch(arr)


def make_mechanism_figure() -> None:
    set_style()
    fig, (axL, axR) = plt.subplots(
        1, 2, figsize=(12.8, 5.5), gridspec_kw={"width_ratios": [1.0, 1.15]}
    )
    fig.subplots_adjust(wspace=0.08)

    # --- Panel A: Local Fock split, flux gauge & RP obstruction ---
    axL.set_xlim(0, 1)
    axL.set_ylim(0, 1)
    axL.axis("off")
    axL.set_title("(A) Full Fock-space split & flux requirement", loc="left", pad=10)

    draw_box(
        axL,
        0.02,
        0.72,
        0.95,
        0.23,
        r"Local 4-state space $\mathcal{F}_x = \mathcal{P}_x \oplus \mathcal{V}_x$  ($\dim = 2 + 2$)",
        r"$\mathcal{P}_x = \mathrm{span}\{|0\rangle, |\uparrow\downarrow\rangle\}$: pseudospin $\Gamma_x^{(1,2,3)}$ ($[\Gamma_x^{(1)}]^2 = P_{\mathcal{P}_x}$)"
        + "\n"
        + r"$\mathcal{V}_x = \mathrm{span}\{|\uparrow\rangle, |\downarrow\rangle\}$: quenched pairs, $H_U = \frac{U}{2}\sum_x P_{\mathcal{V}_x}$, $[H_U, \Gamma_y^{(a)}]=0$",
        PALE_BLUE,
        TEAL,
        body_size=7.8,
        title_size=8.8,
        title_y=0.81,
        body_y=0.35,
        linespacing=1.55,
    )

    draw_box(
        axL,
        0.02,
        0.41,
        0.45,
        0.25,
        r"$\pi$-flux ($\kappa \neq 0$) or $t=0$",
        r"Gauge $U_{\mathrm{phase}}$ maps FM $\leftrightarrow$ AF"
        + "\n"
        + r"Plaquette flux $\pi$ $\Rightarrow$ diagonal"
        + "\n"
        + r"Majorana cut across $x^{(1)} = \frac{1}{2}$"
        + "\n"
        + r"Gram $M \succeq 0$ ($\lambda_{\min} \geq -10^{-16}$)",
        PALE_GREEN,
        GREEN,
        title_color="#065F46",
        title_y=0.82,
        body_y=0.38,
    )

    draw_box(
        axL,
        0.52,
        0.41,
        0.45,
        0.25,
        r"$0$-flux hopping ($t \neq 0$)",
        r"Plaquette flux $0$ (topological)"
        + "\n"
        + r"Mixes $\xi \leftrightarrow \eta$ across cut"
        + "\n"
        + r"Spin RP gives no $1/E_p$ bound"
        + "\n"
        + r"$2\times 2$ ED: $\lambda_{\min}(M) = -0.1464 < 0$",
        PALE_RED,
        RED,
        title_color="#991B1B",
        title_y=0.82,
        body_y=0.38,
    )

    arrow(axL, 0.27, 0.725, 0.245, 0.675, TEAL)
    arrow(axL, 0.72, 0.725, 0.745, 0.675, RED)

    draw_box(
        axL,
        0.02,
        0.06,
        0.45,
        0.26,
        r"Corrected Gaussian dom.",
        r"$Z_\beta(h) \leq Z_\beta(0)$ for all $U \in \mathbb{R}$"
        + "\n"
        + r"$\mathfrak{b}_p \leq (\beta g E_{p+Q})^{-1}$ ($p \neq Q$)"
        + "\n"
        + r"Fixes Koma's factor-of-2 slip"
        + "\n"
        + r"(4-site ring ratio $1.329 > 1$)",
        PALE_GREEN,
        GREEN,
        title_color="#065F46",
        title_y=0.82,
        body_y=0.38,
    )

    draw_box(
        axL,
        0.52,
        0.06,
        0.45,
        0.26,
        r"Open regime ($0$-flux $t \neq 0$)",
        r"Norm series radius $O(|\Lambda|^{-1}) \to 0$"
        + "\n"
        + r"Continuous $U(1)$ Goldstone modes"
        + "\n"
        + r"($\langle \Gamma_x^{(2)}\Gamma_y^{(2)}\rangle \sim |x-y|^{-1}$)"
        + "\n"
        + r"$T > 0$ pair ODLRO remains open",
        PALE_ORANGE,
        ORANGE,
        title_color="#9A3412",
        title_y=0.82,
        body_y=0.38,
    )

    arrow(axL, 0.245, 0.395, 0.245, 0.335, GREEN)
    arrow(axL, 0.745, 0.395, 0.745, 0.335, ORANGE)

    # --- Panel B: Single-shot all-T <= T0 certification pipeline ---
    axR.set_xlim(0, 1)
    axR.set_ylim(0, 1)
    axR.axis("off")
    axR.set_title(r"(B) Single-shot certification for all $0 < k_B T \leq T_0$", loc="left", pad=10)

    draw_box(
        axR,
        0.02,
        0.74,
        0.45,
        0.21,
        "1. Infrared sum rule (KLS)",
        r"$\mathfrak{b}_p \leq (\beta g E_{p+Q})^{-1}$ + Falk–Bruch"
        + "\n"
        + r"+ $p$-avg comm. $12g\mathcal{E}_1 - 2e_{\mathrm{hop}}$"
        + "\n"
        + r"$\Rightarrow$ KLS lower bound on $m_0^2(\beta)$",
        PALE_BLUE,
        TEAL,
        title_y=0.79,
        body_y=0.35,
    )

    draw_box(
        axR,
        0.53,
        0.74,
        0.45,
        0.21,
        "2. Hopping & vacancy control",
        r"At $\kappa=0$: $r \leq (1 + e^{\beta U/2})^{-1}$"
        + "\n"
        + r"$\kappa \neq 0$: $|e_{\mathrm{hop}}| \leq \min(2I_{\sin}|\kappa|, 2\sqrt{6}|\kappa|\sqrt{r})$"
        + "\n"
        + r"(Vacancy CS + $\pi$-flux Bloch band)",
        PALE_BLUE,
        TEAL,
        title_y=0.79,
        body_y=0.35,
    )

    draw_box(
        axR,
        0.02,
        0.43,
        0.45,
        0.22,
        "3. Dimer trial + entropy bound",
        r"4-state dimer free energy $F_{\mathrm{dimer}}(\beta_0, h)$"
        + "\n"
        + r"+ conditional entropy $\mathcal{S}(\rho) \leq \ln 2 + H_2(r)$"
        + "\n"
        + r"$\Rightarrow$ lower bound $\mathcal{E}_1(\beta) \geq \mathcal{E}_1^{\mathrm{lo}}(r)$",
        LIGHT_BG,
        NAVY,
        title_y=0.79,
        body_y=0.35,
    )

    draw_box(
        axR,
        0.53,
        0.43,
        0.45,
        0.22,
        "4. Seven-site star norm",
        r"Exact eigenvalue on $S=3$ sector:"
        + "\n"
        + r"$\max \|\mathcal{O}_x^{\mathrm{star}}\| = 2\sqrt{3}$ on $\mathcal{P}_x$, $0$ on $\mathcal{V}_x$"
        + "\n"
        + r"$\Rightarrow$ upper bound $\mathcal{E}_1(\beta) \leq \frac{1-r}{\sqrt{3}}$",
        LIGHT_BG,
        NAVY,
        title_y=0.79,
        body_y=0.35,
    )

    arrow(axR, 0.245, 0.725, 0.245, 0.665, NAVY)
    arrow(axR, 0.755, 0.725, 0.755, 0.665, NAVY)
    arrow(axR, 0.483, 0.845, 0.517, 0.845, TEAL)

    draw_box(
        axR,
        0.02,
        0.06,
        0.96,
        0.27,
        r"5. 50-digit interval minimization over 800 bins in $r$",
        r"Discard impossible $r$ with $\mathcal{E}_1^{\mathrm{lo}}(r) > \mathcal{E}_1^{\mathrm{hi}}(r)$; minimize convex $m_0^2(r, E)$"
        + "\n"
        + r"over $E \in [\mathcal{E}_1^{\mathrm{lo}}, \mathcal{E}_1^{\mathrm{hi}}]$. Directed rounding down proves $\inf_{0 < T \leq T_0} m_0^2(T) \geq m_{\mathrm{floor}}^2 > 0$"
        + "\n"
        + r"simultaneously for all $\beta \geq \beta_0$ across 15 regimes: $t=0$ ($U/J \in [-0.5, 100]$) & $\pi$-flux ($|\kappa|/g \leq 0.50$).",
        PALE_GREEN,
        GREEN,
        title_color="#065F46",
        body_size=7.7,
        title_size=8.6,
        title_y=0.81,
        body_y=0.36,
    )

    arrow(axR, 0.245, 0.415, 0.34, 0.345, GREEN)
    arrow(axR, 0.755, 0.415, 0.66, 0.345, GREEN)

    save_fig(fig, "pkh_mechanism")


def make_results_figure() -> None:
    set_style()
    fig, (axA, axB) = plt.subplots(
        1, 2, figsize=(12.8, 4.9), gridspec_kw={"width_ratios": [1.05, 1.05]}
    )
    fig.subplots_adjust(wspace=0.45)

    # --- Panel A: Certified ceilings T_0/g vs U/g (exact Table 2 & 3 rows + Remark 3.1) ---
    u_t0 = np.array([-0.5, 0.0, 1.0, 4.0, 10.0, 100.0])
    t0_t0 = np.array([0.155, 0.205, 0.435, 0.900, 1.140, 1.170])
    xy_asymp = 3.0 * np.sqrt((1.75 - 1.516386059151975) / 1.516386059151975)

    u_ticks = [-0.5, 0.0, 1.0, 4.0, 10.0, 20.0, 100.0]
    x_pos = {u: float(i) for i, u in enumerate(u_ticks)}

    axA.plot(
        [x_pos[u] for u in u_t0],
        t0_t0,
        "-o",
        color=NAVY,
        linewidth=2.2,
        markersize=6.5,
        label=r"$t = 0$ certified $T_0/J$",
        zorder=4,
    )
    axA.fill_between(
        [x_pos[u] for u in u_t0],
        0.0,
        t0_t0,
        color=TEAL,
        alpha=0.10,
        zorder=1,
    )
    axA.axhline(
        xy_asymp,
        color=NAVY,
        linestyle="--",
        linewidth=1.3,
        alpha=0.85,
        label=rf"$U\to\infty$ XY limit $\approx {xy_asymp:.4f}$",
        zorder=2,
    )

    pi_rows = [
        (0.0, 0.02, 0.160),
        (0.0, 0.05, 0.085),
        (4.0, 0.05, 0.400),
        (4.0, 0.10, 0.290),
        (4.0, 0.20, 0.045),
        (10.0, 0.10, 0.590),
        (10.0, 0.20, 0.410),
        (10.0, 0.35, 0.080),
        (20.0, 0.50, 0.210),
    ]
    kap_styles = {
        0.02: (TEAL, "^"),
        0.05: (GREEN, "s"),
        0.10: (AMBER, "D"),
        0.20: (ORANGE, "P"),
        0.35: (PURPLE, "v"),
        0.50: (RED, "*"),
    }
    seen_kap = set()
    for u, kap, t0 in pi_rows:
        col, mk = kap_styles[kap]
        ms = 9.5 if mk == "*" else 6.8
        lbl = rf"$\pi$-flux $|\kappa|/g = {kap:.2f}$" if kap not in seen_kap else None
        seen_kap.add(kap)
        axA.plot(
            x_pos[u],
            t0,
            marker=mk,
            linestyle="none",
            color=col,
            markersize=ms,
            markeredgecolor="white",
            markeredgewidth=0.6,
            label=lbl,
            zorder=5,
        )

    for u_val in [0.0, 4.0, 10.0]:
        pts = sorted([t0 for u, _, t0 in pi_rows if u == u_val])
        axA.plot([x_pos[u_val]] * 2, [pts[0], pts[-1]], ":", color="#94A3B8", linewidth=1.1, zorder=2)

    t0_offsets = {
        -0.5: (0, -14),
        0.0: (-22, 8),
        1.0: (7, -12),
        4.0: (7, -10),
        10.0: (-10, -15),
        100.0: (-14, -15),
    }
    for u, t0 in zip(u_t0, t0_t0):
        dx, dy = t0_offsets[float(u)]
        axA.annotate(
            f"{t0:.3f}",
            (x_pos[float(u)], t0),
            textcoords="offset points",
            xytext=(dx, dy),
            fontsize=7.7,
            fontweight="bold",
            color=NAVY,
        )
    axA.annotate(
        r"$|\kappa|/g=0.50$" + "\n" + r"$T_0/g=0.210$",
        (x_pos[20.0], 0.210),
        textcoords="offset points",
        xytext=(-30, 10),
        fontsize=7.7,
        color=RED,
        fontweight="bold",
    )
    axA.annotate(
        "0.590",
        (x_pos[10.0], 0.590),
        textcoords="offset points",
        xytext=(7, -3),
        fontsize=7.6,
        color="#92400E",
    )
    axA.annotate(
        "0.400",
        (x_pos[4.0], 0.400),
        textcoords="offset points",
        xytext=(7, -3),
        fontsize=7.6,
        color="#065F46",
    )

    axA.set_xticks([x_pos[u] for u in u_ticks])
    axA.set_xticklabels(["-0.5", "0", "1", "4", "10", "20", "100"])
    axA.set_xlim(-0.45, 6.45)
    axA.set_ylim(0.0, 1.34)
    axA.set_xlabel(r"On-site coupling $U/g$ (attraction $U>0$, repulsion $U<0$)")
    axA.set_ylabel(r"Certified temperature ceiling $T_0 / g$")
    axA.set_title(r"(A) Certified all-$T \leq T_0$ regimes ($t=0$ & $\pi$-flux)", loc="left", pad=10)
    axA.grid(axis="y", linestyle=":", alpha=0.45)
    axA.spines["top"].set_visible(False)
    axA.spines["right"].set_visible(False)
    axA.legend(loc="upper left", frameon=True, framealpha=0.94, edgecolor="#CBD5E1", ncol=1, fontsize=7.5)

    # --- Panel B: 4-site ring ED factor-of-two test ---
    labels = [
        r"$U=0$ AF, $\kappa=0.0$ ($\beta=1$)",
        r"$U=0$ AF, $\kappa=0.0$ ($\beta=2$)",
        r"$U=0$ AF, $\kappa=0.0$ ($\beta=5$)",
        r"$U=0$ AF, $\kappa=0.1$ ($\beta=1$)",
        r"$U=0$ AF, $\kappa=0.1$ ($\beta=2$)",
        r"$U=0$ AF, $\kappa=0.1$ ($\beta=5$)",
        r"$U=1$ FM, $\kappa=0.1$ ($\beta=1$)",
        r"$U=1$ FM, $\kappa=0.1$ ($\beta=2$)",
        r"$U=1$ FM, $\kappa=0.1$ ($\beta=5$)",
    ]
    corr_ratios = np.array([0.614157, 0.664640, 0.366145, 0.611149, 0.654439, 0.369795, 0.654256, 0.512978, 0.358463])
    koma_ratios = np.array([1.228313, 1.329280, 0.732291, 1.222298, 1.308878, 0.739591, 1.308512, 1.025956, 0.716926])

    y_idx = np.arange(len(labels))[::-1]
    bar_h = 0.34

    axB.barh(
        y_idx + bar_h / 2,
        corr_ratios,
        height=bar_h,
        color=TEAL,
        label=r"Corrected: $\max_{p\neq Q}\mathfrak{b}_p / (\beta g E_{p+Q})^{-1}$",
        zorder=3,
    )
    koma_colors = [ORANGE if v > 1.0 else "#FDBA74" for v in koma_ratios]
    axB.barh(
        y_idx - bar_h / 2,
        koma_ratios,
        height=bar_h,
        color=koma_colors,
        edgecolor=ORANGE,
        linewidth=0.6,
        label=r"Koma (2022): $\max_{p\neq Q}\mathfrak{b}_p / (2\beta g E_{p+Q})^{-1}$",
        zorder=3,
    )
    axB.axvline(1.0, color=RED, linestyle="--", linewidth=1.4, zorder=4)
    axB.text(1.03, -0.38, "Bound threshold (= 1)", color=RED, fontsize=7.6, fontweight="bold", va="bottom")

    for yi, c_val, k_val in zip(y_idx, corr_ratios, koma_ratios):
        axB.text(c_val + 0.02, yi + bar_h / 2, f"{c_val:.3f}", va="center", fontsize=7.3, color=NAVY)
        axB.text(
            k_val + 0.02,
            yi - bar_h / 2,
            f"{k_val:.3f}" + (" !" if k_val > 1.0 else ""),
            va="center",
            fontsize=7.3,
            fontweight="bold" if k_val > 1.0 else "normal",
            color="#9A3412" if k_val > 1.0 else SLATE,
        )

    axB.set_yticks(y_idx)
    axB.set_yticklabels(labels, fontsize=8.0)
    axB.set_xlim(0.0, 1.62)
    axB.set_ylim(-0.65, 10.35)
    axB.set_xlabel(r"Maximum Duhamel ratio across $p \neq Q$ ($N=4$ ring ED)")
    axB.set_title("(B) Exact-diagonalization test of factor of 2 ($N=4$ ring)", loc="left", pad=10)
    axB.grid(axis="x", linestyle=":", alpha=0.45)
    axB.spines["top"].set_visible(False)
    axB.spines["right"].set_visible(False)
    axB.legend(loc="upper right", frameon=True, framealpha=0.96, edgecolor="#CBD5E1", fontsize=7.4)

    save_fig(fig, "pkh_results")


if __name__ == "__main__":
    make_mechanism_figure()
    make_results_figure()
    print("Generated pkh_mechanism and pkh_results PDF/PNG.")
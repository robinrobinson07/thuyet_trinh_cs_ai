import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

os.makedirs("figures", exist_ok=True)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial"],
    "axes.edgecolor": "#334155",
    "axes.linewidth": 1.0,
    "figure.dpi": 220,
})

BLUE = "#0055A7"
TEAL = "#0D9488"
GREEN = "#16A34A"
RED = "#DC2626"
AMBER = "#D97706"
SLATE = "#334155"
LIGHT_BG = "#F8FAFC"


# 1. Object Tracking Joint Distribution Bar Chart
def make_object_tracking_joint():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.6), gridspec_kw={"width_ratios": [1.05, 1.25]})
    fig.patch.set_facecolor("white")

    ax1.set_facecolor(LIGHT_BG)
    t = [1, 2, 3]
    ax1.scatter([1, 2, 3], [0, 2, 2], s=140, color=GREEN, zorder=6,
                label="Số đo cảm biến: (0, 2, 2)", edgecolors="white", linewidth=1.5)

    paths_x2_1 = [([0, 1, 1], -0.04), ([0, 1, 2], 0.02), ([1, 1, 1], -0.02), ([1, 1, 2], 0.04)]
    for p, offset in paths_x2_1:
        ax1.plot(t, [v + offset for v in p], color=BLUE, linewidth=2.0, linestyle="--", alpha=0.75, zorder=3)
    ax1.plot([], [], color=BLUE, linewidth=2.0, linestyle="--", label="4 quỹ đạo qua $X_2=1$ ($w=4$)")

    ax1.plot(t, [1, 2, 1], color="#94A3B8", linewidth=2.2, linestyle=":", zorder=2, label="Quỹ đạo (1, 2, 1) ($w=2$)")
    ax1.plot(t, [1, 2, 2], color=AMBER, linewidth=3.6, zorder=5, label="Max Weight (1, 2, 2) ($w=8$)")
    ax1.scatter([1, 2, 3], [1, 2, 2], s=55, color=AMBER, zorder=5)

    ax1.set_xticks([1, 2, 3])
    ax1.set_xticklabels(["$t=1$ ($X_1$)", "$t=2$ ($X_2$)", "$t=3$ ($X_3$)"], fontsize=10)
    ax1.set_yticks([0, 1, 2])
    ax1.set_ylim(-0.35, 3.05)
    ax1.set_xlim(0.7, 3.3)
    ax1.set_ylabel("Vị trí $X_i \\in \\{0,1,2\\}$", fontsize=10, fontweight="bold", color=SLATE)
    ax1.set_title("6 quỹ đạo có trọng số dương ($>0$)", fontsize=11, fontweight="bold", color=BLUE, pad=7)
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True, facecolor="white", framealpha=0.95)

    ax2.set_facecolor(LIGHT_BG)
    labels = ["(1, 2, 2)", "(1, 2, 1)", "(1, 1, 2)", "(1, 1, 1)", "(0, 1, 2)", "(0, 1, 1)"]
    weights = [8, 2, 4, 4, 4, 4]
    probs = [w / 26.0 for w in weights]
    colors = [AMBER, "#94A3B8", BLUE, BLUE, BLUE, BLUE]

    y = np.arange(len(labels))
    bars = ax2.barh(y, probs, color=colors, edgecolor="white", height=0.62)
    for bar, w, p in zip(bars, weights, probs):
        ax2.text(p + 0.008, bar.get_y() + bar.get_height()/2,
                 f"w={w}  →  {w}/26 ≈ {p*100:.1f}%",
                 va="center", fontsize=8.8, fontweight="bold", color=SLATE)

    ax2.set_yticks(y)
    ax2.set_yticklabels(labels, fontsize=9.5, fontweight="bold")
    ax2.set_xlim(0, 0.48)
    ax2.set_xlabel("Xác suất đồng thời $\\mathbb{P}(X = x) = \\mathrm{Weight}(x)/Z$", fontsize=9.5, fontweight="bold", color=SLATE)
    ax2.set_title("Chuẩn hóa với $Z = 4+4+4+4+2+8 = 26$", fontsize=11, fontweight="bold", color=BLUE, pad=7)
    ax2.grid(True, axis="x", linestyle=":", alpha=0.5)

    plt.tight_layout()
    plt.savefig("figures/object_tracking_joint.png", dpi=220, bbox_inches="tight")
    plt.close()


# 2. Marginal vs MAP Comparison Chart (Zoomed & Crisp!)
def make_marginal_vs_map():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), gridspec_kw={"width_ratios": [1.18, 1.0]})
    fig.patch.set_facecolor("white")

    ax1.set_facecolor(LIGHT_BG)
    x_pos = np.arange(3)
    p_v0 = [8/26, 0.0, 0.0]
    p_v1 = [18/26, 16/26, 10/26]
    p_v2 = [0.0, 10/26, 16/26]

    w = 0.25
    ax1.bar(x_pos - w, p_v0, width=w, color="#64748B", label="Vị trí $v = 0$")
    b1 = ax1.bar(x_pos, p_v1, width=w, color=BLUE, label="Vị trí $v = 1$")
    b2 = ax1.bar(x_pos + w, p_v2, width=w, color=AMBER, label="Vị trí $v = 2$")

    for bars in [b1, b2]:
        for bar in bars:
            h = bar.get_height()
            if h > 0.01:
                ax1.text(bar.get_x() + bar.get_width()/2, h + 0.02, f"{h*100:.0f}%",
                         ha="center", fontsize=10, fontweight="bold", color=SLATE)
    ax1.text(0 - w, 8/26 + 0.02, "31%", ha="center", fontsize=10, fontweight="bold", color=SLATE)

    ax1.set_xticks(x_pos)
    ax1.set_xticklabels(["Biến $X_1$ ($t=1$)", "Biến $X_2$ ($t=2$)", "Biến $X_3$ ($t=3$)"], fontsize=10.5, fontweight="bold")
    ax1.set_ylim(0, 0.96)
    ax1.set_ylabel("Xác suất biên $\\mathbb{P}(X_i = v)$", fontsize=10.5, fontweight="bold", color=SLATE)
    ax1.set_title("Phân phối biên tại từng thời điểm", fontsize=12, fontweight="bold", color=BLUE, pad=8)
    ax1.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax1.legend(loc="upper center", ncol=3, fontsize=8.8, frameon=True, facecolor="white")

    ax2.set_facecolor(LIGHT_BG)
    cats = ["$X_2 = 1$\n(Tổng = 16/26 ≈ 61.5%)", "$X_2 = 2$\n(Tổng = 10/26 ≈ 38.5%)"]
    ax2.bar([0], [4/26], color="#1D4ED8", edgecolor="white", width=0.50, label="4 cấu hình trung bình ($w=4$)")
    ax2.bar([0], [4/26], bottom=[4/26], color="#2563EB", edgecolor="white", width=0.50)
    ax2.bar([0], [4/26], bottom=[8/26], color="#3B82F6", edgecolor="white", width=0.50)
    ax2.bar([0], [4/26], bottom=[12/26], color="#60A5FA", edgecolor="white", width=0.50)
    for k, txt in enumerate(["(0,1,1): 15.4%", "(0,1,2): 15.4%", "(1,1,1): 15.4%", "(1,1,2): 15.4%"]):
        ax2.text(0, (k + 0.5) * (4/26), txt, ha="center", va="center", fontsize=9.0, color="white", fontweight="bold")

    ax2.bar([1], [8/26], color=AMBER, edgecolor="white", width=0.50, label="Max-weight (1,2,2) ($w=8$)")
    ax2.bar([1], [2/26], bottom=[8/26], color="#FCD34D", edgecolor="white", width=0.50, label="Cấu hình phụ (1,2,1) ($w=2$)")
    ax2.text(1, 4/26, "(1,2,2): 30.8%", ha="center", va="center", fontsize=9.2, color="white", fontweight="bold")
    ax2.text(1, 9/26, "(1,2,1): 7.7%", ha="center", va="center", fontsize=8.5, color=SLATE, fontweight="bold")

    ax2.set_xticks([0, 1])
    ax2.set_xticklabels(cats, fontsize=10, fontweight="bold")
    ax2.set_ylim(0, 0.86)
    ax2.set_ylabel("Đóng góp xác suất", fontsize=10.5, fontweight="bold", color=SLATE)
    ax2.set_title("Giải thích \"Sức mạnh số đông\" tại $X_2$", fontsize=12, fontweight="bold", color=BLUE, pad=8)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax2.legend(loc="upper right", fontsize=8.5, frameon=True, facecolor="white")

    plt.tight_layout()
    plt.savefig("figures/object_tracking_plot.png", dpi=220, bbox_inches="tight")
    plt.close()


# 3. Ising Model Phase Transitions & Curves (Larger standalone charts!)
def make_ising():
    rng = np.random.default_rng(42)
    N = 36
    betas = [0.0, 0.25, 0.44, 0.85]
    titles = [
        "$\\beta = 0.0$\n(Độc lập / Nhiễu 50-50)",
        "$\\beta = 0.25$\n(Cụm cục bộ nhỏ)",
        "$\\beta_c \\approx 0.44$\n(Chuyển pha tới hạn)",
        "$\\beta = 0.85$\n(Đồng nhất tầm xa)"
    ]

    fig, axes = plt.subplots(1, 4, figsize=(11.2, 3.6))
    fig.patch.set_facecolor("white")

    for ax, beta, title in zip(axes, betas, titles):
        grid = rng.choice([-1, 1], size=(N, N))
        if beta > 0:
            for _ in range(130):
                for i in range(N):
                    for j in range(N):
                        nb_sum = (
                            grid[(i - 1) % N, j] + grid[(i + 1) % N, j] +
                            grid[i, (j - 1) % N] + grid[i, (j + 1) % N]
                        )
                        p_plus = 1.0 / (1.0 + np.exp(-2.0 * beta * nb_sum))
                        grid[i, j] = 1 if rng.random() < p_plus else -1

        ax.imshow(grid, cmap="binary", interpolation="nearest")
        ax.set_title(title, fontsize=10.5, fontweight="bold", color=BLUE, pad=7)
        ax.set_xticks([]); ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_edgecolor(SLATE); spine.set_linewidth(1.1)

    plt.tight_layout()
    plt.savefig("figures/ising_phase_transition.png", dpi=220, bbox_inches="tight")
    plt.close()

    # Larger curves figure for dedicated Ising curve slide
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.1))
    fig.patch.set_facecolor("white")

    b_vals = np.linspace(0, 1.0, 220)
    ax1.set_facecolor(LIGHT_BG)
    ax1.plot(b_vals, np.exp(b_vals), color=GREEN, lw=2.8, label="Cùng spin ($x_i = x_j$): $f_{ij} = e^{+\\beta}$")
    ax1.plot(b_vals, np.exp(-b_vals), color=RED, lw=2.8, label="Ngược spin ($x_i \\neq x_j$): $f_{ij} = e^{-\\beta}$")
    ax1.axhline(1.0, color=SLATE, ls=":", lw=1.2)
    ax1.set_xlabel("Cường độ liên kết $\\beta$", fontsize=10.5, fontweight="bold")
    ax1.set_ylabel("Giá trị nhân tử $f_{ij}$", fontsize=10.5, fontweight="bold")
    ax1.set_title("Nhân tử Ising $f_{ij}(x_i,x_j) = \\exp(\\beta x_i x_j)$", fontsize=11.5, fontweight="bold", color=BLUE, pad=8)
    ax1.legend(fontsize=9.2, frameon=True, facecolor="white")
    ax1.grid(True, linestyle=":", alpha=0.55)

    ax2.set_facecolor(LIGHT_BG)
    beta_c = 0.5 * np.log(1 + np.sqrt(2))
    mag = np.zeros_like(b_vals)
    mask = b_vals > beta_c
    mag[mask] = (1.0 - np.sinh(2 * b_vals[mask]) ** (-4)) ** (1.0 / 8.0)
    ax2.plot(b_vals, mag, color=BLUE, lw=3.0, label="Độ từ hóa tự phát $|M(\\beta)|$ (Onsager)")
    ax2.axvline(beta_c, color=AMBER, ls="--", lw=2.2, label=f"Điểm tới hạn $\\beta_c \\approx {beta_c:.2f}$")
    ax2.fill_between(b_vals, 0, mag, where=mask, color=BLUE, alpha=0.10)
    ax2.set_xlabel("Cường độ liên kết $\\beta = 1/(k_B T)$", fontsize=10.5, fontweight="bold")
    ax2.set_ylabel("Độ đồng nhất $|\\mathbb{E}[X_i]|$", fontsize=10.5, fontweight="bold")
    ax2.set_title("Hiện tượng Chuyển pha (Phase Transition)", fontsize=11.5, fontweight="bold", color=BLUE, pad=8)
    ax2.set_ylim(-0.05, 1.08)
    ax2.legend(fontsize=9.2, loc="lower right", frameon=True, facecolor="white")
    ax2.grid(True, linestyle=":", alpha=0.55)

    plt.tight_layout()
    plt.savefig("figures/ising_magnetization_curve.png", dpi=220, bbox_inches="tight")
    plt.close()


# 4. Image Denoising Demo + Parameter Sensitivity
def make_image_denoising():
    rng = np.random.default_rng(7)
    H, W = 28, 28
    clean = np.zeros((H, W), dtype=int)
    yy, xx = np.ogrid[:H, :W]
    dist = np.sqrt((xx - 13.5)**2 + (yy - 13.5)**2)
    clean[(dist <= 10.5) & (dist >= 6.5)] = 1
    clean[(dist <= 3.0)] = 1

    obs_mask = rng.random((H, W)) < 0.55
    obs_vals = clean.copy()
    flip = rng.random((H, W)) < 0.08
    obs_vals[flip] = 1 - obs_vals[flip]

    noisy_rgb = np.ones((H, W, 3))
    for i in range(H):
        for j in range(W):
            if not obs_mask[i, j]:
                noisy_rgb[i, j] = [0.85, 0.90, 0.98]
            elif obs_vals[i, j] == 1:
                noisy_rgb[i, j] = [0.1, 0.1, 0.15]
            else:
                noisy_rgb[i, j] = [1.0, 1.0, 1.0]

    icm_grid = rng.integers(0, 2, size=(H, W))
    for _ in range(15):
        for i in range(H):
            for j in range(W):
                w0, w1 = 1.0, 1.0
                if obs_mask[i, j]:
                    w0 *= 3.0 if obs_vals[i, j] == 0 else 0.3
                    w1 *= 3.0 if obs_vals[i, j] == 1 else 0.3
                for di, dj in [(-1,0),(1,0),(0,-1),(0,1)]:
                    ni, nj = i + di, j + dj
                    if 0 <= ni < H and 0 <= nj < W:
                        w0 *= 2.5 if icm_grid[ni, nj] == 0 else 1.0
                        w1 *= 2.5 if icm_grid[ni, nj] == 1 else 1.0
                icm_grid[i, j] = 1 if w1 >= w0 else 0

    def run_gibbs(coh=2.5, iters=150, burn=30):
        g = rng.integers(0, 2, size=(H, W))
        cnt = np.zeros((H, W), dtype=float)
        for it in range(iters):
            for i in range(H):
                for j in range(W):
                    w0, w1 = 1.0, 1.0
                    if obs_mask[i, j]:
                        w0 *= 3.0 if obs_vals[i, j] == 0 else 0.3
                        w1 *= 3.0 if obs_vals[i, j] == 1 else 0.3
                    for di, dj in [(-1,0),(1,0),(0,-1),(0,1)]:
                        ni, nj = i + di, j + dj
                        if 0 <= ni < H and 0 <= nj < W:
                            w0 *= coh if g[ni, nj] == 0 else 1.0
                            w1 *= coh if g[ni, nj] == 1 else 1.0
                    g[i, j] = 1 if rng.random() < (w1 / (w0 + w1)) else 0
            if it >= burn:
                cnt += g
        return g, cnt / (iters - burn)

    single_sample, marginals = run_gibbs(coh=2.5)
    _, weak_coh = run_gibbs(coh=1.25)
    _, strong_coh = run_gibbs(coh=8.0)

    fig, axes = plt.subplots(1, 4, figsize=(11.0, 2.95))
    fig.patch.set_facecolor("white")
    axes[0].imshow(clean, cmap="gray_r", interpolation="nearest")
    axes[0].set_title("1. Ảnh gốc sạch", fontsize=10, fontweight="bold", color=SLATE)
    axes[1].imshow(noisy_rgb, interpolation="nearest")
    axes[1].set_title("2. Quan sát 55% + Nhiễu", fontsize=10, fontweight="bold", color=AMBER)
    axes[2].imshow(icm_grid, cmap="gray_r", interpolation="nearest")
    axes[2].set_title("3. ICM (Kẹt cực trị cục bộ)", fontsize=10, fontweight="bold", color=RED)
    axes[3].imshow(marginals, cmap="gray_r", interpolation="nearest")
    axes[3].set_title("4. Gibbs (Xác suất biên)", fontsize=10, fontweight="bold", color=GREEN)

    for ax in axes:
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_edgecolor(SLATE); s.set_linewidth(1.0)
    plt.tight_layout()
    plt.savefig("figures/image_denoising_demo.png", dpi=220, bbox_inches="tight")
    plt.close()

    fig, axes = plt.subplots(1, 4, figsize=(11.0, 2.9))
    fig.patch.set_facecolor("white")
    axes[0].imshow(single_sample, cmap="gray_r", interpolation="nearest")
    axes[0].set_title("TH1: Mẫu đơn $X^{(t)}$\n(Còn nhiễu hạt ngẫu nhiên)", fontsize=9.3, fontweight="bold", color=SLATE)
    axes[1].imshow(marginals, cmap="gray_r", interpolation="nearest")
    axes[1].set_title("TH2: Trung bình biên ($c=2.5$)\n(Ước lượng MMSE mượt)", fontsize=9.3, fontweight="bold", color=GREEN)
    axes[2].imshow(weak_coh, cmap="gray_r", interpolation="nearest")
    axes[2].set_title("TH3: Liên kết yếu ($c=1.25$)\n(Under-regularization)", fontsize=9.3, fontweight="bold", color=AMBER)
    axes[3].imshow(strong_coh, cmap="gray_r", interpolation="nearest")
    axes[3].set_title("TH4: Liên kết mạnh ($c=8.0$)\n(Oversmoothing / Mất tâm)", fontsize=9.3, fontweight="bold", color=RED)

    for ax in axes:
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_edgecolor(SLATE); s.set_linewidth(1.0)
    plt.tight_layout()
    plt.savefig("figures/denoising_parameter_study.png", dpi=220, bbox_inches="tight")
    plt.close()


# 5. Split ICM vs Gibbs Landscapes (TWO separate crisp figures!)
def make_split_icm_and_gibbs():
    x = np.linspace(0, 10, 400)
    y = (
        1.15 * np.exp(-((x - 2.0) / 0.85)**2) +
        2.35 * np.exp(-((x - 5.2) / 0.95)**2) +
        1.35 * np.exp(-((x - 8.2) / 0.85)**2)
    )

    # Figure A: ICM Landscape
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    fig.patch.set_facecolor("white")
    ax.set_facecolor(LIGHT_BG)
    ax.fill_between(x, 0, y, color="#FEE2E2", alpha=0.55)
    ax.plot(x, y, color=SLATE, linewidth=2.2)

    # Hill-climbing trajectory up to A
    xs_climb = np.linspace(0.6, 2.0, 40)
    ys_climb = 1.15 * np.exp(-((xs_climb - 2.0) / 0.85)**2) + 0.03
    ax.plot(xs_climb, ys_climb, color=RED, lw=2.6, ls="-")
    ax.annotate("", xy=(2.0, 1.18), xytext=(1.35, 0.78), arrowprops=dict(arrowstyle="->", color=RED, lw=2.5))
    ax.scatter([0.6], [ys_climb[0]], s=65, color=SLATE, zorder=5)
    ax.text(0.75, 0.35, "Khởi tạo", fontsize=8.5, fontweight="bold", color=SLATE)

    ax.scatter([2.0], [1.15], s=110, color=RED, zorder=6, edgecolors="white", lw=1.5)
    ax.text(2.0, 1.38, "Đỉnh A (Cực trị cục bộ)\nKẹt vĩnh viễn tại đây!", ha="center", fontsize=9.2, fontweight="bold", color=RED)

    # Cross mark on valley blocking path to B
    ax.scatter([3.45], [0.22], s=140, marker="X", color=RED, zorder=6)
    ax.text(3.55, 0.42, "Không thể đi xuống\nthung lũng!", ha="center", fontsize=8.0, color=RED, fontweight="bold")

    ax.scatter([5.2], [2.35], s=75, color="#94A3B8", zorder=5)
    ax.text(5.2, 2.52, "Đỉnh B (Bỏ lỡ)", ha="center", fontsize=8.8, color="#64748B", fontweight="bold")
    ax.scatter([8.2], [1.35], s=65, color="#94A3B8", zorder=5)
    ax.text(8.2, 1.50, "Đỉnh C", ha="center", fontsize=8.8, color="#64748B", fontweight="bold")

    ax.set_xlim(0, 10); ax.set_ylim(0, 2.95)
    ax.set_xlabel("Không gian cấu hình $x$", fontsize=9.5, fontweight="bold", color=SLATE)
    ax.set_ylabel("Trọng số $\\mathrm{Weight}(x)$", fontsize=9.5, fontweight="bold", color=SLATE)
    ax.set_title("1. ICM: Leo đồi Tất định ($\\arg\\max$)", fontsize=10.8, fontweight="bold", color=RED, pad=7)
    ax.set_xticks([]); ax.set_yticks([])
    plt.tight_layout()
    plt.savefig("figures/icm_landscape.png", dpi=220, bbox_inches="tight")
    plt.close()

    # Figure B: Gibbs Sampling Landscape
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    fig.patch.set_facecolor("white")
    ax.set_facecolor(LIGHT_BG)
    ax.fill_between(x, 0, y, color="#DCFCE7", alpha=0.55)
    ax.plot(x, y, color=SLATE, linewidth=2.2)

    # Gibbs sampled particles distributed proportional to Weight(x)
    ax.scatter([2.0], [1.15], s=95, color=BLUE, zorder=5)
    ax.text(1.75, 1.32, "Thăm A (~24%)", ha="center", fontsize=8.8, fontweight="bold", color=BLUE)

    ax.scatter([5.2], [2.35], s=115, color=GREEN, zorder=6, edgecolors="white", lw=1.5)
    ax.text(5.2, 2.52, "Thăm B (~49%)", ha="center", fontsize=9.2, fontweight="bold", color=GREEN)

    ax.scatter([8.2], [1.35], s=95, color=BLUE, zorder=5)
    ax.text(8.35, 1.50, "Thăm C (~27%)", ha="center", fontsize=8.8, fontweight="bold", color=BLUE)

    # Clean arched arrows jumping across valleys
    ax.annotate("", xy=(5.0, 2.28), xytext=(2.15, 1.18),
                arrowprops=dict(arrowstyle="<->", connectionstyle="arc3,rad=-0.32", color=GREEN, lw=2.2, ls="--"))
    ax.annotate("", xy=(8.05, 1.38), xytext=(5.4, 2.28),
                arrowprops=dict(arrowstyle="<->", connectionstyle="arc3,rad=-0.28", color=GREEN, lw=2.2, ls="--"))
    ax.text(3.3, 2.22, "Bước ngẫu nhiên\nvượt thung lũng", fontsize=8.4, fontweight="bold", color=GREEN, ha="center")

    ax.set_xlim(0, 10); ax.set_ylim(0, 2.95)
    ax.set_xlabel("Không gian cấu hình $x$", fontsize=9.5, fontweight="bold", color=SLATE)
    ax.set_ylabel("Trọng số $\\mathrm{Weight}(x)$", fontsize=9.5, fontweight="bold", color=SLATE)
    ax.set_title("2. Gibbs Sampling: Lấy mẫu Ngẫu nhiên (MCMC)", fontsize=10.8, fontweight="bold", color=GREEN, pad=7)
    ax.set_xticks([]); ax.set_yticks([])
    plt.tight_layout()
    plt.savefig("figures/gibbs_landscape.png", dpi=220, bbox_inches="tight")
    plt.close()


# 6. Annotated Australia Color Map (from Wikimedia Commons PNG)
def make_australia_annotated():
    img = mpimg.imread("figures/australia_color_map.png")
    H, W = img.shape[0], img.shape[1]

    fig, ax = plt.subplots(figsize=(5.6, 4.8))
    fig.patch.set_facecolor("white")
    ax.imshow(img)

    # Normalized coordinates matching File:Australia_Color_Map.svg
    labels = [
        ("WA",  0.22, 0.45, SLATE),
        ("NT",  0.49, 0.31, SLATE),
        ("SA",  0.54, 0.59, SLATE),
        ("Q",   0.77, 0.36, SLATE),
        ("NSW", 0.81, 0.65, SLATE),
        ("V",   0.75, 0.78, SLATE),
        ("T",   0.825, 0.945, GREEN),
    ]
    for name, rx, ry, col in labels:
        bbox_col = "#DCFCE7" if name == "T" else "white"
        edge_col = GREEN if name == "T" else SLATE
        ax.text(rx * W, ry * H, name, ha="center", va="center",
                fontsize=12 if name != "T" else 13, fontweight="bold", color=col,
                bbox=dict(boxstyle="circle,pad=0.32", facecolor=bbox_col, edgecolor=edge_col, lw=1.6, alpha=0.92))

    # Draw subtle ocean divider arc above Tasmania
    ax.plot([0.70 * W, 0.93 * W], [0.855 * H, 0.855 * H], color=BLUE, ls="--", lw=2.0)
    ax.text(0.55 * W, 0.885 * H, "Eo biển Bass (Không giáp ranh)", ha="right", va="center",
            fontsize=9.5, fontweight="bold", color=BLUE,
            bbox=dict(boxstyle="round,pad=0.25", facecolor="#EFF6FF", edgecolor=BLUE, lw=1.0))

    ax.axis("off")
    plt.tight_layout()
    plt.savefig("figures/australia_map_annotated.png", dpi=220, bbox_inches="tight")
    plt.close()


# 7. Complexity Comparison
def make_complexity():
    fig, ax = plt.subplots(figsize=(6.2, 3.5))
    fig.patch.set_facecolor("white")
    ax.set_facecolor(LIGHT_BG)

    n = np.arange(2, 15)
    d = 3
    exp_cost = d ** n
    star_cond_cost = d * (n - 1) * d
    indep_cost = n * d

    ax.semilogy(n, exp_cost, "o-", color=RED, linewidth=2.4, markersize=5, label="Vét cạn / Quay lui: $O(d^n)$")
    ax.semilogy(n, star_cond_cost, "s-", color=BLUE, linewidth=2.4, markersize=5, label="Điều kiện hóa nút thắt ($c=1$): $O(n \\cdot d^2)$")
    ax.semilogy(n, indep_cost, "^--", color=GREEN, linewidth=2.2, markersize=5, label="Đồ thị rời rạc hoàn toàn: $O(n \\cdot d)$")

    ax.set_xlabel("Số lượng biến $n$ (miền $d=3$ giá trị)", fontsize=9.8, fontweight="bold", color=SLATE)
    ax.set_ylabel("Số phép tính cần thực hiện (trục log)", fontsize=9.5, fontweight="bold", color=SLATE)
    ax.set_title("Tiết kiệm cấp số mũ nhờ Độc lập & Điều kiện hóa", fontsize=10.6, fontweight="bold", color=BLUE, pad=7)
    ax.grid(True, which="both", linestyle=":", alpha=0.55)
    ax.legend(loc="upper left", fontsize=8.3, frameon=True, facecolor="white")

    plt.tight_layout()
    plt.savefig("figures/complexity_exponential_vs_linear.png", dpi=220, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    make_object_tracking_joint()
    make_marginal_vs_map()
    make_ising()
    make_image_denoising()
    make_split_icm_and_gibbs()
    make_australia_annotated()
    make_complexity()
    print("All updated figures generated successfully!")

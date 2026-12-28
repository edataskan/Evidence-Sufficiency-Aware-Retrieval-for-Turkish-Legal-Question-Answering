"""Makale şekilleri. Sayılar 04 ve 05 notebook çıktılarından (hybrid retriever, test). Çalıştır: python make_paper_figures.py"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import sqrt

BLUE, ORANGE, GRAY, INK, MUTED = "#257de0", "#f47230", "#8a8a8a", "#191919", "#666666"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#bbbbbb", "axes.labelcolor": INK, "text.color": INK,
                     "xtick.color": MUTED, "ytick.color": MUTED, "figure.dpi": 100})

def save(fig, name):
    fig.savefig(f"figures/{name}.png", dpi=250, bbox_inches="tight"); plt.close(fig)

# 1. Ana karşılaştırma: AUROC ve Coverage, %95 bootstrap GA
M = ["Entropy eşiği", "Gap eşiği", "Top-1 eşiği", "Gradient boosting", "Logistic regression"]
auc = [(0.663, 0.627, 0.698), (0.763, 0.733, 0.794), (0.835, 0.803, 0.861), (0.868, 0.843, 0.890), (0.870, 0.845, 0.892)]
cov = [(0.356, 0.313, 0.393), (0.485, 0.443, 0.528), (0.478, 0.431, 0.518), (0.535, 0.496, 0.574), (0.528, 0.486, 0.571)]
col = [GRAY, GRAY, GRAY, BLUE, BLUE]
fig, ax = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
for a, data, ttl in ((ax[0], auc, "AUROC"), (ax[1], cov, "Coverage (FAR hedefi 0,10)")):
    for i, (v, lo, hi) in enumerate(data):
        a.plot([lo, hi], [i, i], color=col[i], lw=2, solid_capstyle="round")
        a.plot(v, i, "o", color=col[i], ms=8, mec="white", mew=1.5)
        a.text(hi + 0.012, i, f"{v:.3f}", va="center", fontsize=9, color=INK)
    a.set_title(ttl, loc="left", fontsize=10.5); a.set_xlim(min(d[1] for d in data) - 0.04, max(d[2] for d in data) + 0.09)
    a.grid(axis="x", color="#eeeeee"); a.set_axisbelow(True)
ax[0].set_yticks(range(len(M))); ax[0].set_yticklabels(M)
fig.suptitle("Test seti, hybrid retriever: nokta = tahmin, çizgi = %95 bootstrap GA", fontsize=9, color=MUTED, y=1.02)
save(fig, "fig_main_comparison")

# 2. Özellik grubu ablasyonu (LR)
stages = ["Top-1\nskor", "+ skor\ndağılımı", "+ kanun\ntutarlılığı", "+ sorgu-doküman\nörtüşmesi", "+ yöntemler\narası uyum"]
a_all = [0.835, 0.851, 0.856, 0.866, 0.870]; a_mis = [0.777, 0.806, 0.803, 0.823, 0.830]
fig, ax = plt.subplots(figsize=(6.4, 3.4)); x = np.arange(5)
ax.plot(x, a_all, "-o", color=BLUE, lw=2, ms=7, mec="white", mew=1.5)
ax.plot(x, a_mis, "-o", color=ORANGE, lw=2, ms=7, mec="white", mew=1.5)
for xi, v in zip(x, a_all): ax.text(xi, v + 0.007, f"{v:.3f}", ha="center", fontsize=8.5)
for xi, v in zip(x, a_mis): ax.text(xi, v - 0.016, f"{v:.3f}", ha="center", fontsize=8.5)
ax.text(4.12, a_all[-1], "Tümü", color=BLUE, va="center", fontsize=9)
ax.text(4.12, a_mis[-1], "Yalnızca misleading\nnegatifleri", color=ORANGE, va="center", fontsize=9)
ax.set_xticks(x); ax.set_xticklabels(stages, fontsize=8.5); ax.set_ylabel("AUROC (test)"); ax.set_ylim(0.74, 0.90); ax.set_xlim(-0.3, 5.1)
ax.grid(axis="y", color="#eeeeee"); ax.set_axisbelow(True)
save(fig, "fig_ablation")

# 3. Leave-statute-out CV
folds = {"Logistic regression": [0.868, 0.828, 0.817, 0.844], "Gradient boosting": [0.865, 0.835, 0.815, 0.849],
         "Top-1 eşiği": [0.827, 0.778, 0.752, 0.799]}
cols = {"Logistic regression": BLUE, "Gradient boosting": "#00b894", "Top-1 eşiği": GRAY}
fig, ax = plt.subplots(figsize=(5.6, 3.3)); x = np.arange(4)
for k, v in folds.items():
    ax.plot(x, v, "-o", color=cols[k], lw=1.8, ms=6, mec="white", mew=1.2)
    ax.text(3.08, v[-1], k, color=cols[k], va="center", fontsize=9)
ax.set_xticks(x); ax.set_xticklabels([f"Fold {i}" for i in range(4)]); ax.set_xlim(-0.2, 4.4)
ax.set_ylabel("AUROC"); ax.set_ylim(0.72, 0.90); ax.grid(axis="y", color="#eeeeee"); ax.set_axisbelow(True)
ax.set_title("Kanun bazlı 4 katlı çapraz doğrulama", loc="left", fontsize=10.5)
save(fig, "fig_leave_statute_out")

# 4. FAR hedefi: coverage ve gerçekleşen FAR
tg = [0.05, 0.10, 0.20]; far = [0.027, 0.063, 0.140]; cv = [0.375, 0.528, 0.718]
fig, ax = plt.subplots(figsize=(4.6, 3.4))
ax.plot(far, cv, "-o", color=BLUE, lw=2, ms=8, mec="white", mew=1.5)
for f, c, t in zip(far, cv, tg): ax.text(f + 0.006, c - 0.025, f"hedef {t:.2f}", fontsize=8.5)
ax.set_xlabel("Gerçekleşen FAR (test)"); ax.set_ylabel("Coverage"); ax.set_xlim(0, 0.19); ax.set_ylim(0.3, 0.8)
ax.grid(color="#eeeeee"); ax.set_axisbelow(True)
ax.set_title("Çalışma noktası: coverage ve yanlış kabul", loc="left", fontsize=10.5)
save(fig, "fig_operating_points")

# 5. Forum kalibrasyonu (Wilson %95 GA, dilim başına n=20)
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, c - h, c + h
ks = [1, 2, 2, 5, 3]; ms = [0.072, 0.112, 0.143, 0.199, 0.386]
fig, ax = plt.subplots(figsize=(5.2, 3.4))
for i, (k, m) in enumerate(zip(ks, ms)):
    p, lo, hi = wilson(k, 20)
    ax.plot([i, i], [lo, hi], color=ORANGE, lw=2, solid_capstyle="round")
    ax.plot(i, p, "o", color=ORANGE, ms=8, mec="white", mew=1.5); ax.text(i + 0.12, p, f"{p:.2f}", va="center", fontsize=9)
ax.set_xticks(range(5)); ax.set_xticklabels([f"{i+1}\n(skor {m:.2f})" for i, m in enumerate(ms)], fontsize=8.5)
ax.set_xlabel("Skor dilimi (düşükten yükseğe)"); ax.set_ylabel("Elle etiketli 'kanıt yeterli' oranı"); ax.set_ylim(0, 0.7)
ax.grid(axis="y", color="#eeeeee"); ax.set_axisbelow(True)
ax.set_title("Forum: skor ve gerçek yeterlilik (n=20/dilim, %95 Wilson)", loc="left", fontsize=10)
save(fig, "fig_forum_calibration")
print("tamam")

"""Combine the saved charts and tables in this folder into all_results.png. Uses only saved outputs."""
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import pandas as pd

r = str(__import__("pathlib").Path(__file__).parent) + "/"
summary = pd.read_csv(r + "summary.csv")
comparison = pd.read_csv(r + "comparison.csv")

fig = plt.figure(figsize=(16, 15))
grid = fig.add_gridspec(3, 2, width_ratios=[1.35, 1], height_ratios=[1.1, 0.8, 0.9])

for spot, file, title in [(grid[0, 0], "dice_bar_chart.png", "A. Mean test Dice per condition"),
                          (grid[1, 0], "training_curves.png", "B. Training progress")]:
    ax = fig.add_subplot(spot)
    ax.imshow(mpimg.imread(r + file))
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold")
    ax.axis("off")

ax = fig.add_subplot(grid[2, 0])
ax.axis("off")
ax.set_title("C. Numbers (15 test scans)", loc="left", fontsize=13, fontweight="bold")
p = comparison["Wilcoxon p"].map(lambda v: "< 0.001" if v < 0.001 else f"{v:.3f}")
rows = [[m, f"{bm:.3f} ± {bs:.3f}", f"{dm:.3f} ± {ds:.3f}", f"{c:+.3f}".replace("-0.000", "+0.000"),
         f"{b} / {w}", pv]
        for (m, bm, bs, dm, ds), c, b, w, pv in zip(summary.values.tolist(),
                                                    comparison.iloc[:, 1], comparison["Scans better"],
                                                    comparison["Scans worse"], p)]
table = ax.table(cellText=rows, colLabels=["Missing type", "Baseline", "Random hiding",
                                           "Change", "Better / worse", "Wilcoxon p"],
                 loc="upper center", cellLoc="center")
table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1, 1.8)

ax = fig.add_subplot(grid[:, 1])
ax.imshow(mpimg.imread(r + "worst_cases.png"))
ax.set_title("D. Worst test scans", loc="left", fontsize=13, fontweight="bold")
ax.axis("off")

fig.suptitle("Brain tumour U-Net with one MRI type missing: baseline vs random hiding (one CPU run, seed 42)",
             fontsize=15, y=1.02)
plt.tight_layout()
plt.savefig(r + "all_results.png", dpi=110, bbox_inches="tight")

"""Figure 2 du data paper : nombre d'avis publiés par année (TP_pets)."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

RACINE = Path(__file__).resolve().parents[3]
FIGURES = Path(__file__).resolve().parents[1] / "figures"
FIGURES.mkdir(exist_ok=True)

df = pd.read_csv(RACINE / "1_base" / "version_publique" / "TP_pets_reviews_public.csv", usecols=["published"])
annees = df["published"].dropna().astype(str).str[-4:].astype(int)  # 1 avis sans date exclu
n = annees.value_counts().sort_index()
n.rename_axis("annee").rename("nb_avis").to_csv(FIGURES / "figure2_avis_par_an.csv")

plt.rcParams.update({"font.family": "Arial", "font.size": 10})
BLEU, TXT, TXT2 = "#257de0", "#191919", "#666666"
fig, ax = plt.subplots(figsize=(7, 3.6), dpi=300)
bars = ax.bar(n.index, n.values, width=0.78, color=BLEU, edgecolor="white", linewidth=1)
for x, v in zip(n.index, n.values):
    ax.text(x, v + n.max() * 0.015, f"{v:,}".replace(",", " "),
            ha="center", va="bottom", fontsize=7.5, color=TXT)
ax.set_xticks(n.index)
ax.set_xticklabels([f"{a}*" if a == 2023 else str(a) for a in n.index], color=TXT2)
ax.set_ylabel("Nombre d'avis", color=TXT2)
ax.yaxis.set_major_formatter(lambda v, p: f"{int(v):,}".replace(",", " "))
ax.tick_params(colors=TXT2, length=0)
ax.grid(axis="y", color="#e5e5e5", linewidth=0.6)
ax.set_axisbelow(True)
for s in ["top", "right", "left"]:
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#bbbbbb")
fig.text(0.01, 0.01, "* 2023 : collecte arrêtée le 22 novembre 2023.  Source : base TP_pets (N = "
         + f"{n.sum():,}".replace(",", " ") + " avis).", fontsize=7.5, color=TXT2)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(FIGURES / "figure2_avis_par_an.png", dpi=300)
fig.savefig(FIGURES / "figure2_avis_par_an.svg")
print(n.to_string()); print("total", n.sum())

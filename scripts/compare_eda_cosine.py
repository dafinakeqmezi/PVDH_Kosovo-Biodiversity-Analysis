"""Compare municipality cosine similarities with the project's Jaccard matrix."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist, squareform
from scipy.stats import spearmanr
from sklearn.metrics.pairwise import cosine_similarity


ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
ATOL = 1e-12
VARIANTS = {
    "cosine_binare": "Prania binare",
    "cosine_log1p": "Numrat me log1p",
    "cosine_numra": "Numrat origjinalë",
}
EXAMPLE_PAIRS = [
    ("Fushë Kosovë", "Graçanicë"),
    ("Podujevë", "Viti"),
]


def cosine_numpy(values):
    norms = np.linalg.norm(values, axis=1, keepdims=True)
    normalized = np.divide(values, norms, out=np.zeros_like(values, dtype=float), where=norms > 0)
    return normalized @ normalized.T


def load_profiles():
    occurrences = pd.read_csv(ROOT / "processed/biodiversity_features.csv",
                              usecols=["municipality_sq", "species"])
    counts = pd.crosstab(occurrences["municipality_sq"], occurrences["species"])
    jaccard = pd.read_csv(REPORTS / "eda_jaccard.csv", index_col=0)
    if (not jaccard.index.is_unique or not jaccard.columns.is_unique
            or set(jaccard.index) != set(counts.index)
            or set(jaccard.columns) != set(counts.index)):
        raise ValueError("Municipality labels must match the saved Jaccard matrix.")
    counts = counts.loc[jaccard.index]
    jaccard = jaccard.loc[counts.index, counts.index]
    if counts.shape != (38, 4095):
        raise ValueError(f"Expected a 38 × 4095 municipality–species table, got {counts.shape}.")
    np.testing.assert_allclose(
        jaccard.to_numpy(), 1 - squareform(pdist(counts.to_numpy(dtype=bool), "jaccard")),
        rtol=0, atol=ATOL,
    )
    return counts, jaccard


def compare_pairs(counts, jaccard):
    raw = counts.to_numpy(dtype=float)
    profiles = {
        "cosine_binare": raw > 0,
        "cosine_log1p": np.log1p(raw),
        "cosine_numra": raw,
    }
    a, b = np.triu_indices(len(counts), k=1)
    names = counts.index.to_numpy()
    pairs = pd.DataFrame({
        "komuna_a": names[a], "komuna_b": names[b],
        "jaccard": jaccard.to_numpy()[a, b],
    })
    matrices, correlations = {}, {}
    for name, profile in profiles.items():
        similarity = cosine_numpy(profile)
        np.testing.assert_allclose(similarity, cosine_similarity(profile), rtol=0, atol=ATOL)
        matrices[name] = similarity
        pairs[name] = similarity[a, b]
        correlations[name] = float(spearmanr(pairs["jaccard"], pairs[name]).statistic)
    return pairs, matrices, correlations


def pair_scores(pairs, first, second):
    direct = pairs["komuna_a"].eq(first) & pairs["komuna_b"].eq(second)
    reverse = pairs["komuna_a"].eq(second) & pairs["komuna_b"].eq(first)
    return pairs.loc[direct | reverse].iloc[0]


BLUE, NAVY, INK, MUTED, GRID, SURFACE = "#2a78d6", "#0d366b", "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
FIGURE_STYLE = {
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
    "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
    "font.size": 9, "axes.titlesize": 9.5, "axes.titlelocation": "left",
}


def plot_comparisons(pairs, correlations):
    with plt.rc_context(FIGURE_STYLE):
        fig, axes = plt.subplots(1, 3, figsize=(12.8, 4.3), sharex=True, sharey=True, layout="constrained")
        fig.suptitle("Ngjashmëria cosine kundrejt Jaccard-it për 703 çifte komunash",
                     x=0.01, ha="left", fontsize=11, fontweight="bold")
        for ax, (name, label) in zip(axes, VARIANTS.items(), strict=True):
            ax.scatter(pairs["jaccard"], pairs[name], s=15, alpha=0.7, color=BLUE, edgecolors="none")
            ax.set(title=f"{label}  |  ρ = {correlations[name]:.3f}", xlabel="Ngjashmëria Jaccard (0 deri 1)",
                   ylim=(-0.025, 1.0))
        axes[0].set_ylabel("Ngjashmëria cosine (0 deri 1)")
        for position, ((first, second), offset) in enumerate(
            zip(EXAMPLE_PAIRS, [(-8, -20), (9, -20)], strict=True)
        ):
            row = pair_scores(pairs, first, second)
            axes[-1].scatter(row["jaccard"], row["cosine_numra"], s=30, color=NAVY, zorder=3,
                             label="Çiftet e shembullit" if position == 0 else None)
            axes[-1].annotate(
                f"{first}–{second}", (row["jaccard"], row["cosine_numra"]),
                xytext=offset, textcoords="offset points", fontsize=8,
                ha="right" if offset[0] < 0 else "left", color=NAVY,
            )
        axes[-1].legend(frameon=False, loc="upper center")
        fig.savefig(REPORTS / "figures/06_cosine.png", dpi=160)
        plt.close(fig)


def write_report(counts, pairs, correlations):
    table = [
        f"| {label} | {correlations[name]:.3f} |" for name, label in VARIANTS.items()
    ]
    examples = []
    for first, second in EXAMPLE_PAIRS:
        row = pair_scores(pairs, first, second)
        values = [f"{row[name]:.3f}" for name in ["jaccard", *VARIANTS]]
        examples.append(f"| {first} – {second} | " + " | ".join(values) + " |")
    strongest = {
        name: frozenset(pairs.loc[pairs[name].idxmax(), ["komuna_a", "komuna_b"]])
        for name in ["jaccard", *VARIANTS]
    }
    best = "Fushë Kosovë–Graçanicë"
    if all(pair == frozenset(EXAMPLE_PAIRS[0]) for pair in strongest.values()):
        top_sentence = f"Çifti me ngjashmërinë më të lartë në të katër masat ishte **{best}**."
    else:
        top_sentence = "Renditjet dhe pikët e plota janë në tabelën e çifteve."
    frequent_pair = counts.loc[list(EXAMPLE_PAIRS[1])]
    contributions = frequent_pair.iloc[0] * frequent_pair.iloc[1]
    most_influential = contributions.idxmax()
    highest_share = float(contributions.loc[most_influential] / contributions.sum())

    report = f"""# Ngjashmëria cosine mes komunave

Krahasimi përdor {len(counts)} komuna, {counts.shape[1]:,} specie dhe {len(pairs)} çifte. Cosine llogaritet si prodhim skalar i vektorëve të normalizuar. Të tria matricat e NumPy-t përputheshin me `sklearn.metrics.pairwise.cosine_similarity` brenda tolerancës absolute {ATOL:g}. Matrica e ruajtur e Jaccard-it u verifikua nga e njëjta matricë e pranisë së specieve. [Matrica Jaccard](eda_jaccard.csv) · [Tabela e 703 çifteve](eda_cosine_cifte.csv)

## Pajtimi i renditjeve

| Hyrja për cosine | Spearman ρ me Jaccard |
| --- | ---: |
{chr(10).join(table)}

{top_sentence} [Grafiku i krahasimit](figures/06_cosine.png)

| Çifti | Jaccard | Cosine binare | Cosine log1p | Cosine me numra |
| --- | ---: | ---: | ---: | ---: |
{chr(10).join(examples)}

Te Podujeva dhe Vitia, *{most_influential}* jep {highest_share:.1%} të prodhimit skalar mbi numrat origjinalë. Regjistrimet e shumta të një specieje ndikojnë fort në drejtimin e të dy vektorëve, edhe kur pjesa e specieve të përbashkëta është e vogël. Transformimi `log1p` zbut peshën e numrave të mëdhenj.

## Vendimi

Për krahasimin e përbërjes së regjistruar të specieve mbahet varianti binar. Çdo specie e regjistruar ka një peshë të barabartë përpara normalizimit dhe renditja ka pajtimin më të lartë me Jaccard. Matrica 38 × 38 për këtë variant ruhet te `eda_cosine.csv`. Variantet me numra dhe `log1p` mbeten në tabelën e çifteve për krahasim. [Matrica cosine binare](eda_cosine.csv)

## Dokumentimi i detyrës

- **Input** — `municipality_sq` dhe `species` nga `processed/biodiversity_features.csv`, si dhe matrica e ngjashmërisë Jaccard.
- **Çka u bë** — u llogaritën tri variante të cosine me NumPy dhe scikit-learn dhe u krahasuan renditjet me Spearman.
- **Rreshta para / pas** — {len(counts)} / {len(counts)} komuna dhe {len(pairs)} çifte të krahasuara.
- **Pse u bë** — për të matur sa ndikon forma e numërimeve në ngjashmërinë e komunave.
- **Output** — matrica binare, tabela e çifteve dhe figura. Riekzekutimi bëhet me `python scripts/compare_eda_cosine.py`.
- **Commit** — `Compare municipality cosine similarities with Jaccard`.
"""
    (REPORTS / "eda_cosine.md").write_text(report, encoding="utf-8")


def main():
    counts, jaccard = load_profiles()
    pairs, matrices, correlations = compare_pairs(counts, jaccard)
    pd.DataFrame(matrices["cosine_binare"], index=counts.index, columns=counts.index).to_csv(
        REPORTS / "eda_cosine.csv", index_label="komuna",
    )
    pairs.to_csv(REPORTS / "eda_cosine_cifte.csv", index=False)
    plot_comparisons(pairs, correlations)
    write_report(counts, pairs, correlations)


if __name__ == "__main__":
    main()

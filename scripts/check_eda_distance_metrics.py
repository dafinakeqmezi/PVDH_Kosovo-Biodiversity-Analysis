"""Check the metric properties of the municipality distances used in notebook 06."""

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist, squareform
from sklearn.preprocessing import StandardScaler


ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "processed"
REPORTS = ROOT / "reports"
ATOL = 1e-10
TAXON_GROUPS = ("Zogj", "Insekte", "Bimë", "Kërpudha", "Tjera", "E panjohur")


def municipality_profiles(names):
    municipalities = pd.read_csv(PROCESSED / "agg_municipality_v2.csv")
    taxon = pd.read_csv(PROCESSED / "agg_municipality_taxon_v2.csv")
    profile = municipalities.merge(taxon, on=["komuna", "rajoni"], validate="one_to_one")
    profile = profile.set_index("komuna").loc[names]
    threatened_percent = profile["specie_te_kercenuara"].div(profile["specie_unike"]).mul(100)
    effort = profile[["regjistrime", "specie_unike", "specie_per_km2",
                      "regjistrime_per_1000_banore"]].assign(pct_kercenuara=threatened_percent)
    counts = profile[[f"regjistrime_{group}" for group in TAXON_GROUPS]]
    proportions = counts.div(counts.sum(axis=1), axis=0)

    # The PCA section of notebook 06 standardizes five log1p effort features
    # and six taxon proportions before computing PCA and the distances.
    effort_z = StandardScaler().fit_transform(np.log1p(effort.to_numpy(dtype=float)))
    proportions_z = (proportions - proportions.mean()) / proportions.std(ddof=0)
    return np.column_stack([effort_z, proportions_z.to_numpy()])


def read_matrix(filename, names=None):
    frame = pd.read_csv(REPORTS / filename, index_col=0)
    if not frame.index.is_unique or not frame.columns.is_unique:
        raise ValueError(f"Duplicate municipality in {filename}")
    if names is None:
        names = frame.index
    if set(frame.index) != set(names) or set(frame.columns) != set(names):
        raise ValueError(f"Municipality labels differ in {filename}")
    return names, frame.loc[names, names].to_numpy(dtype=float)


def municipality_distances():
    names, l2 = read_matrix("eda_distancat_l2.csv")
    _, l1 = read_matrix("eda_distancat_l1.csv", names)
    _, linf = read_matrix("eda_distancat_linf.csv", names)
    _, jaccard_similarity = read_matrix("eda_jaccard.csv", names)
    if len(names) != 38:
        raise ValueError(f"Expected 38 municipalities, found {len(names)}.")

    profiles = municipality_profiles(names)
    for saved, metric in [(l1, "cityblock"), (l2, "euclidean"), (linf, "chebyshev")]:
        np.testing.assert_allclose(saved, squareform(pdist(profiles, metric)), rtol=0, atol=ATOL)

    occurrences = pd.read_csv(PROCESSED / "biodiversity_features.csv",
                              usecols=["municipality_sq", "species"])
    presence = pd.crosstab(occurrences["municipality_sq"], occurrences["species"])
    binary = presence.loc[names].to_numpy(dtype=bool)
    jaccard = 1 - jaccard_similarity
    smc_distance = squareform(pdist(binary, "hamming"))
    np.testing.assert_allclose(jaccard, squareform(pdist(binary, "jaccard")), rtol=0, atol=ATOL)

    saved_pairs = pd.read_csv(REPORTS / "eda_smc_jaccard.csv")
    first, second = saved_pairs["cifti"].str.split(" – ", n=1, expand=True).to_numpy().T
    a, b = names.get_indexer(first), names.get_indexer(second)
    expected_pairs = len(names) * (len(names) - 1) // 2
    pair_keys = {tuple(sorted((i, j))) for i, j in zip(a, b, strict=True)}
    if ((a < 0) | (b < 0) | (a == b)).any():
        raise ValueError("Invalid municipality pair in the saved SMC table.")
    if len(pair_keys) != expected_pairs or len(saved_pairs) != expected_pairs:
        raise ValueError("The saved SMC table must contain each municipality pair once.")
    np.testing.assert_allclose(smc_distance[a, b], 1 - saved_pairs["smc"], rtol=0, atol=ATOL)

    return names, binary.shape[1], {
        "Manhattan (L1)": l1,
        "Euklidiane (L2)": l2,
        "Chebyshev (L∞)": linf,
        "Distanca Jaccard": jaccard,
        "1 − SMC": smc_distance,
        "L2 në katror": l2**2,
        "1 − cosine": squareform(pdist(profiles, "cosine")),
        "1 − Pearson": squareform(pdist(profiles, "correlation")),
    }


def inspect_metric(matrix):
    if not np.isfinite(matrix).all():
        raise ValueError("A distance matrix contains NaN or infinite values.")
    off_diagonal = ~np.eye(len(matrix), dtype=bool)
    # Axes represent (a, b, c) in the inequality d(a, c) <= d(a, b) + d(b, c).
    triangle_gap = matrix[:, None, :] - (matrix[:, :, None] + matrix[None, :, :])
    return (
        bool(np.allclose(matrix, matrix.T, rtol=0, atol=ATOL)),
        bool(np.allclose(np.diag(matrix), 0, rtol=0, atol=ATOL)),
        bool((matrix >= -ATOL).all() and (matrix[off_diagonal] > ATOL).all()),
        int(np.count_nonzero(triangle_gap > ATOL)),
        np.unravel_index(triangle_gap.argmax(), triangle_gap.shape),
    )


def write_report(names, n_species, distances, checks):
    results = []
    for name, (symmetric, zero_diagonal, positive, violations, _) in checks.items():
        is_metric = symmetric and zero_diagonal and positive and violations == 0
        labels = ["Po" if passed else "Jo" for passed in (symmetric, zero_diagonal, positive, is_metric)]
        results.append(f"| {name} | {labels[0]} | {labels[1]} | {labels[2]} | {violations:,} | {labels[3]} |")

    squared = distances["L2 në katror"]
    a, b, c = checks["L2 në katror"][-1]
    ab, bc, ac = squared[a, b], squared[b, c], squared[a, c]
    example = (
        f"Distanca nga **{names[a]}** në **{names[c]}** është {ac:.3f}. "
        f"Nëpërmjet **{names[b]}**, vlerat në katror janë {ab:.3f} dhe {bc:.3f}, "
        f"me shumë {ab + bc:.3f}. Vlera direkte e tejkalon këtë shumë. "
        f"Para ngritjes në katror, distanca direkte L2 është {np.sqrt(ac):.3f} "
        f"dhe dy segmentet kanë shumë {np.sqrt(ab) + np.sqrt(bc):.3f}."
    )
    report = f"""# Vetitë metrike të distancave mes komunave

U kontrolluan 8 masa mbi matricat {len(names)} × {len(names)}. Distancat L1, L2 dhe L∞ u krahasuan me rillogaritjen mbi 11 vetitë e standardizuara të përdorura para PCA-së në notebook-un 06. I njëjti profil u përdor për L2 në katror, 1 − cosine dhe 1 − Pearson. Distanca Jaccard dhe 1 − SMC bazohen në matricën binare të pranisë së {n_species:,} specieve. Vlerat e ruajtura të të dyja masave u verifikuan me rillogaritje. [Distancat](eda_distancat.md) · [Profilet e PCA-së](eda_pca.md) · [Jaccard](eda_jaccard.csv) · [SMC](eda_smc_jaccard.csv)

NumPy kontrolloi të gjitha {len(names)**3:,} treshet e renditura (a, b, c) me broadcasting. Një shkelje numërohet kur d(a, c) − [d(a, b) + d(b, c)] > 10⁻¹⁰. Kolona e pozitivitetit kërkon vlera jonegative në gjithë matricën dhe distancë pozitive mes komunave të ndryshme. Kolona e fundit përshkruan rezultatin në matricën e kontrolluar.

| Masa | Simetrike | Diagonalja 0 | Pozitive | Shkelje të trekëndëshit | Metrikë në këtë matricë? |
| --- | --- | --- | --- | ---: | --- |
{chr(10).join(results)}

## Shembull nga L2 në katror

{example}

L1, L2, L∞, Jaccard dhe 1 − SMC i plotësuan kushtet në të dhënat e kontrolluara. 1 − SMC është distanca Hamming e normalizuar për profile binare të së njëjtës gjatësi. Tre masat e tjera shkelën mosbarazimin e trekëndëshit në këto profile.

## Dokumentimi i detyrës

- **Input** — matricat L1, L2, L∞ dhe Jaccard, tabela SMC, agregatet komunale dhe regjistrimet e specieve.
- **Çka u bë** — u rillogaritën masat dhe u kontrolluan simetria, diagonalja, pozitiviteti dhe çdo treshe komunash.
- **Rreshta para / pas** — {len(names)} / {len(names)} komuna. Për çdo masë u kontrolluan {len(names)**3:,} treshe.
- **Pse u bë** — për të përcaktuar cilat masa sillen si distanca metrike në profilet e përdorura për eksplorim.
- **Output** — kjo tabelë dhe shembulli i një shkeljeje. Riekzekutimi bëhet me `python scripts/check_eda_distance_metrics.py`.
- **Commit** — `Check metric properties of municipality distances`.
"""
    (REPORTS / "eda_vetite_e_distances.md").write_text(report, encoding="utf-8")


def main():
    names, n_species, distances = municipality_distances()
    checks = {name: inspect_metric(matrix) for name, matrix in distances.items()}
    write_report(names, n_species, distances, checks)


if __name__ == "__main__":
    main()

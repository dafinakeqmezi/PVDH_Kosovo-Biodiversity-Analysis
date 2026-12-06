"""Compare the EDA of notebook 06 before and after outlier handling.

Before: reports/*.csv from biodiversity_features.csv.
After: reports/eda_final/*.csv, written by notebook 06 with EDA_SOURCE=final on biodiversity_final.csv.

Run notebook 06 with EDA_SOURCE=final first, then this script. It writes reports/eda_final.md and
reports/eda_final_diferencat.csv, and removes the files in reports/eda_final/ that are identical to the
ones in reports/ (CSV within 1e-9, text and figures byte for byte), so only the files that changed stay.
"""

from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
FINAL_DIR = REPORTS / "eda_final"
FEATURES = ROOT / "processed" / "biodiversity_features.csv"
FINAL = ROOT / "processed" / "biodiversity_final.csv"
ATOL = 1e-9
SUMMARY_STATS = ["count", "mean", "median", "std", "min", "max", "q1", "q3", "iqr", "skewness", "kurtosis", "cv"]
EFFECT = {"epsilon": (0.01, 0.06, 0.14), "r": (0.10, 0.30, 0.50)}


def numeric_summary(frame, columns):
    rows = []
    for column in columns:
        values = pd.to_numeric(frame[column], errors="coerce").dropna()
        q1, q3 = values.quantile([0.25, 0.75])
        mean, std = values.mean(), values.std(ddof=1)
        rows.append({
            "kolona": column, "count": len(values), "mean": mean, "median": values.median(), "std": std,
            "min": values.min(), "max": values.max(), "q1": q1, "q3": q3, "iqr": q3 - q1,
            "skewness": values.skew(), "kurtosis": values.kurt(), "cv": std / mean if mean != 0 else np.nan,
        })
    return pd.DataFrame(rows)


def is_number(series):
    return pd.api.types.is_numeric_dtype(series) and not pd.api.types.is_bool_dtype(series)


def changed_cells(name, before, after):
    if before.shape != after.shape or list(before.columns) != list(after.columns):
        raise ValueError(f"{name}: the two outputs do not have the same shape and columns.")
    keys = [column for column in before.columns if not is_number(before[column]) and before[column].equals(after[column])]
    rows = []
    for column in before.columns:
        if column in keys:
            continue
        if is_number(before[column]):
            old = before[column].to_numpy(dtype=float)
            new = after[column].to_numpy(dtype=float)
            same = np.isclose(old, new, rtol=ATOL, atol=ATOL, equal_nan=True)
        else:
            old, new = before[column].to_numpy(dtype=object), after[column].to_numpy(dtype=object)
            same = np.array([(a == b) or (pd.isna(a) and pd.isna(b)) for a, b in zip(old, new)])
        for position in np.nonzero(~same)[0]:
            label = " | ".join(str(before[key].iloc[position]) for key in keys) or f"rreshti {position + 1}"
            numeric = is_number(before[column])
            rows.append({
                "skedari": name, "rreshti": label, "kolona": column, "para": old[position], "pas": new[position],
                "diferenca": float(new[position] - old[position]) if numeric else np.nan,
            })
    return rows


def effect_label(value, kind):
    small, medium, large = EFFECT[kind]
    size = abs(value)
    if size < small:
        return "e papërfillshme"
    if size < medium:
        return "e vogël"
    if size < large:
        return "mesatare"
    return "e fortë"


def number(value, digits=3):
    if pd.isna(value):
        return "–"
    value = float(value)
    if round(value, digits) == 0:
        value = 0.0
    return f"{value:,.{digits}f}"


def main():
    saved = pd.read_csv(REPORTS / "eda_numerike.csv")
    columns = saved["kolona"].tolist()
    before_data = pd.read_csv(FEATURES, low_memory=False)
    after_data = pd.read_csv(FINAL, low_memory=False)
    if not before_data["gbifID"].equals(after_data["gbifID"]):
        raise ValueError("The two datasets do not have the same rows in the same order.")

    recomputed = numeric_summary(before_data, columns)
    if not np.allclose(
        recomputed[SUMMARY_STATS].to_numpy(dtype=float), saved[SUMMARY_STATS].to_numpy(dtype=float),
        rtol=1e-9, atol=1e-9, equal_nan=True,
    ):
        raise ValueError("The recomputed summary on biodiversity_features.csv does not match reports/eda_numerike.csv.")
    final_summary = numeric_summary(after_data, columns)
    FINAL_DIR.mkdir(parents=True, exist_ok=True)
    final_summary.to_csv(FINAL_DIR / "eda_numerike.csv", index=False)

    shared = [column for column in before_data.columns if column in after_data.columns]
    new_columns = [column for column in after_data.columns if column not in before_data.columns]
    column_changes = []
    for column in shared:
        if is_number(before_data[column]):
            equal = np.isclose(
                before_data[column].to_numpy(dtype=float), after_data[column].to_numpy(dtype=float),
                rtol=ATOL, atol=ATOL, equal_nan=True,
            )
            equal = pd.Series(equal)
        else:
            equal = (before_data[column].eq(after_data[column])) | (before_data[column].isna() & after_data[column].isna())
        if not equal.all():
            column_changes.append((column, int((~equal).sum())))
    elevation_rows = before_data["elevation"].notna() & after_data["elevation"].isna()
    masked = before_data.loc[elevation_rows, ["gbifID", "elevation", "municipality_sq", "taxon_group"]]
    assert int(elevation_rows.sum()) == 5 and len(masked) == 5
    assert before_data.shape == (46_456, 128) and after_data.shape == (46_456, 138)

    names = sorted(path.name for path in FINAL_DIR.glob("*.csv"))
    if "eda_chi2.csv" not in names:
        raise FileNotFoundError("reports/eda_final/ is incomplete. Run notebook 06 with EDA_SOURCE=final first.")
    all_changes = []
    identical, different = [], []
    for name in names:
        rows = changed_cells(name, pd.read_csv(REPORTS / name), pd.read_csv(FINAL_DIR / name))
        all_changes.extend(rows)
        (different if rows else identical).append(name)
    changes = pd.DataFrame(all_changes, columns=["skedari", "rreshti", "kolona", "para", "pas", "diferenca"])
    changes.to_csv(REPORTS / "eda_final_diferencat.csv", index=False)

    summary_changes = changes[changes["skedari"] == "eda_numerike.csv"]
    changed_summary_columns = sorted(set(summary_changes["rreshti"]))
    assert changed_summary_columns == ["elevation"], changed_summary_columns
    numeric_table = final_summary.set_index("kolona").loc["elevation"]
    numeric_before = recomputed.set_index("kolona").loc["elevation"]
    summary_lines = [
        f"| `{stat}` | {number(numeric_before[stat], digits)} | {number(numeric_table[stat], digits)} | {number(numeric_table[stat] - numeric_before[stat], digits)} |"
        for stat, digits in ((stat, 0 if stat == "count" else 3) for stat in SUMMARY_STATS)
    ]

    def pick(name, **match):
        before, after = pd.read_csv(REPORTS / name), pd.read_csv(FINAL_DIR / name)
        for key, value in match.items():
            before, after = before[before[key] == value], after[after[key] == value]
        assert len(before) == 1 and len(after) == 1, (name, match)
        return before.iloc[0], after.iloc[0]

    normality = pick("eda_normaliteti.csv", kolona="elevation")
    normality_all = [pd.read_csv(path) for path in (REPORTS / "eda_normaliteti.csv", FINAL_DIR / "eda_normaliteti.csv")]
    tested = [frame[frame["shenim"].isna()] for frame in normality_all]
    assert tested[0]["refuzohet_normaliteti"].tolist() == tested[1]["refuzohet_normaliteti"].tolist()
    rejected_count = (int(tested[0]["refuzohet_normaliteti"].sum()), len(tested[0]))

    diff_before, diff_after = pd.read_csv(REPORTS / "eda_diferencat.csv"), pd.read_csv(FINAL_DIR / "eda_diferencat.csv")
    assert len(diff_before) == len(diff_after) == 4
    assert (diff_before[["testi", "grupet"]].equals(diff_after[["testi", "grupet"]]))
    dunn_before, dunn_after = pd.read_csv(REPORTS / "eda_dunn.csv"), pd.read_csv(FINAL_DIR / "eda_dunn.csv")
    boxcox = pick("eda_boxcox.csv", kolona="elevation")

    labels_same = diff_before["forca"].equals(diff_after["forca"])
    dunn_same = all(
        effect_label(a, "r") == effect_label(b, "r") for a, b in zip(dunn_before["r"], dunn_after["r"])
    )
    small_p = (
        (diff_before["p"] < 0.001).all() and (diff_after["p"] < 0.001).all()
        and (dunn_before["p_holm"] < 0.001).all() and (dunn_after["p_holm"] < 0.001).all()
    )
    assert labels_same and dunn_same and small_p

    keys = ["niveli", "metoda", "kolona_a", "kolona_b"]
    corr_before, corr_after = pd.read_csv(REPORTS / "eda_korrelacioni.csv"), pd.read_csv(FINAL_DIR / "eda_korrelacioni.csv")
    merged = corr_before.merge(corr_after, on=keys, suffixes=("_para", "_pas"))
    merged["diferenca"] = merged["koeficienti_pas"] - merged["koeficienti_para"]
    corr_changed = merged[merged["diferenca"].abs() > ATOL]
    assert (corr_changed["kolona_a"].eq("elevation") | corr_changed["kolona_b"].eq("elevation")).all()
    assert (np.sign(corr_changed["koeficienti_para"]) == np.sign(corr_changed["koeficienti_pas"])).all()
    corr_pairs = sorted({f"{r.kolona_a} × {r.kolona_b}" for r in corr_changed.itertuples()})
    max_by_method = corr_changed.groupby("metoda")["diferenca"].apply(lambda s: s.abs().max())
    top = corr_changed[corr_changed["metoda"] == "pearson"].reindex(
        corr_changed[corr_changed["metoda"] == "pearson"]["diferenca"].abs().sort_values(ascending=False).index
    ).iloc[0]

    main_lines = []

    def add(analysis, statistic, before, after, digits=3):
        main_lines.append(
            f"| {analysis} | {statistic} | {number(before, digits)} | {number(after, digits)} | {number(after - before, digits)} |"
        )

    add("Normaliteti, `elevation`", "n", normality[0]["n"], normality[1]["n"], 0)
    add("Normaliteti, `elevation`", "skewness", normality[0]["skewness"], normality[1]["skewness"])
    kw_b, kw_a = diff_before.iloc[0], diff_after.iloc[0]
    add("Kruskal-Wallis", "n", kw_b["n"], kw_a["n"], 0)
    add("Kruskal-Wallis", "H", kw_b["statistika"], kw_a["statistika"], 1)
    add("Kruskal-Wallis", "ε²", kw_b["efekti"], kw_a["efekti"])
    for index in range(len(dunn_before)):
        pair_b, pair_a = dunn_before.iloc[index], dunn_after.iloc[index]
        assert (pair_b["a"], pair_b["b"]) == (pair_a["a"], pair_a["b"])
        add(f"Dunn, {pair_b['a']} kundrejt {pair_b['b']}", "r", pair_b["r"], pair_a["r"])
    for index in range(1, 4):
        test_b, test_a = diff_before.iloc[index], diff_after.iloc[index]
        label = f"Mann-Whitney, {test_b['grupet']}"
        add(label, "n", test_b["n"], test_a["n"], 0)
        add(label, "U", test_b["statistika"], test_a["statistika"], 0)
        add(label, "r", test_b["efekti"], test_a["efekti"])
    for column, name in (("origjinale", "skewness origjinal"), ("log1p", "skewness log1p"), ("boxcox", "skewness Box-Cox"), ("lambda_boxcox", "λ Box-Cox")):
        add("Box-Cox, `elevation`", name, boxcox[0][column], boxcox[1][column])
    main_lines += [
        f"| Korrelacioni, `{top['kolona_a']}` × `{top['kolona_b']}` | Pearson | {number(top['koeficienti_para'])} | {number(top['koeficienti_pas'])} | {number(top['diferenca'])} |",
    ]

    files_changed_text = ", ".join(f"`{name}`" for name in different if name != "eda_numerike.csv")
    markdown_pairs, markdown_same = [], []
    for name in sorted(path.name for path in FINAL_DIR.glob("*.md")):
        same = (REPORTS / name).exists() and (REPORTS / name).read_bytes() == (FINAL_DIR / name).read_bytes()
        (markdown_same if same else markdown_pairs).append(name)
    figures_changed, figures_same = [], []
    for path in sorted((FINAL_DIR / "figures").glob("*.png")):
        old = REPORTS / "figures" / path.name
        same = old.exists() and old.read_bytes() == path.read_bytes()
        (figures_same if same else figures_changed).append(path.name)
    column_text = ", ".join(f"`{column}` ({count})" for column, count in column_changes)
    masked_text = "; ".join(
        f"{row.municipality_sq} / {row.taxon_group}, {number(row.elevation, 0)} m" for row in masked.itertuples()
    )
    n_csv = len(names)
    same_columns = len(final_summary) - len(changed_summary_columns)

    report = f"""# EDA mbi të dhënat finale

**Autor:** Jeta Syla
**Data:** 06.12.2026

Notebook-u `06_eksplorimi.ipynb` u ri-ekzekutua me `EDA_SOURCE=final` mbi `processed/biodiversity_final.csv` ({after_data.shape[0]:,} rreshta × {after_data.shape[1]} kolona). Para mënjanimit është `processed/biodiversity_features.csv` ({before_data.shape[0]:,} rreshta × {before_data.shape[1]} kolona), me rezultatet e ruajtura te `reports/eda_*.csv`. Rezultatet e reja janë te `reports/eda_final/`. Rezultatet e para mënjanimit nuk u prekën.

## Vendimi

Të dhënat finale e ruajnë të gjithë EDA-n. Asnjë përfundim nuk ndryshon: {rejected_count[0]} nga {rejected_count[1]} kolonat e testuara refuzojnë normalitetin para dhe pas, etiketat e efektit te Kruskal-Wallis, Dunn dhe Mann-Whitney janë të njëjta, dhe asnjë koeficient korrelacioni nuk ndryshon shenjë. Ndryshon vetëm ajo që përdor `elevation`. Nga {n_csv} CSV të krahasuara, {len(identical)} janë identike dhe {len(different)} kanë ndryshime: {files_changed_text}, dhe `eda_numerike.csv`, ku ndryshon vetëm rreshti i `elevation`.

Arsyeja është në skedar. {before_data.shape[0]:,} rreshtat janë të njëjtët dhe në të njëjtin rend. Në {len(column_changes)} kolona ndryshojnë vlera, të gjitha te 5 rreshtat me lartësi të maskuar: {column_text}. Rreshtat janë {masked_text}. Skedari final ka 10 kolona të reja ({", ".join(f"`{column}`" for column in new_columns)}). Ato janë flamuj dhe notebook-u 06 nuk i përdor. Numërimet sipas komunës, rajonit, grupit dhe specieve nuk ndryshojnë, prandaj agregatet v2 vlejnë edhe për skedarin final.

## Statistikat numerike të `elevation`

Përmbledhja numerike u rillogarit mbi të dyja skedarët, me të njëjtat formula si `reports/eda_numerike.csv`. Mbi skedarin e para mënjanimit rillogaritja përputhet me skedarin e ruajtur. {same_columns} nga {len(final_summary)} kolonat e matjes janë identike.

| Statistika | Para | Pas | Diferenca |
| --- | ---: | ---: | ---: |
{chr(10).join(summary_lines)}

## Tabela e diferencave

| Analiza | Statistika | Para | Pas | Diferenca |
| --- | --- | ---: | ---: | ---: |
{chr(10).join(main_lines)}

Koeficientët me `elevation` ndryshojnë te {len(corr_pairs)} çifte ({len(corr_changed)} vlera në tre metodat): {", ".join(f"`{pair}`" for pair in corr_pairs)}. Ndryshimi maksimal është {number(max_by_method['pearson'])} te Pearson, {number(max_by_method['spearman'])} te Spearman dhe {number(max_by_method['kendall'])} te Kendall. Spearman mbetet koeficienti i vendimit.

Të gjitha {len(changes)} vlerat që ndryshojnë janë te `reports/eda_final_diferencat.csv`, me skedarin, rreshtin, kolonën, vlerën para, vlerën pas dhe diferencën.

## Çfarë mbeti identik

Identike, deri në tolerancën 1e-9, janë {len(identical)} CSV: {", ".join(f"`{name}`" for name in identical)}.

Tekstet që ndryshojnë janë {len(markdown_pairs)} nga {len(sorted(FINAL_DIR.glob("*.md")))}: {", ".join(f"`{name}`" for name in markdown_pairs)}. Dy prej tyre ndryshojnë vetëm emrin e skedarit dhe numrin e kolonave të futur në tekst (`eda_chi2.md`, `eksplorimi_plani.md`). Te `eda_ngjashmeria.md` ndryshon vetëm numri i specieve me të paktën një lartësi, nga 1,610 në 1,606; të 176 speciet me të tria atributet mbeten të njëjta. Tre të tjerat (`eda_boxcox.md`, `eda_diferencat.md`, `eda_korrelacioni.md`) ndjekin tabelën e diferencave.

## Kufizimet

- `eda_numerike.csv` e shkruan seksioni 1A i notebook-ut 06, edhe me `EDA_SOURCE=final`. `scripts/compare_eda_final.py` e rillogarit për të dyja skedarët dhe kontrollon që përputhet me `reports/eda_numerike.csv`.
- Agregatet v2 dhe matricat e PCA-së së Pjesës I nuk u rillogaritën. Ato numërojnë rreshta sipas komunës, grupit dhe specieve, dhe këta numra janë të njëjtë.
- Figurat u ri-vizatuan mbi të dhënat finale dhe u krahasuan byte për byte me ato të para mënjanimit. {len(figures_same)} nga {len(figures_same) + len(figures_changed)} janë identike. Ndryshojnë {len(figures_changed)}, të gjitha të lidhura me lartësinë: {", ".join(f"`{name}`" for name in figures_changed)}.
- Te `reports/eda_final/` mbeten vetëm skedarët që ndryshojnë: {len(different)} CSV, {len(markdown_pairs)} tekste dhe {len(figures_changed)} figura. Skedarët identikë u hoqën, sepse janë të njëjtë me ato te `reports/`.
- P-vlerat e Kruskal-Wallis, Dunn (Holm) dhe Mann-Whitney janë nën 0.001 para dhe pas, prandaj nuk futen te tabela.

## Si përsëritet

Notebook-u 06 ekzekutohet i plotë me `EDA_SOURCE=final`, që skedarët të shkruhen te `reports/eda_final/`. Pa këtë ndryshore ai lexon `biodiversity_features.csv` dhe shkruan te `reports/`. Pastaj:

```
python scripts/compare_eda_final.py
```

Skedarët te `processed/` nuk u ndryshuan.
"""
    (REPORTS / "eda_final.md").write_text(report, encoding="utf-8")
    for name in identical + markdown_same:
        (FINAL_DIR / name).unlink()
    for name in figures_same:
        (FINAL_DIR / "figures" / name).unlink()
    print(report)


if __name__ == "__main__":
    main()

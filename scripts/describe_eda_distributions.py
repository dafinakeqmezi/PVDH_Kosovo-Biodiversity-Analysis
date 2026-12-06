"""Render the skewness and excess-kurtosis section for the numerical EDA report."""

from pathlib import Path

import pandas as pd


REPORTS = Path(__file__).resolve().parents[1] / "reports"
SECTION = "## Skewness dhe kurtosis në kolonat e matjes"


def skewness_shape(skewness):
    if abs(skewness) < 0.5:
        return "Afërsisht simetrike"
    direction = "djathtas" if skewness > 0 else "majtas"
    if abs(skewness) > 1:
        return f"Shumë e anuar {direction}"
    return f"E anuar {direction}"


def distribution_section():
    summary = pd.read_csv(REPORTS / "eda_numerike.csv").set_index("kolona")
    measurements = pd.read_csv(REPORTS / "eda_asimetria.csv").set_index("kolona")
    selected = summary.loc[measurements.index]
    if not summary.index.is_unique or not selected.index.is_unique:
        raise ValueError("The numerical EDA tables must identify each column once.")
    if selected[["skewness", "kurtosis"]].isna().any().any():
        raise ValueError("The selected measurements must have skewness and kurtosis values.")
    binary = summary.loc[~summary.index.isin(selected.index)]
    sparse = binary.loc["basisOfRecord_Tjera"]
    row_lines = [
        f"| `{column}` | {row['skewness']:,.3f} | {row['kurtosis']:,.3f} | {skewness_shape(row['skewness'])} |"
        for column, row in selected.iterrows()
    ]
    counts = selected.loc["individualCount"]
    counts_log = selected.loc["individualCount_log1p"]
    uncertainty = selected.loc["coordinateUncertaintyInMeters"]
    uncertainty_log = selected.loc["coordinateUncertaintyInMeters_log1p"]

    return f"""{SECTION}

Tabela mbulon {len(selected)} kolonat jobinare të matjes, me vlerat nga përmbledhja numerike. U përjashtuan {len(binary)} kolonat 0/1. Për shembull, `basisOfRecord_Tjera` ka vetëm një vlerë 1 në {sparse["count"]:,.0f} rreshta dhe kurtosis {sparse['kurtosis']:,.0f}. Në një flamur binar, kjo vlerë pasqyron rrallësinë e kategorisë 1. [Statistikat numerike](eda_numerike.csv) · [Përzgjedhja e kolonave të matjes](eda_asimetria.csv)

Sipas rregullit për këtë analizë, |skewness| < 0.5 tregon simetri të përafërt, shenja tregon drejtimin e asimetrisë dhe |skewness| > 1 tregon anim të fortë. `kurt()` i pandas jep kurtosis-in e tepërt, me 0 si referencë për shpërndarjen normale. Vlerat pozitive tregojnë ndikim më të madh të skajeve në momentin e katërt. Vlerat negative tregojnë ndikim më të vogël të skajeve kundrejt së njëjtës referencë.

| Kolona | Skewness | Kurtosis e tepërt | Forma |
| --- | ---: | ---: | --- |
{chr(10).join(row_lines)}

Te `coordinateUncertaintyInMeters`, pak rreze shumë të mëdha japin skewness {uncertainty['skewness']:,.3f} dhe kurtosis {uncertainty['kurtosis']:,.3f}. Mesatarja prej {uncertainty["mean"]:,.0f} m mbetet nën medianën {uncertainty["median"]:,.0f} m, sepse një pjesë e madhe e regjistrimeve përqendrohen te 7 071 m dhe vlerat e vogla e ulin mesataren. Te `individualCount`, numërimet e larta japin skewness {counts['skewness']:,.3f} dhe kurtosis {counts['kurtosis']:,.3f}. Vlerat ekstreme ndikojnë në mesatare dhe devijim standard, ndaj pragu klasik |Z| > 3 lexohet si sinjal për shqyrtim kur shpërndarja është kaq e anuar. Në notebook-un 04, Z-score për numërimet u llogarit mbi `log1p`, ndërsa pasiguria u kontrollua në shkallën lineare. [Krahasimi me Z-score në 04](perjashtuesit_zscore.md)

Pas `log1p`, skewness-i i numërimeve bie në {counts_log['skewness']:,.3f} dhe kurtosis-i në {counts_log['kurtosis']:,.3f}. Numërimet mbeten fort të anuara djathtas. Për pasigurinë, skewness kalon në {uncertainty_log['skewness']:,.3f} dhe kurtosis në {uncertainty_log['kurtosis']:,.3f}. Kompresimi i rrezeve të mëdha nxjerr në pah bishtin e vlerave të vogla në shkallën logaritmike. [Shpërndarja e numërimeve](figures/06_normaliteti_individualCount_log1p.png) · [Shpërndarja e pasigurisë](figures/06_normaliteti_coordinateUncertaintyInMeters_log1p.png)

### Dokumentimi i detyrës

- **Input** — `reports/eda_numerike.csv` dhe përzgjedhja e kolonave jobinare nga `reports/eda_asimetria.csv`.
- **Çka u bë** — u klasifikua forma e 13 kolonave sipas skewness-it dhe u interpretua kurtosis-i i tepërt dhe ndikimi i transformimit.
- **Rreshta para / pas** — 46 456 / 46 456 në të dhënat burimore. 34 nga 47 kolona u përjashtuan sepse janë binare.
- **Pse u bë** — për të interpretuar bishtat e shpërndarjeve, flamujt e Z-score dhe efektin e shkallës logaritmike.
- **Output** — ky seksion. Skripti `python scripts/describe_eda_distributions.py` e riprodhon si Markdown.
- **Commit** — `Describe EDA distributions using skewness and kurtosis`.
"""


if __name__ == "__main__":
    print(distribution_section(), end="")

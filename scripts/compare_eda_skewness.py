"""Compare moment, mean-based, and quartile-based skewness for EDA measurements."""

from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
ATOL = 1e-12

INTERPRETATION = {
    "year": "Skewness për bishtin historik. Bowley për qendrën simetrike.",
    "month": "Bowley për kutinë. Frekuencat mujore ruajnë kuptimin kalendarik.",
    "day": "Bowley për qendrën. Moda në ditën 30 e ndikon fort SK1.",
    "decimalLatitude": "Bowley për 50% qendrore. Skewness për formën e plotë të koordinatave.",
    "decimalLongitude": "Bowley për qendrën. Edhe skewness jep shenjë negative.",
    "coordinateUncertaintyInMeters": "Bowley për qendrën e grumbulluar. Skewness për skajin e lartë.",
    "elevation": "Bowley për qendrën. Të katër koeficientët janë pozitivë.",
    "individualCount": "Bowley për numërimin tipik. Skewness për numërimet ekstreme.",
    "decade": "Skewness për bishtin historik. Barazimi i Q2 me Q3 e çon Bowley në −1.",
    "n_issues": "SK2 për drejtimin. Frekuencat shpjegojnë përqendrimin në zero.",
    "iucn_rank": "SK2 për drejtimin. Përqindjet tregojnë përqendrimin e kodit ordinal.",
    "individualCount_log1p": "Skewness për krahasimin para dhe pas transformimit.",
    "coordinateUncertaintyInMeters_log1p": "Skewness për ndryshimin e bishtit pas log1p. Bowley për qendrën.",
}


def describe_skewness(values):
    q1, median, q3 = values.quantile([0.25, 0.50, 0.75])
    deviation = values.std(ddof=1)
    mean = values.mean()
    modes = values.mode()
    mode = modes.iloc[0] if len(modes) == 1 else np.nan
    lower_half, upper_half = median - q1, q3 - median

    if q3 == q1:
        box_direction = "IQR zero"
        bowley = np.nan
    else:
        if np.isclose(lower_half, upper_half, rtol=0, atol=ATOL):
            box_direction = "Qendër simetrike"
        elif upper_half > lower_half:
            box_direction = "Kutia më e gjatë djathtas"
        else:
            box_direction = "Kutia më e gjatë majtas"
        bowley = (upper_half - lower_half) / (q3 - q1)

    return {
        "n": len(values),
        "mesatarja": mean,
        "moda": mode,
        "n_modave": len(modes),
        "q1": q1,
        "mediana": median,
        "q3": q3,
        "skewness": values.skew(),
        "sk1": (mean - mode) / deviation if deviation > 0 else np.nan,
        "sk2": 3 * (mean - median) / deviation if deviation > 0 else np.nan,
        "bowley": bowley,
        "rregulli_boxplot": box_direction,
    }


def measurement_skewness():
    reference = pd.read_csv(REPORTS / "eda_numerike.csv").set_index("kolona")
    if not reference.index.is_unique:
        raise ValueError("The saved EDA summary contains duplicate column names.")
    data = pd.read_csv(ROOT / "processed/biodiversity_features.csv", usecols=reference.index,
                       low_memory=False)
    rows = []
    excluded_binary = []
    for column in reference.index:
        values = pd.to_numeric(data[column], errors="raise").dropna()
        if values.empty or not np.isfinite(values).all():
            raise ValueError(f"{column} has no finite measurement series.")
        if values.isin([0, 1]).all():
            excluded_binary.append(column)
            continue
        rows.append({"kolona": column, **describe_skewness(values),
                     "interpretimi": INTERPRETATION[column]})
    results = pd.DataFrame(rows).set_index("kolona")
    saved = reference.loc[results.index]
    np.testing.assert_array_equal(results["n"], saved["count"])
    np.testing.assert_allclose(results["skewness"], saved["skewness"], rtol=0, atol=1e-10)
    return results, excluded_binary


def number(value):
    return "—" if pd.isna(value) else f"{value:.3f}"


def write_report(results, excluded_binary):
    row_lines = []
    for column, row in results.iterrows():
        coefficients = " | ".join(number(row[key]) for key in ["skewness", "sk1", "sk2", "bowley"])
        row_lines.append(f"| `{column}` | {coefficients} | {row.rregulli_boxplot} | {row.interpretimi} |")

    uncertainty = results.loc["coordinateUncertaintyInMeters"]
    year = results.loc["year"]
    latitude = results.loc["decimalLatitude"]
    elevation = results.loc["elevation"]
    report = f"""# Koeficientët e asimetrisë për kolonat e matjes

U krahasuan {len(results)} kolona të matjes. U përjashtuan {len(excluded_binary)} kolonat 0/1 nga përmbledhja e Jetës. Për çdo kolonë u përdorën vetëm vlerat e njohura. Skewness-i i rillogaritur me pandas përputhej me përmbledhjen e ruajtur. [Statistikat numerike të EDA-së](eda_numerike.csv) · [Tabela me kuartile dhe modë](eda_asimetria.csv)

SK1 = (mesatarja − moda) / s. SK2 = 3 × (mesatarja − mediana) / s. Bowley = (Q3 + Q1 − 2 × Q2) / (Q3 − Q1). Devijimi standard s vlerësohet mbi mostrën me `ddof=1`. SK1 lihet bosh kur ka disa moda ose kur s = 0. Bowley lihet bosh kur Q3 = Q1. Te boxplot-i, Q3 − Q2 > Q2 − Q1 tregon se gjysma e sipërme e kutisë është më e gjatë. Ky krahasim përshkruan 50% qendrore të të dhënave.

| Kolona | Skewness | SK1 | SK2 | Bowley | Rregulli i boxplot-it | Masa për interpretim |
| --- | ---: | ---: | ---: | ---: | --- | --- |
{chr(10).join(row_lines)}

## Ku ndryshojnë matjet

- **Pasiguria e koordinatave.** Skewness është {uncertainty.skewness:.3f}. Pak rreze shumë të mëdha dominojnë momentin e tretë. Mesatarja ({uncertainty.mesatarja:,.0f} m) bie nën modën dhe medianën ({uncertainty.mediana:,.0f} m), ndaj SK1 dhe SK2 dalin negativë. Q2 dhe Q3 përputhen dhe Bowley është {uncertainty.bowley:.3f}. Për trupin e shpërndarjes përdoren mediana dhe kuartilet. Skewness përshkruan ndikimin e skajit të lartë.
- **Viti.** Skewness është {year.skewness:.3f} dhe pasqyron vitet historike. Q1 = {year.q1:.0f}, Q2 = {year.mediana:.0f} dhe Q3 = {year.q3:.0f}, ndaj Bowley është {year.bowley:.3f}. Kutia është simetrike rreth vitit {year.mediana:.0f}.
- **Gjerësia gjeografike.** Bowley është {latitude.bowley:.3f}, ndërsa skewness është {latitude.skewness:.3f}. Gjysma e sipërme e kutisë shtrihet më gjatë. Përshkrimi i gjithë shpërndarjes përfshin edhe regjistrimet jashtë kutisë.
- **Lartësia.** Të katër masat kanë të njëjtën shenjë. Bowley është {elevation.bowley:.3f} dhe skewness {elevation.skewness:.3f}. Për raportim, kuartilet japin madhësinë e përhapjes qendrore.

## Dokumentimi i detyrës

- **Input** — `processed/biodiversity_features.csv` dhe `reports/eda_numerike.csv`.
- **Çka u bë** — u llogaritën SK1, SK2, Bowley dhe skewness-i i pandas. U krahasua edhe pozicioni i medianës brenda kutisë.
- **Rreshta para / pas** — 46 456 / 46 456 në hyrje. Numri i vlerave të njohura raportohet për çdo kolonë.
- **Pse u bë** — për të dalluar asimetrinë e qendrës nga ndikimi i vlerave ekstreme.
- **Output** — tabela, interpretimi dhe skripti `python scripts/compare_eda_skewness.py`.
- **Commit** — `Compare Pearson and Bowley skewness measures`.
"""
    (REPORTS / "eda_asimetria.md").write_text(report, encoding="utf-8")


def main():
    results, excluded_binary = measurement_skewness()
    results.to_csv(REPORTS / "eda_asimetria.csv", index_label="kolona")
    write_report(results, excluded_binary)


if __name__ == "__main__":
    main()

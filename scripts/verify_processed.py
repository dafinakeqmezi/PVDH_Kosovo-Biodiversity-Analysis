"""Read-only consistency audit of saved preprocessing outputs.

Run from any directory: .venv/bin/python scripts/verify_processed.py
Notebook definitions are reused without executing their export cells.
"""
import ast
import hashlib
import io
import json
from pathlib import Path
import subprocess
import unicodedata

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "processed"
PART_TWO_FLAGS = (
    "coord_reliable", "id_uncertain", "date_uncertain", "elevation_invalid",
    "coordinate_uncertainty_invalid", "individual_count_invalid", "event_interval_invalid",
    "is_outlier", "multivariate_consensus", "multivariate_context_false_positive",
)
PART_TWO_FILES = (
    "notebooks/04_perjashtuesit.ipynb",
    "notebooks/05_menjanimi.ipynb",
    "notebooks/06_eksplorimi.ipynb",
    "processed/biodiversity_final.csv",
    "processed/menjanimi_log.csv",
    "processed/outlier_flags_v1.csv",
    "processed/outlier_flags_v2.csv",
    "processed/dtypes_optimized.json",
    "reports/05_shqyrtimi_v1.csv",
    "reports/05_shqyrtimi_v2.csv",
    "reports/05_ndikimi_ne_agregate.csv",
    "reports/05_anomalite_kolektive.csv",
    "reports/05_koha_ekzekutimit.csv",
    "reports/figures/05_anomalite_kolektive.png",
    "reports/figures/05_koha_lineare.png",
    "reports/figures/05_koha_loglog.png",
    "reports/validimi_pjesa2.md",
    "reports/raporti_pjesa_2_menjanimi.md",
    "reports/rishikimi_i_04.md",
    "reports/ekzekutimi_pipeline_pjesa2.json",
    "tests/test_menjanimi.py",
)


def cells(name):
    notebook = json.loads((ROOT / "notebooks" / name).read_text(encoding="utf-8"))
    return ["".join(c["source"]) for c in notebook["cells"]
            if c["cell_type"] == "code" and c.get("id") != "execute-feature-pipeline"]


def definitions(source, namespace, functions, assignments=()):
    tree = ast.parse(source)
    tree.body = [node for node in tree.body if
                 (isinstance(node, ast.FunctionDef) and node.name in functions)
                 or (isinstance(node, ast.Assign) and any(
                     isinstance(target, ast.Name) and target.id in assignments
                     for target in node.targets))]
    exec(compile(tree, "<notebook definitions>", "exec"), namespace)


def read(name, **kwargs):
    return pd.read_csv(PROCESSED / name, low_memory=False, **kwargs)


def csv_frame(frame, index=False):
    return pd.read_csv(io.StringIO(frame.to_csv(index=index)), low_memory=False)


def same(left, right):
    pd.testing.assert_frame_equal(left.reset_index(drop=True), right.reset_index(drop=True),
                                  check_dtype=False, check_exact=False, rtol=1e-9, atol=1e-10)


def same_aggregate(expected, saved):
    key = expected.columns[0]
    assert expected[key].is_unique and saved[key].is_unique
    # Equal-count rows can change order across pandas versions; compare by key.
    same(expected.sort_values(key), saved.sort_values(key))


def verify_part_two(check, features, value_rules):
    pipeline_record_path = ROOT / "reports/ekzekutimi_pipeline_pjesa2.json"

    def required_outputs():
        missing = [name for name in PART_TWO_FILES if not (ROOT / name).is_file()
                   or not (ROOT / name).stat().st_size]
        assert not missing, f"Missing or empty: {', '.join(missing)}"
        for name in PART_TWO_FILES:
            if name.endswith(".png"):
                with (ROOT / name).open("rb") as stream:
                    assert stream.read(8) == b"\x89PNG\r\n\x1a\n", name
        return f"{len(PART_TWO_FILES)} required files present"

    check("Part II required outputs", required_outputs)
    snapshot = {}

    def load_snapshot():
        snapshot["final"] = read("biodiversity_final.csv")
        snapshot["audit"] = read("menjanimi_log.csv", dtype={
            "gbifID": "Int64", "vlera_para": "string",
        })
        final = snapshot["final"]
        assert final.shape == (46_456, 138), final.shape
        assert list(final.columns) == [*features.columns, *PART_TWO_FLAGS]
        return "46,456 rows, 128 source columns and 10 Part II flags"

    if not check("Part II checkpoint dimensions and schema", load_snapshot):
        return
    final = snapshot["final"]
    audit = snapshot["audit"]

    def digest_check():
        recorded = json.loads(pipeline_record_path.read_text(encoding="utf-8"))
        hashes = recorded["verification"]["verified_sha256"]
        for name in ("biodiversity_features.csv", "biodiversity_final.csv", "menjanimi_log.csv"):
            with (PROCESSED / name).open("rb") as stream:
                assert hashlib.file_digest(stream, "sha256").hexdigest() == hashes[f"processed/{name}"], name
        return "Frozen feature, final CSV and audit log SHA-256 values match"

    check("Part II frozen checksums", digest_check)

    def log_matches_records():
        before_ids = pd.Index(features["gbifID"])
        final_ids = pd.Index(final["gbifID"])
        removed_ids = pd.Index(audit.loc[audit["veprimi"].eq("largim_rreshti"), "gbifID"])
        assert before_ids.is_unique and not before_ids.hasnans
        assert final_ids.is_unique and not final_ids.hasnans
        assert removed_ids.is_unique and not removed_ids.hasnans
        assert final_ids.equals(before_ids[~before_ids.isin(removed_ids)])
        assert set(before_ids.difference(final_ids)) == set(removed_ids)
        freeze = audit.loc[audit["hapi"].eq("05:freeze")]
        assert len(freeze) == 1
        assert tuple(freeze[["rreshta_para", "kolona_para"]].iloc[0]) == features.shape
        assert tuple(freeze[["rreshta_pas", "kolona_pas"]].iloc[0]) == final.shape
        assert freeze["output"].iat[0] == "processed/biodiversity_final.csv"
        return f"{len(removed_ids)} row removals, with IDs and dimensions reconciled"

    check("Part II audit row accounting", log_matches_records)

    def correction_log():
        fields = [
            "elevation", "individualCount", "coordinateUncertaintyInMeters", "event_start", "event_end",
        ]
        before_values = features.set_index("gbifID").loc[final["gbifID"], fields]
        after_values = final.set_index("gbifID")[fields]
        expected = {
            (gbif_id, column)
            for column in fields
            for gbif_id in before_values.index[before_values[column].notna() & after_values[column].isna()]
        }
        corrected = audit.loc[audit["veprimi"].eq("vendos_mungese")]
        actual = set(zip(corrected["gbifID"], corrected["kolona"], strict=True))
        assert actual == expected and len(actual) == len(corrected)
        assert corrected["vlera_pas"].isna().all()
        for row in corrected.itertuples(index=False):
            assert row.vlera_para == str(before_values.at[row.gbifID, row.kolona])
            assert isinstance(row.arsyeja, str) and row.arsyeja.strip()
        return f"{len(corrected)} masked values with original values and reasons"

    check("Part II audit of corrected values", correction_log)

    def final_value_rules():
        failed = [name for name, ok in value_rules(final).items() if not ok]
        assert not failed, ", ".join(failed)
        start, end = (pd.to_datetime(final[column], format="%Y-%m-%d", errors="raise")
                      for column in ("event_start", "event_end"))
        assert not end.lt(start).any()
        return "Coordinates, counts, uncertainty and dates pass the defined validity rules"

    check("Part II valid values and intervals", final_value_rules)

    def final_flags():
        flags = final[list(PART_TWO_FLAGS)]
        assert flags.isin([0, 1]).all().all()
        expected = {"is_outlier": 3_143, "multivariate_consensus": 414,
                    "multivariate_context_false_positive": 889}
        assert flags[list(expected)].sum().to_dict() == expected
        assert not (flags["multivariate_consensus"] & flags["multivariate_context_false_positive"]).any()
        corrected = flags["elevation_invalid"].eq(1)
        assert corrected.sum() == 5
        assert final.loc[corrected, "elevation"].isna().all()
        assert final.loc[corrected, "elevation_zone"].eq("E panjohur").all()
        return "10 binary flags, with expected outlier counts and 5 corrected elevations"

    check("Part II binary flags and decisions", final_flags)

    def flag_files():
        v1 = read("outlier_flags_v1.csv").set_index("gbifID")
        v2 = read("outlier_flags_v2.csv").set_index("gbifID")
        assert v1.index.equals(pd.Index(features["gbifID"])) and v1.index.equals(v2.index)
        univariate = v1.drop(columns="n_metoda")
        multivariate = v2[["spatial_outlier", "knn_outlier", "kmeans_outlier",
                           "if_outlier", "lof_outlier"]]
        assert univariate.isin([0, 1]).all().all() and multivariate.isin([0, 1]).all().all()
        pd.testing.assert_frame_equal(v2[univariate.columns], univariate)
        assert univariate.sum(axis=1).equals(v1["n_metoda"])
        assert v1["n_metoda"].equals(v2["n_univariat"])
        assert multivariate.sum(axis=1).equals(v2["n_multivariat"])
        assert (v2["n_univariat"] + v2["n_multivariat"]).equals(v2["n_metoda"])
        return "v1/v2 IDs, binary method flags and method totals agree"

    check("Part II detection flag files", flag_files)

    def optimization_and_reports():
        types = json.loads((PROCESSED / "dtypes_optimized.json").read_text(encoding="utf-8"))
        optimized = read("biodiversity_final.csv", dtype=types)
        assert final.isna().equals(optimized.isna())
        columns = ["gbifID", "decimalLatitude", "decimalLongitude"]
        pd.testing.assert_frame_equal(final[columns], optimized[columns], check_exact=True)
        assert str(optimized["gbifID"].dtype) == "int64"
        assert isinstance(optimized["taxon_group"].dtype, pd.CategoricalDtype)
        timing = pd.read_csv(ROOT / "reports/05_koha_ekzekutimit.csv")
        assert timing.groupby("rreshta")["operacioni"].nunique().eq(3).all()
        assert len(timing) == 21 and {len(final), 1_000_000}.issubset(timing["rreshta"])
        assert timing[["ms_origjinale", "ms_optimizuara"]].gt(0).all().all()
        groups = pd.read_csv(ROOT / "reports/05_anomalite_kolektive.csv")
        assert len(groups) == 85 and groups["regjistrime"].sum() == 6_136
        assert groups["gbif_verbatim_url"].notna().sum() == 10
        return "Optimized reload, 21 benchmark rows and 85 collective groups"

    check("Part II dtype map and analysis tables", optimization_and_reports)


def main():
    before = {p: hashlib.sha256(p.read_bytes()).hexdigest()
              for folder in ("dataset", "processed") for p in (ROOT / folder).glob("*") if p.is_file()}
    results = []

    def check(label, operation):
        try:
            detail = operation()
            results.append((label, "PASS", str(detail or "Matches saved data")))
        except Exception as error:
            results.append((label, "FAIL", str(error)))
            return False
        return True

    raw = pd.read_csv(ROOT / "dataset/kosovo_overall_biodiversity.csv", low_memory=False)
    clean = read("biodiversity_clean.csv")
    features = read("biodiversity_features.csv")
    removed = read("rreshtat_per_fshirje_duplikate.csv")
    ns = {"pd": pd, "np": np, "json": json, "Path": Path,
          "CLEAN_PATH": PROCESSED / "biodiversity_clean.csv",
          "SCHEMA_PATH": PROCESSED / "biodiversity_clean_schema.json"}
    for source in cells("02_pastrimi.ipynb"):
        definitions(source, ns, {"load_clean_dataset", "validation_value_rules", "assert_duplicate_survivors"})
    typed = ns["load_clean_dataset"]()
    for source in cells("03_vetite.ipynb"):
        # All code cells currently contain imports, constants and pure definitions only.
        tree = ast.parse(source)
        assert all(isinstance(n, (ast.Import, ast.ImportFrom, ast.Assign, ast.For, ast.FunctionDef))
                   for n in tree.body), "Review new notebook execution cells before auditing"
        exec(compile(tree, "<feature definitions>", "exec"), ns)

    def integrity():
        manifest = json.loads((PROCESSED / "biodiversity_clean_manifest.json").read_text(encoding="utf-8"))
        for key in ("source", "dataset", "schema"):
            assert hashlib.sha256((ROOT / manifest[key]).read_bytes()).hexdigest() == manifest[key + "_sha256"]
        path = "dataset/kosovo_overall_biodiversity.csv"
        assert subprocess.check_output(["git", "show", "HEAD:" + path], cwd=ROOT) == (ROOT / path).read_bytes()
        assert clean.shape == (46456, 83) and raw.shape == (46831, 42)
        assert clean.gbifID.is_unique and clean.gbifID.notna().all()
        assert set(raw.gbifID) - set(clean.gbifID) == set(removed.gbifID)
        assert len(removed) == 375 and set(clean.gbifID) <= set(raw.gbifID)
        assert all(ns["validation_value_rules"](typed).values())
        return "Hashes, original Git bytes, schema, value rules and 375 removed IDs agree"

    check("Checkpoint integrity", integrity)

    def duplicate_check():
        candidates = pd.read_csv(io.BytesIO(subprocess.check_output([
            "git", "show", "d2708c640de830014edf4c4f35a528849c98455f:processed/duplicate_candidates.csv"], cwd=ROOT)))
        decisions = pd.read_csv(ROOT / "reports/vendimet_e_grupeve_duplikate.csv")
        ns["assert_duplicate_survivors"](clean, candidates, decisions, removed)

    check("Approved duplicate survivors", duplicate_check)
    check("83 base columns preserved in features", lambda: same(features[clean.columns], clean))
    check("All 128 feature columns rebuilt", lambda: same(
        csv_frame(ns["build_features"](typed, read("gbif_datasets_cache.csv"))), features))

    ns.update({"unicodedata": unicodedata,
               "alb": lambda s: s.str.split(" / ").str[0],
               "pub_map": read("gbif_datasets_cache.csv").set_index("datasetKey").publishingOrg,
               "DISTRICTS": sorted(clean.district.str.split(" / ").str[0].unique())})
    names = {"municipality_key", "prepare", "agg_by_municipality", "agg_municipality_by_taxon",
             "agg_by_time", "agg_class_by_district", "agg_by_species", "run_all"}
    for source in cells("01_mbledhja_kualiteti.ipynb"):
        definitions(source, ns, names, {"JOIN_COLS", "GROUPS", "MONTHS", "MONTH_NAMES"})
    municipalities = read("municipalities.csv")
    municipalities["komuna_key"] = municipalities.komuna.map(ns["municipality_key"])
    ns["municipalities"] = municipalities
    for suffix, data in (("", raw), ("_v2", clean)):
        _, aggregates = ns["run_all"](data)
        for name, expected in aggregates.items():
            filename = name + suffix + ".csv"
            check(filename, lambda e=expected, f=filename: same_aggregate(csv_frame(e, index=True), read(f)))
        matrix = read("agg_municipality_taxon" + suffix + ".csv")
        scaled = ns["standardize_pca_matrix"](matrix)
        check("PCA standardization" + suffix, lambda s=scaled, x=suffix: same(
            csv_frame(s), read("matrica_pca_komuna_taxon" + x + ".csv")))

        def pca_check(matrix=matrix, suffix=suffix):
            expected = ns["run_pca_on_clean_matrix"](matrix)
            saved = read("pca_municipalities" + suffix + ".csv")
            same(expected[["komuna", "rajoni"]], saved[["komuna", "rajoni"]])
            assert list(expected.columns) == list(saved.columns)
            # Component signs may flip across LAPACK versions without changing PCA.
            for col in expected.columns[2:]:
                a, b = expected[col].to_numpy(), saved[col].to_numpy()
                assert np.allclose(a, b, rtol=1e-8, atol=1e-9) or np.allclose(a, -b, rtol=1e-8, atol=1e-9)
        check("PCA scores" + suffix, pca_check)

    raw_text = pd.read_csv(ROOT / "dataset/kosovo_overall_biodiversity.csv", dtype=str, keep_default_na=False)
    for filename in ("sample_random.csv", "sample_stratified.csv"):
        def sample_check(filename=filename):
            sample = read(filename, dtype=str, keep_default_na=False)
            assert sample.shape == (10000, 42) and sample.gbifID.is_unique
            original = raw_text.set_index("gbifID", drop=False).loc[sample.gbifID]
            same(sample, original)
            overlap = sample.gbifID.isin(removed.gbifID.astype(str)).sum()
            return f"10000 original-data rows; {overlap} IDs subsequently removed as duplicates"
        check(filename, sample_check)

    def independent_rules():
        for prefix in ("taxon_group_", "district_", "basisOfRecord_"):
            block = features.filter(regex="^" + prefix)
            assert block.isin([0, 1]).all().all() and block.sum(axis=1).eq(1).all()
        rank = clean.iucnRedListCategory.map({"LC": 1, "NT": 2, "VU": 3, "EN": 4, "CR": 5, "EX": 6})
        np.testing.assert_allclose(features.iucn_rank, rank, equal_nan=True)
        for column in ("individualCount", "coordinateUncertaintyInMeters"):
            np.testing.assert_allclose(features[column + "_log1p"], np.log1p(clean[column]), equal_nan=True)
        assert features.gbifID.equals(clean.gbifID)
    check("Independent one-hot, IUCN and log1p rules", independent_rules)

    def auxiliary_outputs():
        missing = read("missing_report.csv").set_index("kolona").loc[raw.columns]
        np.testing.assert_array_equal(missing.mungojne, raw.isna().sum())
        np.testing.assert_allclose(missing.perqindja, raw.isna().mean() * 100, atol=0.005)
        source = read("sources_summary.csv").groupby("datasetKey").regjistrime.sum()
        pd.testing.assert_series_equal(source.sort_index(), raw.groupby("datasetKey").size().sort_index(),
                                       check_names=False)
        joined = read("biodiversity_municipalities.csv")
        same(joined[raw.columns], raw)
        lookup = municipalities.set_index("komuna_key")
        for col in ns["JOIN_COLS"][1:]:
            expected = raw.municipality.map(ns["municipality_key"]).map(lookup[col])
            pd.testing.assert_series_equal(joined[col], expected, check_names=False, check_dtype=False)
        assert (PROCESSED / "kosovo_biodiversity_clean.csv").read_bytes() == (PROCESSED / "biodiversity_clean.csv").read_bytes()
        assert set(read("rreshtat_e_larguar_duplikate.csv").gbifID) == set(removed.gbifID)
        return "Missing inventory, publisher totals, municipality join, intermediate copy and removed-row IDs agree"
    check("Supporting processed outputs", auxiliary_outputs)
    verify_part_two(check, features, ns["validation_value_rules"])
    assert all(hashlib.sha256(p.read_bytes()).hexdigest() == h for p, h in before.items())
    for label, status, detail in results:
        print(f"{status}: {label}: {detail}")
    failed = sum(status == "FAIL" for _, status, _ in results)
    print(f"\n{len(results) - failed} PASS / {failed} FAIL. No dataset or processed file changed.")
    return bool(failed)


if __name__ == "__main__":
    raise SystemExit(main())

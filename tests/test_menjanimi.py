"""Verify Part II cleaning outputs in an isolated working directory."""

from hashlib import file_digest
import json
from pathlib import Path
import shutil
from unittest.mock import patch

import nbformat
import numpy as np
import pandas as pd
import pytest

from scripts.checkpoint_validation import assert_checkpoint_values


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks/05_menjanimi.ipynb"
FEATURES_SHA256 = "3007f0830a84408d6ac8b77dc6ec8760f059f622291daef842fc3d6bc86595a7"
INPUTS = (
    "notebooks/03_vetite.ipynb",
    "scripts/checkpoint_validation.py",
    "processed/biodiversity_features.csv",
    "processed/biodiversity_clean.csv",
    "processed/municipalities.csv",
    "processed/gbif_datasets_cache.csv",
    "processed/outlier_flags_v1.csv",
    "processed/outlier_flags_v2.csv",
    "reports/04_kontekstual_grupet.csv",
    "reports/05_shqyrtimi_v1.csv",
)


def sha256(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


@pytest.fixture(scope="module")
def cleaning_run(tmp_path_factory):
    workspace = tmp_path_factory.mktemp("menjanimi")
    for relative_path in INPUTS:
        destination = workspace / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / relative_path, destination)

    notebook = nbformat.read(NOTEBOOK, as_version=4)
    namespace = {}
    with pytest.MonkeyPatch.context() as monkeypatch, patch("IPython.display.display"):
        monkeypatch.chdir(workspace)
        for cell in notebook.cells:
            if cell.cell_type == "code":
                exec(compile(cell.source, f"{NOTEBOOK}:{cell.id}", "exec"), namespace)
            if "final_dataset" in namespace:
                break

    namespace["exported_final"] = pd.read_csv(
        workspace / "processed/biodiversity_final.csv", low_memory=False, float_precision="round_trip"
    )
    log = pd.read_csv(workspace / "processed/menjanimi_log.csv")
    return workspace, namespace, log


def test_no_impossible_values_after_cleaning(cleaning_run):
    _, results, _ = cleaning_run
    cleaned = results["exported_final"]
    count = cleaned["individualCount"].dropna()
    uncertainty = cleaned["coordinateUncertaintyInMeters"].dropna()
    elevation = cleaned["elevation"].dropna()
    start = pd.to_datetime(cleaned["event_start"])
    end = pd.to_datetime(cleaned["event_end"])

    assert cleaned["decimalLatitude"].dropna().between(-90, 90).all()
    assert cleaned["decimalLongitude"].dropna().between(-180, 180).all()
    assert (np.isfinite(count) & count.ge(0) & count.mod(1).eq(0)).all()
    assert (np.isfinite(uncertainty) & uncertainty.gt(0)).all()
    assert (np.isfinite(elevation) & elevation.ne(0)).all()
    assert end.ge(start).loc[start.notna() & end.notna()].all()

    confirmed = results["v1_review"].query("vendimi == 'gabim_i_konfirmuar'")
    assert len(confirmed) > 0
    for column, cases in confirmed.groupby("kolona"):
        assert cleaned.set_index("gbifID").loc[cases["gbifID"], column].isna().all()


def test_removed_record_ids_match_audit_log(cleaning_run):
    _, results, log = cleaning_run
    before = pd.Index(results["features"]["gbifID"])
    after = pd.Index(results["exported_final"]["gbifID"])
    logged_removals = log.loc[log["veprimi"].eq("largim_rreshti"), "gbifID"].astype("Int64")

    assert before.is_unique and after.is_unique
    assert after.difference(before).empty
    assert logged_removals.notna().all() and logged_removals.is_unique
    assert set(before.difference(after)) == set(logged_removals)
    freeze_steps = log.loc[log["hapi"].eq("05:freeze")]
    assert len(freeze_steps) == 1
    assert freeze_steps.iloc[0]["rreshta_pas"] == len(after)
    assert freeze_steps.iloc[0]["kolona_pas"] == results["exported_final"].shape[1]


def test_every_masked_value_is_logged(cleaning_run):
    _, results, log = cleaning_run
    before = results["features"].set_index("gbifID")
    cleaned = results["exported_final"].set_index("gbifID")
    before = before.loc[cleaned.index]
    corrected_columns = [
        column for columns, _, _ in results["ERROR_RULES"].values() for column in columns
    ]
    expected = {
        (gbif_id, column)
        for column in corrected_columns
        for gbif_id in cleaned.index[before[column].notna() & cleaned[column].isna()]
    }
    corrections = log.loc[log["veprimi"].eq("vendos_mungese")]
    keys = list(zip(corrections["gbifID"].astype("int64"), corrections["kolona"], strict=True))
    assert set(keys) == expected and len(keys) == len(expected)
    for row, (gbif_id, column) in zip(corrections.itertuples(index=False), keys, strict=True):
        assert str(row.vlera_para) == str(before.at[gbif_id, column])
        assert pd.isna(cleaned.at[gbif_id, column])


def test_part_one_csvs_match_frozen_checksums(cleaning_run):
    workspace, _, _ = cleaning_run
    manifest = json.loads((ROOT / "processed/biodiversity_clean_manifest.json").read_text(encoding="utf-8"))
    original_hashes = {
        manifest["dataset"]: manifest["dataset_sha256"],
        "processed/biodiversity_features.csv": FEATURES_SHA256,
    }
    for relative_path, expected in original_hashes.items():
        assert sha256(ROOT / relative_path) == expected
        assert sha256(workspace / relative_path) == expected


def test_checkpoint_allows_only_tiny_log1p_rounding():
    frozen = pd.DataFrame({
        "gbifID": [6_500_474_327, 6_500_474_328],
        "decimalLatitude": [42.5, 43.0],
        "individualCount_log1p": [9.2, np.nan],
        "coordinateUncertaintyInMeters_log1p": [15.3, 7.0],
    })
    rebuilt = frozen.copy()
    rebuilt.loc[0, "individualCount_log1p"] += 2e-15
    rebuilt.loc[0, "coordinateUncertaintyInMeters_log1p"] -= 2e-15
    assert_checkpoint_values(rebuilt, frozen)

    changed_location = rebuilt.assign(decimalLatitude=[42.5 + 1e-13, 43.0])
    with pytest.raises(AssertionError):
        assert_checkpoint_values(changed_location, frozen)
    rebuilt.loc[0, "individualCount_log1p"] += 1e-9
    with pytest.raises(AssertionError):
        assert_checkpoint_values(rebuilt, frozen)

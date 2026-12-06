"""Execute Parts I and II in a disposable clone using this Python environment.

The source checkout and its data are never modified. The temporary clone and
executed notebooks remain available for inspection at the printed path.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

import nbformat
import pandas as pd
from nbclient import NotebookClient
from jupyter_client import KernelManager
from jupyter_client.kernelspec import KernelSpecManager
from checkpoint_validation import assert_checkpoint_values


ROOT = Path(__file__).resolve().parents[1]


def restore_verified_feature_checkpoint(rebuilt, frozen):
    if rebuilt.read_bytes() != frozen.read_bytes():
        # The feature authoring notebook can serialize nullable integers as
        # "2026". Part II checks the frozen file, which can contain "2026.0".
        def read(path):
            return pd.read_csv(path, low_memory=False, float_precision="round_trip")

        assert_checkpoint_values(read(rebuilt), read(frozen))
        shutil.copyfile(frozen, rebuilt)


def main():
    folder = Path(tempfile.mkdtemp(prefix="pvdh-pipeline-"))
    workspace = folder / "repo"
    print(f"Workspace: {workspace}", flush=True)
    subprocess.run(["git", "clone", "--quiet", "--no-hardlinks", str(ROOT), str(workspace)], check=True)
    for name in ("notebooks", "scripts", "tests"):
        shutil.copytree(ROOT / name, workspace / name, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("__pycache__", ".ipynb_checkpoints"))
    for name in ("requirements.txt", "requirements-lock.txt"):
        shutil.copy2(ROOT / name, workspace / name)
    source_hashes = {p: hashlib.sha256(p.read_bytes()).hexdigest()
                     for name in ("dataset", "processed") for p in (ROOT / name).glob("*") if p.is_file()}
    feature_path = workspace / "processed" / "biodiversity_features.csv"
    frozen_features = folder / feature_path.name
    shutil.copyfile(feature_path, frozen_features)
    # 02 and 05 rebuild their checkpoints and compare with the frozen copies.
    # Retain those references and the cache, then regenerate the audit logs.
    retained = {"gbif_datasets_cache.csv", "biodiversity_clean.csv",
                "biodiversity_clean_schema.json", "biodiversity_clean_manifest.json",
                "biodiversity_final.csv"}
    for path in (workspace / "processed").iterdir():
        if path.is_file() and path.name not in retained:
            path.unlink()

    kernel_dir = folder / "kernels" / "pvdh"
    kernel_dir.mkdir(parents=True)
    (kernel_dir / "kernel.json").write_text(json.dumps({
        "argv": [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"],
        "display_name": "PVDH isolated environment", "language": "python",
        "env": {
            "MPLBACKEND": "Agg",
            "MPLCONFIGDIR": str(folder / "matplotlib"),
            "OMP_NUM_THREADS": "2",
            "OPENBLAS_NUM_THREADS": "2",
        },
    }))
    kernels = KernelSpecManager(kernel_dirs=[str(kernel_dir.parent)])
    # Each entry names the notebook, its execution artifact and an optional
    # cell ID at which to stop before reading a downstream output.
    stages = [
        ("01b_analiza_burimeve.ipynb", "01b_analiza_burimeve.ipynb", None),
        ("01_mbledhja_kualiteti.ipynb", "bootstrap.ipynb", "831902ae"),
        ("02_pastrimi.ipynb", "02_pastrimi.ipynb", None),
        ("01_mbledhja_kualiteti.ipynb", "01_mbledhja_kualiteti.ipynb", None),
        ("03_vetite.ipynb", "03_vetite.ipynb", None),
        # 04 produces the flags consumed by 05. Its section 18 needs the final
        # CSV produced by 05, so run 04 in full after the checkpoint is built.
        ("04_perjashtuesit.ipynb", "04_bootstrap.ipynb", "44fbd82c"),
        ("05_menjanimi.ipynb", "05_menjanimi.ipynb", None),
        ("04_perjashtuesit.ipynb", "04_perjashtuesit.ipynb", None),
        ("06_eksplorimi.ipynb", "06_eksplorimi.ipynb", None),
    ]
    results = []
    try:
        for filename, artifact, stop_cell in stages:
            notebook = nbformat.read(workspace / "notebooks" / filename, as_version=4)
            if stop_cell is not None:
                stop = next((i for i, cell in enumerate(notebook.cells) if cell.id == stop_cell), None)
                if stop is None:
                    raise ValueError(f"Missing pipeline boundary {stop_cell} in {filename}")
                notebook.cells = notebook.cells[:stop]
            label = filename if filename == artifact else f"{filename} ({artifact})"
            print(f"RUN {label}", flush=True)
            started = time.monotonic()
            manager = KernelManager(kernel_name="pvdh", kernel_spec_manager=kernels)
            client = NotebookClient(notebook, km=manager, timeout=1200,
                                    resources={"metadata": {"path": str(workspace)}})
            try:
                client.execute()
            finally:
                if manager.has_kernel:
                    manager.shutdown_kernel(now=True)
                nbformat.write(notebook, folder / artifact)
            results.append({"stage": label, "status": "PASS", "seconds": round(time.monotonic() - started, 2)})
            print(f"PASS {label}", flush=True)
            if filename == "03_vetite.ipynb":
                started = time.monotonic()
                restore_verified_feature_checkpoint(feature_path, frozen_features)
                results.append({
                    "stage": "frozen feature checkpoint",
                    "status": "PASS",
                    "seconds": round(time.monotonic() - started, 2),
                })
                print("PASS frozen feature checkpoint", flush=True)
        check_commands = [
            ("saved-output audit", "audit.txt", [sys.executable, "scripts/verify_processed.py"]),
            ("pytest", "tests.txt", [sys.executable, "-m", "pytest", "-q", "--tb=short", "tests"]),
        ]
        for label, log_name, command in check_commands:
            started = time.monotonic()
            completed = subprocess.run(
                command, cwd=workspace, encoding="utf-8", capture_output=True,
                env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            )
            print(completed.stdout, flush=True)
            print(completed.stderr, flush=True)
            (folder / log_name).write_text(completed.stdout + completed.stderr, encoding="utf-8")
            results.append({
                "stage": label,
                "status": "PASS" if completed.returncode == 0 else "FAIL",
                "seconds": round(time.monotonic() - started, 2),
            })
            completed.check_returncode()
    except Exception as error:
        results.append({"stage": "pipeline", "status": "FAIL", "detail": str(error)})
        raise
    finally:
        assert all(hashlib.sha256(p.read_bytes()).hexdigest() == h for p, h in source_hashes.items())
        (folder / "execution.json").write_text(json.dumps({
            "python": sys.version, "executable": sys.executable, "workspace": str(workspace),
            "source_data_unchanged": True, "stages": results,
        }, indent=2))
        print(f"Execution record: {folder / 'execution.json'}", flush=True)


if __name__ == "__main__":
    main()

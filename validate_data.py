"""Verify that your Nexa Mart CSV files are identical to everyone else's.

Usage:
    python validate_data.py                          # checks Datasets
    python validate_data.py --data-dir path/to/folder

Compares row counts and SHA-256 checksums of every CSV file against
reference_manifest.json (published by the instructor for the default seed and scale).
"""
import argparse
import json
import sys
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd

SCRIPTS_DIR = Path(__file__).resolve().parent / "Nexa-Mart-Data-Scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from nexa.db import DEFAULT_CSV_DIR  # noqa: E402
from nexa.fingerprint import file_fingerprint  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_CSV_DIR)
    parser.add_argument("--reference", type=Path, default=SCRIPTS_DIR / "reference_manifest.json")
    args = parser.parse_args()

    if not args.data_dir.exists():
        sys.exit(f"Data folder not found: {args.data_dir}\nRun:  python generate_data.py")
    ref = json.loads(args.reference.read_text())
    local_manifest = args.data_dir / "manifest.json"
    if local_manifest.exists():
        local = json.loads(local_manifest.read_text())
        if (local.get("seed"), local.get("scale")) != (ref["seed"], ref["scale"]):
            print(f"WARNING: you generated seed={local.get('seed')}, scale={local.get('scale')}; "
                  f"the course uses seed={ref['seed']}, scale={ref['scale']}.")

    versions = dict(numpy=np.__version__, pandas=pd.__version__, duckdb=duckdb.__version__)
    for pkg, v in versions.items():
        if ref.get(pkg) and ref[pkg] != v:
            print(f"WARNING: {pkg} {v} installed, reference uses {ref[pkg]}. "
                  f"Run: pip install -r requirements.txt")

    failures = 0
    print(f"\n{'file':<28}{'rows':>12}  status")
    for name, exp in ref["tables"].items():
        path = args.data_dir / f"{name}.csv"
        if not path.exists():
            failures += 1
            print(f"{name + '.csv':<28}{'-':>12}  MISSING")
            continue
        got = file_fingerprint(path)
        if got == exp:
            status = "OK"
        else:
            failures += 1
            status = (f"MISMATCH (expected {exp['rows']:,} rows)" if got["rows"] != exp["rows"]
                      else "MISMATCH (content differs)")
        print(f"{name + '.csv':<28}{got['rows']:>12,}  {status}")

    if failures:
        sys.exit(f"\n{failures} file(s) differ. Re-install requirements.txt and re-run generate_data.py "
                 f"with the default seed and scale.")
    print("\nAll files match. Your data is identical to everyone else's.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Verify postProcessing against paper reference values."""
import csv
import sys
from pathlib import Path

def main():
    ref_path = Path("reference/reference_values.csv")
    post_dir = Path("case/postProcessing")
    if not ref_path.exists():
        print("FAIL: missing reference_values.csv")
        return 1
    refs = {}
    with open(ref_path) as f:
        for row in csv.DictReader(f):
            refs[row["quantity"]] = (float(row["value"]), float(row["tolerance"]))
    # Look for forceCoeffs output
    coeff_files = list(post_dir.glob("forceCoeffs*/0/coefficient.dat"))
    if not coeff_files:
        print("FAIL: no forceCoeffs output found in postProcessing")
        return 1
    # Parse last line for Cd (column typically 2 or so; simplified)
    last_cd = None
    with open(coeff_files[0]) as f:
        lines = [l for l in f if not l.startswith("#") and l.strip()]
        if lines:
            parts = lines[-1].split()
            if len(parts) > 2:
                last_cd = float(parts[2])  # assume Cd is 3rd column
    if last_cd is None:
        print("FAIL: could not parse Cd")
        return 1
    ref_cd, tol = refs.get("Cd", (0, 0))
    if abs(last_cd - ref_cd) <= tol:
        print(f"PASS: Cd={last_cd:.4f} within {tol} of {ref_cd}")
        return 0
    else:
        print(f"FAIL: Cd={last_cd:.4f} outside {tol} of {ref_cd}")
        return 1

if __name__ == "__main__":
    sys.exit(main())

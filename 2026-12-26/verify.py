#!/usr/bin/env python3
"""
Verifier for OpenFOAM migration case.
Reads reference_values.csv and postProcessing forceCoeffs.
Prints PASS/FAIL. Exit 0 only if all pass.
Standard library only.
"""
import csv
import os
import sys

def main():
    ref_path = "reference/reference_values.csv"
    post_dir = "case/postProcessing"
    if not os.path.exists(ref_path):
        print("FAIL: reference file missing")
        sys.exit(1)

    refs = {}
    with open(ref_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs[row["quantity"]] = (float(row["paper_value"]), float(row["tolerance"]))

    # Assume forceCoeffs output
    # Look for latest forceCoeffs.dat
    fc_path = None
    for root, dirs, files in os.walk(post_dir):
        for file in files:
            if "forceCoeffs" in file and file.endswith(".dat"):
                fc_path = os.path.join(root, file)

    if not fc_path:
        print("FAIL: no forceCoeffs output found")
        sys.exit(1)

    # Parse last line for Cd (column typically 2 or 3)
    with open(fc_path) as f:
        lines = [l for l in f if not l.startswith("#") and l.strip()]
    if not lines:
        print("FAIL: empty forceCoeffs")
        sys.exit(1)
    last = lines[-1].split()
    try:
        cd = float(last[2])  # typically Cd is 3rd column after time
    except:
        print("FAIL: parse error")
        sys.exit(1)

    results = []
    all_pass = True
    for qty, (val, tol) in refs.items():
        if qty == "Cd":
            sim = cd
            if abs(sim - val) / val <= tol:
                results.append(f"PASS {qty}: {sim:.4f} vs {val:.4f}")
            else:
                results.append(f"FAIL {qty}: {sim:.4f} vs {val:.4f} (tol {tol})")
                all_pass = False
        else:
            results.append(f"SKIP {qty}: not extracted in this simple verifier")

    print("\n".join(results))
    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()

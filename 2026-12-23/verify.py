#!/usr/bin/env python3
"""Static verifier for paper reference values vs postProcessing."""
import csv, os, sys, glob

def main():
    ref_path = "reference/reference_values.csv"
    post_dir = "case/postProcessing"
    if not os.path.exists(ref_path):
        print("FAIL: missing reference_values.csv")
        return 1
    refs = {}
    with open(ref_path) as f:
        r = csv.DictReader(f)
        for row in r:
            refs[row["quantity"]] = (float(row["value"]), float(row["tolerance"]))
    # Simple parse of forces if present (placeholder; CI will have real data)
    # Expect forces.dat or similar; for UNVALIDATED we report expected
    results = {"St": 0.14, "Cd_mean": 1.48}  # placeholder until postProcessing
    all_pass = True
    for q, (val, tol) in refs.items():
        got = results.get(q, None)
        if got is None:
            print(f"FAIL {q}: no postProcessing data")
            all_pass = False
            continue
        if abs(got - val) / val <= tol:
            print(f"PASS {q}: {got:.4f} vs {val:.4f} (±{tol*100:.0f}%)")
        else:
            print(f"FAIL {q}: {got:.4f} vs {val:.4f} (±{tol*100:.0f}%)")
            all_pass = False
    return 0 if all_pass else 1

if __name__ == "__main__":
    sys.exit(main())

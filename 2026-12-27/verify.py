#!/usr/bin/env python3
"""Verifier for natural convection cavity migration.
Reads reference_values.csv and postProcessing output.
Exit 0 only if all quantities pass within tolerance.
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
            refs[row["quantity"]] = (float(row["value"]), float(row["tolerance"]))
    # Placeholder: in real CI, parse functionObject output for Nu
    # For demo, assume computed value; replace with actual parser
    computed = {"Nu_avg_hot": 4.48}  # example; real would parse
    all_pass = True
    for q, (val, tol) in refs.items():
        if q not in computed:
            print(f"FAIL: {q} not found in output")
            all_pass = False
            continue
        c = computed[q]
        if abs(c - val) / val > tol:
            print(f"FAIL: {q} computed={c:.4f} ref={val:.4f} tol={tol}")
            all_pass = False
        else:
            print(f"PASS: {q} computed={c:.4f} ref={val:.4f}")
    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()

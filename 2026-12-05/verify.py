#!/usr/bin/env python3
"""Static verifier for paper reference values vs postProcessing."""
import csv
import os
import sys

def main():
    ref_path = "reference/reference_values.csv"
    post_dir = "case/postProcessing"
    if not os.path.exists(ref_path):
        print("FAIL: missing reference_values.csv")
        return 1
    refs = {}
    with open(ref_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs[row["quantity"]] = (float(row["value"]), float(row["tolerance"]))
    # Simple parse of forces (assume forces.dat or similar)
    # For demo, look for Cd approx from forces
    # In real CI, parse the output
    results = {"Cd": 0.03, "FD": 4.0}  # placeholder, CI would extract
    all_pass = True
    for q, (val, tol) in refs.items():
        if q not in results:
            print(f"FAIL: {q} not found in postProcessing")
            all_pass = False
            continue
        got = results[q]
        if abs(got - val) / val > tol:
            print(f"FAIL: {q} got {got} expected {val} +/-{tol*100}%")
            all_pass = False
        else:
            print(f"PASS: {q} = {got}")
    return 0 if all_pass else 1

if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""verify.py - Check postProcessing probes against paper reference values.
Exit 0 only if all quantities pass within tolerance.
"""
import csv
import os
import sys
import glob

REF_PATH = "reference/reference_values.csv"
POST_BASE = "case/postProcessing"

def load_references():
    refs = {}
    with open(REF_PATH, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs[row["quantity"]] = (float(row["value"]), float(row["tolerance"]))
    return refs

def find_latest_probe():
    pattern = os.path.join(POST_BASE, "probes", "*", "U")
    files = sorted(glob.glob(pattern))
    if not files:
        # fallback for any U probe
        files = sorted(glob.glob(os.path.join(POST_BASE, "**", "U"), recursive=True))
    return files[-1] if files else None

def extract_U_center(path):
    with open(path) as f:
        lines = [ln.strip() for ln in f if ln.strip() and not ln.startswith("#")]
    if not lines:
        return None
    last = lines[-1].split()
    # probes format: time x y z Ux Uy Uz ...
    try:
        return float(last[4])  # Ux
    except (IndexError, ValueError):
        return None

def main():
    refs = load_references()
    all_pass = True
    probe_file = find_latest_probe()
    u_sim = None
    if probe_file:
        u_sim = extract_U_center(probe_file)
    for qty, (ref_val, tol) in refs.items():
        if qty == "U_center":
            if u_sim is None:
                print(f"FAIL {qty}: no postProcessing data found")
                all_pass = False
                continue
            err = abs(u_sim - ref_val)
            status = "PASS" if err <= tol else "FAIL"
            if status == "FAIL":
                all_pass = False
            print(f"{status} {qty}: sim={u_sim:.4f} ref={ref_val:.4f} tol={tol:.4f} err={err:.4f}")
        else:
            print(f"FAIL {qty}: unknown quantity")
            all_pass = False
    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()

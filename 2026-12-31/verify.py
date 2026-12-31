#!/usr/bin/env python3
"""
Verify OpenFOAM postProcessing against paper reference values.
Exit 0 only if all quantities pass within tolerance.
"""
import csv
import os
import sys

def find_latest_probe():
    post_dir = "./case/postProcessing/probes"
    if not os.path.isdir(post_dir):
        return None
    times = [d for d in os.listdir(post_dir) if os.path.isdir(os.path.join(post_dir, d))]
    if not times:
        return None
    latest = sorted(times, key=float)[-1]
    return os.path.join(post_dir, latest, "U")

def parse_probe_u(path):
    if not os.path.isfile(path):
        return None
    with open(path) as f:
        lines = f.readlines()
    for line in reversed(lines):
        if line.strip() and not line.startswith("#"):
            parts = line.split()
            if len(parts) >= 4:
                return float(parts[1])  # Ux
    return None

def main():
    ref_path = "./reference/reference_values.csv"
    if not os.path.isfile(ref_path):
        print("FAIL: reference_values.csv not found")
        sys.exit(1)

    refs = []
    with open(ref_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs.append(row)

    probe_file = find_latest_probe()
    u_val = parse_probe_u(probe_file) if probe_file else None

    all_pass = True
    for ref in refs:
        qty = ref["quantity"]
        target = float(ref["paper_value"])
        tol = float(ref["tolerance"])
        if qty == "U_probe_x" and u_val is not None:
            err = abs(u_val - target)
            status = "PASS" if err <= tol else "FAIL"
            print(f"{qty}: {u_val:.6f} vs {target:.6f} ±{tol} -> {status}")
            if status == "FAIL":
                all_pass = False
        else:
            print(f"{qty}: no data -> FAIL")
            all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()

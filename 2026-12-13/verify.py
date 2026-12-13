#!/usr/bin/env python3
"""Verify OpenFOAM Couette flow results against analytical linear profile.
Standard library only.
"""
import csv
import os
import sys

def main():
    ref_path = os.path.join(os.path.dirname(__file__), "reference", "reference_values.csv")
    post_path = os.path.join(os.path.dirname(__file__), "case", "postProcessing", "probes", "0")
    # Find latest time
    if not os.path.isdir(post_path):
        print("FAIL: postProcessing probes not found")
        return 1
    times = [d for d in os.listdir(post_path) if os.path.isdir(os.path.join(post_path, d))]
    if not times:
        print("FAIL: no probe time directories")
        return 1
    latest = sorted(times, key=float)[-1]
    u_file = os.path.join(post_path, latest, "U")
    if not os.path.isfile(u_file):
        print(f"FAIL: U probe file missing at {u_file}")
        return 1

    # Read last line of U probes (3 probes)
    with open(u_file) as f:
        lines = [l.strip() for l in f if l.strip() and not l.startswith("#")]
    if not lines:
        print("FAIL: empty U probes")
        return 1
    last = lines[-1].split()
    # Format: time Ux1 Uy1 Uz1 Ux2 ...
    if len(last) < 10:
        print("FAIL: unexpected probe format")
        return 1
    ux = [float(last[1]), float(last[4]), float(last[7])]  # 3 probes

    refs = []
    with open(ref_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs.append(row)

    all_pass = True
    for i, ref in enumerate(refs):
        val = ux[i]
        ref_val = float(ref["reference"])
        tol = float(ref["tolerance"])
        rel = abs(val - ref_val) / abs(ref_val) if ref_val != 0 else abs(val)
        status = "PASS" if rel <= tol else "FAIL"
        if status == "FAIL":
            all_pass = False
        print(f"{status}: {ref['quantity']} computed={val:.4f} ref={ref_val} tol={tol}")

    return 0 if all_pass else 1

if __name__ == "__main__":
    sys.exit(main())

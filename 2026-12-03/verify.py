#!/usr/bin/env python3
"""
Verify OpenFOAM postProcessing forces against paper reference values.
Reads reference/reference_values.csv and case/postProcessing/forces/*/forces.dat
Computes mean Cd, Cl_rms, and estimates St from lift frequency (zero-crossing or FFT simple).
Exit 0 if all pass within tolerance, else 1.
Standard library only.
"""
import csv
import os
import sys
import math
from pathlib import Path

def find_forces_file(base="case/postProcessing"):
    for root, dirs, files in os.walk(base):
        for f in files:
            if f == "forces.dat":
                return os.path.join(root, f)
    return None

def parse_forces(path):
    times = []
    Cd = []
    Cl = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) < 4:
                continue
            try:
                t = float(parts[0])
                if len(parts) >= 3:
                    cd = float(parts[1])
                    cl = float(parts[2])
                    times.append(t)
                    Cd.append(cd)
                    Cl.append(cl)
            except ValueError:
                continue
    return times, Cd, Cl

def compute_stats(times, Cd, Cl):
    if not times:
        return None, None, None
    n = len(times)
    start = n // 2
    mean_cd = sum(Cd[start:]) / (n - start)
    mean_cl = sum(Cl[start:]) / (n - start)
    rms_cl = math.sqrt(sum((c - mean_cl)**2 for c in Cl[start:]) / (n - start))
    crossings = 0
    for i in range(start+1, n):
        if Cl[i-1] * Cl[i] < 0:
            crossings += 1
    if crossings > 1 and times[-1] > times[start]:
        period = 2 * (times[-1] - times[start]) / crossings
        st = 1.0 / period if period > 0 else 0.0
    else:
        st = 0.0
    return mean_cd, rms_cl, st

def main():
    ref_path = Path("reference/reference_values.csv")
    if not ref_path.exists():
        print("FAIL: reference_values.csv not found")
        return 1
    refs = {}
    with open(ref_path) as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            refs[row["quantity"]] = (float(row["value"]), float(row["tolerance"]))
    forces_path = find_forces_file()
    if not forces_path:
        print("FAIL: forces.dat not found in postProcessing")
        return 1
    times, Cd, Cl = parse_forces(forces_path)
    mean_cd, rms_cl, st = compute_stats(times, Cd, Cl)
    results = {"Cd_mean": mean_cd, "Cl_rms": rms_cl, "St": st}
    all_pass = True
    for q, (val, tol) in refs.items():
        computed = results.get(q)
        if computed is None:
            print(f"FAIL {q}: not computed")
            all_pass = False
            continue
        if abs(computed - val) <= tol:
            print(f"PASS {q}: computed={computed:.4f} ref={val} tol={tol}")
        else:
            print(f"FAIL {q}: computed={computed:.4f} ref={val} tol={tol}")
            all_pass = False
    return 0 if all_pass else 1

if __name__ == "__main__":
    sys.exit(main())

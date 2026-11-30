#!/usr/bin/env python3
"""Static verifier for paper reference values vs postProcessing."""
import csv
import sys
import os
import math
from pathlib import Path

def main():
    ref_path = Path("reference/reference_values.csv")
    post_dir = Path("case/postProcessing")
    if not ref_path.exists():
        print("FAIL: missing reference_values.csv")
        return 1
    refs = {}
    with open(ref_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs[row["quantity"]] = (float(row["value"]), float(row["tolerance"]))

    # Parse forces or forceCoeffs
    forces_file = None
    for p in post_dir.rglob("forces.dat"):
        forces_file = p
        break
    if not forces_file:
        print("FAIL: no forces.dat in postProcessing")
        return 1

    times, cds, cls = [], [], []
    with open(forces_file) as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            parts = line.split()
            if len(parts) < 4:
                continue
            try:
                t = float(parts[0])
                # typical: time total_x total_y ... or forceCoeffs format
                # assume forceCoeffs.dat style: time Cd Cl ...
                if "forceCoeffs" in str(forces_file):
                    cd = float(parts[1])
                    cl = float(parts[2])
                else:
                    # forces.dat: time fx fy ...
                    fx = float(parts[1])
                    fy = float(parts[2])
                    # Cd = Fx / (0.5*rho*U^2*A) with rho=1 U=1 A=0.1
                    cd = fx / 0.05
                    cl = fy / 0.05
                times.append(t)
                cds.append(cd)
                cls.append(cl)
            except ValueError:
                continue

    if len(times) < 10:
        print("FAIL: insufficient data points")
        return 1

    # mean Cd over last half
    n = len(cds)
    mean_cd = sum(cds[n//2:]) / (n - n//2)
    # amplitude Cl ~ (max-min)/2 over last half
    cl_half = cls[n//2:]
    cl_amp = (max(cl_half) - min(cl_half)) / 2.0
    # St: estimate period from zero-crossings or peaks of Cl
    peaks = []
    for i in range(1, len(cl_half)-1):
        if cl_half[i] > cl_half[i-1] and cl_half[i] > cl_half[i+1] and cl_half[i] > 0.05:
            peaks.append(times[n//2 + i])
    if len(peaks) >= 2:
        periods = [peaks[i+1]-peaks[i] for i in range(len(peaks)-1)]
        mean_T = sum(periods)/len(periods)
        st = 1.0 / mean_T   # D=1 U=1
    else:
        st = 0.0

    results = {"Cd": mean_cd, "Cl_amp": cl_amp, "St": st}
    all_pass = True
    for q, (val, tol) in refs.items():
        sim = results.get(q, None)
        if sim is None:
            print(f"FAIL {q}: not computed")
            all_pass = False
            continue
        if abs(sim - val) <= tol:
            print(f"PASS {q}: sim={sim:.4f} ref={val} ±{tol}")
        else:
            print(f"FAIL {q}: sim={sim:.4f} ref={val} ±{tol}")
            all_pass = False

    return 0 if all_pass else 1

if __name__ == "__main__":
    sys.exit(main())

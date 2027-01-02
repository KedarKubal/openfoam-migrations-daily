#!/usr/bin/env python3
"""Verify OpenFOAM postProcessing forces against paper reference values.
Reads reference/reference_values.csv and case/postProcessing/forces/*/forces.dat
Standard library only.
"""
import csv
import os
import sys
from pathlib import Path

REF_CSV = Path("reference/reference_values.csv")
POST_DIR = Path("case/postProcessing")

def find_forces_file():
    for p in POST_DIR.rglob("forces.dat"):
        return p
    return None

def parse_last_cd(forces_path):
    with open(forces_path) as f:
        lines = [l.strip() for l in f if l.strip() and not l.startswith("#")]
    if not lines:
        return None
    last = lines[-1].split()
    # forces.dat typically: time, total_x, total_y, total_z, ...
    # Cd = Fx / (0.5 * rho * U^2 * A) ; A=1 (2D unit depth), rho=1, U=1 => Cd = 2*Fx
    try:
        fx = float(last[1])
        return 2.0 * fx
    except (IndexError, ValueError):
        return None

def main():
    if not REF_CSV.exists():
        print("FAIL: reference CSV missing")
        sys.exit(1)
    forces = find_forces_file()
    if not forces:
        print("FAIL: no forces.dat in postProcessing")
        sys.exit(1)
    cd_sim = parse_last_cd(forces)
    if cd_sim is None:
        print("FAIL: could not parse Cd from forces.dat")
        sys.exit(1)

    all_pass = True
    with open(REF_CSV) as f:
        reader = csv.DictReader(f)
        for row in reader:
            qty = row["quantity"]
            ref = float(row["value"])
            tol = float(row.get("tolerance", 0.1))
            if qty == "Cd":
                sim = cd_sim
                err = abs(sim - ref) / abs(ref) if ref != 0 else abs(sim)
                status = "PASS" if err <= tol else "FAIL"
                print(f"{qty}: sim={sim:.4f} ref={ref:.4f} err={err:.1%} {status}")
                if status == "FAIL":
                    all_pass = False
    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()

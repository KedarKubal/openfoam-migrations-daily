#!/usr/bin/env python3
"""
Verify OpenFOAM postProcessing forces against paper reference values.
Reads reference/reference_values.csv and postProcessing/forces/*/forces.dat
Exits 0 only if all quantities pass within tolerance.
"""
import csv
import os
import sys
import glob

def main():
    ref_path = "reference/reference_values.csv"
    if not os.path.exists(ref_path):
        print("FAIL: reference_values.csv not found")
        sys.exit(1)

    refs = {}
    with open(ref_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs[row["quantity"]] = (float(row["value"]), float(row["tolerance"]))

    # Find latest forces.dat
    force_files = glob.glob("case/postProcessing/forces/*/forces.dat")
    if not force_files:
        print("FAIL: no forces.dat found in postProcessing")
        sys.exit(1)
    latest = max(force_files, key=os.path.getmtime)

    # Parse last line of forces.dat (skip header)
    with open(latest) as f:
        lines = [l for l in f if not l.startswith("#") and l.strip()]
    if not lines:
        print("FAIL: empty forces.dat")
        sys.exit(1)
    last = lines[-1].split()
    # forces.dat format: time, total_x, total_y, total_z, ... (pressure + viscous)
    # For 2D, Cd ~ Fx / (0.5*rho*U^2*c*span), Cl ~ Fy / ...
    # Assume span=0.001, c=0.03, rho=1.225, U=5, q=0.5*1.225*25*0.03*0.001 ≈ 0.000459
    Fx = float(last[1])
    Fy = float(last[2])
    q_dyn = 0.5 * 1.225 * 5**2 * 0.03 * 0.001
    Cd = Fx / q_dyn
    Cl = Fy / q_dyn

    results = {"Cd": Cd, "Cl": Cl}
    all_pass = True
    for qty, (ref_val, tol) in refs.items():
        if qty not in results:
            print(f"FAIL: {qty} not computed")
            all_pass = False
            continue
        computed = results[qty]
        low = ref_val * (1 - tol)
        high = ref_val * (1 + tol)
        status = "PASS" if low <= computed <= high else "FAIL"
        print(f"{status}: {qty} computed={computed:.4f} ref={ref_val} tol=+/-{tol*100}%")
        if status == "FAIL":
            all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()

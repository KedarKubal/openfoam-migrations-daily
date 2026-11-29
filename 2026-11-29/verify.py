#!/usr/bin/env python3
"""verify.py - Compare postProcessing output against paper reference values.
Standard library only. Exit 0 if all pass, else 1.
Parses wallHeatFlux for Nu and fieldMinMax for Umax.
"""
import csv
import os
import sys
import glob

REF_FILE = "reference/reference_values.csv"
POST_DIR = "case/postProcessing"

def load_references():
    refs = []
    with open(REF_FILE) as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs.append({
                "quantity": row["quantity"],
                "value": float(row["value"]),
                "tol": float(row.get("tolerance", 0.1)),
                "unit": row.get("unit", ""),
                "source": row.get("source", "")
            })
    return refs

def parse_wall_heat_flux():
    # Find latest wallHeatFlux dat file
    pattern = os.path.join(POST_DIR, "wallHeatFlux", "*", "hotWall.dat")
    files = sorted(glob.glob(pattern))
    if not files:
        return None
    latest = files[-1]
    with open(latest) as f:
        lines = f.readlines()
    # Typical format: time average min max or just values; assume last line has avg
    # wallHeatFlux outputs time, average, min, max per patch
    for line in reversed(lines):
        if line.strip() and not line.startswith("#"):
            parts = line.split()
            if len(parts) >= 2:
                return float(parts[1])  # average heat flux
    return None

def parse_field_minmax_umax():
    pattern = os.path.join(POST_DIR, "fieldMinMax", "*", "fieldMinMax.dat")
    files = sorted(glob.glob(pattern))
    if not files:
        return None
    latest = files[-1]
    with open(latest) as f:
        for line in reversed(f.readlines()):
            if "U" in line and "max" in line.lower():
                parts = line.split()
                # Look for the max magnitude value
                for p in parts:
                    try:
                        val = float(p)
                        if val > 0.01:  # physical Umax
                            return val
                    except ValueError:
                        continue
    return None

def main():
    if not os.path.exists(REF_FILE):
        print("FAIL: reference file missing")
        sys.exit(1)
    refs = load_references()
    all_pass = True

    # Extract sim values
    q_avg = parse_wall_heat_flux()
    # Nu = q_avg * L / (k * DeltaT); L=1, DeltaT=10, k=alpha=nu/Pr=0.00481/0.71≈0.006775
    alpha = 0.00481 / 0.71
    DeltaT = 10.0
    L = 1.0
    nu_sim = (q_avg * L / (alpha * DeltaT)) if q_avg is not None else None

    u_phys = parse_field_minmax_umax()
    # U_nd = U_phys * L / alpha
    u_nd_sim = (u_phys * L / alpha) if u_phys is not None else None

    sim_map = {
        "Nu_avg_hot": nu_sim,
        "U_max_nd": u_nd_sim
    }

    for ref in refs:
        sim_val = sim_map.get(ref["quantity"])
        if sim_val is None:
            print(f"FAIL {ref['quantity']}: no simulation output found")
            all_pass = False
            continue
        rel_err = abs(sim_val - ref["value"]) / abs(ref["value"]) if ref["value"] != 0 else abs(sim_val)
        status = "PASS" if rel_err <= ref["tol"] else "FAIL"
        print(f"{status} {ref['quantity']}: sim={sim_val:.4g} ref={ref['value']:.4g} (tol={ref['tol']}) {ref['source']}")
        if status == "FAIL":
            all_pass = False
    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()

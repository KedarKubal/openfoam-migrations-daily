#!/usr/bin/env python3
"""
Verify OpenFOAM postProcessing against reference values from the paper.
Reads wallShearStress on bottom patch and computes reattachment length.
Standard library only.
"""
import os
import sys
import csv
import glob
import math

def find_reattachment_length(post_dir):
    """Find the x-location where wall shear stress (x-component) changes from negative to positive on bottom wall."""
    # Look for wallShearStress files
    patterns = [
        os.path.join(post_dir, "wallShear", "*", "wallShearStress_bottom.xy"),
        os.path.join(post_dir, "wallShear", "*", "*.xy"),
        os.path.join(post_dir, "**", "*wallShear*.xy"),
    ]
    shear_file = None
    for pat in patterns:
        files = glob.glob(pat, recursive=True)
        if files:
            # Take the latest time
            shear_file = sorted(files)[-1]
            break
    if not shear_file or not os.path.exists(shear_file):
        print("FAIL: No wallShearStress output found in postProcessing")
        return None

    xs = []
    tau_x = []
    with open(shear_file, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) >= 4:  # x y z tau_x tau_y tau_z or similar
                try:
                    x = float(parts[0])
                    # Assume tau_x is parts[3] for vector
                    tx = float(parts[3])
                    xs.append(x)
                    tau_x.append(tx)
                except ValueError:
                    continue

    if len(xs) < 2:
        print("FAIL: Insufficient data in shear file")
        return None

    # Sort by x
    data = sorted(zip(xs, tau_x))
    # Find where tau_x goes from negative to positive (reattachment after step at x=0)
    reattach_x = None
    for i in range(1, len(data)):
        x1, t1 = data[i-1]
        x2, t2 = data[i]
        if x1 > 0 and t1 < 0 and t2 >= 0:
            # Linear interpolation
            if t2 != t1:
                frac = -t1 / (t2 - t1)
                reattach_x = x1 + frac * (x2 - x1)
            else:
                reattach_x = x1
            break

    if reattach_x is None:
        print("FAIL: Could not detect reattachment point (no sign change in tau_x >0)")
        return None

    step_height = 0.0049
    Lr_over_s = reattach_x / step_height
    return Lr_over_s

def main():
    ref_path = os.path.join(os.path.dirname(__file__), "reference", "reference_values.csv")
    post_path = os.path.join(os.path.dirname(__file__), "case", "postProcessing")

    if not os.path.exists(ref_path):
        print("ERROR: reference_values.csv not found")
        sys.exit(1)

    refs = {}
    with open(ref_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            qty = row["quantity"]
            refs[qty] = {
                "value": float(row["value"]),
                "tol": float(row["tolerance"]),
                "source": row.get("source", "")
            }

    # Compute from simulation
    Lr_s = find_reattachment_length(post_path)
    results = {}
    if Lr_s is not None:
        results["reattachment_length_over_step"] = Lr_s
        results["target_reattachment_length_over_step"] = Lr_s  # same quantity for both checks

    all_pass = True
    for qty, ref in refs.items():
        if qty not in results:
            print(f"FAIL: {qty} - no computed value")
            all_pass = False
            continue
        computed = results[qty]
        low = ref["value"] * (1 - ref["tol"])
        high = ref["value"] * (1 + ref["tol"])
        if low <= computed <= high:
            print(f"PASS: {qty} = {computed:.4f} (ref {ref['value']:.4f} +/-{ref['tol']*100:.0f}%) [{ref['source']}]")
        else:
            print(f"FAIL: {qty} = {computed:.4f} outside [{low:.4f}, {high:.4f}] (ref {ref['value']:.4f})")
            all_pass = False

    if all_pass:
        print("ALL QUANTITIES PASSED")
        sys.exit(0)
    else:
        print("SOME QUANTITIES FAILED")
        sys.exit(1)

if __name__ == "__main__":
    main()

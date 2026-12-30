#!/usr/bin/env python3
"""
Verify OpenFOAM postProcessing against paper reference values.
Reads reference/reference_values.csv and postProcessing/forceCoeffs data.
Exit 0 only if all quantities pass within tolerance.
Standard library only.
"""
import csv
import os
import sys
import math

def read_reference(path):
    refs = {}
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs[row['quantity']] = {
                'value': float(row['reference_value']),
                'tol': float(row['tolerance_percent']) / 100.0,
                'source': row.get('source', '')
            }
    return refs

def compute_mean_cd_and_st(post_dir):
    # Default path for forceCoeffs
    fpath = os.path.join(post_dir, 'forceCoeffs', '0', 'forceCoeffs.dat')
    if not os.path.exists(fpath):
        # Try alternate
        for root, dirs, files in os.walk(post_dir):
            if 'forceCoeffs.dat' in files:
                fpath = os.path.join(root, 'forceCoeffs.dat')
                break
        else:
            print("FAIL: no forceCoeffs.dat found")
            return None, None

    times = []
    cds = []
    cls = []
    with open(fpath) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            parts = line.split()
            if len(parts) >= 4:
                try:
                    t = float(parts[0])
                    cd = float(parts[2])  # typically Cd is column 2 or 3; adjust if needed
                    cl = float(parts[3])
                    times.append(t)
                    cds.append(cd)
                    cls.append(cl)
                except ValueError:
                    continue

    if len(cds) < 10:
        print("FAIL: insufficient data points")
        return None, None

    # Mean Cd over last half
    mid = len(cds) // 2
    mean_cd = sum(cds[mid:]) / len(cds[mid:])

    # St from zero crossings of Cl or simple frequency estimate
    # Count sign changes in last half for period
    cl_half = cls[mid:]
    crossings = 0
    for i in range(1, len(cl_half)):
        if cl_half[i-1] * cl_half[i] < 0:
            crossings += 1
    if crossings < 2:
        st = 0.0
    else:
        duration = times[-1] - times[mid]
        freq = (crossings / 2) / duration  # full periods
        st = freq * 1.0 / 1.0  # St = f * D / U, D=1, U=1

    return mean_cd, st

def main():
    ref_path = 'reference/reference_values.csv'
    post_path = './case/postProcessing'
    if len(sys.argv) > 1:
        post_path = sys.argv[1]

    refs = read_reference(ref_path)
    mean_cd, st = compute_mean_cd_and_st(post_path)

    if mean_cd is None:
        sys.exit(1)

    results = {'mean_Cd': mean_cd, 'St': st}
    all_pass = True
    for q, val in results.items():
        if q not in refs:
            continue
        ref = refs[q]
        rel_err = abs(val - ref['value']) / abs(ref['value']) if ref['value'] != 0 else abs(val)
        passed = rel_err <= ref['tol']
        status = "PASS" if passed else "FAIL"
        print(f"{status}: {q} = {val:.4f} (ref {ref['value']:.4f} ±{ref['tol']*100:.0f}%, err {rel_err*100:.1f}%) source: {ref['source']}")
        if not passed:
            all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""
Verify OpenFOAM postProcessing against paper reference values.
Exit 0 only if all quantities pass within tolerance.
Standard library only.
"""
import csv
import os
import sys

REF_FILE = "reference/reference_values.csv"
POST_DIR = "case/postProcessing"

def read_reference():
    refs = {}
    with open(REF_FILE, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs[row['quantity']] = {
                'value': float(row['reference_value']),
                'tol': float(row['tolerance'])
            }
    return refs

def find_latest_probe():
    # Look for probes output
    for root, dirs, files in os.walk(POST_DIR):
        for file in files:
            if 'U' in file and 'probes' in root.lower():
                return os.path.join(root, file)
    return None

def extract_last_value(path):
    if not path or not os.path.exists(path):
        return None
    with open(path) as f:
        lines = [l.strip() for l in f if l.strip() and not l.startswith('#')]
    if not lines:
        return None
    # Assume last line has time and values
    parts = lines[-1].split()
    try:
        # For vector, take first component
        return float(parts[1]) if len(parts) > 1 else None
    except:
        return None

def main():
    refs = read_reference()
    results = []
    all_pass = True

    # Example extraction for probes
    probe_file = find_latest_probe()
    u_val = extract_last_value(probe_file)

    for qty, data in refs.items():
        if qty == 'U_probe1' and u_val is not None:
            sim = u_val
        else:
            sim = None  # Placeholder; in real CI would parse more
        if sim is None:
            status = 'FAIL'
            reason = 'No simulation data found'
            all_pass = False
        else:
            diff = abs(sim - data['value'])
            if diff <= data['tol'] * data['value']:
                status = 'PASS'
                reason = f'sim={sim:.4f} within {data["tol"]*100}% of {data["value"]}'
            else:
                status = 'FAIL'
                reason = f'sim={sim:.4f} outside tolerance'
                all_pass = False
        results.append(f'{qty}: {status} ({reason})')

    for r in results:
        print(r)
    if all_pass:
        print('ALL PASS')
        sys.exit(0)
    else:
        print('SOME FAIL')
        sys.exit(1)

if __name__ == '__main__':
    main()

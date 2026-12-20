#!/usr/bin/env python3
import csv
import os
import sys

def main():
    ref_path = 'reference/reference_values.csv'
    post_path = 'case/postProcessing/probes/0/U'
    if not os.path.exists(post_path):
        print('FAIL: postProcessing not found')
        sys.exit(1)
    with open(ref_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            qty = row['quantity']
            val = float(row['value'])
            tol = float(row['tolerance'])
            # simple check: read last line of probe
            with open(post_path) as pf:
                lines = pf.readlines()
                if lines:
                    last = lines[-1].strip().split()
                    if len(last) > 1:
                        u = float(last[1])
                        if abs(u - val) <= tol * val:
                            print(f'PASS: {qty}')
                        else:
                            print(f'FAIL: {qty} got {u} expected {val}')
                            sys.exit(1)
    print('ALL PASS')
    sys.exit(0)

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Requirement summary: group requests by type / status.
Usage: python3 requirement_summary.py requests.csv
CSV headers (Chinese or English): title, type, space, area, status, requester
"""
import csv, sys, os
from _i18n import normalize, val


def _open(path, **kwargs):
    import io
    if not os.path.exists(path):
        print(f'File not found: {path}')
        sys.exit(1)
    raw = open(path, 'rb').read()
    for enc in (kwargs.get('encoding', 'utf-8-sig'), 'gb18030', 'utf-8'):
        try:
            return io.StringIO(raw.decode(enc))
        except UnicodeDecodeError:
            continue
    print(f'Cannot decode file: {path}')
    sys.exit(1)

def main():
    if len(sys.argv) < 2:
        print('Usage: python3 requirement_summary.py requests.csv')
        sys.exit(1)
    rows = [normalize(r) for r in csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig'))]
    by_type, by_status = {}, {}
    for r in rows:
        by_type[r['type']] = by_type.get(r['type'], 0) + 1
        by_status[r['status']] = by_status.get(r['status'], 0) + 1
    print(f"Total requests: {len(rows)}\n")
    print("By type:")
    for k, v in by_type.items():
        print(f"  {k}: {v}")
    print("\nBy status:")
    for k, v in by_status.items():
        print(f"  {k}: {v}")
    pending = [r for r in rows if val(r['status']) in ('pending_approval', 'in_review')]
    if pending:
        print("\nPending approval:")
        for r in pending:
            print(f"  - {r['title']} ({r['type']}, {r['area']} sqm, requester {r['requester']})")

if __name__ == '__main__':
    main()

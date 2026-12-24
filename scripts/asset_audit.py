#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Asset audit: book vs actual, flag surplus / shortage.
Usage: python3 asset_audit.py assets.csv
CSV headers (Chinese or English): asset_name, category, book_qty, actual_qty, location
"""
import csv, sys, os
from _i18n import normalize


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
        print('Usage: python3 asset_audit.py assets.csv')
        sys.exit(1)
    rows = [normalize(r) for r in csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig'))]
    same = gain = loss = 0
    print(f"{'Asset':<18}{'Book':>7}{'Actual':>8}{'Diff':>7}  Result")
    print('-' * 52)
    for r in rows:
        book = int(r['book_qty'] or 0); real = int(r['actual_qty'] or 0)
        diff = real - book
        if diff == 0:
            same += 1; res = 'match'
        elif diff > 0:
            gain += 1; res = f'surplus +{diff}'
        else:
            loss += 1; res = f'shortage {diff}'
        print(f"{r['asset_name']:<18}{book:>7}{real:>8}{diff:>7}  {res}")
    print('-' * 52)
    print(f"Summary: match {same}, surplus {gain}, shortage {loss}")
    if loss:
        print('! Shortage detected: check for unrecorded issuance, loss, or disposal without write-off.')

if __name__ == '__main__':
    main()

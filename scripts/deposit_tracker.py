#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deposit tracker: summarize deposits by status (paid / held / exit inspection / refunded).
Usage: python3 deposit_tracker.py ledger.csv
CSV headers (Chinese or English): space_id, space_name, deposit_amount, deposit_status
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
        print('Usage: python3 deposit_tracker.py ledger.csv')
        sys.exit(1)
    rows = [normalize(r) for r in csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig'))]
    states = {'paid': [], 'held': [], 'exit_inspection': [], 'refunded': []}
    labels = {'paid': 'Paid', 'held': 'Held', 'exit_inspection': 'Exit inspection', 'refunded': 'Refunded / offset'}
    total = 0
    for r in rows:
        amt = float(r.get('deposit_amount') or 0)
        st = val(r.get('deposit_status', 'held')) or 'held'
        states.setdefault(st, []).append((r['space_name'], amt))
        total += amt
    print(f"Total deposits: {total:,.0f}\n")
    order = ['paid', 'held', 'exit_inspection', 'refunded']
    for st in order:
        items = states.get(st, [])
        subtotal = sum(a for _, a in items)
        print(f"[{labels[st]}] {len(items)} records, subtotal {subtotal:,.0f}")
        for name, amt in items:
            print(f"  - {name}: {amt:,.0f}")
    exit_check = states.get('exit_inspection', [])
    if exit_check:
        print(f"\n! {len(exit_check)} deposit(s) under exit inspection; follow up on refund/offset.")

if __name__ == '__main__':
    main()

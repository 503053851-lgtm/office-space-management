#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lease expiry scanner: expired / due today / within 7 days / within 30 days.
Usage: python3 lease_scanner.py ledger.csv [--today YYYY-MM-DD]
CSV headers (Chinese or English): space_id, space_name, site_name, lease_expiry, deposit_amount, deposit_status
"""
import csv, sys, os, argparse
from datetime import datetime, date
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
    ap = argparse.ArgumentParser()
    ap.add_argument('csv_path')
    ap.add_argument('--today', default=None, help='baseline date YYYY-MM-DD, defaults to today')
    args = ap.parse_args()
    today = datetime.strptime(args.today, '%Y-%m-%d').date() if args.today else date.today()
    rows = [normalize(r) for r in csv.DictReader(_open(args.csv_path, encoding='utf-8-sig'))]
    expired, urgent, warning, info = [], [], [], []
    for r in rows:
        end = r.get('lease_expiry', '').strip()
        if not end:
            continue
        try:
            d = datetime.strptime(end, '%Y-%m-%d').date()
        except ValueError:
            print(f'  Note: skipping invalid date in "{r.get("space_name", "")}" ({end}); use YYYY-MM-DD')
            continue
        days = (d - today).days
        item = f"{r['space_name']}({r.get('space_id', '')}) expires {end}, {days} days, deposit {r.get('deposit_amount', '0')} ({r.get('deposit_status', '')})"
        if days < 0:
            expired.append(item)
        elif days == 0:
            urgent.append(item)
        elif days <= 7:
            warning.append(item)
        elif days <= 30:
            info.append(item)
    print(f"Baseline date: {today}\n")
    print(f"[Expired {len(expired)}]"); [print('  ' + x) for x in expired]
    print(f"[Due today {len(urgent)}]"); [print('  ' + x) for x in urgent]
    print(f"[Due within 7 days {len(warning)}]"); [print('  ' + x) for x in warning]
    print(f"[Due within 30 days {len(info)}]"); [print('  ' + x) for x in info]

if __name__ == '__main__':
    main()

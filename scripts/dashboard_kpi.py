#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dashboard KPIs: global metrics + health check.
Usage: python3 dashboard_kpi.py ledger.csv
CSV headers (Chinese or English): space_id, space_name, area, seats, monthly_rent, lease_expiry, deposit_status
"""
import csv, sys, os
from datetime import datetime, date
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
        print('Usage: python3 dashboard_kpi.py ledger.csv')
        sys.exit(1)
    rows = [normalize(r) for r in csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig'))]
    today = date.today()
    total_area = sum(float(r['area'] or 0) for r in rows)
    total_cap = sum(float(r['seats'] or 0) for r in rows)
    total_rent = sum(float(r['monthly_rent'] or 0) for r in rows)
    per_sqm = total_rent / total_area if total_area else 0
    per_seat = total_rent / total_cap if total_cap else 0
    expiring = 0
    for r in rows:
        end = r.get('lease_expiry', '').strip()
        if end:
            try:
                d = datetime.strptime(end, '%Y-%m-%d').date()
            except ValueError:
                continue
            if 0 <= (d - today).days <= 30:
                expiring += 1
    exit_check = sum(1 for r in rows if val(r.get('deposit_status')) == 'exit_inspection')
    print("=== Space Management KPIs ===\n")
    print(f"Total spaces: {len(rows)}")
    print(f"Total area: {total_area:.0f} sqm, total seats: {total_cap:.0f}")
    print(f"Total monthly rent: {total_rent:,.0f}, per sqm: {per_sqm:.2f}, per seat: {per_seat:.2f}")
    print(f"Leases expiring within 30 days: {expiring}")
    print(f"Deposits under exit inspection: {exit_check}")
    print("\n=== Top priorities ===")
    alerts = []
    if expiring > 0:
        alerts.append(f"{expiring} lease(s) expiring within 30 days")
    if exit_check > 0:
        alerts.append(f"{exit_check} deposit(s) in exit inspection")
    if not alerts:
        print("Nothing urgent")
    else:
        for a in alerts:
            print(f"  - {a}")

if __name__ == '__main__':
    main()

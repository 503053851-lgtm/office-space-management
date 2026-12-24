#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Workstation utilization: occupancy / vacancy / cost per seat.
Usage: python3 workstation_utilization.py workstations.csv
CSV headers (Chinese or English): space_name, total_seats, occupied_seats, total_cost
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
        print('Usage: python3 workstation_utilization.py workstations.csv')
        sys.exit(1)
    rows = [normalize(r) for r in csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig'))]
    total_cap = total_occ = total_cost = 0
    print(f"{'Space':<16}{'Seats':>7}{'Occupied':>9}{'Utilization':>12}{'Vacant':>8}{'Cost/seat':>11}")
    print('-' * 63)
    for r in rows:
        cap = int(r['total_seats'] or 0); occ = int(r['occupied_seats'] or 0)
        cost = float(r['total_cost'] or 0)
        rate = occ / cap * 100 if cap else 0
        vac = cap - occ
        per = cost / cap if cap else 0
        total_cap += cap; total_occ += occ; total_cost += cost
        flag = ' !vacant' if cap and rate < 70 else ''
        print(f"{r['space_name']:<16}{cap:>7}{occ:>9}{rate:>11.1f}%{vac:>8}{per:>11.2f}{flag}")
    print('-' * 63)
    print(f"Total: seats {total_cap}, occupied {total_occ}, utilization {total_occ / total_cap * 100 if total_cap else 0:.1f}%, avg cost/seat {total_cost / total_cap if total_cap else 0:.2f}/month")

if __name__ == '__main__':
    main()

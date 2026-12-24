#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Site comparison: compare candidates by total / per sqm / per seat, flag the low-total-high-per-seat trap.
Usage: python3 site_comparison.py candidates.csv
CSV headers (Chinese or English): candidate_name, area, seats, monthly_rent, property_fee, location_score, compliant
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
        print('Usage: python3 site_comparison.py candidates.csv')
        sys.exit(1)
    rows = [normalize(r) for r in csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig'))]
    data = []
    for r in rows:
        area = float(r['area'] or 0); cap = float(r['seats'] or 0)
        rent = float(r['monthly_rent'] or 0); prop = float(r['property_fee'] or 0)
        total = rent + prop
        data.append({
            'name': r['candidate_name'], 'area': area, 'cap': cap, 'total': total,
            'per_sqm': total / area if area else 0, 'per_seat': total / cap if cap else 0,
            'loc': int(float(r.get('location_score') or 0)), 'ok': val(r.get('compliant') or 'no') == 'yes',
        })
    data.sort(key=lambda x: x['per_seat'])
    print(f"{'Candidate':<16}{'Area':>7}{'Seats':>7}{'Total':>11}{'Per sqm':>10}{'Per seat':>10}{'Score':>6}{'OK':>4}")
    print('-' * 71)
    for d in data:
        print(f"{d['name']:<16}{d['area']:>7.0f}{d['cap']:>7.0f}{d['total']:>11.0f}{d['per_sqm']:>10.2f}{d['per_seat']:>10.2f}{d['loc']:>6}{'Yes' if d['ok'] else 'No':>4}")
    print('\nNotes:')
    lowest_total = min(data, key=lambda x: x['total'])
    lowest_seat = data[0]
    if lowest_total['name'] != lowest_seat['name']:
        print(f"  ! '{lowest_total['name']}' has the lowest total but '{lowest_seat['name']}' has the lowest per-seat cost - lowest total is not always the best value; compare per-seat.")
    bad = [d['name'] for d in data if not d['ok']]
    if bad:
        print(f"  ! Non-compliant candidates: {', '.join(bad)} - exclude first.")

if __name__ == '__main__':
    main()

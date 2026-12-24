#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cost calculator: cost per sqm / per seat, year-over-year change, reduction score.
Usage: python3 cost_calculator.py input.csv [--target annual_target_pct]
CSV headers (Chinese or English): site_name, area, seats, monthly_rent, property_fee, utilities, other_costs, prior_year_cost
"""
import csv, sys, os, argparse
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
    ap.add_argument('--target', type=float, default=None, help='annual cost-reduction target (%), for scoring')
    args = ap.parse_args()
    rows = [normalize(r) for r in csv.DictReader(_open(args.csv_path, encoding='utf-8-sig'))]
    print(f"{'Site':<16}{'Area':>8}{'Seats':>7}{'Total':>12}{'Cost/sqm':>11}{'Cost/seat':>11}{'YoY':>9}")
    print('-' * 74)
    for r in rows:
        area = float(r.get('area', '0') or 0); seats = float(r.get('seats', '0') or 0)
        rent = float(r.get('monthly_rent', '0') or 0); prop = float(r.get('property_fee', '0') or 0)
        util = float(r.get('utilities', '0') or 0); other = float(r.get('other_costs', '0') or 0)
        total = rent + prop + util + other
        per_sqm = total / area if area else 0
        per_seat = total / seats if seats else 0
        last = float(r.get('prior_year_cost', '0') or 0)
        yoy = (last - total) / last * 100 if last else 0
        print(f"{r.get('site_name', ''):<16}{area:>8.0f}{seats:>7.0f}{total:>12.0f}{per_sqm:>11.2f}{per_seat:>11.2f}{yoy:>8.1f}%")
    if args.target is not None:
        if args.target == 0:
            print('\nNote: reduction target cannot be 0; skipped scoring.')
            return
        print(f'\nReduction score (baseline = {args.target}% annual target):')
        for r in rows:
            total = sum(float(r.get(k, '0') or 0) for k in ('monthly_rent', 'property_fee', 'utilities', 'other_costs'))
            last = float(r.get('prior_year_cost', '0') or 0)
            yoy = (last - total) / last * 100 if last else 0
            score = max(0, min(100, yoy / args.target * 50))
            print(f"  {r.get('site_name', '')}: YoY {yoy:.2f}% -> score {score:.1f}")

if __name__ == '__main__':
    main()

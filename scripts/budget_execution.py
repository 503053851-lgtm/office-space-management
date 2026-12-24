#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Budget execution: execution rate vs time progress, flag overrun risk.
Usage: python3 budget_execution.py budget.csv --month elapsed_months [--year-months 12]
CSV headers (Chinese or English): site_name, annual_budget, spent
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
    ap.add_argument('--month', type=int, required=True, help='elapsed months (1-12)')
    ap.add_argument('--year-months', type=int, default=12)
    args = ap.parse_args()
    rows = [normalize(r) for r in csv.DictReader(_open(args.csv_path, encoding='utf-8-sig'))]
    time_progress = args.month / args.year_months * 100
    print(f"Time progress: {time_progress:.1f}% ({args.month}/{args.year_months} months)\n")
    print(f"{'Site':<16}{'Budget':>13}{'Spent':>13}{'Execution':>11}  Verdict")
    print('-' * 62)
    for r in rows:
        b = float(r['annual_budget'] or 0); s = float(r['spent'] or 0)
        rate = s / b * 100 if b else 0
        if b == 0:
            print(f"{r['site_name']:<16}{'0':>13}{s:>13,.0f}{'—':>11}  budget is 0")
            continue
        if rate > time_progress + 10:
            verdict = '!overrun risk'
        elif rate > time_progress:
            verdict = 'high'
        elif rate < time_progress - 10:
            verdict = 'underspent'
        else:
            verdict = 'on track'
        print(f"{r['site_name']:<16}{b:>13,.0f}{s:>13,.0f}{rate:>10.1f}%  {verdict}")

if __name__ == '__main__':
    main()

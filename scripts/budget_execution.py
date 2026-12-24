#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""预算执行：执行率 vs 时间进度，标超支风险。
用法: python3 budget_execution.py 预算.csv --month 已过月数 --year-months 12
输入 CSV 表头: Site名称,年度预算,已花费
"""
import csv, sys, os, argparse


def _open(path, **kwargs):
    import io
    if not os.path.exists(path):
        print(f'文件不存在：{path}')
        sys.exit(1)
    raw = open(path, 'rb').read()
    for enc in (kwargs.get('encoding', 'utf-8-sig'), 'gb18030', 'utf-8'):
        try:
            return io.StringIO(raw.decode(enc))
        except UnicodeDecodeError:
            continue
    print(f'无法识别文件编码：{path}')
    sys.exit(1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('csv_path')
    ap.add_argument('--month', type=int, required=True, help='已过月数(1-12)')
    ap.add_argument('--year-months', type=int, default=12)
    args = ap.parse_args()
    rows = list(csv.DictReader(_open(args.csv_path, encoding='utf-8-sig')))
    time_progress = args.month / args.year_months * 100
    print(f"时间进度: {time_progress:.1f}%（已过 {args.month}/{args.year_months} 月）\n")
    print(f"{'Site':<16}{'预算':>12}{'已花费':>12}{'执行率':>9}  判断")
    print('-'*60)
    for r in rows:
        b = float(r['年度预算'] or 0); s = float(r['已花费'] or 0)
        rate = s/b*100 if b else 0
        if b == 0:
            print(f"{r['Site名称']:<16}{'0':>12}{s:>12,.0f}{'—':>9}  预算为0"); continue
        if rate > time_progress + 10: judge = '⚠超支风险'
        elif rate > time_progress: judge = '偏高'
        elif rate < time_progress - 10: judge = '富余'
        else: judge = '正常'
        print(f"{r['Site名称']:<16}{b:>12,.0f}{s:>12,.0f}{rate:>8.1f}%  {judge}")

if __name__ == '__main__':
    main()

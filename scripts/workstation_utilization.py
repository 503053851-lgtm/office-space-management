#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""工位利用率：占用率/空置率/单工位成本。
用法: python3 workstation_utilization.py 工位.csv
输入 CSV 表头: 空间名称,总工位数,已占用数,空间总成本
"""
import csv, sys, os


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
    if len(sys.argv) < 2:
        print('用法: python3 workstation_utilization.py 工位.csv'); sys.exit(1)
    rows = list(csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig')))
    total_cap = total_occ = total_cost = 0
    print(f"{'空间':<14}{'总工位':>7}{'已占用':>7}{'占用率':>8}{'空置':>6}{'单工位成本':>10}")
    print('-'*56)
    for r in rows:
        cap = int(r['总工位数'] or 0); occ = int(r['已占用数'] or 0)
        cost = float(r['空间总成本'] or 0)
        rate = occ/cap*100 if cap else 0
        vac = cap - occ
        per = cost/cap if cap else 0
        total_cap += cap; total_occ += occ; total_cost += cost
        flag = ' ⚠空置' if cap and rate < 70 else ''
        print(f"{r['空间名称']:<14}{cap:>7}{occ:>7}{rate:>7.1f}%{vac:>6}{per:>10.2f}{flag}")
    print('-'*56)
    print(f"总计: 工位 {total_cap}, 已占用 {total_occ}, 总占用率 {total_occ/total_cap*100 if total_cap else 0:.1f}%, 平均单工位成本 {total_cost/total_cap if total_cap else 0:.2f} 元/月")

if __name__ == '__main__':
    main()

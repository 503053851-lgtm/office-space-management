#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""成本计算：单平米/单工位成本、同比降幅、降本得分。
用法: python3 cost_calculator.py 输入.csv [--target 全年目标值%]
输入 CSV 表头: 场地名称,面积,工位数,月租金,物业费,水电费,其他成本,去年同期总成本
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
    ap.add_argument('--target', type=float, default=None, help='全年降本目标值(%), 用于算降本得分')
    args = ap.parse_args()
    rows = list(csv.DictReader(_open(args.csv_path, encoding='utf-8-sig')))
    print(f"{'场地':<14}{'面积':>6}{'工位':>6}{'总成本':>10}{'单平米':>9}{'单工位':>9}{'同比降幅':>10}")
    print('-' * 70)
    for r in rows:
        area = float(r.get('面积','0') or 0); cap = float(r.get('工位数','0') or 0)
        rent = float(r.get('月租金','0') or 0); prop = float(r.get('物业费','0') or 0)
        util = float(r.get('水电费','0') or 0); other = float(r.get('其他成本','0') or 0)
        total = rent + prop + util + other
        per_sqm = total / area if area else 0
        per_seat = total / cap if cap else 0
        last = float(r.get('去年同期总成本','0') or 0)
        drop = (last - total) / last * 100 if last else 0
        print(f"{r.get('场地名称',''):<14}{area:>6.0f}{cap:>6.0f}{total:>10.0f}{per_sqm:>9.2f}{per_seat:>9.2f}{drop:>9.2f}%")
    if args.target is not None:
        if args.target == 0:
            print('\n提示：降本目标值不能为 0，跳过降本得分。')
            return
        print('\n降本考核(基准值=全年目标值 {}%)：'.format(args.target))
        for r in rows:
            area = float(r.get('面积','0') or 0); cap = float(r.get('工位数','0') or 0)
            total = float(r.get('月租金','0') or 0)+float(r.get('物业费','0') or 0)+float(r.get('水电费','0') or 0)+float(r.get('其他成本','0') or 0)
            last = float(r.get('去年同期总成本','0') or 0)
            drop = (last-total)/last*100 if last else 0
            score = max(0, min(100, drop/args.target*50))
            print(f"  {r.get('场地名称','')}: 降幅{drop:.2f}% -> 得分 {score:.1f}")

if __name__ == '__main__':
    main()

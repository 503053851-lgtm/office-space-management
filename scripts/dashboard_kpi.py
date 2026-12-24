#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""驾驶舱 KPI：全局指标 + 健康度判断。
用法: python3 dashboard_kpi.py 台账.csv
输入 CSV 表头: 空间编号,空间名称,面积,工位数,月租金,租赁到期,押金状态
"""
import csv, sys, os
from datetime import datetime, date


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
        print('用法: python3 dashboard_kpi.py 台账.csv'); sys.exit(1)
    rows = list(csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig')))
    today = date.today()
    total_area = sum(float(r['面积'] or 0) for r in rows)
    total_cap = sum(float(r['工位数'] or 0) for r in rows)
    total_rent = sum(float(r['月租金'] or 0) for r in rows)
    per_sqm = total_rent/total_area if total_area else 0
    per_seat = total_rent/total_cap if total_cap else 0
    # 到期分档
    expiring = 0
    for r in rows:
        end = r.get('租赁到期','').strip()
        if end:
            try:
                d = datetime.strptime(end, '%Y-%m-%d').date()
            except ValueError:
                continue
            if 0 <= (d-today).days <= 30: expiring += 1
    # 押金状态
    exit_check = sum(1 for r in rows if r.get('押金状态') == '退租验收')
    print("=== 空间管理 KPI ===\n")
    print(f"空间总数: {len(rows)}")
    print(f"总面积: {total_area:.0f} ㎡, 总工位: {total_cap:.0f}")
    print(f"总月租: {total_rent:,.0f} 元, 单平米: {per_sqm:.2f}, 单工位: {per_seat:.2f}")
    print(f"合同 30 天内到期: {expiring} 个")
    print(f"押金退租验收中: {exit_check} 笔")
    print("\n=== 最该先处理 ===")
    alerts = []
    if expiring > 0: alerts.append(f"合同 30 天内到期 {expiring} 个")
    if exit_check > 0: alerts.append(f"押金退租验收 {exit_check} 笔待跟进")
    if not alerts:
        print("无紧急项")
    else:
        for a in alerts: print(f"  - {a}")

if __name__ == '__main__':
    main()

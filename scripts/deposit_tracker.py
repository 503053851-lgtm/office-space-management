#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""押金链追踪：按状态汇总押金（缴纳/使用中/退租验收/退还抵扣）。
用法: python3 deposit_tracker.py 台账.csv
输入 CSV 表头: 空间编号,空间名称,押金金额,押金状态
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
        print('用法: python3 deposit_tracker.py 台账.csv'); sys.exit(1)
    rows = list(csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig')))
    states = {'缴纳': [], '使用中': [], '退租验收': [], '退还抵扣': []}
    total = 0
    for r in rows:
        amt = float(r.get('押金金额') or 0)
        st = r.get('押金状态','使用中') or '使用中'
        states.setdefault(st, []).append((r['空间名称'], amt))
        total += amt
    print(f"押金总额: {total:,.0f} 元\n")
    order = ['缴纳','使用中','退租验收','退还抵扣']
    for st in order:
        items = states.get(st, [])
        subtotal = sum(a for _, a in items)
        print(f"【{st}】{len(items)} 笔, 小计 {subtotal:,.0f} 元")
        for name, amt in items:
            print(f"  - {name}: {amt:,.0f} 元")
    # 链式提醒
    exit_check = states.get('退租验收', [])
    if exit_check:
        print(f"\n⚠ 有 {len(exit_check)} 笔押金在退租验收阶段，需跟进退还/抵扣。")

if __name__ == '__main__':
    main()

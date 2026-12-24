#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""资产盘点：账面 vs 实盘，标出盘盈/盘亏。
用法: python3 asset_audit.py 盘点表.csv
输入 CSV 表头: 资产名称,类别,账面数量,实盘数量,存放空间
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
        print('用法: python3 asset_audit.py 盘点表.csv'); sys.exit(1)
    rows = list(csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig')))
    same = gain = loss = 0
    print(f"{'资产':<16}{'账面':>6}{'实盘':>6}{'差异':>6}  结果")
    print('-'*50)
    for r in rows:
        book = int(r['账面数量'] or 0); real = int(r['实盘数量'] or 0)
        diff = real - book
        if diff == 0: same += 1; res = '一致'
        elif diff > 0: gain += 1; res = f'盘盈 +{diff}'
        else: loss += 1; res = f'盘亏 {diff}'
        print(f"{r['资产名称']:<16}{book:>6}{real:>6}{diff:>6}  {res}")
    print('-'*50)
    print(f"合计: 一致 {same} 项, 盘盈 {gain} 项, 盘亏 {loss} 项")
    if loss:
        print('⚠ 有盘亏，需追查：领用未登记 / 丢失 / 报废未销账。')

if __name__ == '__main__':
    main()

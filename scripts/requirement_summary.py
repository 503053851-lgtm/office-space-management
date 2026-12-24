#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""需求汇总：按类型/状态汇总需求提报。
用法: python3 requirement_summary.py 需求.csv
输入 CSV 表头: 需求标题,类型,空间,面积,状态,提报人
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
        print('用法: python3 requirement_summary.py 需求.csv'); sys.exit(1)
    rows = list(csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig')))
    by_type, by_status = {}, {}
    for r in rows:
        by_type[r['类型']] = by_type.get(r['类型'], 0) + 1
        by_status[r['状态']] = by_status.get(r['状态'], 0) + 1
    print(f"需求总数: {len(rows)}\n")
    print("按类型:")
    for k, v in by_type.items(): print(f"  {k}: {v}")
    print("\n按状态:")
    for k, v in by_status.items(): print(f"  {k}: {v}")
    pending = [r for r in rows if r['状态'] in ('待审批','审批中')]
    if pending:
        print("\n待审批需求:")
        for r in pending: print(f"  - {r['需求标题']} ({r['类型']}, {r['面积']}㎡, 提报人 {r['提报人']})")

if __name__ == '__main__':
    main()

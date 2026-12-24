#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""人员-空间对应：检查每个 Site 是否有负责人。
用法: python3 people_site.py 人员.csv 空间.csv
人员 CSV 表头: 姓名,角色,负责Site
空间 CSV 表头: Site名称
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
    if len(sys.argv) < 3:
        print('用法: python3 people_site.py 人员.csv 空间.csv'); sys.exit(1)
    people = list(csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig')))
    sites = list(csv.DictReader(_open(sys.argv[2], encoding='utf-8-sig')))
    covered = set()
    for p in people:
        for s in (p.get('负责Site') or '').replace('，',',').split(','):
            if s.strip(): covered.add(s.strip())
    all_sites = [r['Site名称'] for r in sites]
    missing = [s for s in all_sites if s not in covered]
    print(f"人员 {len(people)} 人, 覆盖 Site {len(covered)} 个, 共 {len(all_sites)} 个 Site\n")
    print("人员分工:")
    for p in people:
        print(f"  {p['姓名']} ({p['角色']}) -> {p.get('负责Site','')}")
    if missing:
        print(f"\n⚠ 以下 Site 无负责人:")
        for s in missing: print(f"  - {s}")

if __name__ == '__main__':
    main()

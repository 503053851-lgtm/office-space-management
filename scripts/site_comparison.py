#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""选址比价：多个候选场地按 总价/单平米/单工位 对比，点出「总价低但单工位高」的陷阱。
用法: python3 site_comparison.py 比价.csv
输入 CSV 表头: 候选名称,面积,工位数,月租金,物业费,位置评分(1-10),合规(是/否)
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
        print('用法: python3 site_comparison.py 比价.csv'); sys.exit(1)
    rows = list(csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig')))
    data = []
    for r in rows:
        area = float(r['面积'] or 0); cap = float(r['工位数'] or 0)
        rent = float(r['月租金'] or 0); prop = float(r['物业费'] or 0)
        total = rent + prop
        data.append({
            'name': r['候选名称'], 'area': area, 'cap': cap, 'total': total,
            'per_sqm': total/area if area else 0, 'per_seat': total/cap if cap else 0,
            'loc': int((r.get('位置评分') or r.get('位置评分(1-10)') or '0')), 'ok': (r.get('合规') or r.get('合规(是/否)') or '否') == '是'
        })
    # 按单工位成本排序（最该看的指标）
    data.sort(key=lambda x: x['per_seat'])
    print(f"{'候选场地':<14}{'面积':>6}{'工位':>6}{'总价':>10}{'单平米':>9}{'单工位':>9}{'位置':>5}{'合规':>4}")
    print('-'*66)
    for d in data:
        print(f"{d['name']:<14}{d['area']:>6.0f}{d['cap']:>6.0f}{d['total']:>10.0f}{d['per_sqm']:>9.2f}{d['per_seat']:>9.2f}{d['loc']:>5}{'是' if d['ok'] else '否':>4}")
    # 提示陷阱
    print('\n提示：')
    lowest_total = min(data, key=lambda x: x['total'])
    lowest_seat = data[0]
    if lowest_total['name'] != lowest_seat['name']:
        print(f"  ⚠ 总价最低的是「{lowest_total['name']}」，但单工位成本最低的是「{lowest_seat['name']}」——总价低不等于划算，看单工位。")
    bad = [d['name'] for d in data if not d['ok']]
    if bad:
        print(f"  ⚠ 合规不过的候选：{', '.join(bad)}，先排除。")

if __name__ == '__main__':
    main()

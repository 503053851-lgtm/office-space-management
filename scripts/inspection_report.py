#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""巡检报告：按巡检结果(正常/发现问题/严重隐患) + 工单状态 汇总，生成销号闭环清单。
用法: python3 inspection_report.py 巡检.csv
输入 CSV 表头: 巡检日期,空间名称,巡检项,巡检结果,问题描述,整改责任人,整改期限,关联工单状态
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
        print('用法: python3 inspection_report.py 巡检.csv'); sys.exit(1)
    rows = list(csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig')))
    normal = [r for r in rows if r['巡检结果'] == '正常']
    issue = [r for r in rows if r['巡检结果'] == '发现问题']
    critical = [r for r in rows if r['巡检结果'] == '严重隐患']
    open_items = [r for r in rows if r['关联工单状态'] in ('待处理','处理中') and r['巡检结果'] != '严重隐患']
    done = [r for r in rows if r['关联工单状态'] == '已完成']
    print(f"本次巡检 {len(rows)} 项：正常 {len(normal)}，发现问题 {len(issue)}，严重隐患 {len(critical)}")
    print(f"闭环情况：已完成销号 {len(done)} 项，未闭环 {len(open_items)} 项\n")
    if critical:
        print("【严重隐患】(最高优先级)")
        for r in critical:
            print(f"  - {r['空间名称']} / {r['巡检项']}: {r['问题描述']} | 责任人 {r['整改责任人']} | 期限 {r['整改期限']} | 状态 {r['关联工单状态']}")
    if open_items:
        print("【未闭环项】(需催办)")
        for r in open_items:
            print(f"  - {r['空间名称']} / {r['巡检项']}: {r['问题描述']} | 责任人 {r['整改责任人']} | 期限 {r['整改期限']}")
    else:
        print("✓ 全部隐患已闭环销号。")

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""合同到期扫描：输出 30 天/7 天内到期、已过期 的合同（三档口径）。
用法: python3 lease_scanner.py 台账.csv [--today YYYY-MM-DD]
输入 CSV 表头: 空间编号,空间名称,Site名称,租赁到期,押金金额,押金状态
"""
import csv, sys, os, argparse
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
    ap = argparse.ArgumentParser()
    ap.add_argument('csv_path')
    ap.add_argument('--today', default=None, help='基准日期 YYYY-MM-DD, 默认今天')
    args = ap.parse_args()
    today = datetime.strptime(args.today, '%Y-%m-%d').date() if args.today else date.today()
    rows = list(csv.DictReader(_open(args.csv_path, encoding='utf-8-sig')))
    urgent, warning, info, expired = [], [], [], []
    for r in rows:
        end = r.get('租赁到期','').strip()
        if not end: continue
        try:
            d = datetime.strptime(end, '%Y-%m-%d').date()
        except ValueError:
            print(f'  提示：跳过日期格式不对的行「{r.get("空间名称","")}」({end})，请用 YYYY-MM-DD')
            continue
        days = (d - today).days
        item = f"{r['空间名称']}({r.get('空间编号','')}) 到期 {end}, 剩余 {days} 天, 押金 {r.get('押金金额','0')} 元/{r.get('押金状态','')}"
        if days < 0: expired.append(item)
        elif days == 0: urgent.append(item)
        elif days <= 7: warning.append(item)
        elif days <= 30: info.append(item)
    print(f"基准日期: {today}\n")
    print(f"【已过期 {len(expired)} 条】"); [print('  '+x) for x in expired]
    print(f"【当天到期 {len(urgent)} 条】"); [print('  '+x) for x in urgent]
    print(f"【7 天内到期 {len(warning)} 条】"); [print('  '+x) for x in warning]
    print(f"【30 天内到期 {len(info)} 条】"); [print('  '+x) for x in info]

if __name__ == '__main__':
    main()

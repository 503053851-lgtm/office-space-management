#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Inspection report: summarize by result (normal / issue / critical) + work-order status.
Usage: python3 inspection_report.py inspection.csv
CSV headers (Chinese or English): inspection_date, space_name, inspection_item, result, issue, owner, due_date, work_order_status
"""
import csv, sys, os
from _i18n import normalize, val


def _open(path, **kwargs):
    import io
    if not os.path.exists(path):
        print(f'File not found: {path}')
        sys.exit(1)
    raw = open(path, 'rb').read()
    for enc in (kwargs.get('encoding', 'utf-8-sig'), 'gb18030', 'utf-8'):
        try:
            return io.StringIO(raw.decode(enc))
        except UnicodeDecodeError:
            continue
    print(f'Cannot decode file: {path}')
    sys.exit(1)

def main():
    if len(sys.argv) < 2:
        print('Usage: python3 inspection_report.py inspection.csv')
        sys.exit(1)
    rows = [normalize(r) for r in csv.DictReader(_open(sys.argv[1], encoding='utf-8-sig'))]
    normal = [r for r in rows if val(r['result']) == 'normal']
    issue = [r for r in rows if val(r['result']) == 'issue']
    critical = [r for r in rows if val(r['result']) == 'critical']
    open_items = [r for r in rows if val(r['work_order_status']) in ('pending', 'in_progress') and val(r['result']) != 'critical']
    critical_open = [r for r in critical if val(r['work_order_status']) != 'done']
    done = [r for r in rows if val(r['work_order_status']) == 'done']
    open_count = len(open_items) + len(critical_open)
    print(f"This inspection: {len(rows)} items - normal {len(normal)}, issues {len(issue)}, critical {len(critical)}")
    print(f"Closure: {len(done)} closed, {open_count} open\n")
    if critical:
        print("[Critical] (highest priority)")
        for r in critical:
            print(f"  - {r['space_name']} / {r['inspection_item']}: {r['issue']} | owner {r['owner']} | due {r['due_date']} | status {r['work_order_status']}")
    if open_items:
        print("[Open items] (needs follow-up)")
        for r in open_items:
            print(f"  - {r['space_name']} / {r['inspection_item']}: {r['issue']} | owner {r['owner']} | due {r['due_date']}")
    if not open_items and not critical_open:
        print("All issues closed.")

if __name__ == '__main__':
    main()

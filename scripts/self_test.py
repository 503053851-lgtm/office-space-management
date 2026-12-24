#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Script self-test: run all 11 scripts with English headers, then a Chinese-header regression.
Usage: python3 self_test.py
"""
import csv, os, subprocess, sys, tempfile
from _i18n import FIELD_ALIASES, VALUE_ALIASES

HERE = os.path.dirname(os.path.abspath(__file__))


def write(name, header, rows):
    p = os.path.join(tempfile.gettempdir(), name)
    with open(p, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
    return p


def run(args):
    r = subprocess.run([sys.executable, os.path.join(HERE, args[0])] + args[1:], capture_output=True, text=True, timeout=30)
    return r.returncode, (r.stdout or '') + (r.stderr or '')


# English canonical sample data: (label, script_args, header, rows)
SAMPLES = [
    ('cost', ['cost_calculator.py', '--target', '10'],
     ['site_name', 'area', 'seats', 'monthly_rent', 'property_fee', 'utilities', 'other_costs', 'prior_year_cost'],
     [['HQ', 300, 80, 45000, 6000, 8000, 2000, 64000]]),
    ('lease', ['lease_scanner.py', '--today', '2026-12-17'],
     ['space_id', 'space_name', 'site_name', 'lease_expiry', 'deposit_amount', 'deposit_status'],
     [['BJ-A101', 'GM office', 'HQ', '2026-12-20', 40500, 'held'], ['SH-A101', 'R&D 2', 'SH', '2027-01-31', 162000, 'exit_inspection']]),
    ('deposit', ['deposit_tracker.py'],
     ['space_id', 'space_name', 'deposit_amount', 'deposit_status'],
     [['BJ-A101', 'GM office', 40500, 'held'], ['SH-A101', 'R&D 2', 162000, 'exit_inspection']]),
    ('dashboard', ['dashboard_kpi.py'],
     ['space_id', 'space_name', 'area', 'seats', 'monthly_rent', 'lease_expiry', 'deposit_status'],
     [['BJ-A101', 'GM office', 45, 1, 13500, '2026-12-20', 'held'], ['SH-A101', 'R&D 2', 180, 45, 54000, '2027-01-31', 'exit_inspection']]),
    ('comparison', ['site_comparison.py'],
     ['candidate_name', 'area', 'seats', 'monthly_rent', 'property_fee', 'location_score', 'compliant'],
     [['A', 300, 80, 45000, 6000, 9, 'yes'], ['B', 350, 90, 40000, 5000, 6, 'yes']]),
    ('inspection', ['inspection_report.py'],
     ['inspection_date', 'space_name', 'inspection_item', 'result', 'issue', 'owner', 'due_date', 'work_order_status'],
     [['2026-12-01', 'HQ', 'Fire exit', 'issue', 'blocked', 'Zhang San', '2026-12-07', 'in_progress'],
      ['2026-12-01', 'HQ', 'Electrical', 'normal', '', '', '', '']]),
    ('workstation', ['workstation_utilization.py'],
     ['space_name', 'total_seats', 'occupied_seats', 'total_cost'],
     [['HQ', 80, 60, 61000]]),
    ('asset', ['asset_audit.py'],
     ['asset_name', 'category', 'book_qty', 'actual_qty', 'location'],
     [['Laptop', 'IT', 20, 20, 'HQ'], ['Desk', 'Furniture', 50, 48, 'HQ']]),
    ('requirement', ['requirement_summary.py'],
     ['title', 'type', 'space', 'area', 'status', 'requester'],
     [['Expand', 'expansion', 'Shenzhen', 200, 'pending_approval', 'Wang Qiang']]),
    ('budget', ['budget_execution.py', '--month', '8'],
     ['site_name', 'annual_budget', 'spent'],
     [['Beijing', 425000, 300000]]),
    ('people', ['people_site.py', 'sites'],
     ['name', 'role', 'responsible_site'],
     [['Zhang San', 'site manager', 'Beijing HQ']]),
]

CN_HEADER = {}
for _cn, _en in FIELD_ALIASES.items():
    CN_HEADER.setdefault(_en, _cn)
CN_VALUE = {en: cn for cn, en in VALUE_ALIASES.items()}


def cn_row(row):
    return [CN_VALUE.get(v, v) if isinstance(v, str) else v for v in row]


def main():
    tests = []
    cn_tests = []
    for label, args, header, rows in SAMPLES:
        if label == 'people':
            # people_site needs two files
            pp = write('t_people.csv', header, rows)
            ss = write('t_sites.csv', ['site_name'], [['Beijing HQ'], ['Shanghai R&D']])
            tests.append((label, run(['people_site.py', pp, ss])))
            pp_cn = write('t_people_cn.csv', [CN_HEADER.get(h, h) for h in header], [cn_row(r) for r in rows])
            ss_cn = write('t_sites_cn.csv', [CN_HEADER.get('site_name', 'site_name')], [['Beijing HQ'], ['Shanghai R&D']])
            cn_tests.append((label, run(['people_site.py', pp_cn, ss_cn])))
            continue
        p = write(f't_{label}.csv', header, rows)
        tests.append((label, run(args + [p])))
        p_cn = write(f't_{label}_cn.csv', [CN_HEADER.get(h, h) for h in header], [cn_row(r) for r in rows])
        cn_tests.append((label, run(args + [p_cn])))

    print('=== English headers ===')
    ok = 0
    for name, (code, out) in tests:
        status = 'pass' if code == 0 else 'FAIL'
        if code == 0:
            ok += 1
        print(f'{status}  {name}')
        if code != 0 and out.strip():
            print('    ' + out.strip().split(chr(10))[0])

    print('\n=== Chinese header regression ===')
    cn_ok = 0
    for name, (code, out) in cn_tests:
        status = 'pass' if code == 0 else 'FAIL'
        if code == 0:
            cn_ok += 1
        print(f'{status}  {name}')
        if code != 0 and out.strip():
            print('    ' + out.strip().split(chr(10))[0])

    print(f'\nResult: English {ok}/{len(tests)} pass, Chinese {cn_ok}/{len(cn_tests)} pass')

    # Field consistency: scripts read exactly the fields present in templates.
    pairs = {
        'cost_calculator.py': 'cost_table.csv',
        'lease_scanner.py': 'contract_ledger.csv',
        'deposit_tracker.py': 'contract_ledger.csv',
        'dashboard_kpi.py': 'contract_ledger.csv',
        'site_comparison.py': 'site_comparison.csv',
        'inspection_report.py': 'inspection_table.csv',
        'workstation_utilization.py': 'workstation_summary.csv',
        'asset_audit.py': 'asset_audit.csv',
        'requirement_summary.py': 'requirement_form.csv',
        'budget_execution.py': 'budget_execution.csv',
    }
    print('\n=== Field consistency ===')
    field_ok = True
    import re
    for script, tpl in pairs.items():
        sp = open(os.path.join(HERE, script), encoding='utf-8').read()
        fields = set(re.findall(r"r\.get\('([^']+)'", sp)) | set(re.findall(r'r\[[\"\']([^\"\']+)[\"\']\]', sp))
        header = open(os.path.join(os.path.dirname(HERE), 'templates', tpl), encoding='utf-8-sig').readline().replace('\ufeff', '').strip().split(',')
        header = [h.strip() for h in header]
        missing = [f for f in sorted(fields) if f not in header]
        if missing:
            field_ok = False
            print(f'FAIL {script} reads fields not in template: {missing}')
    print('field consistency pass' if field_ok else 'field consistency FAIL')
    sys.exit(0 if (ok == len(tests) and cn_ok == len(cn_tests) and field_ok) else 1)


if __name__ == '__main__':
    main()

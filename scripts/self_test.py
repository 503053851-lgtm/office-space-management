#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""脚本自检：用最小示例数据跑一遍 11 个脚本，验证都能正常工作。
用法: python3 self_test.py
"""
import csv, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

def write(name, header, rows):
    p = os.path.join(tempfile.gettempdir(), name)
    with open(p, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows: w.writerow(r)
    return p

def run(args):
    r = subprocess.run([sys.executable, os.path.join(HERE, args[0])] + args[1:], capture_output=True, text=True, timeout=30)
    return r.returncode, (r.stdout or '') + (r.stderr or '')

def main():
    tests = []
    # 成本
    p = write('t_cost.csv', ['场地名称','面积','工位数','月租金','物业费','水电费','其他成本','去年同期总成本'], [['总部',300,80,45000,6000,8000,2000,64000]])
    tests.append(('成本计算', run(['cost_calculator.py', p, '--target', '10'])))
    # 合同到期 + 押金 + 驾驶舱 共用台账
    p2 = write('t_ledger.csv', ['空间编号','空间名称','面积','工位数','月租金','租赁到期','押金金额','押金状态'], [['BJ-A101','总经理办公室',45,1,13500,'2026-12-20',40500,'使用中'],['SH-A101','研发二部',180,45,54000,'2027-01-31',162000,'退租验收']])
    tests.append(('合同到期扫描', run(['lease_scanner.py', p2, '--today', '2026-12-17'])))
    tests.append(('押金追踪', run(['deposit_tracker.py', p2])))
    tests.append(('驾驶舱KPI', run(['dashboard_kpi.py', p2])))
    # 选址比价
    p3 = write('t_cmp.csv', ['候选名称','面积','工位数','月租金','物业费','位置评分(1-10)','合规(是/否)'], [['A',300,80,45000,6000,9,'是'],['B',350,90,40000,5000,6,'是']])
    tests.append(('选址比价', run(['site_comparison.py', p3])))
    # 巡检
    p4 = write('t_insp.csv', ['巡检日期','空间名称','巡检项','巡检结果','问题描述','整改责任人','整改期限','关联工单状态'], [['2026-12-01','总部','消防通道','发现问题','通道堆放杂物','张三','2026-12-07','处理中'],['2026-12-01','总部','电气','正常','','','','']])
    tests.append(('巡检报告', run(['inspection_report.py', p4])))
    # 工位
    p5 = write('t_ws.csv', ['空间名称','总工位数','已占用数','空间总成本'], [['总部',80,60,61000]])
    tests.append(('工位利用率', run(['workstation_utilization.py', p5])))
    # 资产
    p6 = write('t_asset.csv', ['资产名称','类别','账面数量','实盘数量','存放空间'], [['笔记本','IT',20,20,'总部'],['桌椅','家具',50,48,'总部']])
    tests.append(('资产盘点', run(['asset_audit.py', p6])))
    # 需求
    p7 = write('t_req.csv', ['需求标题','类型','空间','面积','状态','提报人'], [['扩租','扩租','深圳',200,'待审批','王强']])
    tests.append(('需求汇总', run(['requirement_summary.py', p7])))
    # 预算
    p8 = write('t_budget.csv', ['Site名称','年度预算','已花费'], [['北京',425000,300000]])
    tests.append(('预算执行', run(['budget_execution.py', p8, '--month', '8'])))
    # 人员空间
    p9 = write('t_people.csv', ['姓名','角色','负责Site'], [['张三','场地经理','北京总部']])
    p10 = write('t_sites.csv', ['Site名称'], [['北京总部'],['上海研发']])
    tests.append(('人员空间', run(['people_site.py', p9, p10])))

    print('=== 脚本自检 ===')
    ok = 0
    for name, (code, out) in tests:
        status = '✓ 通过' if code == 0 else '✗ 失败'
        if code == 0: ok += 1
        print(f'{status}  {name}')
        if code != 0:
            print('    ' + out.strip().split(chr(10))[0] if out.strip() else '')
    print(f'\n结果: {ok}/{len(tests)} 通过')
    # 字段一致性检查：脚本读的字段 vs 模板表头
    pairs = {
        'cost_calculator.py': 'cost_table.csv', 'lease_scanner.py': 'contract_ledger.csv',
        'deposit_tracker.py': 'contract_ledger.csv', 'site_comparison.py': 'site_comparison.csv',
        'inspection_report.py': 'inspection_table.csv', 'workstation_utilization.py': 'workstation_summary.csv',
        'asset_audit.py': 'asset_audit.csv', 'requirement_summary.py': 'requirement_form.csv',
        'budget_execution.py': 'budget_execution.csv', 'dashboard_kpi.py': 'contract_ledger.csv',
    }
    print('\n=== 字段一致性检查 ===')
    field_ok = True
    for script, tpl in pairs.items():
        sp = open(os.path.join(HERE, script), encoding='utf-8').read()
        import re
        fields = set(re.findall(r"r\.get\('([^']+)'", sp)) | set(re.findall(r'r\[[\"\']([^\"\']+)[\"\']\]', sp))
        header = open(os.path.join(os.path.dirname(HERE), 'templates', tpl), encoding='utf-8-sig').readline().replace('\ufeff','').strip().split(',')
        header = [h.strip() for h in header]
        missing = [f for f in sorted(fields) if f not in header and f+'(1-10)' not in header and f+'(是/否)' not in header]
        if missing:
            field_ok = False
            print(f'✗ {script} 读了模板没有的字段: {missing}')
    print('✓ 字段一致性通过' if field_ok else '有字段不一致，需修')
    sys.exit(0 if (ok == len(tests) and field_ok) else 1)

if __name__ == '__main__':
    main()

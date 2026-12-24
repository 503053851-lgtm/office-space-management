---
name: office-space-management
display_name: 行政空间管理
display_name_en: Office Space Management
description: 行政办公空间管理工具，面向非 IT 行政人员：用大白话说需求，AI 自动算成本、扫合同到期、追押金、盘资产、控预算、管工位与办公场地。Use when the user asks about office space, leases, workstations, assets, budgets, inspections, cost reduction, or site selection.
description_zh: 说一句话，AI 帮你算成本、扫合同、追押金、盘资产、控预算、管办公空间。面向不懂技术的行政人员。
description_en: "Manage office space in plain language: compute costs, scan lease expiries, track deposits, audit assets, and control budgets for non-technical admin staff."
examples_zh:
- "我管 8 个办公室，帮我看看哪些合同快到期了"
- "这个场地 300 平、80 个工位，月租 4.5 万，划不划算"
- "帮我盘一下固定资产，账面和实际对不对得上"
examples_en:
- "I manage 8 offices, which leases are expiring soon?"
- "Is this 300sqm 80-seat site worth 45k monthly rent?"
- "Help me audit fixed assets against the ledger."
version: 1.2.0
allowed-tools: Bash
author: "miya 范敏"
---

# 行政空间管理工具（Office Space Management）

## 这个工具是什么

一句话：**把「靠人记、靠 Excel」的办公空间管理，变成「说一句话，AI 帮你算、扫、追、管」。**

面向非 IT 的行政人员。用户用大白话说需求，AI 自动识别板块、调脚本算出结果、用结论先行的大白话回复。用户不用碰脚本、不用填表、不用学技术。

## 核心价值

- **省时间**：不用手动算成本、扫合同、盘资产，脚本自动算。
- **避坑**：合同到期不漏、押金不丢、成本不误判、资产账实一致。
- **专业口径**：固定数据口径 + 决策树，不是拍脑袋给建议。

## 自动触发 / Triggers

只要用户的话命中下面任意一类就自动使用本技能。Trigger this skill when the request matches any category below, in Chinese or English:

- 空间/场地 Space & site：办公室/office、场地/空间 site/space、工位/座位 workstation/seat、会议室/meeting room、面积/area、办公楼/写字楼/office building
- 合同/租务 Lease & rent：合同/contract、租赁/租约/lease、续租/renewal、退租/exit/termination、押金/deposit、租金/房租/rent、物业费/service charge、违约金/penalty、到期/expiry、签约/signing、出租方/业主/landlord、房东/owner、免租期/rent-free period
- 巡检/安全 Inspection & safety：巡检/inspection、安全检查/safety check、隐患/hazard、整改/rectification、工单/work order、报修/maintenance request、消防/fire safety、责任人/owner
- 成本/效益 Cost & efficiency：成本/cost、费用/expense、降本/省钱/cost reduction、单平米/cost per sqm、单工位/cost per seat、划不划算/value for money、报表/report、导出/export
- 选址/搬迁 Site selection & move：选址/site selection、看房/viewing、搬迁/搬家/relocation、装修/fit-out、入驻/move-in、验收/acceptance、交付/handover、审批/approval、产证/title deed
- 资产/预算/人员/需求 Asset/budget/people/requirement：资产/asset、盘点/audit/stocktake、盘盈亏/surplus/shortage、预算/budget、超支/overrun、执行率/execution rate、负责人/owner、扩租/expansion、需求/requirement
- 谈判 Negotiation：谈判/negotiate、涨价/谈价/rent increase、砍价/haggle
- 工位指标 Workstation metrics：利用率/utilization、使用率/usage、空置率/vacancy
- 全局 Global：总览/overview、看板/dashboard、KPI、健康度/health score

> CSV 表头中英文都接受：`area`/`面积`、`seats`/`工位数`、`monthly_rent`/`月租金` 等可互换。CSV headers accept both English and Chinese field names.

## 核心工作流（一条连续链路，别在中间断）

0. **采集数据**（一次拿全，别一个个问）：
   - 用户有 Excel → 让他直接把表发你（文件/截图/粘贴都行），别让他重填。
   - 用户口述 → 让他一次性给「几个办公室，每个的面积、工位数、月租、租赁起止、押金」；一次说不全，先让他给「几个办公室 + 最关心的事」，你列个清单让他照着补。
   - 啥都没有 → 给 `templates/` 模板。
1. **识别板块**：听用户的话，判断属于哪个板块。
2. **查手册**：读对应板块的执行手册（位于 `@references/` 目录，含决策树、坑、调用命令；具体文件名见下方「详细手册」列表）。
3. **落地 + 算**（关键，别断）：
   - 把采集到的数据，按脚本要求的字段名写成临时 CSV 文件。
   - 调 `scripts/` 里的脚本算结果。
   - 纯对话平台没有脚本 → 按 `@references/metrics-and-standards.md` 里的公式直接手算。
4. **转译输出**（别把脚本原始结果直接甩给用户）：
   - 把脚本/手算结果，转成「结论先行 + 具体数字 + 一句下一步」的大白话。
   - 先给「最该先处理的三件事」，再给明细，字段名说人话。
5. **补数据**：缺字段用 `[待补充]` 占位，主动问，不瞎填。

### 执行示例（完整链路，照着走）

用户：「我管 8 个办公室，帮我看看哪些合同快到期」

1. 采集：让他把 8 个办公室的「名称、面积、工位、月租、租赁到期、押金」一次发来。
2. 识别：合同台账板块。
3. 落地：把数据写成 `/tmp/台账.csv`（字段照 `templates/contract_ledger.csv`）。
4. 算：`python3 scripts/lease_scanner.py /tmp/台账.csv`。
5. 转译：把脚本输出「已过期 2 条、7 天内 1 条」转成大白话--「你有 3 个办公室合同要处理，最急的是 XX，还有 3 天到期，建议今天启动续租谈判」。


## 管理功能板块（11 个 / 11 modules）

| 板块 Module | 触发词 | 功能 What it does |
|---|---|---|
| 合同台账 Lease & expiry | 合同/到期/押金/续租/退租 | 管合同、到期提醒、押金链 / ledger, expiry alerts, deposit chain |
| 成本降本 Cost & reduction | 成本/划算/降本/单平米/单工位 | 单平米/单工位成本、降本 / per-sqm / per-seat cost, reduction |
| 巡检工单 Inspection & work orders | 巡检/隐患/整改/工单/报修 | 巡检、隐患、整改销号 / inspections, hazards, closure |
| 项目退租 Project & exit | 选址/装修/入驻/退租/新项目 | 新场地七阶段、退租四阶段 / onboarding + exit |
| 谈判 Negotiation | 谈判/涨价/谈价/违约金 | 续租谈价、退租违约金 / renewal pricing, exit penalties |
| 工位管理 Workstations | 工位/座位/利用率/空置 | 工位分配、利用率、空置 / allocation, utilization, vacancy |
| 资产盘点 Asset audit | 资产/盘点/账实/领用/报废 | 资产台账、盘点对账 / ledger, book-vs-actual |
| 需求提报 Requirements | 扩租/搬迁/装修/新增空间 | 需求申报、审批流转 / requests + approvals |
| 预算管理 Budget | 预算/执行率/超支/费用 | 预算、执行率、超支预警 / budget, execution, overrun alerts |
| 人员管理 People | 负责人/楼长/谁负责 | 空间负责人、责任对应 / site owners, accountability |
| 驾驶舱 Dashboard | 总览/看板/KPI/健康度 | 全局指标、健康度、待办 / global KPIs, health, to-dos |

每个板块的详细执行手册（含决策树、常见坑）在 `references/`。

## 单办公室 / 多办公室都适用

- **多办公室（多个 Site）**：用 Site 字段分组，驾驶舱做全局汇总，选址比价表对比多个候选。
- **单办公室（只有 1 个）**：Site 填「总部」或留空；驾驶舱简化为「单个办公室的健康度」；不适用跨场地比价，改用「和参考区间比划不划算」。

不管几个办公室，核心字段和口径都一样：面积、工位数、月租金、租赁起止、押金，以及单平米/单工位成本。

## 工具脚本（11 个，AI 通过 Bash 调用）

| 脚本 | 作用 | 调用命令 |
|---|---|---|
| `scripts/cost_calculator.py` | per-sqm / per-seat cost, YoY, reduction score | `python3 scripts/cost_calculator.py cost.csv --target 10` |
| `scripts/lease_scanner.py` | expired / due today / 7d / 30d | `python3 scripts/lease_scanner.py ledger.csv --today YYYY-MM-DD` |
| `scripts/deposit_tracker.py` | deposit chain by status | `python3 scripts/deposit_tracker.py ledger.csv` |
| `scripts/site_comparison.py` | compare candidates, flag per-seat trap | `python3 scripts/site_comparison.py candidates.csv` |
| `scripts/inspection_report.py` | inspection results + open items | `python3 scripts/inspection_report.py inspection.csv` |
| `scripts/workstation_utilization.py` | utilization / vacancy / cost per seat | `python3 scripts/workstation_utilization.py workstations.csv` |
| `scripts/asset_audit.py` | book vs actual, surplus/shortage | `python3 scripts/asset_audit.py assets.csv` |
| `scripts/requirement_summary.py` | group requests by type/status | `python3 scripts/requirement_summary.py requests.csv` |
| `scripts/budget_execution.py` | execution vs time, overrun risk | `python3 scripts/budget_execution.py budget.csv --month 8` |
| `scripts/people_site.py` | check every site has an owner | `python3 scripts/people_site.py people.csv sites.csv` |
| `scripts/dashboard_kpi.py` | global KPIs + health + to-dos | `python3 scripts/dashboard_kpi.py ledger.csv` |

脚本输入输出格式见各自文件顶部 docstring；改完脚本后跑 `python3 scripts/self_test.py` 自检。

## 输出标准（质量门槛，不达标不交付）

1. 结论先行：先给「最该先处理的三件事」，再给明细。
2. 数字说话：所有判断落到数字（单平米/单工位/到期天数/同比降幅/执行率），不给「大概、可能、应该」。
3. 给下一步：结尾给一句明确的「下一步你可以做什么」。
4. 参考值标注：用参考区间时明确说「这是参考值」，并引导用户填真实数据。
5. 大白话：不用 IT 术语，字段名用中文、说人话。

## 红线

- 数据必须真实、完整、关联，不接受空字段和拍脑袋估算数。
- 合同、金额、法务条款查原件，不凭记忆，不编造。
- 只做专业判断，不替用户对外承诺、签约、付款。

## 详细手册（按需加载，AI 用 @ 引用读取）

- 板块执行手册 11 个：`@references/contract-ledger.md`、`@references/cost-reduction.md`、`@references/inspection-workorder.md`、`@references/project-exit.md`、`@references/negotiation.md`、`@references/workstation-management.md`、`@references/asset-audit.md`、`@references/requirement.md`、`@references/budget-management.md`、`@references/people-management.md`、`@references/dashboard.md`。
- 统一数据口径：`@references/metrics-and-standards.md`。
- 领域知识：`@references/domain-knowledge.md`。
- 真实案例：`@references/contract-ledger-optimization.md` 等 6 个 case 文件。
- 对话示例：`@references/dialog-examples.md`（少样本回答格式）。
- 模板 13 个：`templates/contract_ledger.csv`、`templates/cost_table.csv`、`templates/inspection_table.csv`、`templates/workstation_summary.csv`、`templates/asset_audit.csv`、`templates/requirement_form.csv`、`templates/budget_execution.csv`、`templates/people_assignment.csv`、`templates/site_comparison.csv`、`templates/kpi_dashboard.md`、`templates/exit_checklist.md`、`templates/renewal_negotiation.md`、`templates/workstation_assignment.csv`。

> 本 skill 离线即可独立使用，不需要任何外部系统或账号。

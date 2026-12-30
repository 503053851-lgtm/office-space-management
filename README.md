# office-space-management

[![skills.sh](https://skills.sh/b/503053851-lgtm/office-space-management)](https://skills.sh/503053851-lgtm/office-space-management)

**Office space management for AI agents.** Track lease expiries, control cost per seat, audit assets, and manage workstations — by describing the problem in plain language. No spreadsheets, no scripts to run. **Bilingual (English / Chinese).**

[English](#english) · [中文](#中文)

---

## English

**Turn manual, Excel-driven office space management into: describe it in plain words, and the AI computes, scans, tracks, and manages it for you.**

Built for **non-technical admin, facility, and workplace operations staff**. You don't fill in forms or run scripts — you say what you need, the skill runs 11 small Python scripts, and you get a conclusion plus the next action.

**Bilingual**: trigger words, CSV headers, and status values all work in both English and Chinese.

### What it handles (11 modules)

| Module | What it does |
|---|---|
| Lease & expiry | Contract ledger, expiry alerts, deposit chain |
| Cost & reduction | Cost per sqm / per seat, year-over-year reduction |
| Inspection & work-order | Inspections, hazards, rectification closure |
| Project & exit | Seven-stage site onboarding, four-stage exit |
| Negotiation | Lease-renewal pricing, exit penalties |
| Workstation | Seat allocation, utilization, vacancy |
| Asset audit | Asset ledger, book-vs-physical reconciliation |
| Requirement | Expansion / move / fit-out requests and approval |
| Budget | Budget, execution rate, overrun alerts |
| People | Site owners and accountability |
| Dashboard | Global KPIs, health, pending actions |

### What it actually does

You describe the problem in plain language, and the skill runs a script and returns a structured answer.

Real output from `lease_scanner.py`:

```bash
$ python3 scripts/lease_scanner.py ledger.csv --today 2026-12-24
Baseline date: 2026-12-24

[Expired 1]
  Branch office(GZ-03) expires 2026-11-20, -34 days, deposit 60000 (held)
[Due today 0]
[Due within 7 days 1]
  GM office(BJ-01) expires 2026-12-28, 4 days, deposit 40500 (held)
[Due within 30 days 0]
```

The same pattern covers cost per sqm / per seat, deposit lifecycle, asset audit (surplus / shortage), budget execution vs time, and workstation utilization.

### Install & use

```bash
# Option A: install as a skill
npx skills add 503053851-lgtm/office-space-management

# Option B: clone and hand the folder to your agent
git clone https://github.com/503053851-lgtm/office-space-management
```

### Self-check

```bash
python3 scripts/self_test.py
```

Runs all 11 scripts against sample data and verifies field consistency.

### Repository layout

| Path | Contents |
|---|---|
| `SKILL.md` | Entry point: positioning, workflow, module map, quality gates |
| `references/` | 11 module playbooks + data definitions + domain knowledge + real cases |
| `scripts/` | 11 functional scripts + `_i18n.py` + `self_test.py` |
| `templates/` | 13 CSV / Markdown templates |
| `QUICKSTART.md` | Non-technical onboarding |
| `STARTER-PROMPTS.md` | Copy-paste prompts |
| `FAQ.md` / `排障.md` | FAQs and troubleshooting |

### Guardrails

Real data only; verify contracts against originals; never sign or pay on the user's behalf; mark unknowns with `[待补充]`.

---

## 中文

行政办公空间管理工具（Agent Skill），面向**非 IT 行政、设施、办公运营人员**。把「靠人记、靠 Excel」的空间管理，变成「说一句话，AI 帮你算、扫、追、管」。

**中英双语**：触发词、CSV 表头、状态值都支持中英文。

### 能管什么（11 个板块）

| 板块 | 功能 |
|---|---|
| 合同台账 | 管合同、到期提醒、押金链 |
| 成本降本 | 单平米/单工位成本、降本 |
| 巡检工单 | 巡检、隐患、整改销号 |
| 项目退租 | 新场地七阶段、退租四阶段 |
| 谈判 | 续租谈价、退租违约金 |
| 工位管理 | 工位分配、利用率 |
| 资产盘点 | 资产台账、盘点对账 |
| 需求提报 | 扩租/搬迁/装修需求审批 |
| 预算管理 | 预算、执行率、超支预警 |
| 人员管理 | 空间负责人、责任对应 |
| 驾驶舱 | 全局 KPI、健康度、待办 |

### 它实际能做什么

你用大白话描述问题，它跑对应脚本、给你结构化结果。

`lease_scanner.py` 的真实输出：

```bash
$ python3 scripts/lease_scanner.py ledger.csv --today 2026-12-24
Baseline date: 2026-12-24

[Expired 1]
  Branch office(GZ-03) expires 2026-11-20, -34 days, deposit 60000 (held)
[Due today 0]
[Due within 7 days 1]
  GM office(BJ-01) expires 2026-12-28, 4 days, deposit 40500 (held)
[Due within 30 days 0]
```

同样的方式还覆盖：单平米/单工位成本、押金生命周期、资产盘点（盘盈/盘亏）、预算执行 vs 时间、工位利用率。

### 怎么用

```bash
# 方式 A：作为技能安装
npx skills add 503053851-lgtm/office-space-management

# 方式 B：克隆后把整个文件夹交给你的 AI 工具
git clone https://github.com/503053851-lgtm/office-space-management
```

### 自检

```bash
python3 scripts/self_test.py
```

### 红线

数据真实、合同查原文、不替用户签约付款、不确定的字段用 `[待补充]` 占位并主动问。

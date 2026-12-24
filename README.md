# office-space-management

行政办公空间管理工具（Agent Skill） · Office Space Management Agent Skill

[English](#english) · [中文](#中文)

---

## English

**Turn manual, Excel-driven office space management into: describe it in plain words, and the AI computes, scans, tracks, and manages it for you.**

Built for **non-technical admin staff**. Hand this folder to your AI tool and ask in plain language, for example: "I manage 8 offices, which leases are expiring soon?"

### What it manages (11 modules)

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

### Install & use

```bash
# Option A: install as a skill
npx skills add 503053851-lgtm/office-space-management

# Option B: clone and hand the folder to your agent
git clone https://github.com/503053851-lgtm/office-space-management
```

Then ask in plain language:

- "I manage 8 offices, which leases are expiring soon?"
- "Is this 300 sqm / 80-seat site worth 45k monthly rent?"
- "Help me audit fixed assets against the ledger."

### Self-check

```bash
python3 scripts/self_test.py
```

The self-test runs all 11 scripts against minimal sample data and verifies field consistency.

### Repository layout

| Path | Contents |
|---|---|
| `SKILL.md` | Entry point: positioning, workflow, module map, quality gates |
| `references/` | 11 module playbooks + data definitions + domain knowledge + real cases |
| `scripts/` | 11 functional scripts + `self_test.py` |
| `templates/` | 13 CSV/Markdown templates |
| `QUICKSTART.md` | Non-technical onboarding |
| `STARTER-PROMPTS.md` | Copy-paste prompts |
| `FAQ.md` / `排障.md` | FAQs and troubleshooting |

### Guardrails

Real data only; verify contracts against originals; never sign or pay on the user's behalf; mark unknowns with `[待补充]`.

> For multi-user collaboration, persistent storage, or multi-tenancy, consider an online system such as asmspace.cn. This skill works offline on its own.

---

## 中文

行政办公空间管理工具（Agent Skill），面向**非 IT 行政人员**。把「靠人记、靠 Excel」的空间管理，变成「说一句话，AI 帮你算、扫、追、管」。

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

### 怎么用

```bash
# 方式 A：作为技能安装
npx skills add 503053851-lgtm/office-space-management

# 方式 B：克隆后把整个文件夹交给你的 AI 工具
git clone https://github.com/503053851-lgtm/office-space-management
```

然后用大白话说需求，例如：「我管 8 个办公室，帮我看看哪些合同快到期了」。

### 自检

```bash
python3 scripts/self_test.py
```

### 红线

数据真实、合同查原文、不替用户签约付款、不确定的字段用 `[待补充]` 占位并主动问。

> 需要多人在线协作、数据持久化、多租户时，可升级用 asmspace.cn 这类线上系统；本 skill 离线即可独立使用。

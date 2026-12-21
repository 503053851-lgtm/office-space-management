# office-space-management

行政办公空间管理工具（Agent Skill），面向**非 IT 行政人员**。把「靠人记、靠 Excel」的空间管理，变成「说一句话，AI 帮你算、扫、追、管」。

## 安装

```bash
npx skills add 503053851-lgtm/office-space-management
```

仓库：https://github.com/503053851-lgtm/office-space-management

## 一句话怎么用

把本目录交给你的 AI 工具，然后用大白话说需求，例如：「我管 8 个办公室，帮我看看哪些合同快到期了」。

## 能管什么（11 个板块）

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

## 目录结构

| 目录 | 内容 |
|---|---|
| SKILL.md | 入口：定位 + 工作流 + 板块表 + 质量门槛 |
| references/ | 11 个板块执行手册 + 数据口径（含决策树、坑） |
| scripts/ | 11 个功能脚本 + self_test 自检 |
| templates/ | 13 个模板（台账/成本/巡检/工位/资产/需求/预算/人员/比价/KPI/退租/续租） |
| examples/ | 6 个真实案例 |
| knowledge/ | 领域知识库 |
| 提示词包.md | 复制粘贴到任意 AI（元宝/通义/豆包/文心/智谱/Kimi）即可用 |
| 多平台使用说明.md | 三种形态接入说明（Skill/提示词包/知识库） |
| FAQ.md | 常见问题 |
| 排障.md | 出问题怎么办 |
| 发布checklist.md | 发布前/发布动作/发布后 |
| STARTER-PROMPTS.md | 启动提示词，装完复制就能用 |
| agents/openai.yaml | 多平台适配配置 |

## 自检

```bash
python3 scripts/self_test.py
```

## 红线

数据真实、合同查原文、不替用户签约付款、不确定的字段用 `[待补充]` 占位并主动问。

> 需要多人在线协作、数据持久化、多租户时，可升级用 asmspace.cn 这类线上系统；本 skill 离线即可独立使用。

---

# office-space-management (English)

An Agent Skill for office space management, built for **non-technical admin staff**: describe your need in plain words, and the AI computes, scans, tracks, and manages for you.

## Quick use

Hand this folder to your AI tool, then say things like: "I manage 8 offices, which leases are expiring soon?"

## 11 modules

Lease & expiry, cost & reduction, inspection & work-order, project & exit, negotiation, workstation, asset, requirement, budget, people, dashboard.

## Self-check

```bash
python3 scripts/self_test.py
```

## Guardrails

Real data only, verify contracts against originals, never sign/pay on the user's behalf, mark unknowns with `[待补充]`.

# 发布 Checklist

## 已发布
- [x] GitHub 仓库 `503053851-lgtm/office-space-management`（public，MIT），`main` 与本地同步。
- [x] 仓库 Description 已填；Topics 待补（见下）。
- [x] README 回填安装命令 `npx skills add 503053851-lgtm/office-space-management`。
- [x] `.gitignore` 排除 `__pycache__` / `.DS_Store` / `*.log`。

## v1.1.0 变更（2026-12-24）
- [x] 文件名英文化：scripts / templates / references 全部英文名，knowledge 与 examples 合并进 references。
- [x] SKILL.md frontmatter 双语（description_zh / description_en / examples_en），description 精简。
- [x] README 英文重写并置于首位。
- [x] self_test.py 对齐英文文件名，11/11 + 字段一致性通过。

## 待办
- [ ] GitHub Topics：`office-space` `administrative` `agent-skill` `office-space-management`
- [ ] skills.sh 提交（`npx skills add <owner>/office-space-management` 可安装）
- [ ] 真实 agent 触发验证
- [ ] 提示词包在真实国产 AI 试一次
- [ ] 收集使用反馈，迭代 references / scripts

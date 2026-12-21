# 发布 Checklist

## 发布前
- [x] SKILL.md：frontmatter + 触发词 + 流贯工作流 + 质量门槛
- [x] 11 板块 references + 11 脚本 + 13 模板 + 6 案例 + 1 知识库
- [x] self_test 11/11 + 字段一致性通过
- [x] LICENSE（MIT）+ VERSION + CHANGELOG + agents/openai.yaml
- [x] 多形态：Skill / 提示词包 / 知识库
- [x] FAQ + 排障

## 发布动作（待执行）
1. 建 GitHub 仓库 `office-space-management`，推整个目录。
2. 补仓库 Description + Topics（office-space, administrative, agent-skill, 行政空间管理）。
3. 补 `.gitignore`（排除 `__pycache__`、`.DS_Store`）。
4. 提交到 skills.sh（`npx skills add <owner>/office-space-management` 可安装）。
5. 发布后回填 skills.sh 的安装链接到 README。

## 发布后
- [ ] 真实 agent 里跑触发验证（已准备，待实测）
- [ ] 提示词包在真实国产 AI 里试一次
- [ ] 收集使用反馈，迭代 references/脚本

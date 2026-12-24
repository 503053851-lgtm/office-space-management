# Changelog

## 1.2.0 (2026-12-24)

- 全球客户可用：脚本/模板/手册全英文化，CSV 表头与状态值中英双语识别。
- 新增 `scripts/_i18n.py` 统一表头/取值双语映射；11 个脚本输出改英文，同时兼容中文输入。
- SKILL.md 正文触发词、板块表、脚本表双语；20 个 references 手册与 3 个 md 模板翻译为英文。
- self_test 增加中英双语回归：English 11/11、Chinese 11/11、字段一致性通过。

## 1.1.0 (2026-12-24)

- 全球客户适配：README 英文重写并置于首位，SKILL.md frontmatter 双语（description_zh / description_en / examples_en）。
- 文件名全面英文化：scripts / templates / references 统一为英文名，knowledge 与 examples 合并进 references。
- description 精简（原 974 字关键词堆砌改为 150 字以内的双语定位），降低误触发。
- 补回 self_test.py 并对齐英文文件名，脚本 docstring 同步更新，11/11 自检通过。
- 移除 asmspace 引用，保持离线独立工具定位。

## 1.0.0 (2026-12-17)

- 首个完整版：11 个管理板块、11 个可执行脚本、13 个模板、6 个案例、1 个知识库。
- 三种形态：Agent Skill（Claude/Codex）、提示词包（任意 AI）、知识库（RAG 平台）。
- 独立通用工具，不依赖任何系统；单办公室/多办公室都适用。
- 数据采集三方式：上传 Excel、口述引导、填模板。

# Changelog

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

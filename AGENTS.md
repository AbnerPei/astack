# astack 协作规则

- 技能原件放在 skills/<name>/SKILL.md。使用 create 生成头部，保留两行字段顺序和 JSON 双引号描述。正文提供真实触发场景、操作步骤、异常处理和可验证结果。
- 先查重，再决定新增或扩展。不得覆盖用户已有入口。分开报告原件和链接、宿主发现、实际调用。
- 只放适合公开的材料。逐项核查暂存差异、第三方许可、个人路径、凭证和业务数据。自动检查覆盖有限。
- 行为变更更新 CHANGELOG 的 Unreleased、相关指南和测试。运行 python3 scripts/astack.py doctor 和 python3 -m unittest discover -s tests -v。
- 版本号以 plugin.json 为准。每版一份独立档案、一个标签和一份 Release。按 docs/releases/README.md 操作。历史档案只作勘误，禁止重用或移动已发布标签。未获得发布授权时只准备本地版本。

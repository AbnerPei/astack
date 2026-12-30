---
name: astack-create
description: "把对话中的可复用经验沉淀为技能，查重后新建或扩展 astack 技能，提供示例和验收。"
---

# astack-create

从本技能真实路径向上两级进入 astack 根目录。读 AGENTS.md。用户只问可行性时输出设计，明确要沉淀时按以下步骤操作。

1. 提取触发条件、输入、可重复步骤、失败信号和可观察结果。对照 `python3 scripts/astack.py list` 及可见的已安装技能查重。已有能力足够就给示例，部分覆盖时优先扩展有权修改的原件。保留旧用法。
2. 把人名和项目路径当参数。仅使用可公开的示例，去掉凭证、内部资料及私人路径。新建时运行 `python3 scripts/astack.py create <英文短名> "<用途与触发场景>"`。重名时检查原件，禁止覆盖或自动改名。
3. 保留生成的头部，替换正文占位。写明操作、异常处理、示例和验收。确定性操作可放在技能内的 scripts/。补测试和 CHANGELOG 的 Unreleased，更新 README 的技能表。
4. 运行 `python3 scripts/astack.py doctor` 和 `python3 -m unittest discover -s tests`。用隔离样本测试一次正常和一次失败或重复操作。报告改动、实际验证与缺口。安装、提交、发布分别遵循用户授权。

例如「把追踪某一位作者的经验做成技能」，先检查通用人物追踪能力，再评估需要补充的平台与去重规则。

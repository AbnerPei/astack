---
name: astack-maintain
description: "检查 astack 原件与宿主安装入口，诊断缺失、断链和冲突，准备版本档案、验证与发布。"
---

# astack-maintain

从本技能真实路径向上两级进入 astack 根目录，读 AGENTS.md。默认只读，按请求选择检查或版本准备。

## 检查入口

运行 `python3 scripts/astack.py doctor`，再针对用户指定的安装目录追加 `--host "$HOME/.codex/skills"` 等参数。逐项报告缺失、断链、目标冲突。用户要求安装或补齐时，先运行 `python3 scripts/astack.py install --host "$HOME/.codex/skills" --dry-run`。按实际宿主替换路径，局部操作追加指定技能全名。预检通过后按授权去掉 --dry-run 执行。已有文件或错误指向先列出，不覆盖。修复后重复检查。分别记录文件检查、宿主技能清单和实际调用，缺少证据时标为待确认。

## 准备发布

1. 对照上次标签、Git 变更、Unreleased 和测试记录核实增删项。按 docs/releases/README.md 准备档案。首版保留「项目的起源」。
2. 更新 plugin.json、CHANGELOG 和版本目录。运行单元测试、doctor 与 `python3 scripts/release.py vX.Y.Z`。检查公开内容和 staged diff，列出失败项。
3. 仅在明确授权发布后按版本目录的步骤推送标签。核对远端标签、Actions 结果、Release 正文与归档。失败时保留现场，先查已有发布，禁止移动历史标签。

例如「准备下一个补丁版」只生成变更与验证报告，停在推送之前。

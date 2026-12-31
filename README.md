<p align="center"><img src="astack.svg" width="100" alt="astack 标志"></p>
<h1 align="center">astack</h1>
<p align="center">查找已有技能 · 沉淀新的经验 · 维护安装入口</p>

用三个技能管理日常积累的 AI 工作方法。灵感来自 Lauren Tan 的 [pstack](https://github.com/cursor/plugins/tree/main/pstack)。

| 想做什么 | 技能 | 试着这样问 |
| --- | --- | --- |
| 找到可用的技能 | [astack-help](skills/astack-help/SKILL.md) | `$astack-help 哪个技能能检查断链？` |
| 把经验写成技能 | [astack-create](skills/astack-create/SKILL.md) | `$astack-create 把刚才的排查过程整理成通用技能，先查重。` |
| 检查安装或准备版本 | [astack-maintain](skills/astack-maintain/SKILL.md) | `$astack-maintain 检查 Codex 入口，只报告问题。` |

[项目的起源](docs/releases/v0.0.1.md#项目的起源) · [版本档案](docs/releases/README.md) · [更新记录](CHANGELOG.md)

## 快速开始

需要 Git 和 Python 3.9 以上。以下命令在 macOS 或 Linux 运行，无需第三方 Python 包。

```sh
git clone https://github.com/AbnerPei/astack.git
cd astack
python3 scripts/astack.py list
python3 scripts/astack.py list 断链
python3 scripts/astack.py doctor
```

## 接入 Codex

在仓库根目录先预览变更。预览不会创建目录或链接。

```sh
python3 scripts/astack.py install --host "$HOME/.codex/skills" --dry-run
```

确认目标后安装全部技能，再检查入口。

```sh
python3 scripts/astack.py install --host "$HOME/.codex/skills"
python3 scripts/astack.py doctor --host "$HOME/.codex/skills"
```

只想试用技能助手时，可以单独安装。

```sh
python3 scripts/astack.py install --host "$HOME/.codex/skills" astack-help
```

| 检查结果 | 处理方式 |
| --- | --- |
| 已安装 | 保留原链接，重复运行不会重建 |
| 计划新增 | 预检全部通过后补齐缺失入口 |
| 断链或入口冲突 | 整批预检停止。先核对旧目标和文件归属，再决定如何处理 |
| 写入中断 | 检查目录权限，重新预览并补齐剩余项 |

从宿主的技能列表核对三个名称，再试用上表中的只读查询。移动仓库后需重新检查链接。

## 扩展技能库

`python3 scripts/astack.py create demo-example "演示如何整理排查步骤"` 会生成草稿。填写正文后再运行 doctor。重复名称会被拒绝。开发规则见 [AGENTS.md](AGENTS.md)。

[更新摘要](CHANGELOG.md) · [版本档案与发布步骤](docs/releases/README.md) · [GitHub Releases](https://github.com/AbnerPei/astack/releases)

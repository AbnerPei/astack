# astack

astack built out of admiration for pstack（因崇拜pstack而建的astack）

用三个技能管理日常积累的 AI 工作方法。灵感来自 Lauren Tan 的 [pstack](https://github.com/cursor/plugins/tree/main/pstack)。

| 想做什么 | 技能 | 试着这样问 |
| --- | --- | --- |
| 找到可用的技能 | [astack-help](skills/astack-help/SKILL.md) | `$astack-help 哪个技能能检查断链？` |
| 把经验写成技能 | [astack-create](skills/astack-create/SKILL.md) | `$astack-create 把刚才的排查过程整理成通用技能，先查重。` |
| 检查安装或准备版本 | [astack-maintain](skills/astack-maintain/SKILL.md) | `$astack-maintain 检查 Codex 入口，只报告问题。` |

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

在仓库根目录运行下列命令。已有入口会跳过，检查命令会报告断链与冲突。

```sh
mkdir -p "$HOME/.codex/skills"
for skill in skills/astack-*; do
  dest="$HOME/.codex/skills/${skill##*/}"
  if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
    ln -s "$PWD/$skill" "$dest"
  fi
done
python3 scripts/astack.py doctor --host "$HOME/.codex/skills"
```

从宿主的技能列表核对三个名称，再试用上表中的只读查询。移动仓库后需重新检查链接。

## 扩展技能库

`python3 scripts/astack.py create demo-example "演示如何整理排查步骤"` 会生成草稿。填写正文后再运行 doctor。重复名称会被拒绝。开发规则见 [AGENTS.md](AGENTS.md)。

[更新摘要](CHANGELOG.md) · [版本档案与发布步骤](docs/releases/README.md) · [GitHub Releases](https://github.com/AbnerPei/astack/releases)

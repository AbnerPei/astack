# 版本档案

| 版本 | 主题 | 技能总数 |
| --- | --- | ---: |
| [v0.0.2](v0.0.2.md) | 技能安装预览与冲突检查 | 3 |
| [v0.0.1](v0.0.1.md) | 项目的起源与三个基础技能 | 3 |

## 准备版本

1. 从上个标签比对变更，核对实际测试记录。在 plugin.json 写入不带 v 的版本号。将 CHANGELOG 的 Unreleased 内容归档，保留空的开发区。
2. 复制 [模板](template.md) 为 vX.Y.Z.md，替换所有占位项。记录实际能力、测试和限制。在上表和 CHANGELOG 中按现有格式添加链接。日期以 GitHub Release 实际发布时间为准。
3. 在干净的仓库副本运行下列命令。检查暂存差异和公开范围，提交版本。未经授权停在本地。

```sh
python3 scripts/astack.py doctor
python3 -m unittest discover -s tests -v
python3 scripts/release.py
```

## 发布

确认发布授权、工作树干净且远端没有同名标签或 Release 后，在 master 执行。先推分支并确认验证通过，再单独推送附注标签。

```sh
tag="v$(python3 -c 'import json; print(json.load(open("plugin.json"))["version"])')"
python3 scripts/release.py "$tag" && git push origin master
```

```sh
git tag -a "$tag" -m "astack $tag" && git push origin "refs/tags/$tag"
```

标签触发验证与发布。Actions 使用标签对应的版本档案生成 Release。对照远端提交、技能数量、正文和下载入口。失败先检查 Actions 日志与现有 Release。临时故障可以重跑失败任务，代码错误另发补丁版，不移动旧标签。

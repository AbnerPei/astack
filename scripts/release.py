"""Validate a release without writing files or contacting GitHub."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check(tag, root=ROOT):
    def read(name):
        return (root / name).read_text(encoding='utf-8')

    if not re.fullmatch(r'v(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)', tag):
        raise ValueError('版本格式无效')
    if 'v' + json.loads(read('plugin.json'))['version'] != tag:
        raise ValueError('plugin.json 与标签不匹配')
    index = read('docs/releases/README.md')
    log = read('CHANGELOG.md')
    if f'[{tag}]({tag}.md)' not in index or f'[{tag}](docs/releases/{tag}.md)' not in log:
        raise ValueError('版本索引或变更记录缺失')
    doc = read(f'docs/releases/{tag}.md')
    if not doc.startswith(f'# astack {tag}\n') or re.search(r'TODO|待填写|待发布|\{\{', doc):
        raise ValueError('版本标题或占位符错误')
    count = len(list((root / 'skills').glob('*/SKILL.md')))
    if f'- 技能总数 {count}' not in doc.splitlines():
        raise ValueError('技能总数与版本快照不符')
    sections = ['本次变化', '验收记录', '已知限制']
    if tag == 'v0.0.1':
        sections.append('项目的起源')
    for title in sections:
        body = doc.partition('## ' + title + '\n')[2].split('\n## ', 1)[0].strip()
        if not body:
            raise ValueError('缺少 ' + title)
    for file in root.rglob('*'):
        if '.git' in file.parts or '__pycache__' in file.parts or not file.is_file():
            continue
        if file.is_symlink():
            raise ValueError('请检查软链接 ' + file.name)
        if re.search(rb'/(Users|home)/[^/\s]+/|gh[pousr]_[A-Za-z0-9]{30,}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----', file.read_bytes()):
            raise ValueError('检查可能的敏感信息 ' + file.name)
    print(tag, count, 'skills OK')


if __name__ == '__main__':
    check(sys.argv[1] if len(sys.argv) > 1 else 'v' + json.loads((ROOT / 'plugin.json').read_text())['version'])

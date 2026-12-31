"""Local skill management. Python 3.9+, no third-party dependencies."""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'skills'


def valid(name):
    return len(name) <= 64 and re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', name)


def create(name, description):
    if not valid(name) or not description.strip() or len(description) > 1024:
        raise ValueError('检查名称和描述，使用小写字母、数字和单连字符')
    folder = SKILLS / name
    folder.mkdir(parents=True, exist_ok=False)
    quoted = json.dumps(description.strip(), ensure_ascii=False)
    (folder / 'SKILL.md').write_text(
        f'---\nname: {name}\ndescription: {quoted}\n---\n\n# {name}\n\n'
        'TODO 填写步骤、失败处理、调用示例和验收方法。\n', encoding='utf-8')
    print(folder / 'SKILL.md')


def inspect(folder):
    if folder.is_symlink() or not valid(folder.name):
        raise ValueError('目录名不规范或为软链接')
    path = folder / 'SKILL.md'
    if path.is_symlink():
        raise ValueError('需要仓库内原件')
    text = path.read_text(encoding='utf-8')
    header, sep, body = text.partition('\n---\n')
    lines = header.splitlines()
    if not sep or len(lines) != 3 or lines[:2] != ['---', 'name: ' + folder.name]:
        raise ValueError('头部或技能名称不匹配')
    if not lines[2].startswith('description: '):
        raise ValueError('缺少 description')
    desc = json.loads(lines[2].split(': ', 1)[1])
    if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
        raise ValueError('描述无效')
    if not body.strip() or 'TODO' in body:
        raise ValueError('技能正文尚未完成')
    return desc


def entry_state(link, folder):
    if not link.exists():
        return '断链' if link.is_symlink() else '入口缺失'
    return '已安装' if link.samefile(folder) else '入口冲突'


def scan(query='', host=None, install=False, names=(), dry_run=False):
    missing = set(names)
    planned = []
    if install:
        host = host.expanduser().resolve()
        if host.is_relative_to(ROOT) or (host.exists() and not host.is_dir()):
            raise ValueError('请选择仓库外的宿主技能目录')
    errors = 0
    found = 0
    for folder in sorted(SKILLS.iterdir()):
        if not folder.is_dir() and not folder.is_symlink():
            continue
        if names and folder.name not in names:
            continue
        missing.discard(folder.name)
        try:
            desc = inspect(folder)
            if query.casefold() not in (folder.name + ' ' + desc).casefold():
                continue
            found += 1
            if not host:
                print(folder.name, desc)
                continue
            link = host / folder.name
            state = entry_state(link, folder)
            if install and state == '入口缺失':
                planned.append((link, folder))
                print(folder.name, '计划新增', link)
            elif state == '已安装':
                print(folder.name, state)
            else:
                raise ValueError(f'{state} {link}')
        except (OSError, ValueError) as exc:
            print(folder.name, exc, file=sys.stderr)
            errors += 1
    if missing:
        raise ValueError('未知技能 ' + ', '.join(sorted(missing)))
    if planned and not errors and not dry_run:
        host.mkdir(parents=True, exist_ok=True)
        for link, folder in planned:
            link.symlink_to(folder, target_is_directory=True)
            print(folder.name, '已新增', link)
    if not found:
        print('没有匹配的有效技能', file=sys.stderr)
    return int(errors > 0 or not found)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest='command', required=True)
    modes.add_parser('list').add_argument('query', nargs='?', default='')
    new = modes.add_parser('create')
    new.add_argument('name')
    new.add_argument('description')
    modes.add_parser('doctor').add_argument('--host', type=Path)
    install = modes.add_parser('install', help='检查选定技能并补齐缺失入口')
    install.add_argument('names', nargs='*', help='技能全名，省略时安装全部')
    install.add_argument('--host', type=Path, required=True)
    install.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    if args.command == 'install':
        return scan(host=args.host, install=True, names=args.names, dry_run=args.dry_run)
    if args.command == 'create':
        create(args.name, args.description)
        return 0
    if args.command == 'list':
        return scan(args.query)
    return scan(host=args.host)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))

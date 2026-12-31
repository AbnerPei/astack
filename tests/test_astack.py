import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.release import ROOT, check


class Skills(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / 'repo'
        shutil.copytree(ROOT / 'scripts', self.root / 'scripts')
        shutil.copytree(ROOT / 'skills', self.root / 'skills')

    def cli(self, *args, ok=True):
        r = subprocess.run([sys.executable, 'scripts/astack.py', *args],
                           cwd=self.root, capture_output=True, text=True)
        self.assertEqual(r.returncode == 0, ok, r.stderr)
        return r.stdout + r.stderr

    def test_search(self):
        self.assertIn('astack-maintain', self.cli('list', '断链'))
        self.cli('list', 'unmatched-xyz-123', ok=False)

    def test_create(self):
        self.cli('create', '../unsafe', 'x', ok=False)
        self.assertFalse((self.root / 'unsafe').exists())
        self.cli('create', 'demo-example', '示例: "hello"')
        self.cli('doctor', ok=False)
        file = self.root / 'skills/demo-example/SKILL.md'
        file.write_text(file.read_text().split('TODO')[0] + '示例正文')
        before = file.read_bytes()
        self.cli('create', 'demo-example', '覆盖', ok=False)
        self.assertEqual(before, file.read_bytes())
        self.cli('doctor')

    def test_install(self):
        host = self.root.parent / 'host'
        cmd = ('install', '--host', host)
        self.cli(*cmd, '--dry-run')
        self.assertFalse(host.exists())
        self.cli(*cmd, 'unknown', ok=False)
        self.cli(*cmd, 'astack-help')
        link = host / 'astack-help'
        inode = link.lstat().st_ino
        self.assertEqual(list(host.iterdir()), [link])
        self.cli(*cmd)
        self.cli(*cmd)
        self.assertEqual(inode, link.lstat().st_ino)
        self.cli('doctor', '--host', host)

    def test_install_conflicts(self):
        host = self.root.parent / 'host'
        host.mkdir()
        link = host / 'astack-maintain'
        link.symlink_to(host / 'gone')
        cmd = ('install', '--host', host)
        self.assertIn('断链', self.cli(*cmd, ok=False))
        self.assertEqual(list(host.iterdir()), [link])
        link.unlink()
        link.write_text('keep')
        self.assertIn('冲突', self.cli(*cmd, ok=False))
        self.assertEqual(link.read_text(), 'keep')
        self.assertEqual(list(host.iterdir()), [link])
        self.cli('install', '--host', self.root / 'skills/sub', ok=False)

    def test_extra_skill(self):
        self.cli('create', 'notes', '整理笔记')
        f = self.root / 'skills/notes/SKILL.md'
        host = self.root.parent / 'host'
        self.cli('install', '--host', host, ok=False)
        self.assertFalse(host.exists())
        f.write_text(f.read_text().split('TODO')[0] + '整理笔记')
        self.cli('install', '--host', host)
        self.assertTrue((host / 'notes').samefile(f.parent))

    def test_host(self):
        host = self.root.parent / 'host'
        host.mkdir()
        self.assertIn('缺失', self.cli('doctor', '--host', host, ok=False))
        for skill in (self.root / 'skills').iterdir():
            if skill.is_dir():
                (host / skill.name).symlink_to(skill)
        self.cli('doctor', '--host', host)
        link = host / 'astack-help'
        link.unlink()
        link.symlink_to(host / 'absent')
        self.assertIn('断链', self.cli('doctor', '--host', host, ok=False))
        link.unlink()
        link.mkdir()
        self.assertIn('冲突', self.cli('doctor', '--host', host, ok=False))
        self.assertTrue(link.is_dir())

    def test_bad_release(self):
        (self.root / 'plugin.json').write_text('{"version":"0.0.1"}')
        with self.assertRaisesRegex(ValueError, '不匹配'):
            check('v0.0.2', self.root)
        with self.assertRaises(FileNotFoundError):
            check('v0.0.1', self.root)
        shutil.copytree(ROOT / 'docs', self.root / 'docs')
        shutil.copy(ROOT / 'CHANGELOG.md', self.root)
        doc = self.root / 'docs/releases/v0.0.1.md'
        doc.write_text(doc.read_text().replace('## 项目的起源', '## 背景').replace('技能总数 3', f'技能总数 {len(list((self.root / "skills").glob("*/SKILL.md")))}'))
        with self.assertRaisesRegex(ValueError, '项目的起源'):
            check('v0.0.1', self.root)

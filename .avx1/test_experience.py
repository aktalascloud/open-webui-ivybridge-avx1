"""Offline tests. No real user data, network or service is needed."""

import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    'xp', Path(__file__).resolve().parents[1] / 'backend/open_webui/utils/experience.py'
)
xp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(xp)


class Experience(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve(strict=True)
        self.scope = xp.digest('synthetic')
        self.chat = xp.digest('chat')

    def test_fts_checkpoint_and_control(self):
        record = lambda: xp.record(
            self.root, self.scope, self.chat, [('DECISIONS', 'db', 'SQLite WAL сохраняет отзывчивость')]
        )
        record()
        record()
        self.assertEqual(len(xp.manage(self.root)), 1)
        self.assertTrue(xp.manage(self.root)[0]['queued'])
        self.assertEqual(xp.consolidate(self.root, self.scope, self.chat), 1)
        self.assertEqual(xp.consolidate(self.root, self.scope, self.chat), 0)
        self.assertEqual(len(list((self.root / self.scope).glob('*.md'))), 6)
        self.assertFalse(xp.lookup(self.root, xp.digest('other'), 'SQLite'))
        row = xp.lookup(self.root, self.scope, 'SQLite')[0]
        xp.manage(self.root, 'edit', row['id'], 'Postgres isolation')
        self.assertFalse(xp.lookup(self.root, self.scope, 'SQLite'))
        self.assertTrue(xp.lookup(self.root, self.scope, 'postgres'))
        xp.manage(self.root, 'delete', row['id'])
        self.assertFalse(xp.manage(self.root))
        xp.record(self.root, 'global', self.chat, [('MEMORY', 'food', 'Проверка резервирования')])
        self.assertTrue(xp.lookup(self.root, self.scope, 'резерв'))
        xp.manage(self.root, 'clear')
        xp.record(self.root, self.scope, self.chat, [('MEMORY', '', 'late write')], 0)
        self.assertFalse(xp.manage(self.root))
        self.assertNotIn('резерв', (self.root / 'global/MEMORY.md').read_text('utf8'))

    def test_proof(self):
        success = {'status': 'done', 'exit_code': 0}
        tool = {'type': 'terminal'}
        check = lambda cmd, res: xp.proof('run_command', tool, {'command': cmd}, res)
        self.assertIsNone(check('pytest && echo done', success))
        self.assertIsNone(check('pytest', {'content': 'success'}))
        self.assertIsNone(check('pytest', {'status': 'done', 'exit_code': False}))
        self.assertEqual(check('pytest', (success, {})), ('pytest', True))

        def vote(key, ok=True):
            xp.verify(self.root, self.scope, xp.digest(key), 'pytest', ok, 0)

        skills = lambda: [r for r in xp.lookup(self.root, self.scope, 'pytest') if r['kind'] == 'SKILLS']
        for key in ('one', 'one', 'two'):
            vote(key)
        self.assertFalse(skills())
        vote('three')
        self.assertEqual(len(skills()), 1)
        vote('four', False)
        self.assertFalse(skills())
        self.assertTrue(any(r['kind'] == 'ERRORS' for r in xp.lookup(self.root, self.scope, 'pytest')))
        xp.manage(self.root, 'clear')
        vote('five')
        self.assertFalse(skills())

    def test_confirmation_and_revision(self):
        assert xp.confirmed('я думаю что работает') is None
        for chat in ('a', 'b', 'c'):
            xp.start(self.root, self.scope, chat, 'Проверил: локальный индекс — работает', True, None)
        assert any(r['kind'] == 'SKILLS' for r in xp.lookup(self.root, self.scope, 'индекс'))
        xp.start(self.root, self.scope, 'd', 'Проверил: локальный индекс — не работает', True, None)
        assert not any(r['kind'] == 'SKILLS' for r in xp.lookup(self.root, self.scope, 'индекс'))

    def test_redaction_and_replacement(self):
        for s in (
            'Bearer abc',
            'пароль: abc',
            'sk-test',
            'https://secret',
            'foo@example.com',
            'a' * 430,
            'stdout: print',
        ):
            self.assertFalse(xp.clean(s))
        for s in ('SQLite first', 'SQLite newest'):
            xp.record(self.root, self.scope, self.chat, [('MEMORY', 'facts/storage', s)])
        self.assertEqual([r['body'] for r in xp.manage(self.root)], ['SQLite newest'])


if __name__ == '__main__':
    unittest.main()

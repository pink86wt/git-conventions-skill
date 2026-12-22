#!/usr/bin/env python3
"""Maintainer tests: stdlib only. No init, commit, push or hook activation."""
import hashlib
import os
from pathlib import Path
import re
import shutil
import shlex
import signal
import subprocess
import tempfile
import time
import unittest

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / 'scripts/validate.sh'
PROCESS_TIMEOUT = 5


def run_bounded(command, *, timeout=PROCESS_TIMEOUT, hold_stdin_open=False, **kwargs):
    """Bound every test process and reap its descendants on timeout (POSIX hosts).

    Default stdin is closed. The targeted regression keeps a pipe open until
    the validator exits, exposing accidental implicit AWK input processing.
    """
    with subprocess.Popen(command, stdin=subprocess.PIPE if hold_stdin_open else subprocess.DEVNULL,
                          start_new_session=True, **kwargs) as process:
        try:
            if hold_stdin_open:
                process.wait(timeout=timeout)
                process.stdin.close()
                process.stdin = None
            stdout, stderr = process.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            # Killing just the shell leaves AWK holding captured pipes open.
            # This session contains only this test subprocess and its children.
            os.killpg(process.pid, signal.SIGKILL)
            process.communicate(timeout=PROCESS_TIMEOUT)
            raise AssertionError(f'Subprocess exceeded {timeout}s: {Path(command[0]).name}') from None
        return subprocess.CompletedProcess(command, process.returncode, stdout, stderr)


def snapshot(path):
    return {str(p.relative_to(path)): (p.stat().st_mode, hashlib.sha256(p.read_bytes()).hexdigest())
            for p in path.rglob('*') if p.is_file() and not p.is_symlink()}


class Validation(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='git-conventions-test-')
        self.addCleanup(self.temp.cleanup)
        self.work = Path(self.temp.name)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        self.env['GIT_CONFIG_NOSYSTEM'] = '1'
        self.env['GIT_CONFIG_GLOBAL'] = os.devnull
        self.env['GIT_CONFIG_COUNT'] = '2'
        self.env['GIT_CONFIG_KEY_0'] = 'core.hooksPath'
        self.env['GIT_CONFIG_VALUE_0'] = str(self.work / 'inactive-hooks')
        self.env['GIT_CONFIG_KEY_1'] = 'core.fsmonitor'
        self.env['GIT_CONFIG_VALUE_1'] = 'false'
        selected = os.environ.get('GCV_TEST_AWK')
        if selected:
            executable = shutil.which(selected)
            if not executable:
                self.fail('GCV_TEST_AWK executable is unavailable: ' + selected)
            bindir = self.work / 'selected-awk'
            bindir.mkdir()
            (bindir / 'awk').symlink_to(Path(executable).resolve())
            self.env['PATH'] = str(bindir) + os.pathsep + self.env['PATH']

    def config(self, settings, name='rules.md'):
        p = self.work / name
        p.write_text('Project rules\n```git-conventions\n' + settings + '\n```\n')
        return p

    def run_check(self, mode, value, config=None, expected=0, cwd=None, hold_stdin_open=False):
        if mode == 'commit':
            msg = self.work / 'message.txt'
            msg.write_text(value)
            value = str(msg)
        command = ['sh', str(VALIDATOR), mode, str(value)]
        if config is not None:
            command.append(str(config))
        result = run_bounded(command, cwd=cwd or self.work, env=self.env,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                             hold_stdin_open=hold_stdin_open)
        self.assertEqual(result.returncode, expected, result.stderr)
        return result

    def test_default_commits(self):
        for subject in ['feat(skill): add branch naming support', 'fix(audit): improve token detection',
                        'docs(readme): update installation guide', 'refactor(auth): simplify token validation',
                        'chore(release): bump version to 1.1.0', 'feat(api)!: remove legacy field',
                        'feat(api): remove legacy field\n\nBREAKING CHANGE: use new field',
                        'revert(auth): restore session validation']:
            with self.subTest(subject=subject):
                self.run_check('commit', subject)
        for subject in ['', 'feat: add support', 'unknown(api): add support', 'fix(): add support',
                        'fix(two words): add support', 'fix(auth): Add support',
                        'fix(auth): add support.', 'fix(auth): add Support',
                        'fix(auth): ', 'fix(auth): add support ']:
            with self.subTest(subject=subject):
                self.run_check('commit', subject, expected=1)

    def test_length(self):
        subject = 'feat(api): ' + 'a' * 80
        self.assertIn('Warning', self.run_check('commit', subject).stderr)
        self.run_check('commit', subject, self.config('length_policy=error'), expected=1)
        self.assertNotIn('Warning', self.run_check('commit', subject, self.config('length_policy=off')).stderr)
        c = self.config('commit_format=regex\ncommit_subject_regex=[a-z]+\nlength_policy=error')
        self.assertNotIn('Warning', self.run_check('commit', 'ninechars', c).stderr)

    def test_custom_commits(self):
        self.run_check('commit', 'fix: add support', self.config('scope=optional'))
        c = self.config('commit_format=regex\ncommit_subject_regex=PC-[0-9]+ (Add|Fix): .+\nlength_policy=off')
        self.run_check('commit', 'PC-62 Add: support previews', c)
        self.run_check('commit', 'feat(api): add support', c, expected=1)
        c = self.config('types=change|repair\ndescription_regex=[A-Z].*')
        self.run_check('commit', 'repair(api): Restore cache', c)
        self.run_check('commit', 'fix(api): restore cache', c, expected=1)

    def test_generated_messages(self):
        subjects = ['Merge branch \'topic\'', 'Merge remote-tracking branch \'origin/main\'',
                    'Revert "feat(api): add endpoint"', 'fixup! feat(api): add endpoint',
                    'squash! fix(api): restore cache', 'amend! fix(api): restore cache']
        for subject in subjects:
            self.assertIn('exception', self.run_check('commit', subject).stderr)
            self.run_check('commit', subject, self.config('generated_messages=reject'), expected=1)
        c = self.config('generated_messages=validate')
        self.run_check('commit', subjects[0], c, expected=1)
        self.run_check('commit', subjects[3], c)
        self.run_check('commit', 'fixup! nonsense', c, expected=1)

    def test_default_branches(self):
        for name in ['feat/add-dark-mode', 'fix/login-validation', 'refactor/auth-service', 'docs/update-readme']:
            self.run_check('branch', name)
        for name in ['feat/Add-dark-mode', 'fix/login_validation', 'feat/', 'topic', 'feat/add--filter']:
            self.run_check('branch', name, expected=1)

    def test_project_patterns_and_missing_values(self):
        cases = [
            ('(feat|fix)/CO-[0-9]+/[a-z]+(-[a-z]+)*', 'feat/CO-417/add-filter', 'feat/add-filter'),
            ('[a-z]+/(feat|fix)-[0-9]+-[a-z]+(-[a-z]+)*', 'sample/fix-8201-resolve-search', 'fix-8201-resolve-search'),
            ('PC-[0-9]+/[a-z]+(-[a-z]+)*', 'PC-62/update-readme', 'update-readme'),
            ('feature/QM-[0-9]+', 'feature/QM-38', 'feature/'),
            ('(feat|fix)/[a-z]+(-[a-z]+)*', 'fix/add-filter', 'add-filter'),
            ('users/[a-z]+/[0-9]+', 'users/sample/9302', 'users/9302'),
            ('(feat|fix)/(CO-[0-9]+/)?[a-z]+(-[a-z]+)*', 'fix/add-filter', 'fix/co-417/add-filter'),
            ('Team_[A-Z]+/TASK_[0-9]+', 'Team_QA/TASK_12', 'team_qa/task_12'),
        ]
        for pattern, good, bad in cases:
            c = self.config('branch_regex=' + pattern)
            with self.subTest(pattern=pattern):
                self.run_check('branch', good, c)
                self.run_check('branch', bad, c, expected=1)

    def test_git_ref_rules_even_with_permissive_pattern(self):
        c = self.config('branch_regex=.+')
        for branch in ['HEAD', '-bad', 'bad..name', 'bad.lock', 'bad name', 'bad@{name', '@{-1}',
                       'bad//name', 'bad/.hidden', 'bad/name.', 'bad/name.lock', 'bad\\name']:
            with self.subTest(branch=branch):
                self.run_check('branch', branch, c, expected=1)

    def test_configuration_errors_and_data_only(self):
        for settings in ['unknown=value', 'scope=required\nscope=optional', 'scope=maybe',
                         'subject_limit=0', 'length_policy=reject', 'commit_format=other',
                         'generated_messages=maybe', 'commit_format=regex', 'types=', 'scope =required',
                         'export X=y', 'branch_regex=[']:
            with self.subTest(settings=settings):
                self.run_check('branch', 'feat/add-filter', self.config(settings), expected=2)
        c = self.work / 'rules.md'
        for text in ['Only prose', '```git-conventions\nscope=required\n',
                     '```git-conventions\n```\n```git-conventions\n```\n']:
            c.write_text(text)
            self.run_check('commit', 'fix(api): add support', c, expected=2)
        self.run_check('branch', 'feat/add-filter', self.work / 'missing', expected=2)
        marker = self.work / 'executed'
        c = self.config('description_regex=$(touch ' + str(marker) + ')')
        self.run_check('commit', 'fix(api): add support', c, expected=2)
        self.assertFalse(marker.exists())
        c.write_bytes(b'```git-conventions\r\nscope=optional\r\n```\r\n')
        self.run_check('commit', 'fix: add support', c)

    def test_open_stdin_never_blocks_validation(self):
        c = self.work / 'rules.md'
        # Exact final input from the independently reported hanging test.
        c.write_bytes(b'```git-conventions\r\nscope=optional\r\n```\r\n')
        self.run_check('commit', 'fix: add support', c, hold_stdin_open=True)
        self.run_check('commit', 'bad subject', c, expected=1, hold_stdin_open=True)
        for pattern in ['[', '$(touch marker)', 'a**', '\\']:
            with self.subTest(pattern=pattern):
                c = self.config('description_regex=' + pattern)
                self.run_check('commit', 'fix(api): add support', c,
                               expected=2, hold_stdin_open=True)
        c = self.config('commit_format=regex\ncommit_subject_regex=PC-[0-9]+ Add: .+')
        self.run_check('commit', 'PC-62 Add: support previews', c, hold_stdin_open=True)
        self.run_check('branch', 'feat/add-filter', hold_stdin_open=True)

    def test_nonregular_inputs_do_not_block(self):
        fifo = self.work / 'input-fifo'
        os.mkfifo(fifo)
        self.run_check('branch', 'feat/add-filter', fifo, expected=2)
        self.run_check('branch', 'feat/add-filter', self.work, expected=2)
        # A commit input is an explicit path, so exercise its raw command form.
        for message in [fifo, self.work]:
            r = run_bounded(['sh', str(VALIDATOR), 'commit', str(message)],
                            cwd=self.work, env=self.env, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE)
            self.assertEqual(r.returncode, 2)
        # Auto-discovered configuration must not silently ignore a FIFO either.
        bindir = self.work / 'fake-git'
        bindir.mkdir()
        git = bindir / 'git'
        git.write_text('#!/bin/sh\nif [ "$1" = rev-parse ] && [ "$2" = --show-toplevel ]; then pwd; else exit 1; fi\n')
        git.chmod(0o755)
        self.env['PATH'] = str(bindir) + os.pathsep + self.env['PATH']
        os.mkfifo(self.work / 'GIT-CONVENTIONS.md')
        self.run_check('branch', 'feat/add-filter', expected=2)

    def test_timeout_helper_stops_descendants(self):
        fixture = self.work / 'blocked-process.sh'
        fixture.write_text('#!/bin/sh\nsleep 30 &\nwait\n')
        started = time.monotonic()
        with self.assertRaisesRegex(AssertionError, 'Subprocess exceeded'):
            run_bounded(['sh', str(fixture)], timeout=0.2, cwd=self.work,
                        stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        # If the descendant survived, it would keep these capture pipes open.
        self.assertLess(time.monotonic() - started, PROCESS_TIMEOUT)

    def test_malformed_and_unsupported_regexes(self):
        patterns = ['[', '(', ')', '(a', 'a)', 'a|', '|a', '()', 'a**', 'a+?',
                    'a{', 'a{2,1}', 'a{1,x}', 'a{256}', 'a}', ']', '\\',
                    '[[:unknown:]]', '[z-a]', r'\d+', r'(?=a)', r'(?:a)',
                    r'(a)\1', 'a$b', 'a^b', '$(touch marker)',
                    r'[a\-z]', '[[.a.]]', '[[=a=]]']
        for key in ['types', 'description_regex', 'branch_regex', 'commit_subject_regex']:
            for pattern in patterns:
                with self.subTest(key=key, pattern=pattern):
                    c = self.config(key + '=' + pattern)
                    # Even inactive settings and generated-message exceptions
                    # must not conceal invalid regex configuration.
                    result = self.run_check('branch', 'feat/add-filter', c, expected=2)
                    self.assertNotIn(pattern, result.stderr)
                    self.assertNotIn('REcompile()', result.stderr)
                    self.assertNotIn('panic:', result.stderr)
            c = self.config(key + '=[')
            self.run_check('commit', 'fixup! feat(api): add filter', c, expected=2)

    def test_valid_literal_shell_text_is_data(self):
        marker = self.work / 'must-not-exist'
        subjects = ['$(touch ' + str(marker) + ')', '`touch ' + str(marker) + '`',
                    '; touch ' + str(marker)]
        for subject in subjects:
            pattern = ''.join('\\' + ch if ch in r'\.^$[]()|*+?{}' else ch for ch in subject)
            c = self.config('commit_format=regex\nlength_policy=off\ncommit_subject_regex=' + pattern)
            self.run_check('commit', subject, c)
            self.run_check('commit', 'different subject', c, expected=1)
            self.assertFalse(marker.exists())

    def test_valid_custom_regex_constructs(self):
        cases = [
            ('[[:lower:]]+/[[:digit:]]+', 'topic/123', 'topic/ABC'),
            ('^[a-z]+/(foo|bar)$', 'topic/foo', 'topic/baz'),
            (r'foo/\[bar\]', 'foo/[bar]', 'foo/bar'),
            ('foo/[a-z_]+', 'foo/custom_name', 'foo/UPPER'),
            ('foo/(ab)?cd+', 'foo/abcddd', 'foo/ab'),
            ('foo/(a|ab)', 'foo/ab', 'foo/aba'),
            ('foo/[[]value[]]', 'foo/[value]', 'foo/value'),
        ]
        for pattern, good, bad in cases:
            # Commit regex mode tests syntax without Git branch-name restrictions.
            with self.subTest(pattern=pattern):
                c = self.config('commit_format=regex\ncommit_subject_regex=' + pattern)
                self.run_check('commit', good, c)
                self.run_check('commit', bad, c, expected=1)

    def test_interval_capability(self):
        # Old mawk treats intervals as literal characters. Refuse them explicitly
        # there rather than silently changing the meaning of a valid pattern.
        native = run_bounded(['awk', 'BEGIN { r="^a{2}$"; exit !("aa" ~ r) }'],
                                cwd=self.work, env=self.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        for pattern, subject in [('a{2}', 'aa'), ('a{1,3}', 'aaa'), ('a{2,}', 'aaa')]:
            c = self.config('commit_format=regex\ncommit_subject_regex=' + pattern)
            r = self.run_check('commit', subject, c, expected=0 if native.returncode == 0 else 2)
            if native.returncode != 0:
                self.assertIn('interval expressions unsupported', r.stderr)
            else:
                self.run_check('commit', 'b', c, expected=1)

    def test_awk_runtime_errors_are_normalized(self):
        bindir = self.work / 'broken-awk'
        bindir.mkdir()
        shim = bindir / 'awk'
        self.env['PATH'] = str(bindir) + os.pathsep + self.env['PATH']
        c = self.config('branch_regex=.+')
        for status in [1, 2, 10, 20, 100, 139]:
            with self.subTest(status=status):
                shim.write_text("#!/bin/sh\nprintf '%s\\n' 'PRIVATE_ENGINE_DIAGNOSTIC' >&2\nexit " + str(status) + '\n')
                shim.chmod(0o755)
                r = self.run_check('branch', 'topic', c, expected=2)
                self.assertIn('awk could not process', r.stderr)
                self.assertNotIn('PRIVATE_ENGINE_DIAGNOSTIC', r.stderr)
        shim.write_text('#!/bin/sh\nexit 0\n')
        r = self.run_check('branch', 'topic', c, expected=2)
        self.assertIn('no valid result', r.stderr)

    def test_no_message_echo(self):
        secret = 'EXAMPLE_SECRET_DO_NOT_LOG'
        r = self.run_check('commit', secret, expected=1)
        self.assertNotIn(secret, r.stdout + r.stderr)

    def test_usage_and_shell_syntax(self):
        for script in (ROOT / 'scripts').iterdir():
            r = run_bounded(['sh', '-n', str(script)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
        for args in [[], ['wrong', 'x'], ['commit', str(self.work / 'missing')]]:
            r = run_bounded(['sh', str(VALIDATOR), *args], cwd=self.work, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.assertEqual(r.returncode, 2)

    def test_wrapper_without_installation(self):
        # Executed as an ordinary script, not installed or activated as a hook.
        msg = self.work / 'message.txt'
        msg.write_text('fix(api): reject expired sessions')
        for subject, expected in [('fix(api): reject expired sessions', 0), ('bad subject', 1)]:
            msg.write_text(subject)
            r = run_bounded(['sh', str(ROOT / 'scripts/commit-msg'), str(msg)],
                               cwd=self.work, env=self.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.assertEqual(r.returncode, expected)
            self.assertEqual(msg.read_text(), subject)

    def test_packaging_links_and_frontmatter(self):
        text = (ROOT / 'SKILL.md').read_text()
        self.assertTrue(text.startswith('---\n'))
        front = text.split('---', 2)[1]
        self.assertRegex(front, r'\nname: git-conventions\n')
        self.assertRegex(front, r'\ndescription: [^\n]+')
        self.assertIn('version: "1.1.0"', front)
        for doc in ROOT.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
                if '://' not in link and not link.startswith('#'):
                    self.assertTrue((doc.parent / link.split('#')[0]).exists(), f'{doc}: {link}')
        self.assertFalse((ROOT / 'package.json').exists())

    def test_copied_repository_read_only_and_conflicts(self):
        source = os.environ.get('GCV_TEST_SOURCE')
        if not source:
            self.skipTest('Set GCV_TEST_SOURCE to an existing ordinary local repository')
        source = Path(source).resolve()
        if not (source / '.git').is_dir():
            self.skipTest('Fixture source must have a .git directory')
        source_before = snapshot(source)
        repo = self.work / 'repo'
        repo.mkdir()
        shutil.copytree(source / '.git', repo / '.git')
        # Avoid linked worktrees/config redirection; this fixture never writes source data.
        config_text = (repo / '.git/config').read_text()
        self.assertNotRegex(config_text, r'(?im)^\s*(worktree|commondir|objectformat)\s*=|\[include')
        self.assertFalse((repo / '.git/commondir').exists())
        def git(*args):
            result = run_bounded(['git', *args], cwd=repo, env=self.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            return result.stdout.strip()
        head = git('rev-parse', 'HEAD')
        # Test-only refs inside disposable copied metadata. No branches are switched.
        git('update-ref', 'refs/heads/feat/existing', head)
        git('update-ref', 'refs/remotes/origin/fix/cached', head)
        (repo / 'GIT-CONVENTIONS.md').write_text('```git-conventions\nbranch_regex=.+\n```\n')
        before = snapshot(repo)
        self.run_check('commit', 'fix(api): add support', cwd=repo)
        self.run_check('commit', 'bad subject', expected=1, cwd=repo)
        for name in ['feat/existing', 'feat/existing/child', 'feat', 'fix/cached']:
            self.run_check('branch', name, expected=1, cwd=repo)
        self.run_check('branch', 'feat/new-name', cwd=repo)
        real_awk = shutil.which('awk', path=self.env['PATH'])
        bindir = self.work / 'conflict-awk'
        bindir.mkdir()
        counter = self.work / 'awk-count'
        shim = bindir / 'awk'
        shim.write_text('#!/bin/sh\n' +
                        'if [ -e ' + shlex.quote(str(counter)) + ' ]; then exit 100; fi\n' +
                        ': > ' + shlex.quote(str(counter)) + '\n' +
                        'exec ' + shlex.quote(real_awk) + ' "$@"\n')
        shim.chmod(0o755)
        self.env['PATH'] = str(bindir) + os.pathsep + self.env['PATH']
        self.run_check('branch', 'feat/new-name', expected=2, cwd=repo)
        self.assertEqual(snapshot(repo), before)
        self.assertEqual(snapshot(source), source_before)


if __name__ == '__main__':
    unittest.main(verbosity=2)

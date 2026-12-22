#!/usr/bin/env python3
"""Regex-only checks of public naming examples; no Git binary is executed.

The existing validator uses the same full-match helper for commit/branch regexes.
Commit regex mode with an explicit config exercises those shapes independently of
Git ref/conflict checks. This is not a branch availability or semantic policy test.
"""
import os
from pathlib import Path
import shlex
import subprocess
import tempfile
import unittest

from test_validation import ROOT, VALIDATOR, run_bounded


class TaskPatternShapes(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix='gcv-task-patterns-')
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        self.guard_log = self.work / 'git-was-blocked'
        bindir = self.work / 'bin'
        bindir.mkdir()
        guard = bindir / 'git'
        guard.write_text('#!/bin/sh\n: > ' + shlex.quote(str(self.guard_log)) + '\nexit 99\n')
        guard.chmod(0o755)
        self.env['PATH'] = str(bindir) + os.pathsep + self.env['PATH']

    def check_example(self, heading, good, bad):
        doc = (ROOT / 'references/examples.md').read_text()
        section = doc.split('### ' + heading + '\n', 1)[1]
        pattern = section.split('```text\n', 1)[1].split('\n```', 1)[0]
        config = self.work / 'rules.md'
        config.write_text('```git-conventions\ncommit_format=regex\nlength_policy=off\n'
                          'branch_regex=' + pattern + '\ncommit_subject_regex=' + pattern + '\n```\n')
        message = self.work / 'name.txt'
        for name, status in [(n, 0) for n in good] + [(n, 1) for n in bad]:
            with self.subTest(name=name):
                message.write_text(name)
                result = run_bounded(['sh', str(VALIDATOR), 'commit', str(message), str(config)],
                                     cwd=self.work, env=self.env, stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE, text=True)
                self.assertEqual(result.returncode, status, result.stderr)
                self.assertFalse(self.guard_log.exists(), 'Unexpected Git request was blocked')

    def test_fallback_shapes(self):
        self.check_example('Fallback — Maple Forge',
                           ['feat/MF-123/add-service', 'feat/NO-REF/add-service'],
                           ['feat/add-service', 'feat/NO-TICKET/add-service', 'feat//add-service'])

    def test_omitted_reference_shapes(self):
        self.check_example('Omit — Amber Harbor',
                           ['dev-example/fix-12345-search', 'dev-example/fix-search'],
                           ['dev-example/fix--search', 'fix-search'])

    def test_ticket_free_shapes(self):
        self.check_example('Ticket-free — Cedar Atlas', ['feat/add-dark-mode'],
                           ['feat//add-dark-mode', 'feat/42/add-dark-mode'])

    def test_custom_alternative_shapes(self):
        self.check_example('Custom — Lumen Grove',
                           ['feat/LG-42/add-service', 'initiative/service-rollout'],
                           ['feat/add-service', 'initiative//service-rollout'])

    def test_required_reference_shapes(self):
        self.check_example('Required — Slate Brook', ['fix/SB-17/search'],
                           ['fix/search', 'fix/NO-REF/search'])


if __name__ == '__main__':
    unittest.main(verbosity=2)

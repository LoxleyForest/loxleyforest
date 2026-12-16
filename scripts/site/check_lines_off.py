#!/usr/bin/env python3
"""Lines off (the Chief's plumbing route, 2026-12-16, section 4): removals only.

    python3 scripts/site/check_lines_off.py       (MAIN=<ref>; default origin/main)

Against main, on every built page and llms.txt: each changed line is its old line with words taken out, in order, and
no word added; no line is added outright. And the bridge's limit of eight stays on every page that carries it today."""
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def words(s):
    return re.findall(r"[A-Za-z0-9'’$,.]+", re.sub(r'<[^>]+>', ' ', s))


base = subprocess.run(['git', 'merge-base', 'HEAD', os.environ.get('MAIN', 'origin/main')], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
diff = subprocess.run(['git', 'diff', '-U0', base, '--', '*.html', 'llms.txt'], cwd=ROOT, capture_output=True, text=True, check=True).stdout
hunks = re.split(r'^@@.*$', diff, flags=re.M)[1:]
changed = out = 0
for h in hunks:
    minus = [l[1:] for l in h.splitlines() if l.startswith('-') and not l.startswith('---')]
    plus = [l[1:] for l in h.splitlines() if l.startswith('+') and not l.startswith('+++')]
    old, new = words(' '.join(minus)), words(' '.join(plus))
    it = iter(old)
    kept = all(any(x == y for y in it) for x in new)
    changed += 1
    out += len(old) - len(new)
    if not kept or len(new) >= len(old):
        check(False, 'a changed line adds or changes a word: ' + ' '.join(plus)[:140])
check(changed > 0, f'{changed} lines changed, {out} words taken out, none added')
for page, least in (('elopements.html', 1), ('elope-in-dahlonega.html', 2), ('eloping-from-atlanta.html', 1), ('romantic-getaways-near-atlanta.html', 1)):
    n = len(re.findall(r'eight people', open(os.path.join(ROOT, page), encoding='utf-8').read(), re.I))
    check(n >= least, f'{page} still carries the bridge\'s limit of eight ({n})')
print(f'check_lines_off: {fails} failed')
sys.exit(1 if fails else 0)

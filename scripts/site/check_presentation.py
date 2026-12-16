#!/usr/bin/env python3
"""The presentation route's switch, OFF: every built page and every CSS and JS file is byte for byte main's.

    python3 scripts/site/check_presentation.py     (after python3 scripts/site/build_v2.py, switch off)

It reads git, not a copy: against the commit this branch left main at, the only paths that may differ are the build's
own scripts and checks, the cut pictures (images/v2/pk-*, new files linked from nowhere while off), the handoff file
and the branch's briefs. Any other path that differs, committed or not, fails. It also fails if the switch is
committed on, or if any built page, stylesheet or script names a cut picture.
"""
import glob
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ALLOWED = (r'scripts/site/', r'images/v2/pk-[a-z0-9-]+\.(webp|jpg)$', r'docs/briefs/', r'NEXT-SESSION\.md$')


def git(*a):
    return subprocess.run(('git',) + a, cwd=ROOT, capture_output=True, text=True, check=True).stdout


fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


base = git('merge-base', 'HEAD', os.environ.get('MAIN', 'origin/main')).strip()
changed = [l.split('\t')[-1] for l in git('diff', '--name-status', base).splitlines()]
changed += [l[3:] for l in git('status', '--porcelain').splitlines() if l.startswith('??')]
other = sorted({p for p in changed if not any(re.match(a, p) for a in ALLOWED)})
check(not other, f'against main ({base[:7]}), no built page, stylesheet, script or picture main serves differs ({len(other)}: {", ".join(other[:6])})')
src = open(os.path.join(ROOT, 'scripts', 'site', 'presentation.py')).read()
check(re.search(r'^PRESENTATION = False$', src, re.M) is not None, 'the switch is committed off')
named = [p for pat in ('*.html', 'private/*/*.html', 'css/*.css', 'js/*.js') for p in glob.glob(os.path.join(ROOT, pat))
         if 'images/v2/pk-' in open(p, encoding='utf-8', errors='replace').read() or 'lf-pr-' in open(p, encoding='utf-8', errors='replace').read()]
check(not named, f'no built page, stylesheet or script names a cut picture or a presentation rule ({len(named)})')
pk = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, 'images', 'v2', 'pk-*')))
print(f'  note {len(pk)} cut pictures on the branch, linked from nowhere while off')
print(f'check_presentation (off): {fails} failed')
sys.exit(1 if fails else 0)

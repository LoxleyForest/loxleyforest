#!/usr/bin/env python3
"""The two hidden ad fields (the Chief's plumbing route, 2026-12-16): nothing else moved.

    python3 scripts/site/check_plumbing.py        (MAIN=<ref> to compare against another ref; default origin/main)

Walks the difference between main and this tree over every built page: no line may be removed, and every added line
must be one of the four the route names. Then every form that keeps the ad click (name="gclid") must carry exactly
one utm_medium and one utm_content field."""
import glob
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
MAY_ADD = {
    '<input type="hidden" name="utm_medium" data-lf-attr="utm_medium">',
    '<input type="hidden" name="utm_content" data-lf-attr="utm_content">',
    '<input type="hidden" name="utm_content" id="attr-utm_content">',
    "put('attr-utm_content', pick('utm_content'));",
}
fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


base = subprocess.run(['git', 'merge-base', 'HEAD', os.environ.get('MAIN', 'origin/main')], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
diff = subprocess.run(['git', 'diff', '-U0', base, '--', '*.html', 'css', 'js', 'llms.txt', 'sitemap.xml'], cwd=ROOT, capture_output=True, text=True, check=True).stdout
removed = [l for l in diff.splitlines() if l.startswith('-') and not l.startswith('---')]
added = [l[1:].strip() for l in diff.splitlines() if l.startswith('+') and not l.startswith('+++')]
other = [l for l in added if l not in MAY_ADD]
check(not removed, f'no line main serves is removed ({len(removed)})')
check(not other, f'every added line is one of the four hidden-field lines ({len(added)} added, {len(other)} other: {other[:2]})')
pages = sorted(glob.glob(os.path.join(ROOT, '*.html')) + glob.glob(os.path.join(ROOT, 'private', '*', '*.html')))
forms = bad = 0
for p in pages:
    for f in re.findall(r'<form\b.*?</form>', open(p, encoding='utf-8').read(), re.S | re.I):
        if not re.search(r'name=["\']gclid["\']', f):
            continue
        forms += 1
        if any(len(re.findall(r'name=["\']%s["\']' % k, f)) != 1 for k in ('utm_medium', 'utm_content')):
            bad += 1
            print('       ' + os.path.relpath(p, ROOT) + ' lacks one of the two')
check(forms and not bad, f'every form that keeps the ad click carries one utm_medium and one utm_content ({forms} forms, {bad} without)')
print(f'check_plumbing: {fails} failed')
sys.exit(1 if fails else 0)

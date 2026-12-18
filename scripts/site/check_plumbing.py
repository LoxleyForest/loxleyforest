#!/usr/bin/env python3
"""The two hidden ad fields (the Chief's plumbing route, 2026-12-16; live since 2026-12-17, de56302): every form that
keeps the ad click (name="gclid") carries exactly one utm_medium and one utm_content field, so two posts in one
campaign can be told apart.

    python3 scripts/site/check_plumbing.py

Until 2026-12-18 this also walked the difference between main and the tree and failed on any line that was not one of
the four hidden-field lines. That was a test of the plumbing branch itself, proven the day it merged; kept on main it
went red on every approved change to a page, so it is cut (the Chief's word, 2026-12-18). What stays is the one
lasting line. check_forms.py holds the same rule for the inquiry forms; this reads every form on every page, the
private demo and the hand-authored your-adventure.html included."""
import glob
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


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

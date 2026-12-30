#!/usr/bin/env python3
"""The check for the photographer's line on /proposals (proposals_photographer.py). Holds before and after his yes.
    python3 scripts/site/check_proposals_photographer.py"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import proposals_photographer as M

fails = 0


def check(ok, what):
    global fails
    fails += not ok
    print(('  ok   ' if ok else '  FAIL ') + what)


def read(*p):
    return open(os.path.join(*p), encoding='utf-8').read()


def files(root):
    out = {}
    for d, subs, names in os.walk(root, followlinks=False):
        rel = os.path.relpath(d, root)
        subs[:] = [s for s in subs if s not in ('.git', 'node_modules', 'images', 'tmp', 'docs', 'scripts', '__pycache__')]
        for n in names:
            if n.endswith(('.html', '.css', '.js', '.txt', '.xml')):
                p = os.path.join(d, n)
                out[os.path.normpath(os.path.join(rel, n))] = open(p, 'rb').read()
    return out


check(M.APPROVED_SHA256 in (None, M.sha256()), 'no hash is set, or the one set is the words\' own')
check(os.path.exists(M.HASH_PAGE) and read(M.HASH_PAGE) == M.hash_page(), 'the hash page on disk is the one the words make')
here = files(ROOT)
page = here[M.PAGE].decode()
check((M.NEW in page, M.OLD in page) == ((True, False) if M.approved() else (False, True)), 'the committed page carries the %s line only' % ('new' if M.approved() else 'old'))
with tempfile.TemporaryDirectory() as t:
    out = os.path.join(t, 'site')
    p = subprocess.run(['sh', os.path.join(HERE, 'preview_copy.sh'), out, 'LF_PREVIEW_PROPOSALS_PHOTOGRAPHER=1'], capture_output=True, text=True)
    check(p.returncode == 0, 'the preview copy builds' + p.stdout[-200:] * (p.returncode != 0))
    if p.returncode == 0:
        on = files(out)
        differ = sorted(f for f in set(here) | set(on) if here.get(f) != on.get(f) and f != 'build.log')
        check(differ == ([] if M.approved() else [M.PAGE]), 'on, no served file but /proposals differs: ' + ', '.join(differ))
        new = on[M.PAGE].decode()
        check(new.replace(M.NEW, M.OLD) == page.replace(M.NEW, M.OLD), 'on /proposals that one line is the whole difference')
        check(new.count('<li>%s</li>' % M.NEW) == 1, 'the new line stands once, as a list line')
        text = re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', new, flags=re.S))
        data = ' '.join(re.findall(r'(?:content|alt|title|aria-label)="([^"]*)"', new)) + ' '.join(re.findall(r'ld\+json"[^>]*>(.*?)</script>', new, flags=re.S))
        hits = re.findall(r'[^.]{0,30}(?:hidden|secret|camera|spy|unseen|disguis|conceal)[^.]{0,30}', text + ' ' + data, flags=re.I)
        check(len(hits) == 1 and 'keep the secret' in hits[0], 'no other word on the page says hidden or secret camera; "We\'ll keep the secret." alone is left: %r' % [h.strip() for h in hits])
print('\ncheck_proposals_photographer: %d failed' % fails)
sys.exit(1 if fails else 0)

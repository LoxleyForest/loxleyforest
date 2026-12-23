#!/usr/bin/env python3
"""/elopements, the Amangiri pass (scripts/site/elopements_air.py): its nineteen cuts, in both states of its switch.

    python3 scripts/site/check_air.py

OFF, as committed: the switch is off (the page untouched is proven by check_ladder.py: every built page is main's).
ON, alone (LF_PREVIEW_AIR=1) and with the ladder (LF_PREVIEW_AIR=1 LF_PREVIEW_LADDER=1), in preview copies: every
cut's words are gone from what a visitor reads and from the hidden data; every "stays" line is still there; the three
sections whose large heading is cut are still named by their small heading; alone, only /elopements and the pages'
stylesheet differ from the committed build; not one word is ADDED to the page.
ANY LETTER MAY BE STRUCK: the page builds with each cut left out in turn. Nothing in the repo is written.
"""
import html
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
for k in ('LF_PREVIEW_AIR', 'LF_PREVIEW_LADDER'):
    os.environ.pop(k, None)
import elopements_air as A

# AFTER ITS GO this check has nothing true to say: it proves the branch BEFORE (off, every page is main's; on, in a
# private preview copy, it does what the ticket says). Once Mick's hash is set the switch is on in the committed tree.
# Then it says so and stops; scripts/site/check_go.py is the proof for an approved tree. (2026-12-22)
if A.approved():
    print('check_air: APPROVED on this tree at ' + A.sha256() + '. This check proves the switch before its go; it is on now. Run: python3 scripts/site/check_go.py')
    sys.exit(0)

fails = 0


def check(ok, what):
    global fails
    print(('  ok   ' if ok else '  FAIL ') + what)
    fails += 0 if ok else 1


def visible(page):
    body = page.split('<body', 1)[1]
    body = re.sub(r'<aside class="lf-review".*?</aside>', ' ', body, flags=re.S)
    body = re.sub(r'<(script|style|noscript)\b.*?</\1>', ' ', body, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', body)))


def words(t):
    return re.findall(r"[A-Za-z0-9$%'’,.]+", t)


print('OFF, as committed')
check(A.APPROVED_SHA256 is None and not A.on(), 'the switch is off: no approved hash, no preview flag')
on_disk = open(A.HASH_PAGE, encoding='utf-8').read() if os.path.exists(A.HASH_PAGE) else ''
check(on_disk == A.hash_page() and all(('**%s.**' % c[0]) in on_disk for c in A.CUTS), 'the hash page on disk is the one the cuts make, all %d of them, each with what stays beside it (hash %s...)' % (len(A.CUTS), A.sha256()[:12]))
base_el = open(os.path.join(ROOT, 'elopements.html'), encoding='utf-8').read()

with tempfile.TemporaryDirectory() as tmp:
    for name, flags in (('ALONE', ['LF_PREVIEW_AIR=1']), ('WITH THE LADDER', ['LF_PREVIEW_AIR=1', 'LF_PREVIEW_LADDER=1'])):
        print('ON, ' + name)
        out = os.path.join(tmp, name.replace(' ', '-'))
        p = subprocess.run(['sh', os.path.join(HERE, 'preview_copy.sh'), out] + flags, capture_output=True, text=True)
        check(p.returncode == 0, 'the preview copy builds (' + ' '.join(flags) + ')' + ('' if p.returncode == 0 else ': ' + (p.stdout + p.stderr)[-300:]))
        if p.returncode:
            continue
        el = open(os.path.join(out, 'elopements.html'), encoding='utf-8').read()
        vis, raw = visible(el), html.unescape(el)
        left = [c[0] for c in A.CUTS for piece in c[3].split(' · ') if piece in vis and not (c[5] and piece in c[5])]
        check(not left, 'every one of the %d cuts is gone from what a visitor reads' % len(A.CUTS) + (': still there, ' + ', '.join(left) if left else ''))
        check("design something extraordinary" not in raw and 'something sacred' not in raw, 'and from the page\'s hidden data')
        gone = [c[0] for c in A.CUTS if c[5] and any(s not in vis for s in c[5].split(' · '))]
        check(not gone, 'every "stays" line is still there' + (': missing beside ' + ', '.join(gone) if gone else ''))
        heads = {i: re.findall(r'<(h2|p)[^>]*id="%s"[^>]*>(.*?)</\1>' % i, el) for i in ('sp-h', 'pk-h', 'iq-h')}
        check(all(len(v) == 1 and v[0][0] == 'h2' for v in heads.values()) and [re.sub(r'<[^>]+>', '', v[0][1]) for v in heads.values()] == ['Ceremony spaces', 'Elopement packages', 'Inquire']
              and all(('aria-labelledby="%s"' % i) in el for i in heads),
              'the three sections whose large heading is cut are named by their small one: Ceremony spaces, Elopement packages, Inquire')
        if name == 'ALONE':
            changed = sorted(f for f in os.listdir(out) if f.endswith('.html') and os.path.exists(os.path.join(ROOT, f)) and open(os.path.join(out, f), encoding='utf-8').read() != open(os.path.join(ROOT, f), encoding='utf-8').read())
            check(changed == ['elopements.html'], 'alone, the switch changes /elopements and no other page (' + ', '.join(changed) + ')')
            before, after = words(visible(base_el)), words(vis)
            it = iter(before)
            check(all(w in it for w in after), 'NOT ONE WORD IS ADDED: what a visitor reads after is what they read today with words taken out, in the same order (%d words today, %d after, %d off)' % (len(before), len(after), len(before) - len(after)))
            css = open(os.path.join(out, 'css', 'v2-pages.css'), encoding='utf-8').read()
            check('data-lf-path="/elopements"] .lf-sec' in css and css.count('elopements_air.py') == 1, 'the wider margins are this page\'s alone, in the pages\' stylesheet')

print('ANY LETTER MAY BE STRUCK')
import importlib.util
os.environ['LF_PREVIEW_AIR'] = '1'
sys.path.insert(0, HERE)
os.chdir(ROOT)
ok_all = True
full = list(A.CUTS)
src = subprocess.run(['python3', '-c', 'import sys; sys.path.insert(0, "scripts/site"); import build_v2 as B; mods = B.page_modules(); el = sys.modules["lfpage_elopements"]; import elopements_air as A; full = list(A.CUTS); bad = []\nfor i in range(len(full)):\n    A.CUTS[:] = full[:i] + full[i + 1:]\n    try:\n        el.page_elopements()\n    except SystemExit as e:\n        bad.append(full[i][0])\nprint("STRUCK-OK" if not bad else "STRUCK-BAD " + ",".join(bad))'],
                     cwd=ROOT, capture_output=True, text=True, env=dict(os.environ, LF_PREVIEW_AIR='1'))
check('STRUCK-OK' in src.stdout, 'the page builds with each of the %d cuts left out in turn' % len(full) + ('' if 'STRUCK-OK' in src.stdout else ': ' + (src.stdout + src.stderr)[-200:]))

print('\ncheck_air: %d failed' % fails)
sys.exit(1 if fails else 0)

#!/usr/bin/env python3
"""The check for Counsel's step 1 on /privacy and the survey's Privacy link (scripts/site/privacy_step1.py).
  python3 scripts/site/check_privacy_step1.py
BOTH SIDES ARE BUILT ON EVERY TREE. Before approval: the old site is this tree, the new one a private preview copy.
Once approved: the new site is this tree as committed, and the old one is built in a private copy with the hash taken
out and no preview flag. No row leans on main. Two more copies rehearse the go itself: approved with no date must
refuse to build; approved with a date must print it and carry no mark."""
import html
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import privacy_step1 as S

fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def run(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def read(p):
    return open(p, encoding='utf-8').read()


def text(p):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', p))).strip()


def paras(t):
    return [text(p) for p in re.findall(r'<p[^>]*>(.*?)</p>', t[t.index('lf-legal__text'):t.index('lf-legal-sign')].rsplit('<p', 1)[0], flags=re.S)]


CLEAN = {k: v for k, v in os.environ.items() if not k.startswith('LF_PREVIEW_')}


def copy(out, flag=None, hash_=None, date=None):
    """A private copy built with the module's two values set as named. (the copy's folder, did it build, what it said)"""
    r = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, *([flag] if flag else ['LF_NO_FLAG=1']), env=CLEAN)
    if flag:
        return out, r.returncode == 0, r.stdout + r.stderr
    p = os.path.join(out, 'scripts', 'site', 'privacy_step1.py')
    m = read(p)
    for key, v in (('APPROVED_SHA256', hash_), ('SHIP_DATE', date)):
        m, n = re.subn(r'(?m)^%s = \S.*$' % key, lambda _: '%s = %r' % (key, v), m, count=1)
        assert n == 1, key
    open(p, 'w', encoding='utf-8').write(m)
    r = run('python3', 'scripts/site/build_v2.py', cwd=out, env=CLEAN)
    return out, r.returncode == 0, r.stdout + r.stderr


APPROVED = S.approved()
print(('APPROVED, as committed (at %s)' % S.sha256()) if APPROVED else 'OFF, as committed')
check((S.APPROVED_SHA256 == S.sha256() and S.on() and S.SHIP_DATE) if APPROVED else (S.APPROVED_SHA256 is None and not S.on() and S.SHIP_DATE is None),
      'the switch is ' + ('on at the approved hash, with the day it shipped' if APPROVED else 'off, no hash is approved and the date is blank'))
check(read(S.HASH_PAGE) == S.hash_page() and S.sha256() in read(S.HASH_PAGE), 'the hash page is what the module writes, and names ' + S.sha256())

print('THE WORDS')
memo = read(S.MEMO)
for w in (S.CLAUDE, S.COMPANIES, S.LAST_NEW, S.DATE_LINE):
    check('\n> ' + w + '\n' in memo, 'Counsel\'s, letter for letter: "%s..."' % w[:60])
bare = memo.replace('**', '')
check('and stay preferences~~ \u2192 stay preferences, and anything else you tell us' in bare and S.COLLECT_NEW == S.COLLECT_OLD.replace('and stay preferences', 'stay preferences, and anything else you tell us')
      and S.COLLECT_NEW != S.COLLECT_OLD, 'the first redline is Counsel\'s and moves nothing else in its line')
check('We use this information to host you, and to write to you about your stay' in bare and S.USE_NEW.replace(' to host you, and', '', 1) == S.USE_OLD, 'the second redline is Counsel\'s and moves nothing else in its line')
memo2 = read(S.MEMO_2)
check('\n> ' + S.LEAVE_NEW + '\n' in memo2 and S.LEAVE_OLD in S.PP.page_words(), 'the unsubscribe sentence is Counsel\'s, letter for letter, in place of the live one')
src2 = os.path.expanduser('~/work/chief/docs/briefs/2026-12-30-counsel-follow-up-pulse-and-sealed-letters.md')
if os.path.exists(src2):
    check(memo2.split('---\n', 1)[1].strip() in read(src2), 'and the copy of her point here is still what the Chief\'s repo holds')
src = os.path.expanduser('~/work/chief/docs/briefs/2026-12-29-counsel-lino-guest-memory.md')
if os.path.exists(src):
    now = read(src)
    check(all(part.strip() in now for part in memo.split('---\n', 1)[1].split('**Redlines')) if '**Redlines' in memo else False, 'the copy of the memo here is still what the Chief\'s repo holds')
else:
    print('  --   the Chief\'s repo is not on this machine; the copy is not compared')
staged = ' '.join((S.COLLECT_NEW, S.USE_NEW, S.LEAVE_NEW, S.CLAUDE, S.COMPANIES, S.LAST_NEW, S.DATE_LINE))
check('\u2014' not in staged and '\u2013' not in staged, 'no dash of either long kind in the staged words')
check(not re.search(r'\bnotes?\b|remember|allerg|health', ' '.join(S.page_words()), flags=re.I), 'step 1 only: the page says nothing of notes, allergies or health')

with tempfile.TemporaryDirectory() as tmp:
    jobs = {'other': (None, None, None) if APPROVED else ('LF_PREVIEW_PRIVACY_STEP1=1', None, None), 'blank': (None, S.sha256(), None), 'go': (None, S.sha256(), 'January 5, 2027')}
    os.symlink(os.path.join(os.path.dirname(ROOT), 'loxley-rescue'), os.path.join(tmp, 'loxley-rescue'))   # once, before the copies race for it
    with ThreadPoolExecutor(3) as ex:
        got = {k: f.result() for k, f in {k: ex.submit(copy, os.path.join(tmp, k), *v) for k, v in jobs.items()}.items()}
    print('OLD AND NEW')
    check(got['other'][1], 'the other side builds in a private copy' + ('' if got['other'][1] else ': ' + got['other'][2][-200:]))
    old, new = (got['other'][0], ROOT) if APPROVED else (ROOT, got['other'][0])
    names = lambda d: {os.path.relpath(os.path.join(b, f), d) for b, ds, fs in os.walk(d) if not ds.__setitem__(slice(None), [x for x in ds if x not in ('.git', 'images', 'node_modules', 'tmp', '_site', '__pycache__', 'docs', 'scripts')]) for f in fs if f not in ('.git', 'build.log')}
    no, nn = names(old), names(new)
    differ = sorted(f for f in no | nn if f not in no or f not in nn or open(os.path.join(old, f), 'rb').read() != open(os.path.join(new, f), 'rb').read())
    check(differ == [S.PAGE, S.SURVEY], 'of %d served files exactly two differ: %s' % (len(no), ', '.join(differ)))
    a, b = read(os.path.join(old, S.PAGE)), read(os.path.join(new, S.PAGE))
    want = S.page_words()
    if S.SHIP_DATE:
        want[-1] = S.DATE_LINE.replace('[date]', S.SHIP_DATE)
    strip = lambda ps: [p.replace('BLANK UNTIL IT SHIPS ', '') for p in ps]
    check(paras(a) == S.PP.page_words(), 'the old page is the one live since Dec 28, %d paragraphs' % len(paras(a)))
    check(strip(paras(b)) == want, 'the new page reads exactly as the hash page prints it, %d paragraphs in order' % len(want))
    check('every email includes' not in b and 'No hoops' not in b, 'the old promise, a link in every email, is gone from the new page')
    cut = lambda t: (t[:t.index('lf-legal__text')], t[t.index('<p class="lf-legal-sign"'):])
    check(cut(a) == cut(b), 'nothing above or below the words moved: head, Tag Manager, header, sign-off, foot')
    check(b.count('href="mailto:stay@loxleyforest.com"') == a.count('href="mailto:stay@loxleyforest.com"') and b.count('href="tel:+17065024823"') == a.count('href="tel:+17065024823"'), 'the address and the number still open')
    check(('BLANK UNTIL IT SHIPS' in b) == (S.SHIP_DATE is None) and ('[date]' in b) == (S.SHIP_DATE is None), 'the date is ' + ('a marked blank in the preview' if S.SHIP_DATE is None else 'printed: ' + S.SHIP_DATE))
    sa, sb = read(os.path.join(old, S.SURVEY)), read(os.path.join(new, S.SURVEY))
    check('href="/privacy"' not in sa and sb.count('href="/privacy"') == 1 and sb.replace(S._LINK, '') == sa, 'the survey is the old page but for one line, the link')
    check(sb.index('</form>') < sb.index('href="/privacy"') and '<footer' in sb[:sb.index('href="/privacy"')], 'the link stands in the foot, below the form; the form is not touched')
    print('THE GO, REHEARSED')
    check(not got['blank'][1] and 'SHIP_DATE is not set' in got['blank'][2], 'approved with no date: the site refuses to build')
    check(got['go'][1], 'approved with a date: it builds' + ('' if got['go'][1] else ': ' + got['go'][2][-200:]))
    g = read(os.path.join(got['go'][0], S.PAGE))
    check(paras(g)[-1] == 'This page last changed on January 5, 2027.' and '[date]' not in g and 'lf-wait' not in g, 'and it prints the date, with no blank and no mark')
    r = run('python3', 'scripts/site/build_v2.py', cwd=got['go'][0], env=CLEAN)
    check(r.returncode == 0 and read(os.path.join(got['go'][0], S.PAGE)) == g and read(os.path.join(got['go'][0], S.SURVEY)).count('href="/privacy"') == 1, 'built twice, it is the same: one link, one set of words')

print('\ncheck_privacy_step1: %d failed' % fails)
sys.exit(1 if fails else 0)

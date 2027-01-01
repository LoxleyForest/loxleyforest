#!/usr/bin/env python3
"""The check for the one privacy page and the survey's Privacy link (scripts/site/privacy_page.py).
  python3 scripts/site/check_privacy_page.py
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
import privacy_page as S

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
    p = os.path.join(out, 'scripts', 'site', 'privacy_page.py')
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
doc = read(S.WORDS)
body = doc[doc.index('We keep this simple'):doc.index('\n## Ruled by the Chief')]
# The Chief's page, paragraph by paragraph; his two bracketed notes stand for the live paragraphs, which stay as they are.
live = S.PP.page_words()
want = []
for p in [x.strip() for x in body.split('\n\n') if x.strip()]:
    want += live[live.index(S.PP.NEW_7[0]):live.index(S.PP.NEW_7[3]) + 1] if p.startswith('[The cookies') else [S.PP.TEXTS] if p.startswith('[Text messages') else [S.QUIET_NEW] if p == S.QUIET_OLD else [p]   # his later wording, sent the same night
check(want == S.page_words(), 'the page is the Chief\'s page, letter for letter and in his order, %d paragraphs, with the bracketed ones exactly as live' % len(want))
src = os.path.expanduser('~/work/chief/docs/drafts/2027-01-01-privacy-page-words.md')
if os.path.exists(src):
    now = read(src)
    check(body == now[now.index('We keep this simple'):now.index('\n## Ruled by the Chief')], 'and the copy here is still what the Chief\'s repo holds')
else:
    print('  --   the Chief\'s repo is not on this machine; the copy is not compared')
check(not re.search('[\u2013\u2014]', ' '.join(S.page_words())), 'no dash of either long kind in the words')
check([t for t in live if t not in S.page_words()] == [S.COLLECT_OLD, S.USE_OLD, S.LEAVE_OLD, S.QUIET_OLD, S.LAST_OLD], 'exactly five live paragraphs leave or change; every other stays as it is')

with tempfile.TemporaryDirectory() as tmp:
    jobs = {'other': (None, None, None) if APPROVED else ('LF_PREVIEW_PRIVACY_PAGE=1', None, None), 'blank': (None, S.sha256(), None), 'go': (None, S.sha256(), 'January 5, 2027')}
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
    want = S.page_words(S.SHIP_DATE)
    strip = lambda ps: [p.replace('BLANK UNTIL IT SHIPS ', '') for p in ps]
    check(paras(a) == S.PP.page_words(), 'the old page is the one live since Dec 28, %d paragraphs' % len(paras(a)))
    check(strip(paras(b)) == want, 'the new page reads exactly as the hash page prints it, %d paragraphs in order' % len(want))
    check('every email includes' not in b and 'No hoops' not in b, 'the old promise, a link in every email, is gone from the new page')
    cut = lambda t: (t[:t.index('lf-legal__text')], t[t.index('<p class="lf-legal-sign"'):])
    check(cut(a) == cut(b), 'nothing above or below the words moved: head, Tag Manager, header, sign-off, foot')
    check(b.count('href="mailto:stay@loxleyforest.com"') == a.count('href="mailto:stay@loxleyforest.com"') and b.count('href="tel:+17065024823"') == a.count('href="tel:+17065024823"'), 'the address and the number still open')
    check((b.count('BLANK UNTIL IT SHIPS'), b.count('[the day this page goes live]'), b.count('[date]')) == ((2, 1, 1) if S.SHIP_DATE is None else (0, 0, 0)), 'the two dates are ' + ('marked blanks in the preview' if S.SHIP_DATE is None else 'printed: ' + S.SHIP_DATE))
    sa, sb = read(os.path.join(old, S.SURVEY)), read(os.path.join(new, S.SURVEY))
    check('href="/privacy"' not in sa and sb.count('href="/privacy"') == 1 and sb.replace(S._LINK, '') == sa, 'the survey is the old page but for one line, the link')
    check(sb.index('<button type="submit">') < sb.index('href="/privacy"') < sb.index('</form>'), 'the link stands under the button')
    fields = lambda t: re.findall(r'<(?:form|input|textarea|select|button)\b[^>]*>', t)
    check(fields(sa) == fields(sb), 'the survey\'s form and every field are untouched')
    print('THE GO, REHEARSED')
    check(not got['blank'][1] and 'SHIP_DATE is not set' in got['blank'][2], 'approved with no date: the site refuses to build')
    check(got['go'][1], 'approved with a date: it builds' + ('' if got['go'][1] else ': ' + got['go'][2][-200:]))
    g = read(os.path.join(got['go'][0], S.PAGE))
    check(paras(g) == S.page_words('January 5, 2027') and g.count('January 5, 2027') == 2 and not any(x in g for x in S.BLANKS) and 'lf-wait' not in g, 'and it prints the one day in both places, with no blank and no mark')
    check(S.sha256() in run('python3', 'scripts/site/privacy_page.py', cwd=got['go'][0], env=CLEAN).stdout, 'and the hash is the same with the date set: one yes covers any day')
    r = run('python3', 'scripts/site/build_v2.py', cwd=got['go'][0], env=CLEAN)
    check(r.returncode == 0 and read(os.path.join(got['go'][0], S.PAGE)) == g and read(os.path.join(got['go'][0], S.SURVEY)).count('href="/privacy"') == 1, 'built twice, it is the same: one link, one set of words')

print('\ncheck_privacy_page: %d failed' % fails)
sys.exit(1 if fails else 0)

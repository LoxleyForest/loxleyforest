#!/usr/bin/env python3
"""The dark check for the quiet pages (scripts/site/quiet_pages.py, branch dark/privacy-pixel): /proposals and the page
its inquiry lands on carry no advertising or analytics tag.   python3 scripts/site/check_quiet.py
OFF, as committed: no hash set, no served file differs from main, a rebuild changes nothing; the deploy step and the
forms check read as on main.
ON, in a private preview copy: only proposals.html differs and success-proposal.html is new; each is the tagged page
with Tag Manager taken out and nothing else moved; the deploy step leaves them alone and would stop on a tag; every
other page still carries Tag Manager.
IN A BROWSER: with the switch on, the two pages ask for no advertising or analytics host at all, and the next page is
told nothing of where the visitor came from; the same test on today's /proposals DOES see Tag Manager, so it can see one."""
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import quiet_pages as Q

AD = re.compile(r'googletagmanager|google-analytics|doubleclick|googleadservices|googlesyndication|facebook|fbcdn|clarity\.ms|bing\.com|tiktok|linkedin|pinterest|hotjar', re.I)
ALLOWED = {'fonts.googleapis.com', 'fonts.gstatic.com', 'book.loxleyforest.com'}
fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def run(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def read(p):
    return open(p, encoding='utf-8').read()


def hosts(site, *pages):
    r = run('node', os.path.join(HERE, 'check_quiet_hosts.js'), site, *pages)
    return json.loads(r.stdout.strip().split('\n')[-1]) if r.returncode == 0 and r.stdout.strip() else None


if Q.approved():
    print('check_quiet: APPROVED on this tree at %s; the proof of an approved tree is check_go.py (and the browser rows below still run)' % Q.sha256())

print('OFF, as committed' if not Q.approved() else 'AS COMMITTED')
if not Q.approved():
    check(Q.APPROVED_SHA256 is None and not Q.on(), 'the switch is off and no hash is approved')
    # Only the pages this switch can touch are compared with main: a row that compares the WHOLE tree with main goes
    # falsely red the day this branch meets another that is ahead of main by its own pages (the lesson of Dec 26).
    changed = [f for f in [Q.PAGE, Q.FROM] if run('git', 'show', 'main:' + f, cwd=ROOT).stdout != read(os.path.join(ROOT, f))]
    check(changed == [], 'the pages this switch can touch are main\'s, byte for byte: ' + ', '.join([Q.PAGE, Q.FROM]) + ('; DIFFER: ' + ', '.join(changed) if changed else ''))
    b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
    dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip()]
    check(b.returncode == 0 and dirty == [], 'a rebuild leaves every file as committed' + (': ' + dirty[0] if dirty else ''))
    check(not os.path.exists(os.path.join(ROOT, Q.LANDING)), 'no %s is written while the switch is off' % Q.LANDING)
    check(read(Q.HASH_PAGE) == Q.hash_page() and Q.sha256() in read(Q.HASH_PAGE), 'the hash page is what the module writes, and names ' + Q.sha256())
    g = run('python3', os.path.join(ROOT, 'scripts', 'ensure_gtm.py'), '--check', cwd=ROOT)
    check(g.returncode == 0 and 'quiet' not in g.stdout, 'the deploy step reads as on main: Tag Manager on every page, no quiet page')
    f = run('python3', os.path.join(HERE, 'check_forms.py'), cwd=ROOT)
    check(f.returncode == 0 and 'quiet' not in f.stdout, 'the forms check reads as on main: ' + f.stdout.strip().split('\n')[-1][:100])

with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, 'site')
    p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, 'LF_PREVIEW_QUIET=1')
    print('ON, in a private preview copy')
    check(p.returncode == 0, 'the preview copy builds' + ('' if p.returncode == 0 else ': ' + p.stdout[-200:]))
    if p.returncode == 0:
        pages = sorted(f for f in os.listdir(ROOT) if f.endswith('.html') and f != Q.LANDING)
        prev = sorted(f for f in os.listdir(out) if f.endswith('.html'))
        differ = [f for f in pages if read(os.path.join(ROOT, f)) != read(os.path.join(out, f))]
        if not Q.approved():
            check(differ == [Q.PAGE] and [f for f in prev if f not in pages] == [Q.LANDING], 'exactly one page differs, %s, and one page is new, %s' % (Q.PAGE, Q.LANDING) + ('' if differ == [Q.PAGE] else ': ' + ', '.join(differ)))
        # The TAGGED /proposals this switch starts from. Before approval that is main's page. Once the quiet pages are
        # approved and pushed, main's page is the quiet one, so the tagged page is built in a private copy with the
        # hash taken out and no preview flag: what the builder writes with this switch off.
        if not Q.approved():
            a_src = run('git', 'show', 'main:' + Q.PAGE, cwd=ROOT).stdout
        else:
            off = os.path.join(tmp, 'off')
            clean = {k: v for k, v in os.environ.items() if not k.startswith('LF_PREVIEW_')}
            r0 = run('sh', os.path.join(HERE, 'preview_copy.sh'), off, env=clean)
            qp = os.path.join(off, 'scripts', 'site', 'quiet_pages.py')
            m = read(qp)
            line = [l for l in m.split('\n') if l.startswith('APPROVED_SHA256 = ')]
            assert r0.returncode == 0 and len(line) == 1 and Q.sha256() in line[0]
            open(qp, 'w', encoding='utf-8').write(m.replace(line[0], 'APPROVED_SHA256 = None'))
            assert run('python3', 'scripts/site/build_v2.py', cwd=off, env=clean).returncode == 0
            a_src = read(os.path.join(off, Q.PAGE))
        check('gtm.js?id=' in a_src and Q.OLD_ACTION in a_src and Q.REFERRER not in a_src, 'with this switch off the builder writes /proposals TAGGED, posting to /success, with no referrer rule: the switch alone makes the change')
        s_src = read(os.path.join(out, Q.FROM))
        c = read(os.path.join(out, Q.PAGE))
        check(Q.quiet(a_src.replace(Q.OLD_ACTION, Q.NEW_ACTION, 1)) == c, '%s is the tagged page with Tag Manager taken out, the no-referrer line added and the form\'s landing address changed; not a byte else' % Q.PAGE)
        canon = '<link rel="canonical" href="https://loxleyforest.com/success">'
        land = read(os.path.join(out, Q.LANDING))
        made = Q.quiet(s_src.replace(canon, canon.replace('/success', '/success-proposal'), 1))
        # The proposal page's own form (proposal_form.py), once it is on in this tree, changes ONE line of this page: the
        # line after sending. Then the page is /success with that one line changed and nothing else.
        try:
            import proposal_form as PF
            pf_on = PF.on()
        except Exception:
            pf_on = False
        if pf_on:
            made = PF.landing((Q.LANDING, made))[1]
        check(made == land, '%s is /success as built, word for word, with Tag Manager out, the no-referrer line and its own address' % Q.LANDING + ('; and, with the proposal form on, its one line after sending' if pf_on else '') + '; not a byte else')
        fa, fc = a_src[a_src.index('<form'):a_src.index('</form>')], c[c.index('<form'):c.index('</form>')]
        check(fa.replace(Q.OLD_ACTION, Q.NEW_ACTION, 1) == fc and 'name="booking-inquiry"' in fc, 'the form is main\'s but for where the browser goes afterwards: the same Netlify form name and every field')
        for f in Q.PAGES:
            t = read(os.path.join(out, f))
            left = [m for m in Q.TAG_MARKS if m in t]
            check(left == [] and Q.REFERRER in t and 'content="noindex' in t, f + ': no Tag Manager and no tag of any kind in its source; sends no referrer; noindex' + (': ' + ', '.join(left) if left else ''))
        others = [f for f in prev if f not in Q.PAGES]
        loud = [f for f in others if 'gtm.js?id=' not in read(os.path.join(out, f))]
        check(loud == [], 'every other page (%d) still carries Tag Manager: the switch quiets these two and nothing else' % len(others) + (': missing on ' + ', '.join(loud) if loud else ''))
        env = dict(os.environ, LF_PREVIEW_QUIET='1')
        g = run('python3', 'scripts/ensure_gtm.py', '--check', cwd=out, env=env)
        check(g.returncode == 0 and '2 quiet pages carry none' in g.stdout, 'the deploy step, switch on: ' + g.stdout.strip().split('\n')[-1][:130])
        g2 = run('python3', 'scripts/ensure_gtm.py', cwd=out, env=env)
        check(g2.returncode == 0 and all('GTM-' not in read(os.path.join(out, f)) for f in Q.PAGES), 'the deploy step run in full (as Netlify runs it) does NOT put Tag Manager back on the two quiet pages')
        open(os.path.join(out, Q.PAGE), 'a', encoding='utf-8').write('<!-- https://www.googletagmanager.com/gtm.js?id=GTM-TEST -->')
        g3 = run('python3', 'scripts/ensure_gtm.py', cwd=out, env=env)
        check(g3.returncode != 0 and 'QUIET PAGE CARRIES TAG MANAGER' in g3.stderr, 'a quiet page that carries the container STOPS the deploy')
        open(os.path.join(out, Q.PAGE), 'w', encoding='utf-8').write(c)
        f = run('python3', 'scripts/site/check_forms.py', cwd=out, env=env)
        check(f.returncode == 0 and 'quiet page, uncounted on purpose' in f.stdout, 'the forms check, switch on: ' + f.stdout.strip().split('\n')[-1][:170])

        print('IN A BROWSER, phone size (every request recorded; nothing leaves this machine)')
        # The control: a page that IS tagged. Before approval that is this tree's own /proposals; once the quiet pages are
        # approved this tree's /proposals is quiet, so the control is the home page, which carries Tag Manager like every other page.
        ctl = '/' if Q.approved() else '/proposals'      # the home page stays tagged whatever this switch does
        today = hosts(ROOT, ctl)
        check(today is not None and any(AD.search(h) for h in today[ctl]['hosts']), 'the test can see a tag: a tagged page (' + ctl + ') asks for ' + ', '.join(h for h in (today or {ctl: {'hosts': []}})[ctl]['hosts'] if AD.search(h)))
        q = hosts(out, '/proposals', '/success-proposal')
        check(q is not None, 'the two quiet pages load')
        if q:
            for pg in ('/proposals', '/success-proposal'):
                hs = q[pg]['hosts']
                check(not any(AD.search(h) for h in hs) and set(hs) <= ALLOWED, pg + ' asks for no advertising or analytics host; the only outside hosts are ' + (', '.join(hs) or 'none'))
                check(q[pg]['referrer_policy'] == 'no-referrer' and q[pg]['next_page_sees_referrer'] == '', pg + ': the next page a visitor opens is told nothing of where they came from')
        if today:
            check(today[ctl]['next_page_sees_referrer'] != '', '(from a tagged page the next page IS told: "' + today[ctl]['next_page_sees_referrer'][-22:] + '")')

print('\ncheck_quiet: %d failed' % fails)
sys.exit(1 if fails else 0)

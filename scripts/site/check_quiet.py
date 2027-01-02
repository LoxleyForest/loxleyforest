#!/usr/bin/env python3
"""The dark check for the quiet pages (scripts/site/quiet_pages.py, branch dark/privacy-pixel): /proposals and the page
its inquiry lands on carry no advertising or analytics tag.   python3 scripts/site/check_quiet.py
OFF, as committed: no hash set, no served file differs from main, a rebuild changes nothing; the deploy step and the
forms check read as on main.
ON, in a private preview copy: only proposals.html differs and success-proposal.html is new; each is the tagged page
with Tag Manager taken out and nothing else moved; the deploy step leaves them alone and would stop on a tag; every
other page still carries Tag Manager.
IN A BROWSER: with the switch on, the two pages ask for no advertising or analytics host at all, and the next page is
never told which page the visitor came from; the same test on today's /proposals DOES see Tag Manager, so it can see one."""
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
            d_src = run('git', 'show', 'main:' + Q.GUIDE, cwd=ROOT).stdout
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
            d_src = read(os.path.join(off, Q.GUIDE))
        check('gtm.js?id=' in a_src and Q.OLD_ACTION in a_src and '<meta name="referrer"' not in a_src, 'with this switch off the builder writes /proposals TAGGED, posting to /success, with no referrer rule: the switch alone makes the change')
        s_src = read(os.path.join(out, Q.FROM))
        c = read(os.path.join(out, Q.PAGE))
        check(Q.quiet(a_src.replace(Q.OLD_ACTION, Q.NEW_ACTION, 1), Q.FORM_REFERRER) == c, '%s is the tagged page with Tag Manager taken out, the referrer line added and the form\'s landing address changed; not a byte else' % Q.PAGE)
        # The proposal guide (2027-01-01): the same change to its own page.
        d = read(os.path.join(out, Q.GUIDE))
        check('gtm.js?id=' in d_src and Q.GUIDE_ACTION in d_src and '<meta name="referrer"' not in d_src, 'with this switch off the builder writes the proposal guide TAGGED, as it was')
        check(Q.quiet(d_src.replace(Q.GUIDE_ACTION, Q.NEW_ACTION, 1), Q.FORM_REFERRER) == d, '%s is the tagged page with Tag Manager taken out, the referrer line added and every inquiry landing on the quiet page; not a byte else' % Q.GUIDE)
        fields = re.findall(r'<input type="hidden" name="([^"]+)"', d[d.index('<form'):d.index('</form>')])
        check(fields == ['form-name', 'page', 'gclid', 'fbclid', 'utm_source', 'utm_medium', 'utm_content', 'utm_campaign', 'landing_page', 'referrer', 'src'] and 'noindex' not in d, 'the guide\'s form still carries the ad click and source fields (' + ', '.join(fields[2:]) + '), and the page can still be found')
        canon = '<link rel="canonical" href="https://loxleyforest.com/success">'
        land = read(os.path.join(out, Q.LANDING))
        check(Q.quiet(s_src.replace(canon, canon.replace('/success', '/success-proposal'), 1)) == land, '%s is /success as built, word for word, with Tag Manager out, the no-referrer line and its own address; not a byte else' % Q.LANDING)
        fa, fc = a_src[a_src.index('<form'):a_src.index('</form>')], c[c.index('<form'):c.index('</form>')]
        check(fa.replace(Q.OLD_ACTION, Q.NEW_ACTION, 1) == fc and 'name="booking-inquiry"' in fc, 'the form is main\'s but for where the browser goes afterwards: the same Netlify form name and every field')
        for f in Q.PAGES:
            t = read(os.path.join(out, f))
            left = [m for m in Q.TAG_MARKS if m in t]
            form = f in Q.FORM_PAGES
            rule = Q.FORM_REFERRER if form else Q.REFERRER
            check(left == [] and re.findall(r'<meta name="referrer"[^>]*>', t) == [rule] and (f == Q.GUIDE or 'content="noindex' in t), f + ': no Tag Manager and no tag of any kind in its source; ' + ('names only the site to the next page' if form else 'sends no referrer') + ('' if f == Q.GUIDE else '; noindex') + (': ' + ', '.join(left) if left else ''))
        others = [f for f in prev if f not in Q.PAGES]
        loud = [f for f in others if 'gtm.js?id=' not in read(os.path.join(out, f))]
        check(loud == [], 'every other page (%d) still carries Tag Manager: the switch quiets these %d and nothing else' % (len(others), len(Q.PAGES)) + (': missing on ' + ', '.join(loud) if loud else ''))
        env = dict(os.environ, LF_PREVIEW_QUIET='1')
        g = run('python3', 'scripts/ensure_gtm.py', '--check', cwd=out, env=env)
        check(g.returncode == 0 and '%d quiet pages carry none' % len(Q.PAGES) in g.stdout, 'the deploy step, switch on: ' + g.stdout.strip().split('\n')[-1][:130])
        g2 = run('python3', 'scripts/ensure_gtm.py', cwd=out, env=env)
        check(g2.returncode == 0 and all('GTM-' not in read(os.path.join(out, f)) for f in Q.PAGES), 'the deploy step run in full (as Netlify runs it) does NOT put Tag Manager back on the quiet pages')
        open(os.path.join(out, Q.PAGE), 'a', encoding='utf-8').write('<!-- https://www.googletagmanager.com/gtm.js?id=GTM-TEST -->')
        g3 = run('python3', 'scripts/ensure_gtm.py', cwd=out, env=env)
        check(g3.returncode != 0 and 'QUIET PAGE CARRIES TAG MANAGER' in g3.stderr, 'a quiet page that carries the container STOPS the deploy')
        open(os.path.join(out, Q.PAGE), 'w', encoding='utf-8').write(c)
        f = run('python3', 'scripts/site/check_forms.py', cwd=out, env=env)
        check(f.returncode == 0 and 'on a quiet page, uncounted on purpose' in f.stdout, 'the forms check, switch on: ' + f.stdout.strip().split('\n')[-1][:170])

        print('IN A BROWSER, phone size (every request recorded; nothing leaves this machine)')
        # The control: a page that IS tagged. Before approval that is this tree's own /proposals; once the quiet pages are
        # approved this tree's /proposals is quiet, so the control is the home page, which carries Tag Manager like every other page.
        ctl = '/' if Q.approved() else '/proposals'      # the home page stays tagged whatever this switch does
        today = hosts(ROOT, ctl)
        check(today is not None and any(AD.search(h) for h in today[ctl]['hosts']), 'the test can see a tag: a tagged page (' + ctl + ') asks for ' + ', '.join(h for h in (today or {ctl: {'hosts': []}})[ctl]['hosts'] if AD.search(h)))
        GUIDE = '/' + Q.GUIDE[:-5]
        q = hosts(out, '/proposals', '/success-proposal', GUIDE)
        check(q is not None, 'the three quiet pages load')
        if q:
            for pg in ('/proposals', '/success-proposal', GUIDE):
                hs = q[pg]['hosts']
                check(not any(AD.search(h) for h in hs) and set(hs) <= ALLOWED, pg + ' asks for no advertising or analytics host; the only outside hosts are ' + (', '.join(hs) or 'none'))
                if pg != '/success-proposal':      # the two with a form: its origin must stay whole
                    saw = q[pg]['next_page_sees_referrer']
                    check(q[pg]['referrer_policy'] == 'strict-origin' and re.fullmatch(r'https?://[^/]+/', saw) and 'propos' not in saw, pg + ': the next page is told the site\'s name and never this page (' + saw + ')')
                    continue
                check(q[pg]['referrer_policy'] == 'no-referrer' and q[pg]['next_page_sees_referrer'] == '', pg + ': the next page a visitor opens is told nothing of where they came from')
        if today:
            check(today[ctl]['next_page_sees_referrer'] != '', '(from a tagged page the next page IS told: "' + today[ctl]['next_page_sees_referrer'][-22:] + '")')

print('\ncheck_quiet: %d failed' % fails)
sys.exit(1 if fails else 0)

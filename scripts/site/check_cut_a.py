#!/usr/bin/env python3
"""The dark check for branch dark/cut-a (scripts/site/cut_a.py).  python3 scripts/site/check_cut_a.py
OFF, as committed: no hash set, no served file differs from main, a rebuild changes nothing, the hash page is the module's.
ON, in a private preview copy: only elopements.html differs; it is main's page with exactly the one section out, and
put back it is main's byte for byte; the paragraph is on no page; nothing was written in its place."""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import cut_a as CA

fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def run(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def read(p):
    return open(p, encoding='utf-8').read()


if CA.approved():
    print('check_cut_a: APPROVED on this tree at %s; the proof of an approved tree is check_go.py' % CA.sha256())
    sys.exit(0)

print('OFF, as committed')
check(CA.APPROVED_SHA256 is None and not CA.on(), 'the switch is off and no hash is approved')
changed = [l for l in run('git', 'diff', '--name-only', 'main', '--', '*.html', 'css', 'js', 'images', 'llms.txt', 'sitemap.xml', 'robots.txt', 'netlify.toml', cwd=ROOT).stdout.split('\n') if l]
check(changed == [], 'no page, stylesheet, script or picture differs from main' + (': ' + ', '.join(changed) if changed else ''))
b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip()]
check(b.returncode == 0 and dirty == [], 'a rebuild leaves every file as committed' + (': ' + dirty[0] if dirty else ''))
check(read(CA.HASH_PAGE) == CA.hash_page() and CA.sha256() in read(CA.HASH_PAGE), 'the hash page is what the module writes, and names ' + CA.sha256())
pages = sorted(f for f in os.listdir(ROOT) if f.endswith('.html'))
carry = [f for f in pages if CA.PARAGRAPH in read(os.path.join(ROOT, f))]
check(carry == ['elopements.html'], 'today the paragraph stands on one page only, elopements.html' + ('' if carry == ['elopements.html'] else ': ' + ', '.join(carry)))

print('ON, in a private preview copy')
with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, 'site')
    p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, 'LF_PREVIEW_CUT_A=1')
    check(p.returncode == 0, 'the preview copy builds')
    if p.returncode == 0:
        files = pages + ['llms.txt', 'sitemap.xml'] + [d + '/' + f for d in ('css', 'js') for f in sorted(os.listdir(os.path.join(ROOT, d))) if os.path.isfile(os.path.join(ROOT, d, f))]
        differ = [f for f in files if read(os.path.join(ROOT, f)) != read(os.path.join(out, f))]
        check(differ == ['elopements.html'], 'of %d served files, exactly one differs: elopements.html' % len(files) + ('' if differ == ['elopements.html'] else ': ' + ', '.join(differ)))
        a, c = read(os.path.join(ROOT, 'elopements.html')), read(os.path.join(out, 'elopements.html'))
        check(a.count(CA.BLOCK) == 1 and a.replace(CA.BLOCK, '', 1) == c, 'the page is main\'s with the one section out and nothing else moved: put it back and it is main\'s byte for byte')
        check(len(a) - len(c) == len(CA.BLOCK), 'nothing was written in its place (the page is shorter by exactly the section)')
        still = [f for f in pages if CA.PARAGRAPH in read(os.path.join(out, f))]
        check(still == [] and 'lf-el-legal"' not in c, 'the paragraph is on no page, and no empty section or rule line is left behind' + (': ' + ', '.join(still) if still else ''))
        check('name="elopement-inquiry"' in c and c.index('name="elopement-inquiry"') < c.index('<footer'), 'the inquiry form is still there, above the footer')
        r = run('python3', 'scripts/site/check_forms.py', cwd=out, env=dict(os.environ, LF_PREVIEW_CUT_A='1'))
        check(r.returncode == 0, 'in the preview copy, check_forms: ' + (r.stdout.strip().split('\n') or [''])[-1][:90])
        r = run('python3', 'scripts/site/check_elopements_schema.py', cwd=out, env=dict(os.environ, LF_PREVIEW_CUT_A='1'))
        check(r.returncode == 0, 'in the preview copy, the data check: ' + (r.stdout.strip().split('\n') or [''])[-1][:60])

print('\ncheck_cut_a: %d failed' % fails)
sys.exit(1 if fails else 0)

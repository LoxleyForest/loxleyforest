#!/usr/bin/env python3
"""The check for the footer's year (scripts/site/footer_year.py).   python3 scripts/site/check_footer_year.py
Builds the other side in a private copy and proves the year in the footer is the only thing that moves, on every page with one."""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import footer_year as F

fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def served(d):
    out = {}
    for b, ds, fs in os.walk(d):
        ds[:] = [x for x in ds if x not in ('.git', 'images', 'node_modules', 'tmp', '_site', '__pycache__', 'docs', 'scripts')]
        out.update({os.path.relpath(os.path.join(b, f), d): open(os.path.join(b, f), 'rb').read() for f in fs if f not in ('.git', 'build.log')})
    return out


here = served(ROOT)
want = (F.NEW if F.on() else F.OLD).encode()
with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, 'site')
    env = {k: v for k, v in os.environ.items() if not k.startswith('LF_PREVIEW_')}
    flag = 'LF_NO_FLAG=1' if F.approved() else 'LF_PREVIEW_FOOTER_YEAR=1'
    r = subprocess.run(['sh', os.path.join(HERE, 'preview_copy.sh'), out, flag], env=env, capture_output=True, text=True)
    if F.approved():      # the other side is the site with this switch off
        p = os.path.join(out, 'scripts', 'site', 'footer_year.py')
        m = open(p, encoding='utf-8').read()
        line = "APPROVED_SHA256 = '%s'" % F.sha256()
        assert m.count(line) == 1
        open(p, 'w', encoding='utf-8').write(m.replace(line, 'APPROVED_SHA256 = None'))
        r = subprocess.run([sys.executable, 'scripts/site/build_v2.py'], cwd=out, env=env, capture_output=True, text=True)
    check(r.returncode == 0, 'the other side builds')
    other = served(out)
old, new = (other, here) if F.approved() else (here, other)
foot = [f for f in sorted(old) if b'lf-foot__small' in old[f] and f.endswith('.html')]
differ = [f for f in sorted(set(old) | set(new)) if old.get(f) != new.get(f)]
check(set(old) == set(new) and differ == foot and len(foot) > 30, '%d served files: the %d pages with a footer change, and nothing else' % (len(old), len(foot)))
check(all(old[f].count(F.OLD.encode()) == 1 and old[f].replace(F.OLD.encode(), F.NEW.encode()) == new[f] for f in foot), 'on each, the year is the only thing that moves')
check(all(want in here[f] for f in foot), 'this tree reads ' + want.decode())
print('\ncheck_footer_year: %d failed' % fails)
sys.exit(1 if fails else 0)

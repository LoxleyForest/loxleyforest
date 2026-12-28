#!/usr/bin/env python3
"""The dark check for quiet_trails.py (branch dark/quiet-trails): no trails of ours on the pages people read.
  python3 scripts/site/check_quiet_trails.py
OFF, as committed: no hash set; the pages it can touch and llms.txt are main's; a rebuild changes nothing.
ON, in a private preview copy: exactly four served files differ; each is main's but for the lines named; the trails
question is gone from /faq and from its search-engine data, which still reads as valid data; llms.txt gains one line,
Mick's four sentences word for word; a second build adds nothing more."""
import html
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import quiet_trails as Q

HIS = "you have 42 acres to explore. Any trails that look manicured are service trails. You're on the wrong one. Find the path untraveled for the best experience in the forest."
TOUCHED = sorted(Q.PAGES) + ['llms.txt']
fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def run(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def read(p):
    return open(p, encoding='utf-8').read()


def vis(t):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S))))


def old_site(tmp):
    """The site as the builder writes it with THIS switch off, in a private copy: the hash taken out, no preview flag."""
    off = os.path.join(tmp, 'off')
    clean = {k: v for k, v in os.environ.items() if not k.startswith('LF_PREVIEW_')}
    r = run('sh', os.path.join(HERE, 'preview_copy.sh'), off, env=clean)
    mp = os.path.join(off, 'scripts', 'site', 'quiet_trails.py')
    m = read(mp)
    line = [l for l in m.split('\n') if l.startswith('APPROVED_SHA256 = ')]
    assert r.returncode == 0 and len(line) == 1 and Q.sha256() in line[0]
    open(mp, 'w', encoding='utf-8').write(m.replace(line[0], 'APPROVED_SHA256 = None'))
    # llms.txt is edited in place by the builder, so the old file is the one without his line.
    lp = os.path.join(off, 'llms.txt')
    was = read(lp)                      # read BEFORE the file is opened for writing, or it is read empty
    open(lp, 'w', encoding='utf-8').write(was.replace(Q.LLMS_LINE, ''))
    assert run('python3', 'scripts/site/build_v2.py', cwd=off, env=clean).returncode == 0
    return off


APPROVED = Q.approved()
b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip()]
if APPROVED:
    print('APPROVED, as committed (at %s)' % Q.sha256())
    check(Q.APPROVED_SHA256 == Q.sha256() and Q.on(), 'the switch is on at the approved hash')
else:
    print('OFF, as committed')
    check(Q.APPROVED_SHA256 is None and not Q.on(), 'the switch is off and no hash is approved')
    changed = [f for f in TOUCHED if run('git', 'show', 'main:' + f, cwd=ROOT).stdout != read(os.path.join(ROOT, f))]
    check(changed == [], 'the files this switch can touch are main\'s, byte for byte: ' + ', '.join(TOUCHED) + ('; DIFFER: ' + ', '.join(changed) if changed else ''))
check(b.returncode == 0 and dirty == [], 'a rebuild leaves every file as committed' + (': ' + dirty[0] if dirty else ''))
check(read(Q.HASH_PAGE) == Q.hash_page() and Q.sha256() in read(Q.HASH_PAGE), 'the hash page is what the module writes, and names ' + Q.sha256())
check(Q.LLMS_LINE.strip() == '- ' + HIS[0].upper() + HIS[1:], 'the line for llms.txt is his four sentences, word for word')

with tempfile.TemporaryDirectory() as tmp:
    # BOTH SIDES ARE BUILT ON EVERY TREE. Before approval: the old site is this tree, the new one a preview copy.
    # Once approved: the new site is this tree as committed, and the old one is built with the hash taken out.
    if APPROVED:
        old, new, label = old_site(tmp), ROOT, 'ON, as committed, against the old site built in a private copy with the hash taken out'
        p_ok = True
    else:
        new = os.path.join(tmp, 'site')
        p = run('sh', os.path.join(HERE, 'preview_copy.sh'), new, 'LF_PREVIEW_QUIET_TRAILS=1')
        old, label, p_ok = ROOT, 'ON, in a private preview copy', p.returncode == 0
    print(label)
    check(p_ok, 'both sites build')
    if p_ok:
        served = sorted(f for f in os.listdir(ROOT) if f.endswith('.html')) + ['llms.txt', 'sitemap.xml']
        differ = sorted(f for f in served if read(os.path.join(old, f)) != read(os.path.join(new, f)))
        check(differ == sorted(TOUCHED), 'exactly four served files differ between the old site and the new: ' + ', '.join(differ))
        check(Q.KITCHEN_OLD in read(os.path.join(old, 'faq.html')) and Q.FAQ_QUESTION in read(os.path.join(old, 'faq.html')) and Q.LLMS_LINE not in read(os.path.join(old, 'llms.txt')), 'the old site still says "A fully equipped kitchen." and asks "What are the trails like?", and its llms.txt has no such line: the switch alone makes the change')
        for f in Q.PAGES:
            want = read(os.path.join(old, f))
            if f == 'faq.html':
                want = Q._FAQ_ITEM.sub('', Q._FAQ_DATA.sub('', want, count=1), count=1)
            for page, o, n_, n in Q.CUTS:
                if page == f:
                    want = want.replace(o, n_)
            check(want == read(os.path.join(new, f)), f + ' is the old page byte for byte but for the lines named')
        t = read(os.path.join(new, 'faq.html'))
        v = vis(t)
        check(Q.FAQ_QUESTION not in t and 'hidden waterfall' not in t and 'service trails' not in t, '/faq: the trails question is gone, from the page and from its data; no "hidden waterfall", no "service trails"')
        ok, names = True, []
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', t, flags=re.S):
            try:
                d = json.loads(m.group(1))
                names += [q.get('name') for q in d.get('mainEntity', [])] if isinstance(d, dict) else []
            except Exception:
                ok = False
        shown = [html.unescape(x).strip() for x in re.findall(r'<h2 class="lf-faq__q"><button[^>]*>(.*?)<span', t, flags=re.S)]
        check(ok and names == shown and len(shown) > 5, '/faq\'s data for search engines is valid and lists the same %d questions the page shows, in order' % len(shown))
        check(v.count(Q.KITCHEN_NEW) == 1 and v.count(Q.ICE_NEW + ' A willingness to do absolutely nothing.') == 1 and Q.KITCHEN_OLD not in t, '/faq reads the forest kitchen sentence once and "Ice for the cooler." in its place; "A fully equipped kitchen." nowhere')
        check(not re.search(r'\bsinks?\b|stainless steel grill|grill over', Q.KITCHEN_NEW + Q.ICE_NEW, flags=re.I) and '—' not in Q.KITCHEN_NEW, 'the kitchen words: no sink, no grill written as there, no long dash')
        check(all(h in read(Q.HASH_PAGE) for h in Q.RETIRED) and Q.sha256() not in Q.RETIRED, 'the hash page names both retired hashes, and the hash is neither')
        check(v.count(Q.FOOTPATHS_NEW) == 1 and v.count(Q.SHOES_NEW + ' Layers') == 1, '/faq reads "%s" and "%s" once each to a visitor' % (Q.FOOTPATHS_NEW, Q.SHOES_NEW))
        a_, c_ = read(os.path.join(old, 'llms.txt')), read(os.path.join(new, 'llms.txt'))
        check(c_ == a_.replace(Q.LLMS_AFTER, Q.LLMS_AFTER + Q.LLMS_LINE, 1) and c_.count(Q.LLMS_LINE) == 1, 'llms.txt is the old file with one line added under the 42 acres line')
        if not APPROVED:
            env = dict(os.environ, LF_PREVIEW_QUIET_TRAILS='1')
            b2 = run('python3', 'scripts/site/build_v2.py', cwd=new, env=env)
            check(b2.returncode == 0 and read(os.path.join(new, 'llms.txt')) == c_ and read(os.path.join(new, 'faq.html')) == t, 'a second build adds nothing more')

print('\ncheck_quiet_trails: %d failed' % fails)
sys.exit(1 if fails else 0)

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


if Q.approved():
    print('check_quiet_trails: APPROVED on this tree; the proof of an approved tree is check_go.py')
    sys.exit(0)
print('OFF, as committed')
check(Q.APPROVED_SHA256 is None and not Q.on(), 'the switch is off and no hash is approved')
changed = [f for f in TOUCHED if run('git', 'show', 'main:' + f, cwd=ROOT).stdout != read(os.path.join(ROOT, f))]
check(changed == [], 'the files this switch can touch are main\'s, byte for byte: ' + ', '.join(TOUCHED) + ('; DIFFER: ' + ', '.join(changed) if changed else ''))
b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip()]
check(b.returncode == 0 and dirty == [], 'a rebuild leaves every file as committed' + (': ' + dirty[0] if dirty else ''))
check(read(Q.HASH_PAGE) == Q.hash_page() and Q.sha256() in read(Q.HASH_PAGE), 'the hash page is what the module writes, and names ' + Q.sha256())
check(Q.LLMS_LINE.strip() == '- ' + HIS[0].upper() + HIS[1:], 'the line for llms.txt is his four sentences, word for word')

with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, 'site')
    p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, 'LF_PREVIEW_QUIET_TRAILS=1')
    print('ON, in a private preview copy')
    check(p.returncode == 0, 'the preview copy builds' + ('' if p.returncode == 0 else ': ' + p.stdout[-300:]))
    if p.returncode == 0:
        served = sorted(f for f in os.listdir(ROOT) if f.endswith('.html')) + ['llms.txt', 'sitemap.xml']
        differ = sorted(f for f in served if read(os.path.join(ROOT, f)) != read(os.path.join(out, f)))
        check(differ == sorted(TOUCHED), 'exactly four served files differ: ' + ', '.join(differ))
        for f in Q.PAGES:
            want = read(os.path.join(ROOT, f))
            if f == 'faq.html':
                want = Q._FAQ_ITEM.sub('', Q._FAQ_DATA.sub('', want, count=1), count=1)
            for page, old, new, n in Q.CUTS:
                if page == f:
                    want = want.replace(old, new)
            check(want == read(os.path.join(out, f)), f + ' is main\'s byte for byte but for the lines named')
        t = read(os.path.join(out, 'faq.html'))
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
        left = sorted(set(m.group(0) for f in Q.PAGES for m in re.finditer(r'[^.]{0,60}\b(?:trails?|footpaths?)\b[^.]{0,40}', vis(read(os.path.join(out, f))), flags=re.I)))
        print('  --   what those three pages still say of a trail (each known, none of ours to explore):')
        for l in left:
            print('         ' + l.strip()[:150])
        check(v.count(Q.KITCHEN_NEW) == 1 and v.count(Q.ICE_NEW + ' A willingness to do absolutely nothing.') == 1 and Q.KITCHEN_OLD not in t, '/faq reads the forest kitchen sentence once and "Ice for the cooler." in its place; "A fully equipped kitchen." nowhere')
        check(not re.search(r'\\bsinks?\\b|stainless steel grill|grill over', Q.KITCHEN_NEW + Q.ICE_NEW, flags=re.I) and '\u2014' not in Q.KITCHEN_NEW, 'the kitchen words: no sink, no grill written as there, no long dash')
        check(all(h in read(Q.HASH_PAGE) for h in Q.RETIRED) and Q.sha256() not in Q.RETIRED, 'the hash page names both retired hashes, and the hash is neither')
        check(v.count(Q.FOOTPATHS_NEW) == 1 and v.count(Q.SHOES_NEW + ' Layers') == 1, '/faq reads "%s" and "%s" once each to a visitor' % (Q.FOOTPATHS_NEW, Q.SHOES_NEW))
        a, c = read(os.path.join(ROOT, 'llms.txt')), read(os.path.join(out, 'llms.txt'))
        check(c == a.replace(Q.LLMS_AFTER, Q.LLMS_AFTER + Q.LLMS_LINE, 1) and c.count(Q.LLMS_LINE) == 1, 'llms.txt is main\'s with one line added under the 42 acres line')
        env = dict(os.environ, LF_PREVIEW_QUIET_TRAILS='1')
        b2 = run('python3', 'scripts/site/build_v2.py', cwd=out, env=env)
        check(b2.returncode == 0 and read(os.path.join(out, 'llms.txt')) == c and read(os.path.join(out, 'faq.html')) == t, 'a second build adds nothing more')

print('\ncheck_quiet_trails: %d failed' % fails)
sys.exit(1 if fails else 0)

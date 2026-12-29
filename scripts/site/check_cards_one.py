#!/usr/bin/env python3
"""The dark check for ONE TEXT (ladder2027.py's staged second step, branch dark/cards-one): each package card is the
booking server's Included list for that package, line for line.   python3 scripts/site/check_cards_one.py
LIVE, as committed: the ladder is approved at today's live hash and builds today's cards; the pages it can touch are main's.
THE ENGINE'S WORDS: each of the Forge's four lines blocks on its origin main hashes to the hash Mick approved on
Dec 26, and each staged card IS that block: every line, in order, letter for letter (read by git show; nothing fetched).
PREVIEW (LF_PREVIEW_CARDS_ONE=1): only /elopements and llms.txt differ; the four cards carry exactly the staged lines;
prices, picture labels, foot lines, buttons and the line under the cards are today's.
THE DAY, REHEARSED: the live hash replaced by the staged one in a private copy, no flag: the same pages, byte for byte."""
import hashlib
import html
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import ladder2027 as L

FORGE_REPO = os.path.join(os.path.dirname(ROOT), 'loxley-rescue')
FORGE_REF = 'refs/remotes/origin/main'
FORGE_BLOCKS = {'firelight': 'c8d0410fa801c47577bf64fa9a90aac8b5530386f54e40bd94670e785c92a20b',
                'the-vow': 'be845eaeedb29637863630415768954abae17561b0075e3db37449268ddb99d7',
                'the-crossing': '6bdf6c58a84d952c8efcea9178bfb9a0b043d44155c1b8c8bbf2b728becfdf62',
                'the-falls': '8a6e770d81f8e3102ffdd3b3102e0552ae353e289d3554d81c8144fe028a913f'}
TOUCHED = ['elopements.html', 'llms.txt']
fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def run(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def read(p):
    return open(p, encoding='utf-8').read()


def cards(t):
    out = {}
    for m in re.finditer(r'<article class="lf-pkg[^"]*"[^>]*>(.*?)</article>', t, flags=re.S):
        a = m.group(1)
        name = re.sub(r'<[^>]+>', '', re.search(r'<h3[^>]*>(.*?)</h3>', a, flags=re.S).group(1)).strip()
        out[name] = {'items': [html.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<li[^>]*>(.*?)</li>', a, flags=re.S)],
                     'rest': re.sub(r'<ul[^>]*>.*?</ul>', '<ul/>', a, flags=re.S)}
    return out


if L.APPROVED_SHA256 == L.ONE_SHA256:
    print('check_cards_one: the staged hash is APPROVED on this tree; the proof of an approved tree is check_go.py')
    sys.exit(0)

print('LIVE, as committed')
check(L.APPROVED_SHA256 == L.ONE_FROM_SHA256 == L.sha256() and L.approved() and not L.ONE_ON, 'the ladder is approved at its live hash %s..., building today\'s cards; the staged hash is %s' % (L.ONE_FROM_SHA256[:8], L.ONE_SHA256))
changed = [f for f in TOUCHED + ['proposals.html', 'your-day.html'] if run('git', 'show', 'main:' + f, cwd=ROOT).stdout != read(os.path.join(ROOT, f))]
check(changed == [], 'the pages this step can touch are main\'s, byte for byte' + ('; DIFFER: ' + ', '.join(changed) if changed else ''))
b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip()]
check(b.returncode == 0 and dirty == [], 'a rebuild leaves every file as committed' + (': ' + dirty[0] if dirty else ''))
check(read(L.ONE_HASH_PAGE) == L.one_hash_page() and L.ONE_SHA256 in read(L.ONE_HASH_PAGE), 'the hash page is what the module writes')
check(L.broken_rules() == [] and not any('—' in t or '–' in t for v in L.ONE_ITEMS.values() for t in v), 'no locked word and no long dash in any staged line')

print('THE BOOKING SERVER\'S LINES (the Forge\'s origin main, read by git show)')
tip = run('git', '-C', FORGE_REPO, 'rev-parse', '--short', FORGE_REF)
if tip.returncode != 0:
    check(False, 'the Forge\'s main is not on this machine: the cards cannot be held to its blocks')
else:
    for slug, want in FORGE_BLOCKS.items():
        src = run('git', '-C', FORGE_REPO, 'show', '%s:canon/packages-2027/%s.md' % (FORGE_REF, slug)).stdout
        m = re.search(r'<!-- lines:begin -->\n([\s\S]*?)\n<!-- lines:end -->', src)
        got = hashlib.sha256(m.group(1).encode('utf-8')).hexdigest() if m else None
        check(got == want, '%s: the engine\'s lines block at %s is the one he approved on Dec 26 (%s...)' % (slug, tip.stdout.strip(), want[:8]) + ('' if got == want else ' BUT IT HASHES ' + str(got)))
        engine = re.findall(r'"((?:[^"\\]|\\.)*)"', re.sub(r'"(includes|gifts)":', '', m.group(1))) if m else []
        mine = [re.sub(r'^\{N\} nights?', '{Nights}', t).replace('{stay_days}', L.fill('{stay_days}', slug) if '{stay_days}' in t else '') for t in L.ONE_ITEMS[slug]]
        check(mine == engine, '%s: the staged card IS that block: %d lines, the same order, letter for letter' % (slug, len(engine)) + ('' if mine == engine else ': ' + ' | '.join(a + ' <> ' + b for a, b in zip(mine, engine) if a != b)[:300]))

with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, 'pv')
    p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, 'LF_PREVIEW_CARDS_ONE=1')
    print('PREVIEW (LF_PREVIEW_CARDS_ONE=1), in a private copy')
    check(p.returncode == 0, 'the preview copy builds' + ('' if p.returncode == 0 else ': ' + p.stdout[-300:]))
    if p.returncode == 0:
        served = sorted(f for f in os.listdir(ROOT) if f.endswith('.html')) + ['llms.txt', 'sitemap.xml'] + [d + '/' + f for d in ('css', 'js') for f in sorted(os.listdir(os.path.join(ROOT, d))) if os.path.isfile(os.path.join(ROOT, d, f))]
        differ = [f for f in served if read(os.path.join(ROOT, f)) != read(os.path.join(out, f))]
        check(differ == TOUCHED, 'exactly two served files differ: ' + ', '.join(differ))
        a, c = cards(read(os.path.join(ROOT, 'elopements.html'))), cards(read(os.path.join(out, 'elopements.html')))
        check(list(a) == list(c) and len(c) == 4, 'the same four cards in the same order: ' + ', '.join(c))
        for name, old, new in L.one_changes():
            check(a[name]['items'] == old and c[name]['items'] == new, '%s: today\'s %d lines become the %d staged lines, exactly' % (name, len(old), len(new)))
            check(a[name]['rest'] == c[name]['rest'], '%s: everything on the card but its list is today\'s, byte for byte (price, picture, label, foot line, button)' % name)
        # The page's data for search engines (not seen by a visitor) describes each package by its card's own lines, joined.
        strip = lambda t: re.sub(r'<article class="lf-pkg.*?</article>', '', t, flags=re.S)
        A, B = strip(read(os.path.join(ROOT, 'elopements.html'))).split('\n'), strip(read(os.path.join(out, 'elopements.html'))).split('\n')
        moved = [(x, y) for x, y in zip(A, B) if x != y]
        check(len(A) == len(B) and len(moved) == 4 and all(y.strip().startswith('"description": "') for _x, y in moved), '/elopements outside the four cards is today\'s, byte for byte, but for four lines of search-engine data, one a package')
        for (name, _old, new), (_x, y) in zip(L.one_changes(), moved):
            check(html.unescape(y).strip().startswith('"description": "' + ' '.join(new)), '%s: its search-engine description is its staged card lines, joined, and nothing else' % name)
        ll = read(os.path.join(out, 'llms.txt'))
        check(all(n in ll for _n, _o, new in L.one_changes() for n in new[1:]) and 'florals' not in ll, 'llms.txt lists each package by the same staged lines')
        day = os.path.join(tmp, 'day')
        p2 = run('sh', os.path.join(HERE, 'preview_copy.sh'), day)
        src = read(os.path.join(day, 'scripts', 'site', 'ladder2027.py'))
        print('THE DAY, REHEARSED: the staged hash set in a private copy, no preview flag')
        check(p2.returncode == 0 and src.count("'" + L.ONE_FROM_SHA256 + "'") == 1, 'the live hash stands once in the module, to be replaced in one step')
        if p2.returncode == 0 and src.count("'" + L.ONE_FROM_SHA256 + "'") == 1:
            open(os.path.join(day, 'scripts', 'site', 'ladder2027.py'), 'w', encoding='utf-8').write(src.replace("'" + L.ONE_FROM_SHA256 + "'", "'" + L.ONE_SHA256 + "'"))
            b = run('python3', 'scripts/site/build_v2.py', cwd=day)
            st = run('python3', 'scripts/site/ladder2027.py', cwd=day).stdout
            check(b.returncode == 0 and L.ONE_SHA256 in st and '(ON' in st, 'the ladder is then approved and ON at the staged hash')
            diff2 = [f for f in served if read(os.path.join(day, f)) != read(os.path.join(out, f))]
            check(diff2 == [], 'every served file is the preview\'s, byte for byte' + ('' if not diff2 else ': ' + ', '.join(diff2)))
            g = run('python3', 'scripts/site/check_go.py', cwd=day)
            check(g.returncode == 0, 'check_go on that copy: ' + g.stdout.strip().split('\n')[-1][:90])

print('\ncheck_cards_one: %d failed' % fails)
sys.exit(1 if fails else 0)

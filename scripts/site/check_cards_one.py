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
import json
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

# The Forge's repository is read by git show only. FORGE_REPO may name another clone of it (the seat's scratch clone, where
# a fetch is allowed); the blocks are looked for on its main first, then on its staged branch dark/no-toast.
FORGE_REPO = os.environ.get('FORGE_REPO') or os.path.join(os.path.dirname(ROOT), 'loxley-rescue')
# (ref, where the four blocks sit there): placed on its main once its train lands; until then, proposed on its staged branch.
FORGE_REFS = [('refs/remotes/origin/main', 'canon/packages-2027/%s.md'), ('refs/remotes/origin/dark/firelight-one-hour', 'canon/packages-2027/proposed-one-hour-2026-12-28/%s.md'), ('refs/remotes/origin/dark/no-toast', 'canon/packages-2027/proposed-no-toast-2026-12-28/%s.md')]
# His typed hashes of 2026-12-28 for the four Included blocks WITHOUT the toast (chief docs/log.md at 49b7477).
# Firelight's is his later hash of the same evening, with one hour of photography (chief docs/log.md at b06f93a).
FORGE_BLOCKS = {'firelight': '04cf8561e41d1cbeffa051f327201ce4e6f6efcc528957d82dbbddcfd4103cef',
                'the-vow': 'daad4ea24bf8a4ba50b76d17ae808a0aea6c883cf6ccf35689eca0966885e6fc',
                'the-crossing': 'da7962093bdacd7dc37ae0b677a1d78cb8a4645376083875688e1228478ef50b',
                'the-falls': '991fc302a4529ba39950b5ac979423ae51da3b36e60b9d4f2414bbae2995bd3a'}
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
def block(refpath, slug):
    src = run('git', '-C', FORGE_REPO, 'show', '%s:%s' % (refpath[0], refpath[1] % slug)).stdout
    m = re.search(r'<!-- lines:begin -->\n([\s\S]*?)\n<!-- lines:end -->', src)
    return m.group(1) if m else None


def hashed(refpath, slug):
    b_ = block(refpath, slug)
    return hashlib.sha256(b_.encode('utf-8')).hexdigest() if b_ is not None else None


have = [r for r in FORGE_REFS if run('git', '-C', FORGE_REPO, 'rev-parse', '--short', r[0]).returncode == 0]
if not have:
    check(False, 'the Forge\'s repository is not readable here: the cards cannot be held to its blocks')
all_on_main = True
for slug, want in FORGE_BLOCKS.items():
    # each block is looked for on the Forge's main first (once its train has placed it), then on its staged branches
    where = [r for r in have if hashed(r, slug) == want]
    if not where:
        check(False, '%s: NONE of the Forge\'s refs read here carries its lines block at the hash he typed (%s...)' % (slug, want[:8]))
        all_on_main = False
        continue
    ref = where[0]
    tip = run('git', '-C', FORGE_REPO, 'rev-parse', '--short', ref[0]).stdout.strip()
    on_main = ref[0].endswith('/main')
    all_on_main = all_on_main and on_main
    blk = block(ref, slug)
    check(True, '%s: the engine\'s lines block is the one he approved on Dec 28 (%s...), read from the Forge\'s %s at %s%s' % (slug, want[:8], ref[0].split('/origin/')[-1], tip, '' if on_main else '  [NOT YET ON ITS MAIN]'))
    engine = re.findall(r'"((?:[^"\\]|\\.)*)"', re.sub(r'"(includes|gifts)":', '', blk))
    mine = [re.sub(r'^\{N\} nights?', '{Nights}', t).replace('{stay_days}', L.fill('{stay_days}', slug) if '{stay_days}' in t else '') for t in L.ONE_ITEMS[slug]]
    check(mine == engine, '%s: the staged card IS that block: %d lines, the same order, letter for letter' % (slug, len(engine)) + ('' if mine == engine else ': ' + ' | '.join(a_ + ' <> ' + b_ for a_, b_ in zip(mine, engine) if a_ != b_)[:300]))
    check(not any(re.search(r'cider|chilled glasses|toast|champagne', t, flags=re.I) for t in engine + mine), '%s: no cider, no glasses, no toast in the block or the card' % slug)
print('  --   ' + ('every block is on the Forge\'s main' if all_on_main else 'NOT every block is on the Forge\'s main yet: read this check again when its trains have landed, before any push'))
if os.environ.get('REQUIRE_FORGE_MAIN') == '1':
    check(all_on_main, 'REQUIRED FOR THE PUSH: all four blocks are on the Forge\'s main at the hashes he typed')
check(L.GLASSES_LINE_CUT not in json.dumps(L.ONE_ITEMS) and L.FIRELIGHT_PHOTOGRAPHS_WAS not in json.dumps(L.ONE_ITEMS) and L.FIRELIGHT_PHOTOGRAPHS in L.ONE_ITEMS['firelight'], 'the glasses line is in no staged card; Firelight says "One hour of photography" and no card says an hour and a half')
import copy as _c


def _hash_with(items):
    return hashlib.sha256(json.dumps({'words': dict(L.WORDS, cards=[dict(c, items=[[t, dict((x.rstrip('.'), m) for x, m in c['items']).get(t)] for t in items[c['slug']]]) for c in _c.deepcopy(L._NEXT)]), 'sheet': L.SHEET}, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


check(_hash_with(L.ONE_ITEMS) == L.ONE_SHA256, 'the check\'s own way of hashing a set of cards gives the module\'s staged hash (so the two rows below mean what they say)')
_fl = _c.deepcopy(L.ONE_ITEMS)
_fl['firelight'] = [L.FIRELIGHT_PHOTOGRAPHS_WAS if t == L.FIRELIGHT_PHOTOGRAPHS else t for t in _fl['firelight']]
check(_fl != L.ONE_ITEMS and _hash_with(_fl) == L.ONE_RETIRED_2, 'PROOF OF THE ONLY CHANGE from 1f417362: putting "An hour and a half of photography" back on the Firelight card, and nothing else, gives exactly the retired hash 1f417362')
_gl = _c.deepcopy(_fl)
for k, v in _gl.items():
    v.insert({'the-crossing': 5, 'the-vow': 5, 'firelight': 5, 'the-falls': 3}[k], L.GLASSES_LINE_CUT)
check(_hash_with(_gl) == L.ONE_RETIRED, 'and putting the glasses line back as well, on all four cards, gives exactly this morning\'s retired hash c9fbed44')
check(all(h in read(L.ONE_HASH_PAGE) for h in (L.ONE_RETIRED, L.ONE_RETIRED_2)) and L.ONE_SHA256 not in (L.ONE_RETIRED, L.ONE_RETIRED_2), 'the hash page names both retired hashes, and the staged hash is neither')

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

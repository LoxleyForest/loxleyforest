#!/usr/bin/env python3
"""The dark check for the /proposals cleanup (scripts/site/proposals_clean.py, branch dark/proposals-clean).
OFF, as committed: no hash set, no served file differs from main, a rebuild changes nothing, no live hash has moved.
THE WORDS: each staged line is in the Writer's memo at the Chief's commit, letter for letter; the credit line is in
Counsel's memo; the price, the credit and the picture count agree with the Forge's sheet; no banned shape or word.
ON, in a private preview copy: only proposals.html differs, by the card alone; the form is main's byte for byte."""
import html
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import proposals_clean as P
import ladder2027 as L

CHIEF = os.path.join(os.path.dirname(ROOT), 'chief')
fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


def run(*a, **k):
    return subprocess.run(a, capture_output=True, text=True, **k)


def read(p):
    return open(p, encoding='utf-8').read()


if P.approved():
    print('check_proposals_clean: APPROVED on this tree at %s; the proof of an approved tree is check_go.py' % P.sha256())
    sys.exit(0)

print('OFF, as committed')
check(P.APPROVED_SHA256 is None and not P.on(), 'the switch is off and no hash is approved (none is asked yet)')
changed = [l for l in run('git', 'diff', '--name-only', 'main', '--', '*.html', 'css', 'js', 'images', 'llms.txt', 'sitemap.xml', 'robots.txt', 'netlify.toml', cwd=ROOT).stdout.split('\n') if l]
check(changed == [], 'no page, stylesheet, script or picture differs from main' + (': ' + ', '.join(changed) if changed else ''))
b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip()]
check(b.returncode == 0 and dirty == [], 'a rebuild leaves every file as committed' + (': ' + dirty[0] if dirty else ''))
check(read(P.HASH_PAGE) == P.hash_page() and P.sha256() in read(P.HASH_PAGE), 'the hash page is what the module writes, and names ' + P.sha256())
for mod in ('ladder2027', 'elopements_air', 'writer_words', 'pictures22', 'holiday_banner', 'giveaway_note', 'cut_a', 'cut_b', 'cut_c'):
    m = __import__(mod)
    check(m.APPROVED_SHA256 == m.sha256() and m.on(), '%s: its live approved hash stands (%s...); this staging moves none' % (mod, m.sha256()[:8]))

print('THE WORDS')
w = run('git', '-C', CHIEF, 'show', '%s:%s' % (P.CHIEF_COMMIT, P.WRITER_MEMO))
c = run('git', '-C', CHIEF, 'show', '%s:%s' % (P.CHIEF_COMMIT, P.COUNSEL_MEMO))
if w.returncode == 0 and c.returncode == 0:
    memo, counsel = w.stdout, c.stdout
    card = memo[memo.index('The card as it would read, top to bottom:'):memo.index('### Section 3')]
    check(('> **The Question**\n> ' + P.PRICE + ' plus tax\n') in card, 'the card\'s head: "The Question", then "%s plus tax", as the Writer set it (chief %s)' % (P.PRICE, P.CHIEF_COMMIT))
    for i in P.ITEMS:
        check(('> - ' + i + '\n') in card, 'the Writer\'s line, letter for letter: "%s"' % i)
    check(('> ' + P.FOOT + '\n') in card, 'the foot line, the Writer\'s draft, letter for letter: "%s"' % P.FOOT)
    check(('"' + P.FOOT_IF_ONLY + '"') in memo and ('"' + P.FOOT_COUNSEL + '"') in counsel, 'the two other foot lines printed as OPEN are the Writer\'s "only" line and Counsel\'s suggestion, letter for letter')
    check(('> ' + P.ITEMS[5] + '.') in counsel, 'the credit line is the one Counsel cleared as written')
else:
    print('  --   the Chief\'s commit %s is not on this machine: the words are held by the hash alone' % P.CHIEF_COMMIT)
PS = L.PS
check(P.PRICE == L.money(PS['sites']['canopy']['price_cents']), 'the one price is the sheet\'s first price for The Question: %s' % P.PRICE)
check(L.money(PS['credit_cents']) in P.ITEMS[5], 'the credit\'s amount is the sheet\'s: %s' % L.money(PS['credit_cents']))
check(P.ITEMS[2].startswith(L.num(L.TEASERS, True) + ' pictures'), 'the picture count is the sheet\'s, spelled: %s' % L.num(L.TEASERS, True))
print('  note the sheet still says: nights %s (the page is staged "One night"), credit_days %s (staged "twelve months"), and a second price %s (removed here). OPEN on the hash page; the Forge\'s to restage.'
      % (PS['nights'], PS['credit_days'], L.money(PS['sites']['waterfall']['price_cents'])))
words = ' '.join(P.ITEMS + [P.FOOT])
bad = re.findall(r'—|–|!|\b(?:champagne|wine|toast|cocktail|beer|prosecco|venue|event|reception|discount|deal|free|gift)\b|\bNot\b[^.]*\. It|\bNo [a-z]+\. No ', words, flags=re.I)
check(bad == [], 'no dash, no exclamation mark, no alcohol word, no "venue", "event" or "reception", no "discount", "free" or "gift", no banned sentence shape' + (': ' + ', '.join(bad) if bad else ''))

print('ON, in a private preview copy')
with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, 'site')
    p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, 'LF_PREVIEW_PROPOSALS=1')
    check(p.returncode == 0, 'the preview copy builds' + ('' if p.returncode == 0 else ': ' + p.stdout[-200:]))
    if p.returncode == 0:
        pages = sorted(f for f in os.listdir(ROOT) if f.endswith('.html'))
        files = pages + ['llms.txt', 'sitemap.xml'] + [d + '/' + f for d in ('css', 'js') for f in sorted(os.listdir(os.path.join(ROOT, d))) if os.path.isfile(os.path.join(ROOT, d, f))]
        differ = [f for f in files if read(os.path.join(ROOT, f)) != read(os.path.join(out, f))]
        check(differ == ['proposals.html'], 'of %d served files exactly one differs: proposals.html' % len(files) + ('' if differ == ['proposals.html'] else ': ' + ', '.join(differ)))
        a, c = read(os.path.join(ROOT, 'proposals.html')), read(os.path.join(out, 'proposals.html'))
        old_ul = P.UL % P._li(P.OLD_ITEMS, False)
        check(c.replace(P.NEW_PRICES, P.OLD_PRICES, 1).replace(P.UL % P._li(P.ITEMS, False) + P.NEW_FOOT, old_ul, 1) == a, 'put the live card back and the page is main\'s byte for byte: nothing but the card moved')
        v = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', c)))
        check('$2,450' not in v and 'Waterfall' not in v and 'Canopy' not in v and '60 days' not in v and 'Two nights' not in v and v.count('$2,250') == 1, 'one price on the page, $2,250; no second price, no "Canopy" or "Waterfall", no "60 days", no "Two nights"')
        check(all(i in v for i in P.ITEMS) and P.FOOT in v, 'the six lines and the foot line are on the page')
        fa, fc = a[a.index('<form'):a.index('</form>')], c[c.index('<form'):c.index('</form>')]
        check(fa == fc and 'name="booking-inquiry"' in fc and 'name="treehouse"' in fc, 'the form is main\'s byte for byte: the same Netlify form, every field, the "Which treehouse?" field kept; nothing about how it posts has changed')
        check('<meta name="robots" content="noindex' in c, '/proposals stays noindex')
        check(not [f for f in pages if f != 'proposals.html' and re.search(r'href="/?proposals(?:\.html)?"', read(os.path.join(out, f)))], '/proposals is still linked from no page')
        for cmd in (['python3', 'scripts/site/check_forms.py'], ['python3', 'scripts/site/check_pseo.py'], ['python3', 'scripts/site/check_elopements_schema.py']):
            r = run(*cmd, cwd=out, env=dict(os.environ, LF_PREVIEW_PROPOSALS='1'))
            check(r.returncode == 0, 'in the preview copy, %s: %s' % (os.path.basename(cmd[1]), (r.stdout.strip().split('\n') or [''])[-1][:80]))

print('\ncheck_proposals_clean: %d failed' % fails)
sys.exit(1 if fails else 0)

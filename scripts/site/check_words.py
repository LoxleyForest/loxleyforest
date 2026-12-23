#!/usr/bin/env python3
"""The Writer's launch words for the website (scripts/site/writer_words.py), in both states of their switch.

    python3 scripts/site/check_words.py

OFF, as committed: the switch is off (every built page is main's: check_ladder.py). The six texts are in the Writer's
memo letter for letter. ON, alone and with the ladder and the cuts, in preview copies: the Fire Circle card's
paragraph is the picked version and nothing else; the seasons answer is the Writer's; /your-day is given the picked
headline while its approved words stay ready; "The Morning After" is no longer /your-day's headline; alone, only
/elopements, /your-day, the offer page and the private demo that copies it change; the words break no copy lock.
"""
import html
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
for k in ('LF_PREVIEW_AIR', 'LF_PREVIEW_LADDER', 'LF_PREVIEW_WORDS'):
    os.environ.pop(k, None)
import writer_words as W

# AFTER ITS GO this check has nothing true to say: it proves the branch BEFORE (off, every page is main's; on, in a
# private preview copy, it does what the ticket says). Once Mick's hash is set the switch is on in the committed tree.
# Then it says so and stops; scripts/site/check_go.py is the proof for an approved tree. (2026-12-22)
if W.approved():
    print('check_words: APPROVED on this tree at ' + W.sha256() + '. This check proves the switch before its go; it is on now. Run: python3 scripts/site/check_go.py')
    sys.exit(0)

fails = 0


def check(ok, what):
    global fails
    print(('  ok   ' if ok else '  FAIL ') + what)
    fails += 0 if ok else 1


def visible(page):
    body = re.sub(r'<(script|style|noscript)\b.*?</\1>', ' ', page.split('<body', 1)[1], flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', body)))


print('OFF, as committed')
check(W.APPROVED_SHA256 is None and not W.on(), 'the switch is off: no approved hash, no preview flag')
texts = W.WORDS['fire_circle'] + [W.WORDS['seasons']] + W.WORDS['headline']
if os.path.exists(W.MEMO):
    memo = open(W.MEMO, encoding='utf-8').read()
    check(all(t in memo for t in texts), 'all six texts are in the Writer\'s memo letter for letter (two Fire Circle versions, the seasons answer, three headlines)')
else:
    print('  note the Writer\'s memo is not on this machine; the copy here stands unchecked against it')
low = ' '.join(texts).lower()
bad = [w for w in ('champagne', 'toast', 'bottle', 'wood-fired', 'sauce', 'topping', 'chef', 'rated for', 'venue', 'unforgettable', 'dramatic', 'cathedral', '—') if w in low] + (['The Morning After'] if 'The Morning After' in ' '.join(texts) else [])
check(not bad, 'the words break no copy lock (no champagne, toast, "wood-fired", "The Morning After", "venue", "dramatic", "cathedral")' + (': ' + ', '.join(bad) if bad else ''))
on_disk = open(W.HASH_PAGE, encoding='utf-8').read() if os.path.exists(W.HASH_PAGE) else ''
check(on_disk == W.hash_page() and 'HIS TO CONFIRM, both versions: "oak benches"' in on_disk and '"storm-felled oak"' in on_disk,
      'the hash page on disk is the one the words make, with "oak benches" and "storm-felled oak" marked his to confirm (hash %s...)' % W.sha256()[:12])

with tempfile.TemporaryDirectory() as tmp:
    for name, flags in (('ALONE', ['LF_PREVIEW_WORDS=1']), ('WITH THE LADDER AND THE CUTS', ['LF_PREVIEW_WORDS=1', 'LF_PREVIEW_AIR=1', 'LF_PREVIEW_LADDER=1'])):
        print('ON, ' + name)
        out = os.path.join(tmp, name.replace(' ', '-'))
        p = subprocess.run(['sh', os.path.join(HERE, 'preview_copy.sh'), out] + flags, capture_output=True, text=True)
        check(p.returncode == 0, 'the preview copy builds (' + ' '.join(flags) + ')' + ('' if p.returncode == 0 else ': ' + (p.stdout + p.stderr)[-300:]))
        if p.returncode:
            continue
        el = open(os.path.join(out, 'elopements.html'), encoding='utf-8').read()
        card = re.search(r'<h3 class="lf-h3">The Fire Circle</h3><p>(.*?)</p>', el)
        check(bool(card) and html.unescape(card.group(1)) == W.fire_circle(), 'the Fire Circle card reads the Writer\'s version %d, whole, and nothing else' % W.PICK_FIRE_CIRCLE)
        check('boulder fire pit' not in el and 'emerged from the earth' not in el, 'the old "boulder fire pit ... emerged from the earth centuries ago" sentence is gone')
        ans = re.search(r"<summary>What's the best season\?</summary><p>(.*?)</p>", el)
        check(bool(ans) and html.unescape(ans.group(1)) == W.WORDS['seasons'] and 'seven seasons' not in el and 'cathedral of gold' not in el, 'the seasons answer is the Writer\'s 38 words; "seven seasons" and "a cathedral of gold and crimson" are gone')
        yd = open(os.path.join(out, 'your-day.html'), encoding='utf-8').read()
        words = json.loads(re.search(r'<script type="application/json" id="lf-offer-words">(.*?)</script>', yd, re.S).group(1))
        check(words.get('yd_h1') == W.headline() and words.get('ready') is True and 'The Morning After' not in words.get('yd_h1', ''),
              '/your-day is given the headline "%s"; its approved words are still ready' % W.headline())
        if name == 'ALONE':
            changed = sorted(os.path.relpath(os.path.join(d, f), out) for d, _, fs in os.walk(out) for f in fs if f.endswith('.html') and not d.startswith(os.path.join(out, 'scripts'))
                             and os.path.exists(os.path.join(ROOT, os.path.relpath(os.path.join(d, f), out))) and open(os.path.join(d, f), encoding='utf-8').read() != open(os.path.join(ROOT, os.path.relpath(os.path.join(d, f), out)), encoding='utf-8').read())
            want = ['elopement-offer.html', 'elopements.html', 'your-day.html']
            check([c for c in changed if not c.startswith('private/')] == want, 'alone, the switch changes /elopements, /your-day and the offer page that shares its words, and no other public page (' + ', '.join(changed) + ')')
            before = visible(open(os.path.join(ROOT, 'elopements.html'), encoding='utf-8').read()).replace(W.WAS['fire_circle'], W.fire_circle()).replace(W.WAS['seasons'], W.WORDS['seasons'])
            check(visible(el) == before, 'on /elopements nothing else a visitor reads has moved by a letter')

print('\ncheck_words: %d failed' % fails)
sys.exit(1 if fails else 0)

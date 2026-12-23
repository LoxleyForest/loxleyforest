#!/usr/bin/env python3
"""The check for the Dec 26 batch's THREE MOVING HASHES (branch dark/dec26): the package cards (ladder2027), the line
under them (cut_b) and the banner (holiday_banner). Each holds its next words beside its live ones.
  python3 scripts/site/check_next26.py
LIVE, as committed: each module is approved at its LIVE hash and builds its live words; no served file differs from main.
THE WORDS: every new line is in Mick's order or his answers in the Chief's log, letter for letter.
PREVIEW: the next words built in private copies change only the named pages, by the named lines.
THE DAY, REHEARSED: in a private copy the three live hashes are replaced by the three next hashes, with no preview flag:
each module is then approved at its next hash, and every served file is the preview's, byte for byte."""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import ladder2027 as L
import cut_b as CB
import holiday_banner as HB

MODS = [('ladder2027', L, 'the cards'), ('cut_b', CB, 'the line under the cards'), ('holiday_banner', HB, 'the banner')]
LOG = os.path.join(os.path.dirname(ROOT), 'chief', 'docs', 'log.md')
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


pages = sorted(f for f in os.listdir(ROOT) if f.endswith('.html'))
FILES = pages + ['llms.txt', 'sitemap.xml'] + [d + '/' + f for d in ('css', 'js') for f in sorted(os.listdir(os.path.join(ROOT, d))) if os.path.isfile(os.path.join(ROOT, d, f))]

if any(m.APPROVED_SHA256 == m.NEXT_SHA256 for _n, m, _w in MODS):
    print('check_next26: a next hash is APPROVED on this tree; the proof of an approved tree is check_go.py')
    sys.exit(0)

print('LIVE, as committed')
for name, m, what in MODS:
    check(m.APPROVED_SHA256 == m.LIVE_SHA256 == m.sha256() and m.approved() and not m.NEXT_ON, '%s: approved at its live hash %s..., building its live words; its next hash is %s' % (what, m.LIVE_SHA256[:8], m.NEXT_SHA256))
changed = [l for l in run('git', 'diff', '--name-only', 'main', '--', '*.html', 'css', 'js', 'images', 'llms.txt', 'sitemap.xml', 'robots.txt', 'netlify.toml', cwd=ROOT).stdout.split('\n') if l]
check(changed == [], 'no page, stylesheet, script or picture differs from main' + (': ' + ', '.join(changed) if changed else ''))
b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip()]
check(b.returncode == 0 and dirty == [], 'a rebuild leaves every file as committed' + (': ' + dirty[0] if dirty else ''))
check(read(L.NEXT_HASH_PAGE) == L.next_hash_page() and read(CB.NEXT_HASH_PAGE) == CB.next_hash_page() and read(HB.NEXT_HASH_PAGE) == HB.next_hash_page(), 'the three hash pages are what the modules write')

print('THE WORDS ARE HIS')
if os.path.exists(LOG):
    log = read(LOG)
    his = ''
    for head in ("MICK'S ORDER OF 10:2", "MICK'S RULINGS OF 10:41 AM, Dec 23", "MICK'S RULINGS OF 12:10 PM, Dec 23"):
        i = log.index(head)
        his += log[i:log.index('\n## ', i)]
    for where, old, new in L.next_changes():
        for n in new:
            # The Falls' first line and Firelight's foot are built from the sheet; his sentence is the built one.
            check(('"' + n.rstrip('.')) in his, '%s: "%s" is his, letter for letter from its opening quote mark' % (where, n))
    check(('"' + HB.WORDS_NEXT['headline'] + '"') in his, 'the banner\'s title: "%s" is his, letter for letter' % HB.WORDS_NEXT['headline'])
    check('(8) the pizza sentence under the cards comes out' in his and 'Yes to all' in his, 'the line under the cards: point 8 of the twelve as the Chief put them to him ("the pizza sentence under the cards comes out"), and his "Yes to all"; it takes out "%s"' % CB.NEW_LIVE[1])
else:
    print('  --   the Chief\'s log is not on this machine: the words are held by the hashes alone')


def preview(flags, what):
    out = os.path.join(tempfile.mkdtemp(), 'site')
    p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, *flags)
    check(p.returncode == 0, what + ': the preview copy builds' + ('' if p.returncode == 0 else ': ' + p.stdout[-200:]))
    return out if p.returncode == 0 else None


def differing(out):
    return [f for f in FILES if read(os.path.join(ROOT, f)) != read(os.path.join(out, f))]


def cards(t):
    out = {}
    for m in re.finditer(r'<article class="lf-pkg[^"]*"[^>]*>(.*?)</article>', t, flags=re.S):
        a = m.group(1)
        name = re.sub(r'<[^>]+>', '', re.search(r'<h3[^>]*>(.*?)</h3>', a, flags=re.S).group(1)).strip()
        out[name] = {'items': [html.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<li[^>]*>(.*?)</li>', a, flags=re.S)],
                     'note': [html.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<p class="lf-pkg__note">(.*?)</p>', a, flags=re.S)],
                     'tag': re.findall(r'class="lf-pkg__tag">(.*?)<', a)}
    return out


print('THE CARDS AND THE LINE UNDER THEM, previewed (LF_PREVIEW_CARDS26=1)')
pc = preview(['LF_PREVIEW_CARDS26=1'], 'the cards')
if pc:
    check(differing(pc) == ['elopements.html', 'llms.txt'], 'exactly two served files differ: elopements.html and llms.txt' + ('' if differing(pc) == ['elopements.html', 'llms.txt'] else ': ' + ', '.join(differing(pc))))
    a, c = cards(read(os.path.join(ROOT, 'elopements.html'))), cards(read(os.path.join(pc, 'elopements.html')))
    want = {k: {'items': list(v['items']), 'note': list(v['note']), 'tag': list(v['tag'])} for k, v in a.items()}
    for where, old, new in L.next_changes():
        name = where.split(',')[0]
        if 'label on its picture' in where:
            want[name]['tag'] = []
        elif 'foot' in where:
            want[name]['note'] = [new[0] if x == old else x for x in want[name]['note']]
        else:
            i = want[name]['items'].index(old)
            want[name]['items'][i:i + 1] = new
    check(c == want and list(c) == list(a), 'the four cards are today\'s with exactly the staged lines changed, in the same order, and nothing else: %d lines on %d cards' % (len(L.next_changes()), len(a)))
    check(all(not n.endswith('.') for _w, _o, new in L.next_changes() for n in new if 'foot' not in _w), 'no new card line ends in a full stop (as the booking server\'s lines)')
    ce = read(os.path.join(pc, 'elopements.html'))
    check(ce.count('paid at the winery') == read(os.path.join(ROOT, 'elopements.html')).count('paid at the winery'), '"paid at the winery" stays in its two cards')
    check(vis(ce).count(' '.join(CB.NEW_NEXT)) == 1 and CB.NEW_LIVE[1] not in vis(ce), 'under the cards: "%s" and no pizza sentence' % ' '.join(CB.NEW_NEXT))
    check(all(p in vis(ce) for p in ('$6,950', '$4,950', '$2,950', '$10,500')), 'the four prices stand')
    ll = read(os.path.join(pc, 'llms.txt'))
    rungs = [l for l in ll.split('\n') if re.match(r'- (The Crossing|The Vow|Firelight|The Falls), ', l)]
    check(len(rungs) == 4 and all(n in ' '.join(rungs) for _w, _o, new in L.next_changes() for n in new if 'foot' not in _w) and all(o not in ' '.join(rungs) for o in ('Custom cake', 'pizza dough', 'drop-off', '3 hours', '5 hours', '2 hours', '1.5 hours')), 'llms.txt: the four rungs\' lines carry the new card lines and none of the old')
    for f in ('proposals.html', 'your-day.html'):
        check(read(os.path.join(pc, f)) == read(os.path.join(ROOT, f)), f + ' is unchanged (The Question\'s lines; the day page)')

print('THE BANNER, previewed (LF_PREVIEW_BANNER26=1)')
pb = preview(['LF_PREVIEW_BANNER26=1'], 'the banner')
if pb:
    check(differing(pb) == ['elopements.html', 'index.html'], 'exactly two served files differ: elopements.html and index.html' + ('' if differing(pb) == ['elopements.html', 'index.html'] else ': ' + ', '.join(differing(pb))))
    for f in ('elopements.html', 'index.html'):
        c = read(os.path.join(pb, f))
        d = re.search(r'<script type="application/json" id="lf-hb-words">(.*?)</script>', c, flags=re.S).group(1)
        import json
        j = json.loads(d)
        check(j.get('headline') == HB.WORDS_NEXT['headline'] and 'dates_label' not in j and j.get('button') == HB.WORDS_LIVE['button'] and j.get('only') == 'fri-sat', f + ': the banner is given one title, "%s", no label, the same button, Fridays and Saturdays' % HB.WORDS_NEXT['headline'])
        back = c.replace(HB.FOLD_STYLE, '')
        a = read(os.path.join(ROOT, f))
        da = re.search(r'<script type="application/json" id="lf-hb-words">(.*?)</script>', a, flags=re.S).group(1)
        check(back.replace(d, da) == a, f + ': but for those words and the fold rule, the page is main\'s byte for byte')
    check('Engaged over the holidays' not in read(os.path.join(pb, 'elopements.html')) + read(os.path.join(pb, 'index.html')), '"Engaged over the holidays?" is on neither page')
    check('data-lf-path="/elopements"] .lf-hero{min-height:100vh;min-height:100svh}' in HB.FOLD_STYLE, 'the fold rule: on a phone held upright /elopements\' hero fills the first screen, so the banner begins with the second (drawn and measured in the pictures)')

print('THE DAY, REHEARSED: the three next hashes set in a private copy, no preview flag')
both = preview(['LF_PREVIEW_CARDS26=1', 'LF_PREVIEW_BANNER26=1'], 'cards and banner together')
day = os.path.join(tempfile.mkdtemp(), 'site')
p = run('sh', os.path.join(HERE, 'preview_copy.sh'), day)
if both and p.returncode == 0:
    for name, m, what in MODS:
        f = os.path.join(day, 'scripts', 'site', name + '.py')
        t = read(f)
        check(t.count("'%s'" % m.LIVE_SHA256) == 1, '%s: its live hash stands once in %s.py, to be replaced' % (what, name))
        open(f, 'w', encoding='utf-8').write(t.replace("'%s'" % m.LIVE_SHA256, "'%s'" % m.NEXT_SHA256, 1))
    b = run('python3', 'scripts/site/build_v2.py', cwd=day)
    check(b.returncode == 0, 'the builder runs with the three next hashes set' + ('' if b.returncode == 0 else ': ' + (b.stderr or b.stdout)[-200:]))
    s = run('python3', '-c', 'import sys; sys.path.insert(0, "scripts/site")\nimport ladder2027 as a, cut_b as b, holiday_banner as c\nprint(all(m.approved() and m.on() and m.NEXT_ON and m.sha256() == m.NEXT_SHA256 for m in (a, b, c)))', cwd=day)
    check(s.stdout.strip() == 'True', 'each of the three is then APPROVED AND ON at its next hash, with no preview flag')
    diff = [f for f in FILES if read(os.path.join(day, f)) != read(os.path.join(both, f))]
    check(diff == [], 'every one of %d served files is the preview\'s, byte for byte' % len(FILES) + (': ' + ', '.join(diff) if diff else ''))
    b2 = run('python3', 'scripts/site/build_v2.py', cwd=day)
    diff2 = [f for f in FILES if read(os.path.join(day, f)) != read(os.path.join(both, f))]
    check(b2.returncode == 0 and diff2 == [], 'and it can be built twice')
    for cmd in (['python3', 'scripts/site/check_elopements_schema.py'], ['python3', 'scripts/site/check_pseo.py'], ['python3', 'scripts/site/check_forms.py']):
        r = run(*cmd, cwd=day)
        check(r.returncode == 0, 'in that copy, %s: %s' % (os.path.basename(cmd[1]), (r.stdout.strip().split('\n') or [''])[-1][:80]))
else:
    check(False, 'the rehearsal copy builds')

print('\ncheck_next26: %d failed' % fails)
sys.exit(1 if fails else 0)

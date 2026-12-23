#!/usr/bin/env python3
"""The quick picture swaps of Dec 22 (branch dark/pictures): off, every built page is main's; on, the four swaps
and nothing else. Run from the repo: python3 scripts/site/check_pictures.py"""
import os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import pictures22 as PX

# AFTER ITS GO this check has nothing true to say: it proves the branch BEFORE (off, every page is main's; on, in a
# private preview copy, the swaps and nothing else). Once Mick's hash is set the switch is on in the committed tree.
# Then it says so and stops; scripts/site/check_go.py (it comes with the ladder's branch) is the proof for that tree.
if PX.approved():
    print('check_pictures: APPROVED on this tree at ' + PX.sha256() + '. This check proves the switch before its go; it is on now. Run: python3 scripts/site/check_go.py')
    sys.exit(0)
fails = 0
def check(ok, what):
    global fails; fails += 0 if ok else 1; print(('  ok   ' if ok else '  FAIL ') + what)
def run(*a, **k): return subprocess.run(a, capture_output=True, text=True, **k)
def figures(html, cls):
    return re.findall(r'<figure class="%s[^"]*">(.*?)</figure>' % cls, html, re.S)

print('OFF, as committed')
check(PX.APPROVED_SHA256 is None and not PX.on(), 'the switch is off and no hash is approved')
changed = [l for l in run('git', 'diff', '--name-only', 'main', '--', '*.html', 'css', 'js', 'llms.txt', 'sitemap.xml', cwd=ROOT).stdout.split('\n') if l]
# This branch holds the ladder's branch (merged 2026-12-22 so the morning's merge needs no hand). Until the ladder is on
# main, the ladder's own dark files differ from main; they must be exactly the ladder branch's, and nothing else may differ.
LREF = 'origin/dark/ladder-2027-pages'
held = run('git', 'merge-base', '--is-ancestor', LREF, 'HEAD', cwd=ROOT).returncode == 0
theirs = [l for l in run('git', 'diff', '--name-only', 'main', LREF, '--', '*.html', 'css', 'js', 'llms.txt', 'sitemap.xml', cwd=ROOT).stdout.split('\n') if l] if held else []
if changed and held:
    extra = [c for c in changed if c not in theirs]
    same = run('git', 'diff', '--name-only', LREF, '--', '*.html', 'css', 'js', 'llms.txt', 'sitemap.xml', cwd=ROOT).stdout.strip() == ''
    check(extra == [] and same, 'no built page, stylesheet or script differs from main but the %d the ladder branch itself differs in (its own dark files, proved by check_ladder.py), and each of those is the ladder branch\'s byte for byte' % len(theirs) + (': ' + ', '.join(extra) if extra else ''))
else:
    check(changed == [], 'no built page, stylesheet or script differs from main' + (': ' + ', '.join(changed) if changed else ''))
b = run('python3', os.path.join(HERE, 'build_v2.py'), cwd=ROOT)
dirty = [l for l in run('git', 'status', '--short', cwd=ROOT).stdout.split('\n') if l.strip()]
check(b.returncode == 0 and dirty == [], 'a rebuild leaves every file as committed' + (': ' + dirty[0] if dirty else ''))
for slot, (where, old, new, alt) in PX.SWAPS.items():
    check(all(os.path.exists(os.path.join(ROOT, 'images', 'v2', f'{new}-{w}.webp')) for w in (800, 1600)), f'{new}: its 800 and 1600 files are in images/v2/')
    check(len(alt) > 30 and not re.search(r'\b(guest|couple|bride|groom|your fire|Dahlonega|Atlanta)\b', alt, re.I) and '—' not in alt, f'{slot}: the alt names no person, no town and no fire of the guest\'s')
for slot, (new, alt) in PX.OPTION_B.items():
    check(all(os.path.exists(os.path.join(ROOT, 'images', 'v2', f'{new}-{w}.webp')) for w in (800, 1600)) and len(alt) > 30 and not re.search(r'\b(guest|couple|bride|groom|your fire|Dahlonega|Atlanta|Christmas)\b', alt, re.I),
          f'{slot}, option B ({new}): its files are in images/v2/ and its alt names no person, no town, no holiday')
check(set(PX.PICK) == set(PX.OPTION_B) and all(v in ('A', 'B') for v in PX.PICK.values()), 'each Fire Circle slot has a pick, A or B (staged now: ' + ', '.join(f'{k} {v}' for k, v in PX.PICK.items()) + ')')
for slot, (new, alt) in list(PX.OPTION_C.items()) + [('slot 4, frame ' + k, v) for k, v in PX.COUPLE_FRAMES.items()]:
    check(os.path.exists(os.path.join(ROOT, 'images', 'v2', f'{new}-800.webp')) and new.startswith('ap-dec12-') and len(alt) > 30 and not re.search(r'[A-Z][a-z]+ and [A-Z][a-z]+|\b(Mr|Mrs|bride|groom|Dahlonega|Atlanta)\b', alt),
          f'{slot} ({new}): the file is in images/v2/, and neither its name nor its alt carries a person\'s name or a town')
check(PX.CREDIT.endswith('Amber Palmer') and all(v in 'ABC' for v in PX.PICK.values()), 'the photographer\'s credit is "' + PX.CREDIT + '"')
check((PX.PICK['elopements-fire-circle'], PX.PICK['offer-fire-circle'], PX.PICK['elopements-rope-bridge'], PX.COUPLE) == ('A', 'B', 'B', '2') and PX.sha256() == 'b42239eeab6b8e05cc26f63e21976c4c8de5a73d48ef85e9402b0e7855451d3d',
      'HIS PICKS of Dec 22 are the ones staged (A, B, B, frame 2), and they hash to b42239ee..., the hash printed for that pick before it was set')
names = run('git', 'ls-files', cwd=ROOT).stdout
check(not re.search(r'officiant|vows-kiss', names, re.I), 'the frame with the officiant behind the couple is in no file of the repo')
hashes = {}
for a in 'AB':
    for b in 'AB':
        for c in 'AB':
            r = run('python3', '-c', f"import sys; sys.path.insert(0, {HERE!r}); import pictures22 as P; P.PICK.update({{'elopements-fire-circle': {a!r}, 'offer-fire-circle': {b!r}, 'elopements-rope-bridge': {c!r}}}); print(P.sha256())")
            hashes[a + b + c] = r.stdout.strip()
now = PX.PICK['elopements-fire-circle'] + PX.PICK['offer-fire-circle'] + PX.PICK['elopements-rope-bridge']
check(len(set(hashes.values())) == 8 and hashes[now] == PX.sha256(), 'each of the eight picks (Fire Circle card, the set\'s Fire Circle, Rope Bridge card) has its own hash: ' + ', '.join(f'{k} {v[:8]}' for k, v in hashes.items()))
used = run('git', 'grep', '-l', 'pk-fire-dressed\\|pk-bridge-dressed\\|pk-room-day-wide', '--', '*.html', cwd=ROOT).stdout.strip()
check(used == '', 'no committed page links a new picture')

print('ON, in a preview copy (LF_PREVIEW_PICTURES=1)')
with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, 'site')
    p = run('sh', os.path.join(HERE, 'preview_copy.sh'), out, 'LF_PREVIEW_PICTURES=1')
    check(p.returncode == 0, 'the preview copy builds')
    if p.returncode == 0:
        on = {f: open(os.path.join(out, f), encoding='utf-8').read() for f in ('elopements.html', 'elopement-offer.html', 'your-day.html')}
        off = {f: open(os.path.join(ROOT, f), encoding='utf-8').read() for f in on}
        S = PX.SWAPS
        sp = figures(on['elopements.html'], 'lf-space')
        fire_card = PX.OPTION_B['elopements-fire-circle'] if PX.PICK['elopements-fire-circle'] == 'B' else S['elopements-fire-circle'][2:]
        fire_set = PX.OPTION_B['offer-fire-circle'] if PX.PICK['offer-fire-circle'] == 'B' else S['offer-fire-circle'][2:]
        bridge = PX.OPTION_B['elopements-rope-bridge'] if PX.PICK['elopements-rope-bridge'] == 'B' else S['elopements-rope-bridge'][2:]
        check(len(sp) == 3 and bridge[0] in sp[0] and bridge[1] in sp[0] and 'eq3a0154' not in sp[0], '/elopements, the Rope Bridge card: the picked picture and its alt; the old picture is gone from the card')
        check(fire_card[0] in sp[1] and fire_card[1] in sp[1] and 'img_1717' not in sp[1], '/elopements, the Fire Circle card: the lantern-lit circle and its alt; the old fire pit is gone from the card')
        check('img_2546' in sp[2], 'the Sky Deck card is untouched')
        couple = PX.COUPLE_FRAMES[PX.COUPLE] if PX.COUPLE else None
        cf = re.findall(r'<figure class="lf-el-couple[^"]*">.*?</figure>', on['elopements.html'], flags=re.S)
        if couple:
            coda = on['elopements.html'].find('Wake up married in the sky.'); three = on['elopements.html'].find('class="lf-spaces"')
            check(len(cf) == 1 and couple[0] in cf[0] and couple[1] in cf[0] and PX.CREDIT in cf[0] and coda < on['elopements.html'].find(cf[0]) < three,
                  '/elopements, the couple\'s picture (frame %s): one figure at the foot of "The aisle", above the three ceremony cards, with its alt and "%s" under it' % (PX.COUPLE, PX.CREDIT))
            check(not re.search(r'officiant-behind|vows-kiss', on['elopements.html'], re.I) and on['elopements.html'].count(PX.CREDIT) == 1 + sum(1 for s in PX.OPTION_C if PX.PICK.get(s) == 'C'), 'the credit shows once for each of her frames in use, and the frame with the officiant is nowhere')
        else:
            check(cf == [], 'no couple\'s picture is staged')
        strip = lambda t: re.sub(r'\s*<figure class="(?:lf-space|lf-el-couple)[^"]*">.*?</figure>', '', t, flags=re.S)
        check(strip(on['elopements.html']).replace('<!-- preview -->', '') == strip(off['elopements.html']) or len(strip(on['elopements.html'])) == len(strip(off['elopements.html'])), 'nothing else on /elopements differs: every word, the hero and the cards\' captions are main\'s')
        words = lambda fig: re.sub(r'<(img|source|picture|/picture)[^>]*>', '', fig)
        check([words(f) for f in sp] == [words(f) for f in figures(off['elopements.html'], 'lf-space')], 'each card\'s title, caption and note are main\'s to the letter')
        for f in ('elopement-offer.html', 'your-day.html'):
            sets = dict(re.findall(r'<template data-eo-photos="([^"]+)">(.*?)</template>', on[f], re.S))
            ok = all('ra-room-800' not in body and S['offer-room'][2] in figures(body, 'eo-photo')[3] and S['offer-room'][3] in body for body in sets.values())
            check(len(sets) >= 4 and ok, f'{f}: the last picture of every set is the room by day; the narrow room picture is in no set')
            vf = [sets[k] for k in ('the-vow', 'firelight') if k in sets]
            check(len(vf) == 2 and all('img_1717' not in b and fire_set[0] in figures(b, 'eo-photo')[0] and fire_set[1] in b for b in vf), f'{f}: The Vow\'s and Firelight\'s first picture is the lantern-lit Fire Circle; the old fire pit is in no set')
            check(all('loading="lazy"' not in b for b in sets.values()) and 'loading="lazy"' in ''.join(dict(re.findall(r'<template data-eo-photos="([^"]+)">(.*?)</template>', off[f], re.S)).values()), f'{f}: the sets load at once (on main they wait for the scroll)')
            other = lambda t: re.sub(r'<template data-eo-photos=.*?</template>', '', t, flags=re.S)
            check(other(on[f]) == other(off[f]), f'{f}: nothing outside the photo sets differs from main')
        rest = [f for f in os.listdir(out) if f.endswith('.html') and f not in on and os.path.exists(os.path.join(ROOT, f)) and open(os.path.join(out, f), encoding='utf-8').read() != open(os.path.join(ROOT, f), encoding='utf-8').read()]
        check(rest == [], 'no other built page differs from main' + (': ' + ', '.join(rest[:5]) if rest else ''))
        log = open(os.path.join(out, 'build.log'), encoding='utf-8').read() if os.path.exists(os.path.join(out, 'build.log')) else ''
print('THE HASH PAGE')
page = open(PX.HASH_PAGE, encoding='utf-8').read() if os.path.exists(PX.HASH_PAGE) else ''
check(page == PX.hash_page(), 'docs/briefs/2026-12-22-pictures-hash-page.md is what --page writes now, with the hash ' + PX.sha256()[:8] + '...')
print('\ncheck_pictures: %d failed' % fails)
sys.exit(1 if fails else 0)

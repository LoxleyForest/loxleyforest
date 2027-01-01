#!/usr/bin/env python3
"""The North Georgia elopement guide (/eloping-in-north-georgia, scripts/site/pages/elope_guide.py), checked.

    python3 scripts/site/check_elope_guide.py

Prints the words hash the build prints, and fails (exit 1) when the page breaks a rule it must keep:
  - the page is written, with Tag Manager and the FAQPage schema in its head
  - noindex until Mick's hash names the words; never in sitemap.xml and linked from no root page until then
  - no {{...}} placeholder left at all (Counsel's ship-now edits of 2026-12-10 took the court's page off the page)
  - the word "venue" nowhere (Counsel, 2026-12-10: "Not a wedding venue" is cut, a legal label, not a fact)
  - Counsel's seventeen edits of Dec 10 hold, and its six of Dec 30: no "November 11", no "court's page", no chapel row,
    no Vogel or Unicoi line, no $230 cabin, no "we arrange your officiant", no "paid to appear"; the five rivals dated
    December 30, 2026; the law, the forest page and the blood test December 9; the "paid" line present only when
    PAID_LINE_ON, and then word for word; the word "paid" nowhere else but "paid at the winery" in our own rows
  - no "free", "no fee" or "waived" within reach of "license" (Counsel's bar, C29:38)
  - every row in the price table carries a source link and the day it was read
  - the Scout's four fixes present: "no additional charge", "limited to ten people", "luxury hotel, or B&B near
    Dahlonega", "Up to 4 hours"
  - our four rows are the cards on /elopements as built, word for word
  - with the switch on (a private copy) the three links, llms.txt, the sitemap and noindex move, and nothing else
  - the FAQ schema's questions and answers are the page's visible ones, word for word; no EventVenue anywhere
  - the only link to our own site from the guide's body is /elopements (the Writer: one pointer)
  - no em dash
Standard library only. One line per check; the last line is the verdict.
"""
import html as htmllib
import subprocess
import tempfile
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'site'))
import elope_guide_words as G  # noqa: E402
import ladder2027 as L  # noqa: E402

fails = []


def ok(label):
    print(f'  ok    {label}')


def fail(label):
    fails.append(label)
    print(f'  FAIL  {label}')


def main():
    path = os.path.join(ROOT, G.SLUG + '.html')
    if not os.path.exists(path):
        fail(f'{G.SLUG}.html is not written')
        print('1 failed')
        return 1
    h = open(path, encoding='utf-8').read()
    body = h.split('<main', 1)[-1] if '<main' in h else h
    guide = re.search(r'<!-- ========== The North Georgia elopement guide.*?<section class="lf-sec lf-dark eg-close".*?</section>', h, flags=re.S)
    guide = guide.group(0) if guide else ''
    text = htmllib.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<script.*?</script>', ' ', guide, flags=re.S)))
    print(f'  words sha256: {G.words_sha256()}' + (' (approved)' if G.approved() else " (not yet Mick's)"))

    ok('the page is written') if guide else fail('the guide\'s body is not on the page')
    ok('Tag Manager in the head') if 'GTM-' in h else fail('no Tag Manager')
    ready = G.approved()
    noindex = 'content="noindex, nofollow, noarchive"' in h
    if ready and noindex:
        fail('approved, but still noindex')
    elif not ready and not noindex:
        fail('not yet approved, but indexable')
    else:
        ok('noindex while the words are not yet his' if not ready else 'indexable, approved')
    sitemap = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
    if not ready and G.SLUG in sitemap:
        fail('in sitemap.xml before approval')
    else:
        ok('not in sitemap.xml before approval' if not ready else 'sitemap: the seat adds it on approval')
    linked = [f for f in os.listdir(ROOT) if f.endswith('.html') and f != G.SLUG + '.html' and ('/' + G.SLUG) in open(os.path.join(ROOT, f), encoding='utf-8').read()]
    if not ready and linked:
        fail('linked before approval from: ' + ', '.join(linked))
    else:
        ok('linked from no page before approval' if not ready else f'linked from {len(linked)} page(s)')
    ok('no placeholder left') if '{' not in text else fail('a placeholder left on the page (Counsel\'s edits leave none)')
    ok('the hash page on disk is the one the words make') if os.path.exists(G.HASH_PAGE) and open(G.HASH_PAGE, encoding='utf-8').read() == G.hash_page() else fail('the hash page on disk is not the one the words make: --write')

    venue = re.findall(r'[^.]*\bvenue\b[^.]*\.', text, flags=re.I)
    ok('"venue" nowhere') if not venue else fail('"venue" on the page: ' + ' | '.join(v.strip()[:80] for v in venue))
    # Counsel's seventeen edits (chief docs/briefs/2026-12-10-counsel-guide-ship-now.md, section 4), each held.
    for gone in ['November 11', "court's page", 'Juliette', 'Vogel', 'Unicoi', '$230', 'we arrange your officiant', 'paid to appear', 'Not a wedding',
                 'publishes no wedding rule', '"$2,400 starting price" covers', 'Its pages are undated', 'No affiliation or endorsement']:
        ok(f'gone: "{gone}"') if gone not in text else fail(f'still on the page: "{gone}"')
    for kept in ["The law lines below quote Georgia's code.", "This page quotes Georgia's code, read on December 9, 2026. It is general information, not legal advice.", '"As of July 1, 2003, premarital blood tests are no longer required."',
                 # Counsel's six edits of the second read (chief docs/briefs/2026-12-30-counsel-guide.md)
                 'The published prices we read run from', 'the all-inclusive with "up to ten guests", "Hair & Make-Up" and "Two nights', 'its all-inclusive page',
                 'Each of our four is for the two of you and up to six guests. The treehouse sleeps four comfortably, six in all. Each comes with', 'Ours are for the two of you and up to six; the treehouse sleeps four comfortably, six in all.',
                 'For your own license, ask the court.', 'Ask the probate court what a license costs.',
                 "the site Georgia's probate judges' council lists for it", 'For the license price, ask the probate court.', 'Ask the court when it issues licenses.',
                 'on its marriage license page read December 9, 2026:', 'permits page, read December 9, 2026, does not mention weddings',
                 'ask what the price covers, and where you will sleep.', 'Only the castle can confirm its prices.', "That's us. You stay with us,"]:
        ok(f'reads: "{kept}"') if kept in text else fail(f'missing Counsel\'s words: "{kept}"')
    # Mick, 2026-12-30: "we're a suspended treehouse". The cabin is someone else's, and ours says so by name.
    heads = [htmllib.unescape(x) for x in re.findall(r'<h3 class="lf-h3">(.*?)</h3>', guide)]
    ok('way 4 is a rented cabin, way 5 is Loxley Forest by name, a suspended treehouse') if len(heads) == 5 and heads[3].startswith('4. A rented cabin,') and heads[4] == '5. Loxley Forest, a treehouse suspended 60 feet in the canopy' else fail('the headings of ways 4 and 5: ' + ' | '.join(heads[3:]))
    limits = re.findall(r'(.{0,28})Amicalola Falls Lodge limits the wedding party to ten people', text)
    ok('the ten-person limit is said of an outdoor ceremony, all %d times' % len(limits)) if len(limits) == 3 and all(x.endswith('For an outdoor ceremony, ') for x in limits) else fail('the ten-person limit stands without "For an outdoor ceremony,"')
    rivals_read = [r[5] for r in G.WORDS['rivals']]
    ok(f'{len(rivals_read)} rival rows, every one read December 30, 2026') if len(rivals_read) == 5 and set(rivals_read) == {'December 30, 2026'} else fail('a rival row is not dated December 30, 2026: ' + ', '.join(rivals_read))
    n30, n9 = text.count('linked, read on December 30, 2026'), text.count('December 9, 2026')
    ok('the cost lead and the closing carry December 30; December 9 stands three times, on the law note, the forest page and the blood test') if n30 == 2 and n9 == 3 else fail(f'read dates: December 30 in {n30} of 2 lines, December 9 {n9} times, not 3')
    paid = G.PAID_LINE in text
    # The cards say a tasting is "paid at the winery": that one phrase, and only inside our own rows, may say paid.
    winery = ', paid at the winery.'
    unpaid = text.lower().replace(winery, '.')
    n_card = sum(r[2].count(winery) for r in G.our_rows())
    ok(f'"paid at the winery" stands only in our own rows ({n_card})') if text.count(winery) == n_card else fail('"paid at the winery" outside our own rows')
    if G.PAID_LINE_ON:
        ok('the "paid" line is on, word for word') if paid and G.WORDS['close'][1].endswith(G.PAID_LINE) else fail('PAID_LINE_ON but the line is not on the page word for word')
    else:
        ok('the "paid" line is off until Mick confirms the fact') if not paid and 'paid' not in unpaid else fail('a "paid" line on the page without Mick\'s confirmation')
    near = [m.group(0) for m in re.finditer(r'.{0,60}\blicen[cs]e\b.{0,60}', text, flags=re.I) if re.search(r'\bfree\b|no fee|waived', m.group(0), flags=re.I)]
    ok('no free, no fee or waived near license') if not near else fail('near license: ' + near[0])
    for s in ['no additional charge', 'limited to ten people', 'luxury hotel, or B&B near Dahlonega', 'Up to 4 hours']:
        ok(f'the Scout\'s fix: "{s}"') if s in text else fail(f'missing the Scout\'s fix "{s}"')

    tbody = re.search(r'<tbody>(.*?)</tbody>', guide, flags=re.S)
    rows = re.findall(r'<tr(?: class="is-ours")?>(.*?)</tr>', tbody.group(1) if tbody else '', flags=re.S)
    bad = [r for r in rows if not re.search(r'<a href="[^"]+"', r) or not re.search(r'2026|the card today', r)]
    ok(f'{len(rows)} rows, each with a source link and its read day') if rows and not bad else fail(f'{len(bad)} row(s) without a source or a read day')
    # Our rows against the LIVE cards as /elopements prints them, line for line, not against the module they come from.
    ours = {r[0].replace('Loxley Forest, ', ''): r for r in G.our_rows()}
    e = open(os.path.join(ROOT, 'elopements.html'), encoding='utf-8').read()
    cards = [a for a in re.findall(r'<article class="lf-pkg.*?</article>', e, flags=re.S)]
    plain = lambda s: re.sub(r'\s+', ' ', htmllib.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
    seen = 0
    for a in cards:
        name = plain(re.search(r'<h3[^>]*>(.*?)</h3>', a, flags=re.S).group(1))
        if name not in ours:
            fail('a card on /elopements the guide does not have: ' + name)
            continue
        seen += 1
        lis = [plain(x) for x in re.findall(r'<li[^>]*>(.*?)</li>', a, flags=re.S)]
        want = ' '.join(x.rstrip('.') + '.' for x in lis)
        price = re.search(r'\$[\d,]+', plain(a)).group(0)
        ok(f'{name}: the row is the live card, {price} and its {len(lis)} lines, word for word') if ours[name][2].startswith(want) and plain(a).find(ours[name][2][len(want):].strip()) >= 0 and ours[name][1].startswith(price + ' plus tax') else fail(f'{name}: the row is not the live card\n        row  {ours[name][2]}\n        card {want}')
        ok(f'{name}: that row is on the page') if any(plain(x).find(ours[name][2]) >= 0 for x in rows) else fail(f'{name}: its row is not on the page')
    ok('four cards, four rows, in the page\'s table') if seen == 4 and len(rows) == 9 else fail(f'{seen} cards matched, {len(rows)} rows')
    cakes = {n: 'cake' in r[2] for n, r in ours.items()}
    ok('Firelight has no cake, the other three have one') if cakes == {'Firelight': False, 'The Vow': True, 'The Crossing': True, 'The Falls': True} else fail('cakes: ' + str(cakes))
    old = [x for x in ['The Morning After', 'champagne', '$6,500', '$4,500', '$3,750', 'October 2027'] if x in text]
    # $2,500 is a photographer's price; it must never stand beside our name
    ok('no old name, price or champagne of ours') if not old and not re.search(r'Firelight[^.]{0,30}\$2,500', text) else fail('old words: ' + ', '.join(old))

    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, flags=re.S)
    schemas = [json.loads(s.replace('<\\/', '</')) for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, flags=re.S)]
    faqs = [s for s in schemas if s.get('@type') == 'FAQPage']
    visible = re.findall(r'<details class="lf-faq__item"><summary>(.*?)</summary><p>(.*?)</p></details>', guide, flags=re.S)
    visible = [(htmllib.unescape(q), htmllib.unescape(a)) for q, a in visible]
    if faqs and [(x['name'], x['acceptedAnswer']['text']) for x in faqs[0]['mainEntity']] == visible and len(visible) == len(G.WORDS['faq']):
        ok(f'the FAQ schema is the page\'s {len(visible)} questions, word for word')
    else:
        fail('the FAQ schema and the visible questions differ')
    ok('no EventVenue') if 'EventVenue' not in h else fail('EventVenue on the page')
    internal = sorted(set(re.findall(r'href="(/[^"#]*)', guide)))
    ok('the body\'s one pointer to our site is /elopements') if internal == ['/elopements'] else fail('internal links in the body: ' + ', '.join(internal))
    ok('no em dash') if '—' not in text else fail('an em dash on the page')

    # THE SAME YES: in a private copy with the switch on, the links stand, noindex is off, and nothing else moves.
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, 'site')
        p = subprocess.run(['sh', os.path.join(ROOT, 'scripts', 'site', 'preview_copy.sh'), out, 'LF_PREVIEW_GUIDE=1'], capture_output=True, text=True)
        ok('the preview copy builds') if p.returncode == 0 else fail('the preview copy does not build: ' + p.stdout[-300:])
        if p.returncode == 0:
            rd = lambda root, f: open(os.path.join(root, f), encoding='utf-8').read()
            names = [f for f in os.listdir(out) if f.endswith(('.html', '.txt', '.xml'))]
            differ = sorted(f for f in names if not os.path.exists(os.path.join(ROOT, f)) or rd(out, f) != rd(ROOT, f))
            want = [] if G.approved() else sorted([G.SLUG + '.html', 'llms.txt', 'sitemap.xml'] + list(G.LINKS))
            ok('on: ' + (', '.join(want) or 'nothing') + ' change, and no other page') if differ == want else fail('on, these change: ' + ', '.join(differ))
            for f in G.LINKS:
                ok(f'on: {f} links to it once, "{G.LINK_WORDS}"') if len(re.findall(r'href="/%s"' % G.SLUG, rd(out, f))) == 1 and G.LINK_WORDS in rd(out, f) else fail(f'on: {f} does not carry the link once')
            ok('on: one line in llms.txt, one entry in the sitemap, no noindex on the page') if rd(out, 'llms.txt').count(G.LLMS_LINE) == 1 and rd(out, 'sitemap.xml').count('/' + G.SLUG + '<') == 1 and 'noindex' not in rd(out, G.SLUG + '.html') else fail('on: llms.txt, the sitemap or noindex is not as it should be')
            again = subprocess.run(['python3', 'scripts/site/build_v2.py'], cwd=out, env=dict(os.environ, LF_PREVIEW_GUIDE='1'), capture_output=True, text=True)
            ok('on, built twice: still one of each') if again.returncode == 0 and rd(out, 'llms.txt').count(G.LLMS_LINE) == 1 and rd(out, 'sitemap.xml').count('/' + G.SLUG + '<') == 1 else fail('a second build doubles a line')

    print(f'{len(fails)} failed')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())

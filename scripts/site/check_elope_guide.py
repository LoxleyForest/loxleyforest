#!/usr/bin/env python3
"""The North Georgia elopement guide (/eloping-in-north-georgia, scripts/site/pages/elope_guide.py), checked.

    python3 scripts/site/check_elope_guide.py

Prints the words hash the build prints, and fails (exit 1) when the page breaks a rule it must keep:
  - the page is written, with Tag Manager and the FAQPage schema in its head
  - noindex until Mick's hash names the words; never in sitemap.xml and linked from no root page until then
  - no {{...}} placeholder left at all (Counsel's ship-now edits of 2026-12-10 took the court's page off the page)
  - the word "venue" nowhere (Counsel, 2026-12-10: "Not a wedding venue" is cut, a legal label, not a fact)
  - Counsel's seventeen edits hold: no "November 11", no "court's page", no chapel row, no Vogel or Unicoi line, no
    $230 cabin, no "we arrange your officiant", no "paid to appear"; the five rivals dated December 9, 2026; the
    blood test dated; the "paid" line present only when PAID_LINE_ON, and then word for word
  - no "free", "no fee" or "waived" within reach of "license" (Counsel's bar, C29:38)
  - every row in the price table carries a source link and the day it was read
  - the Scout's four fixes present: "no additional charge", "limited to ten people", "luxury hotel, or B&B near
    Dahlonega", "Up to 4 hours"
  - our four rows read the elopements page's cards (Firelight's with no cake), so they cannot drift
  - the FAQ schema's questions and answers are the page's visible ones, word for word; no EventVenue anywhere
  - the only link to our own site from the guide's body is /elopements (the Writer: one pointer)
  - no em dash
Standard library only. One line per check; the last line is the verdict.
"""
import html as htmllib
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'site'))
import build_v2 as B  # noqa: E402

spec = importlib.util.spec_from_file_location('lfpage_elope_guide_check', os.path.join(ROOT, 'scripts', 'site', 'pages', 'elope_guide.py'))
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)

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
    print(f'  words sha256: {G.words_sha256()}' + (' (approved)' if G.ready() else " (not yet Mick's)"))

    ok('the page is written') if guide else fail('the guide\'s body is not on the page')
    ok('Tag Manager in the head') if 'GTM-' in h else fail('no Tag Manager')
    ready = G.ready()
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
    n = G.placeholders()
    ok('no placeholder left') if n == 0 and '{{' not in text else fail(f'{n} placeholder(s) left (Counsel\'s edits leave none)')

    venue = re.findall(r'[^.]*\bvenue\b[^.]*\.', text, flags=re.I)
    ok('"venue" nowhere') if not venue else fail('"venue" on the page: ' + ' | '.join(v.strip()[:80] for v in venue))
    # Counsel's seventeen edits (chief docs/briefs/2026-12-10-counsel-guide-ship-now.md, section 4), each held.
    for gone in ['November 11', "court's page", 'Juliette', 'Vogel', 'Unicoi', '$230', 'we arrange your officiant', 'paid to appear', 'Not a wedding',
                 'publishes no wedding rule', '"$2,400 starting price" covers', 'Its pages are undated']:
        ok(f'gone: "{gone}"') if gone not in text else fail(f'still on the page: "{gone}"')
    for kept in ['read on December 9, 2026', 'For your own license, ask the court.', 'Ask the probate court what a license costs.',
                 "the site Georgia's probate judges' council lists for it", 'For the license price, ask the probate court.', 'Ask the court when it issues licenses.',
                 'on its marriage license page read December 9, 2026:', 'permits page, read December 9, 2026, does not mention weddings',
                 'ask what the price covers, and where you will sleep.', 'Only the castle can confirm its prices.', "That's us. You stay with us,"]:
        ok(f'reads: "{kept}"') if kept in text else fail(f'missing Counsel\'s words: "{kept}"')
    rivals_read = [r[5] for r in G.WORDS['rivals']]
    ok(f'{len(rivals_read)} rival rows, every one read December 9, 2026') if rivals_read and all(d == 'December 9, 2026' for d in rivals_read) else fail('a rival row is not dated December 9, 2026: ' + ', '.join(rivals_read))
    paid = G.PAID_LINE in text
    if G.PAID_LINE_ON:
        ok('the "paid" line is on, word for word') if paid and G.WORDS['close'][1].endswith(G.PAID_LINE) else fail('PAID_LINE_ON but the line is not on the page word for word')
    else:
        ok('the "paid" line is off until Mick confirms the fact') if not paid and 'paid' not in text.lower() else fail('a "paid" line on the page without Mick\'s confirmation')
    near = [m.group(0) for m in re.finditer(r'.{0,60}\blicen[cs]e\b.{0,60}', text, flags=re.I) if re.search(r'\bfree\b|no fee|waived', m.group(0), flags=re.I)]
    ok('no free, no fee or waived near license') if not near else fail('near license: ' + near[0])
    for s in ['no additional charge', 'limited to ten people', 'luxury hotel, or B&B near Dahlonega', 'Up to 4 hours']:
        ok(f'the Scout\'s fix: "{s}"') if s in text else fail(f'missing the Scout\'s fix "{s}"')

    tbody = re.search(r'<tbody>(.*?)</tbody>', guide, flags=re.S)
    rows = re.findall(r'<tr(?: class="is-ours")?>(.*?)</tr>', tbody.group(1) if tbody else '', flags=re.S)
    bad = [r for r in rows if not re.search(r'<a href="[^"]+"', r) or not re.search(r'2026|the card today', r)]
    ok(f'{len(rows)} rows, each with a source link and its read day') if rows and not bad else fail(f'{len(bad)} row(s) without a source or a read day')
    ours = G.our_rows()
    fire = [r for r in ours if 'Firelight' in r[0]]
    if fire and 'cake' not in fire[0][2] and 'The Morning After' in fire[0][2] and sum('cake' in r[2] for r in ours) == 3:
        ok('our rows read the cards: Firelight without the cake, the other three with it')
    else:
        fail('our rows do not read the cards as they stand')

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

    print(f'{len(fails)} failed')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""The North Georgia elopement guide (/eloping-in-north-georgia, scripts/site/pages/elope_guide.py), checked.

    python3 scripts/site/check_elope_guide.py

Prints the words hash the build prints, and fails (exit 1) when the page breaks a rule it must keep:
  - the page is written, with Tag Manager and the FAQPage schema in its head
  - noindex until Mick's hash names the words; never in sitemap.xml and linked from no root page until then
  - no {{...}} placeholder left when the page is called ready (the court's live read dates it)
  - the word "venue" nowhere but in Counsel's one sentence, "Not a wedding venue"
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
    if ready and n:
        fail(f'{n} placeholder(s) in approved words')
    else:
        ok(f'{n} placeholder(s) still to fill (the court\'s live read)' if n else 'no placeholder left')

    venue = re.findall(r'[^.]*\bvenue\b[^.]*\.', text, flags=re.I)
    if all('Not a wedding venue' in v for v in venue) and len(venue) <= 1:
        ok('"venue" only in Counsel\'s one sentence' if venue else '"venue" nowhere')
    else:
        fail('"venue" elsewhere: ' + ' | '.join(v.strip()[:80] for v in venue))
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

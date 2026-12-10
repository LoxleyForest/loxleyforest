"""/eloping-in-north-georgia: the North Georgia elopement guide, a fair comparison of five ways to elope,
with each rival's published price linked and dated, Georgia's license law in its own words, and our four
packages read from the elopements page's own cards (pages/elopements.py), so they cannot drift.

Built dark on branch elopement-guide for the Chief's Founding Year route of 2026-12-04 ("named by AI":
engines cite a company's own site most; put the facts on our own domain). The words are the Writer's
draft of 2026-11-11 (chief docs/briefs/2026-11-11-engine-writer-guide.md) with the Scout's four fixes
and its closed gaps (chief docs/briefs/2026-11-11-engine-scout-gaps.md), verbatim where the Writer
wrote them. The Morning After line is the Writer's re-cut of 2026-12-04 (Firelight carries no cake since 2026-12-02).
Nothing goes live without Mick's yes by the hash words_sha256() prints at build: until APPROVED_SHA256
names it the page is noindex, in no nav, no sitemap and linked from nowhere.

Counsel's ship-now edits of 2026-12-10 (chief docs/briefs/2026-12-10-counsel-guide-ship-now.md, section 4,
seventeen of them, applied by the Chief's route under Mick's standing term W1, build first, approve after)
made the page need no attorney and no court call: every legal line is the code's words, the judges'
council's or the Supreme Court's, and each points the couple to the court; no court-page placeholder is
left; "Not a wedding venue" is cut (a legal label, not a fact; the page never says "venue"); the chapel row
and the two lines Counsel could not re-read are cut; the five rivals' quotes were re-read word for word on
December 9, 2026 and are dated so. Still open: Mick's yes by the hash, and one fact his alone, whether any
business named here paid, was paid or has a deal with the house: until he confirms, the "paid" line is off
(PAID_LINE_ON); on his yes it returns as PAID_LINE, a one-line change. Every rival quote is re-read on its
own page the day it publishes.
"""
import hashlib
import html
import json
import os
import sys

import build_v2 as B

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'eloping-in-north-georgia'
URL = B.SITE + '/' + SLUG
APPROVED_SHA256 = None   # Mick's yes names the hash the build prints; until then the page is noindex and dark
READ = 'December 9, 2026'   # the day Counsel re-read every rival's page, word for word (23:11 ET); re-read and re-dated on publish day
# Whether any business named here paid, was paid or has a deal with the house is Mick's fact alone (Counsel, section 3).
# Off until he confirms it; on his yes, PAID_LINE_ON = True puts the sentence back, word for word.
PAID_LINE = 'No business named here paid to be listed, and we have no deal with any of them.'
PAID_LINE_ON = False

WORDS = {
    'title': 'Eloping in North Georgia: Costs, Places, License | Loxley Forest',
    'meta': "Five ways to elope in north Georgia, from a state park to a private treehouse, with each published price linked and dated, and what Georgia's license law says.",
    'eyebrow': 'A plain guide',
    'h1': 'Eloping in North Georgia',
    'h1_em': 'a plain guide',
    'intro_1': ('You can elope in north Georgia at a state park, a chapel, a castle, a rented cabin, or a private treehouse like ours. '
                'Published prices, read on December 9, 2026, run from an outdoor ceremony at Amicalola Falls Lodge "at no additional charge with prior approval" '
                'to $10,500 plus tax for our three-night package.'),
    'intro_2': 'Loxley Forest wrote this guide and sells packages in it.',
    'cost_h': 'What it costs',
    'cost_lead': 'Prices as each business published them, linked, read on December 9, 2026. Ask them before you book.',
    'cost_cols': ['Option', 'Published price', 'What it includes, in their words', 'Source', 'Read'],
    # (option, price, includes, source url, source label, read day). Each rival's words are the Scout's exact quotes
    # of 2026-11-11, re-read word for word by Counsel on 2026-12-09 (all 21 strings matched). The Juliette Chapel row
    # is cut (Counsel, edit 4): its WeddingWire listing refused the workshop (403) and could not be re-read; it returns
    # only when a browser read on publish day matches both quotes.
    'rivals': [
        ['Amicalola Falls Lodge', '"at no additional charge with prior approval"', 'An outdoor ceremony; the wedding party "limited to ten people"',
         'https://www.amicalolafallslodge.com/wedding-venues/', 'amicalolafallslodge.com', READ],
        ['Cavender Castle, near Dahlonega', '"$695" / "$1595" / "$2295"; all-inclusive "Starting at $4495"',
         '"The couple, and up to four guests" / "up to ten guests" / "up to 25 guests"; the all-inclusive with "Two nights lodging at luxury hotel, or B&B near Dahlonega for the couple". Only the castle can confirm its prices.',
         'https://cavendercastle.com/cheap-elopement-packages/', 'cavendercastle.com', READ],
        ['Ceremonies by Ben, officiant, Blairsville', '"Starts at $250."', '"a 10- 15 minute quick ceremony for just the two of you"',
         'https://gazelle-grasshopper-9fbk.squarespace.com/north-georgia-wedding-officiant-services', 'Its own page', READ],
        ['North Georgia Adventure Photography, on Airbnb Services', '"Starting $2,500"', '"Up to 4 hours of photography coverage"',
         'https://www.airbnb.com/services/7226104', 'airbnb.com', READ],
        ['Peak Memories Photography', '"Prices start at $3800" / "$4800" / "$6100"', '"4 hours of coverage", "One location" / "8 hours of coverage" / "12+ hours of coverage"',
         'https://peakmemoriesphotography.com/services', 'peakmemoriesphotography.com', READ],
    ],
    # The Writer's re-cut of 2026-12-04 (chief docs/drafts/2026-12-04-founding-year-page-words.md, section 3): Firelight
    # carries no cake since 2026-12-02.
    'after_table': ('Each of our four is for the two of you and up to six guests, and each comes with The Morning After: champagne brunch carried across the bridge. '
                    'The Vow, The Crossing and The Falls add a small cake. Ours are plus tax. For anyone else\'s, ask whether tax is in.'),
    'law_h': 'The marriage license in Georgia',
    'law_lead': "The law lines below quote Georgia's code. For your own license, ask the court.",
    'law': [
        ['Who issues it.', 'The statute says marriage licenses "shall be issued only by the judge of the probate court or his clerk" (O.C.G.A. § 19-3-30(a)).'],
        ['Where.', 'The statute says that if one of you is a Georgia resident, "the license may be issued in any county of this state" (§ 19-3-30(b)(2)). '
                   'The statute says that if neither of you is a Georgia resident, "the license shall be issued in the county in which the ceremony is to be performed" (§ 19-3-30(b)(2)). Loxley Forest is in Lumpkin County.'],
        ['What you swear and bring.', 'The statute says the application is "verified by oath of the applicants" (§ 19-3-33(a)), and "The judge shall require all applicants to furnish the court with documentary evidence of proof of age" (§ 19-3-36). Ask the court what else to bring.'],
        ['Cost.', "Ask the probate court what a license costs. Lumpkin County's court is at lumpkincounty.gov/218/Probate-Court, the site Georgia's probate judges' council lists for it."],
    ],
    'law_note': "This page quotes Georgia's code, read on December 9, 2026. It is general information, not legal advice. For your own situation, ask the court or a lawyer.",
    'ways_h': 'Five ways to do it',
    'ways': [
        ['A state park or a park lodge, on your own',
         'Amicalola Falls Lodge publishes an outdoor ceremony "at no additional charge with prior approval." The Chattahoochee-Oconee National Forest\'s permits page, read December 9, 2026, does not mention weddings and says to "contact the local district."',
         'the place itself can cost nothing.', 'you find the officiant, the photographer and the bed yourselves, in a public place.'],
        ['A chapel', '', 'a roof if it rains, and a set place and time.', 'ask what the price covers, and where you will sleep.'],
        ['An all-in package at a hotel or castle', '', 'one booking, and room for up to 25 guests at the castle.',
         'the castle\'s all-inclusive puts your nights at a "luxury hotel, or B&B near Dahlonega," so you marry in one place and sleep in another.'],
        ['A cabin, with a traveling officiant and photographer', '', 'you choose every person.',
         'three or four bookings to line up. An officiant from $250 and a photographer from $2,500 come on top of the cabin. Ask the owner, in writing, whether a ceremony is allowed.'],
        ['A private treehouse stay', "That's us. You stay with us, and your ceremony is part of your stay.",
         'you marry where you sleep, and the rest is in one price, plus tax.', ''],
    ],
    'way5_walk': 'You park, walk five to ten minutes through the forest, and cross a hundred feet of suspended bridge to a treehouse 60 feet up. That bridge is the front door. In The Vow, it can be your aisle.',
    'way5_wrong_h': 'We are the wrong choice for:',
    'way5_wrong': [
        'More than six guests. Each package is for the two of you and up to six.',
        'A reception. Nothing here is built for one.',
        'A tight budget. Firelight is $2,500 plus tax, Monday to Thursday. A park ceremony with an officiant alone costs less.',   # the Writer's re-cut of 2026-12-05 (Sunday a weekend night)
        'A fear of heights. Firelight\'s vows are on the forest floor, but the bed is across the bridge.',
    ],
    'way5_link': 'Our packages, and the form to ask about a date, are at',
    'way5_link_text': 'loxleyforest.com/elopements',
    'faq_h': 'Questions couples ask',
    'faq': [
        ['How much does it cost to elope in Georgia?', 'In what we read: officiants from $250, photographers from $2,500, and packages with a stay from $2,500 plus tax. For the license price, ask the probate court.'],
        ['Where can we elope in north Georgia?', 'A state park, a chapel, a castle, a rented cabin, or a private stay like ours. See the five ways above.'],
        ['Can we get married the same day we get the license?', 'The statute says a license "may be issued immediately and without any waiting period" (§ 19-3-35). Ask the court when it issues licenses.'],
        ['Do we need a blood test?', 'Georgia\'s probate judges\' council says, on its marriage license page read December 9, 2026: "As of July 1, 2003, premarital blood tests are no longer required."'],
        ['Can a friend marry us?', 'The statute says the license is directed to officials it names, among them judges and magistrates, and to a "minister, or other person of any religious society or sect authorized by the rules of such society to perform the marriage ceremony" (§ 19-3-30(c)). Whether your friend fits those words is a question for the court or a lawyer.'],
        ['Can same-sex couples elope in Georgia?', 'The Supreme Court says: "The Court, in this decision, holds same-sex couples may exercise the fundamental right to marry in all States." (Obergefell v. Hodges, 576 U.S. 644 (2015)).'],
        ['Can our family come?', 'Amicalola Falls Lodge limits the wedding party to ten people. Cavender Castle\'s tiers go to 25 guests. Ours are for the two of you and up to six.'],
        ['Will you get the license for us?', 'No. Your license is yours: we do not handle licenses and cannot get one for you.'],
    ],
    'close': [
        'Prices as each business published them, linked, read on December 9, 2026. Ask them before you book.',
        # "No one paid to appear." is cut (Counsel, edit 17) until Mick confirms the fact; then PAID_LINE, on his yes.
        'Loxley Forest wrote this guide and sells packages in it.' + (' ' + PAID_LINE if PAID_LINE_ON else ''),
        'Names belong to their owners, used only to compare. No affiliation or endorsement.',
    ],
}


def _elopements():
    """The elopements page module, so our four rows are the cards' own words and can never drift."""
    import importlib.util
    spec = importlib.util.spec_from_file_location('lfpage_elopements_for_guide', os.path.join(HERE, 'elopements.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def our_rows():
    """(option, price, includes, url, label, read) for the four cards, in the page's own order, the gifts included."""
    e = _elopements()
    rows = []
    for name, price, when, lead, items, close, *_ in e.ordered_packages() if hasattr(e, 'ordered_packages') else e.PACKAGES:
        gift = e.GIFTS_FIRELIGHT if name == e.FIRELIGHT_NAME else e.GIFTS
        lines = ([lead + ':'] if lead else []) + list(items) + [gift] + ([close] if isinstance(close, str) else list(close or []))
        # Firelight's price cell carries both prices (the Writer, 2026-12-04, spec 23.1), read from the card's constants.
        cell = (f'{e.FIRELIGHT_PRICE} plus tax {e.FIRELIGHT_WEEKDAYS}; {e.FIRELIGHT_WEEKEND_PRICE} plus tax {e.FIRELIGHT_WEEKEND}'
                if name == e.FIRELIGHT_NAME else price + ' plus tax')
        rows.append(['Loxley Forest, ' + name, cell, ' '.join(lines), '/elopements', 'loxleyforest.com/elopements', 'the card today'])
    w = e.WATERFALL
    rows.append(['Loxley Forest, ' + e.WATERFALL_NAME, w['price'] + ' plus tax',
                 ' '.join([w['about'], w['lead'] + ':'] + list(w['items']) + [e.GIFTS, w['close']]), '/elopements', 'loxleyforest.com/elopements', 'the card today'])
    return rows


def words_sha256():
    """The hash Mick's approval names: WORDS and our four rows (the cards' words ride in it, so a card change
    asks for his yes again), as canonical JSON."""
    return hashlib.sha256(json.dumps({'words': WORDS, 'ours': our_rows()}, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def placeholders():
    return json.dumps(WORDS, ensure_ascii=False).count('{{')


def ready():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == words_sha256() and placeholders() == 0


def esc(s):
    return html.escape(s, quote=False)


def attr(s):
    return html.escape(s, quote=True)


def faq_schema():
    data = {'@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in WORDS['faq']]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + '</script>'


def row_html(r, ours=False):
    option, price, includes, url, label, read = r
    link = (f'<a href="{attr(url)}">{esc(label)}</a>' if ours
            else f'<a href="{attr(url)}" rel="nofollow noopener" target="_blank">{esc(label)}</a>')
    cols = WORDS['cost_cols']
    return (f'<tr{" class=\"is-ours\"" if ours else ""}><td data-label="{attr(cols[0])}"><b>{esc(option)}</b></td><td data-label="{attr(cols[1])}">{esc(price)}</td>'
            f'<td data-label="{attr(cols[2])}">{esc(includes)}</td><td data-label="{attr(cols[3])}">{link}</td><td data-label="{attr(cols[4])}">{esc(read)}</td></tr>')


def page_guide():
    w = WORDS
    head, gtm = sys.modules['lfpage_gift'].head_for(w['title'], w['meta'], URL, noindex=not ready())
    head = head.replace('</head>', '  ' + faq_schema() + '\n</head>', 1)
    rows = ''.join(row_html(r) for r in w['rivals']) + ''.join(row_html(r, ours=True) for r in our_rows())
    law = ''.join(f'<li><b>{esc(h)}</b> {esc(t)}</li>' for h, t in w['law'])
    ways = ''
    for i, (title, text, good, harder) in enumerate(w['ways'], 1):
        extra = ''
        if i == 5:
            extra = (f'<p>{esc(w["way5_walk"])}</p>'
                     f'<p class="eg-wrong-h"><b>{esc(w["way5_wrong_h"])}</b></p><ul class="lf-acorns">' + ''.join(f'<li>{esc(x)}</li>' for x in w['way5_wrong']) + '</ul>'
                     f'<p>{esc(w["way5_link"])} <a href="/elopements">{esc(w["way5_link_text"])}</a>.</p>')
        ways += (f'<article class="eg-way"><h3 class="lf-h3">{i}. {esc(title)}</h3>'
                 + (f'<p>{esc(text)}</p>' if text else '')
                 + (f'<p><b>Good:</b> {esc(good)}</p>' if good else '')
                 + (f'<p><b>Harder:</b> {esc(harder)}</p>' if harder else '')
                 + extra + '</article>')
    faq = ''.join(f'<details class="lf-faq__item"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in w['faq'])
    photo = B.pic('aerial-bridge', 'From above: the hundred-foot rope bridge through the canopy at golden hour', '(min-width: 900px) 50vw, 100vw')
    body = f'''
    <!-- ========== The North Georgia elopement guide, scripts/site/pages/elope_guide.py; the words by hash ========== -->
    <section class="lf-sec lf-dark eg-top" aria-labelledby="eg-h1">
      <div class="lf-wrap">
        <p class="lf-eyebrow">{esc(w["eyebrow"])}</p>
        <h1 class="lf-h1" id="eg-h1">{esc(w["h1"])} <em>{esc(w["h1_em"])}</em></h1>
        <p class="lf-lead">{esc(w["intro_1"])}</p>
        <p class="lf-lead eg-disclose">{esc(w["intro_2"])}</p>
      </div>
    </section>

    <section class="lf-sec lf-light" aria-labelledby="eg-cost-h">
      <div class="lf-wrap">
        <p class="lf-eyebrow lf-rise">{esc(w["cost_h"])}</p>
        <h2 class="lf-h2 lf-rise" id="eg-cost-h">{esc(w["cost_h"])}</h2>
        <p class="lf-lead lf-rise">{esc(w["cost_lead"])}</p>
        <div class="eg-tablewrap lf-rise"><table class="eg-table"><thead><tr>{''.join(f'<th scope="col">{esc(c)}</th>' for c in w["cost_cols"])}</tr></thead><tbody>{rows}</tbody></table></div>
        <p class="lf-body lf-rise">{esc(w["after_table"])}</p>
      </div>
    </section>

    <section class="lf-sec lf-parch" aria-labelledby="eg-law-h">
      <div class="lf-wrap">
        <p class="lf-eyebrow lf-rise">Georgia law</p>
        <h2 class="lf-h2 lf-rise" id="eg-law-h">{esc(w["law_h"])}</h2>
        <p class="lf-lead lf-rise">{esc(w["law_lead"])}</p>
        <ul class="lf-acorns eg-law lf-rise">{law}</ul>
        <p class="lf-body eg-note lf-rise">{esc(w["law_note"])}</p>
      </div>
    </section>

    <section class="lf-sec lf-light" aria-labelledby="eg-ways-h">
      <div class="lf-wrap lf-split">
        <div>
          <p class="lf-eyebrow lf-rise">{esc(w["ways_h"])}</p>
          <h2 class="lf-h2 lf-rise" id="eg-ways-h">{esc(w["ways_h"])}</h2>
          <div class="eg-ways lf-rise">{ways}</div>
        </div>
        <figure class="lf-photo lf-photo--tall lf-rise">{photo}</figure>
      </div>
    </section>

    <section class="lf-sec lf-parch" aria-labelledby="eg-faq-h">
      <div class="lf-wrap lf-faq">
        <p class="lf-eyebrow lf-rise">Questions</p>
        <h2 class="lf-h2 lf-rise" id="eg-faq-h">{esc(w["faq_h"])}</h2>
        <div class="lf-faq__list lf-rise">{faq}</div>
      </div>
    </section>

    <section class="lf-sec lf-dark eg-close" aria-label="About this guide">
      <div class="lf-wrap">{''.join(f'<p class="lf-body">{esc(x)}</p>' for x in w["close"])}</div>
    </section>
'''
    return SLUG + '.html', head, gtm, body, '/book', False


print(f"elopement guide: words sha256 {words_sha256()} ({'approved' if ready() else 'not yet Mick\'s'})"
      + (f'; {placeholders()} placeholder(s) still to fill' if placeholders() else ''))
PAGES = [page_guide]

CSS = '''
.eg-top { padding-top: calc(var(--hdr-h) + clamp(40px, 7vw, 80px)); }
.eg-top .lf-h1 { font-size: clamp(2.4rem, 7vw, 4rem); }
.eg-top .lf-h1 em { font-style: italic; }
.eg-disclose { opacity: .78; }
.eg-tablewrap { margin: 24px 0 20px; overflow-x: auto; }
.eg-table { width: 100%; border-collapse: collapse; font-size: 1rem; line-height: 1.45; }
.eg-table th, .eg-table td { text-align: left; vertical-align: top; padding: 12px 14px 12px 0; border-bottom: 1px solid rgba(61, 50, 40, 0.16); }
.eg-table th { font-family: 'Inter', sans-serif; font-size: .78rem; letter-spacing: .14em; text-transform: uppercase; color: var(--forest-deep, #1a2e1a); }
.eg-table tr.is-ours td { background: rgba(196, 162, 101, 0.08); }
.eg-table a { color: inherit; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
@media (max-width: 767px) {
  .eg-table thead { display: none; }
  .eg-table tr { display: block; padding: 14px 0; border-bottom: 1px solid rgba(61, 50, 40, 0.16); }
  .eg-table td { display: block; border: 0; padding: 4px 0; }
  .eg-table td::before { content: attr(data-label); display: block; font-family: 'Inter', sans-serif; font-size: .72rem; letter-spacing: .12em; text-transform: uppercase; opacity: .7; margin-top: 6px; }
  .eg-table tr.is-ours td { background: none; }
  .eg-table tr.is-ours { background: rgba(196, 162, 101, 0.1); padding-left: 10px; padding-right: 10px; }
}
.eg-law li { margin-bottom: 12px; }
.eg-note { margin-top: 18px; font-size: .98rem; opacity: .85; }
.eg-ways { display: grid; gap: 26px; }
.eg-way p { margin: 8px 0 0; }
.eg-way .lf-acorns { margin: 10px 0 12px; }
.eg-wrong-h { margin-top: 14px; }
.eg-close .lf-body { opacity: .8; font-size: .98rem; margin: 6px 0; }
'''

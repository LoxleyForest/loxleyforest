"""THE NORTH GEORGIA ELOPEMENT GUIDE: its words, its four rows of ours, its links, and its switch (branch elopement-guide).
The page is scripts/site/pages/elope_guide.py, which only lays this out. /eloping-in-north-georgia.

THE WORDS are the Writer's of 2026-12-30 (chief docs/drafts/2026-12-30-guide/page.md, "The draft"), cleared by Counsel
the same day (chief docs/briefs/2026-12-30-counsel-guide.md, six edits, in) over its seventeen of 2026-12-10. The seat
wrote none, but for two headings changed after Mick's own remark of 2026-12-30 (he read "A cabin, with..." as ours):
number 4 says "rented", number 5 says our name and the site's own "suspended 60 feet in the canopy". OUR FOUR ROWS are read from the live cards (ladder2027.py) and our prices in the running text from the same
sheet, so they cannot drift; they ride in the hash, so a card change asks for his yes again.

Rivals' prices were read December 30, 2026 (READ). Georgia's code, the judges' council's page and the forest page stand
at December 9, 2026, the day they were read; the words say so.

THE SAME YES turns on what stands in LINKS, LLMS_LINE and the sitemap, and takes noindex off. Until then the page is
noindex, in no menu, no sitemap and linked from nowhere. On only by LF_PREVIEW_GUIDE=1 (a private copy) or his hash.
"""
import hashlib
import json
import os
import re

import ladder2027 as L

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-30-elopement-guide-hash-page.md')
SLUG = 'eloping-in-north-georgia'
SITE = 'https://loxleyforest.com'

PREVIEW = os.environ.get('LF_PREVIEW_GUIDE') == '1'
APPROVED_SHA256 = 'e9f845d882224c776ff08a6f7f773df0b3c2a9ebdb653c82be65a4e64c34e088'   # Mick, Dec 30, 2026, 11:37 PM: "Yes by hash e9f845d8, the guide."
READ = 'December 30, 2026'   # the day every rival's page was read again; re-read and re-dated on publish day
# Whether any business named here paid, was paid or has a deal with the house is Mick's fact alone (Counsel, section 3).
PAID_LINE = 'No business named here paid to be listed, and we have no deal with any of them.'
PAID_LINE_ON = False

WORDS = {
    'title': 'Where to Elope in North Georgia with 8 or Fewer | Loxley Forest',
    'meta': "Where to elope in north Georgia with eight people or fewer: five ways, the prices we found, linked and dated, and Georgia's license law in its own words.",
    'eyebrow': 'A plain guide',
    'h1': 'Where to elope in North Georgia with eight people or fewer',
    'intro_1': ("With eight people or fewer, counting the two of you, you can elope in north Georgia at a state park, a chapel, a castle, a rented cabin, or a private treehouse like ours. "
                "We're Loxley Forest, in Dahlonega, just over an hour from Atlanta. We wrote this guide and sell packages in it. "
                "Here the two of you marry and stay, with up to six guests at your vows, from {firelight} plus tax, Monday to Thursday."),
    'intro_2': ('Looking for a small mountain wedding within two hours of Atlanta, with about six guests? Start in and around Dahlonega, just over an hour from the city: our treehouse, or Cavender Castle, '
                'which publishes a price for "up to ten guests". For an outdoor ceremony, Amicalola Falls Lodge limits the wedding party to ten people; check the drive from your door.'),
    'cost_h': 'What it costs',
    'cost_lead': ('The published prices we read run from an outdoor ceremony at Amicalola Falls Lodge "at no additional charge with prior approval" to {falls} plus tax for our three-night package. '
                  'Prices as each business published them, linked, read on ' + READ + '. Ask them before you book.'),
    'cost_cols': ['Option', 'Published price', 'What it includes, in their words', 'Source', 'Read'],
    # (option, price, includes, source url, source label, read day). Each rival's words are the Scout's exact quotes
    # of 2026-11-11, re-read by the Scout and Counsel on 2026-12-30 (chief docs/drafts/2026-12-30-guide/scout-recheck.md). The Juliette Chapel row
    # is cut (Counsel, edit 4): its WeddingWire listing refused the workshop (403) and could not be re-read; it returns
    # only when a browser read on publish day matches both quotes.
    'rivals': [
        ['Amicalola Falls Lodge', '"at no additional charge with prior approval"', 'An outdoor ceremony; the wedding party "limited to ten people"',
         'https://www.amicalolafallslodge.com/wedding-venues/', 'amicalolafallslodge.com', READ],
        ['Cavender Castle, near Dahlonega', '"$695" / "$1595" / "$2295"; all-inclusive "Starting at $4495"',
         '"The couple, and up to four guests" / "up to ten guests" / "up to 25 guests"; the all-inclusive with "up to ten guests", "Hair & Make-Up" and "Two nights lodging at luxury hotel, or B&B near Dahlonega for the couple". Only the castle can confirm its prices.',
         'https://cavendercastle.com/cheap-elopement-packages/', 'cavendercastle.com', READ,
         'https://cavendercastle.com/all-inclusive-elopement-packages/', 'its all-inclusive page'],      # Counsel, edit 4 of Dec 30: the first page lacks the $4495
        ['Ceremonies by Ben, officiant, Blairsville', '"Starts at $250."', '"a 10- 15 minute quick ceremony for just the two of you"',
         'https://gazelle-grasshopper-9fbk.squarespace.com/north-georgia-wedding-officiant-services', 'Its own page', READ],
        ['North Georgia Adventure Photography, on Airbnb Services', '"Starting $2,500"', '"Up to 4 hours of photography coverage"',
         'https://www.airbnb.com/services/7226104', 'airbnb.com', READ],
        ['Peak Memories Photography', '"Prices start at $3800" / "$4800" / "$6100"', '"4 hours of coverage", "One location" / "8 hours of coverage" / "12+ hours of coverage"',
         'https://peakmemoriesphotography.com/services', 'peakmemoriesphotography.com', READ],
    ],
    'after_table': ('Each of our four is for the two of you and up to six guests. The treehouse sleeps four comfortably, six in all. '
                    'Each comes with The Dawn Table, a gift from us: the morning after, a brunch made from scratch and carried by hand across the bridge to your door. '
                    'The Vow has a small local cake; The Crossing and The Falls have a cake made for your wedding. '
                    "For vows at the Fire Circle, the wood is chopped; if you'd like it lit, just ask. Ours are plus tax. For anyone else's, ask whether tax is in."),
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
        ['An all-in package at a hotel or castle', '', 'one booking, and at the castle a tier for "up to 25 guests (or more)".',
         'the castle\'s all-inclusive puts your nights at a "luxury hotel, or B&B near Dahlonega," so you marry in one place and sleep in another.'],
        ['A rented cabin, with a traveling officiant and photographer', '', 'you choose every person.',
         'three or four bookings to line up. An officiant from $250 and a photographer from $2,500 come on top of the cabin. Ask the owner, in writing, whether a ceremony is allowed.'],
        ['Loxley Forest, a treehouse suspended 60 feet in the canopy', "That's us. You stay with us, and your ceremony is part of your stay.",
         'you marry where you sleep, with your officiant, photographs and flowers in one price, plus tax.',
         'the marriage license is yours to bring. Hair and makeup, and any food and drink beyond what your package lists, are yours to arrange.'],
    ],
    'way5_walk': 'You park, walk five to ten minutes through the forest, and cross a hundred feet of suspended bridge to a treehouse 60 feet up. That bridge is the front door. In The Vow, it can be your aisle.',
    'way5_wrong_h': 'We are the wrong choice for:',
    'way5_wrong': [
        'More than six guests. Each package is for the two of you and up to six.',
        'A reception. Nothing here is built for one.',
        'A tight budget. Firelight is {firelight} plus tax, Monday to Thursday. A park ceremony with an officiant alone costs less.',
        'A fear of heights. Firelight\'s vows are on the forest floor, but the bed is across the bridge.',
    ],
    'way5_link': 'Our packages, and the form to ask about a date, are at',
    'way5_link_text': 'loxleyforest.com/elopements',
    'faq_h': 'Questions couples ask',
    'faq': [
        ['How much does it cost to elope in Georgia?', 'In what we read: officiants from $250, photographers from $2,500, and packages that include your stay from {firelight} plus tax, which is our Firelight, Monday to Thursday. For the license price, ask the probate court.'],
        ['Where should we elope in north Georgia with just a few guests?', 'At a state park, a chapel, a castle, a rented cabin, or a private treehouse. Count your people first. For an outdoor ceremony, Amicalola Falls Lodge limits the wedding party to ten people. '
         'Cavender Castle\'s smallest tier is for "The couple, and up to four guests". Loxley Forest, which wrote this guide, is for the two of you and up to six. See the five ways above.'],
        ['Where can we have a small mountain wedding within two hours of Atlanta, with about six guests?', 'Start in and around Dahlonega, just over an hour from Atlanta. Loxley Forest, which wrote this guide, is a private treehouse there for the two of you and up to six guests, from {firelight} plus tax, Monday to Thursday. '
         'Cavender Castle, near Dahlonega, publishes a price for "up to ten guests". If you want a reception, ask the castle; nothing at Loxley is built for one.'],
        ['Can we get married the same day we get the license?', 'The statute says a license "may be issued immediately and without any waiting period" (§ 19-3-35). Ask the court when it issues licenses.'],
        ['Do we need a blood test?', 'Georgia\'s probate judges\' council says, on its marriage license page read December 9, 2026: "As of July 1, 2003, premarital blood tests are no longer required."'],
        ['Can a friend marry us?', 'The statute says the license is directed to officials it names, among them judges and magistrates, and to a "minister, or other person of any religious society or sect authorized by the rules of such society to perform the marriage ceremony" (§ 19-3-30(c)). Whether your friend fits those words is a question for the court or a lawyer.'],
        ['Can same-sex couples elope in Georgia?', 'The Supreme Court says: "The Court, in this decision, holds same-sex couples may exercise the fundamental right to marry in all States." (Obergefell v. Hodges, 576 U.S. 644 (2015)).'],
        ['Can our family come?', 'For an outdoor ceremony, Amicalola Falls Lodge limits the wedding party to ten people. Cavender Castle\'s largest tier says "up to 25 guests (or more)". Ours are for the two of you and up to six; the treehouse sleeps four comfortably, six in all.'],
        ['Will you get the license for us?', 'No. Your license is yours: we do not handle licenses and cannot get one for you.'],
    ],
    'close': [
        'Prices as each business published them, linked, read on ' + READ + '. Ask them before you book.',
        # "No one paid to appear." is cut (Counsel, edit 17) until Mick confirms the fact; then PAID_LINE, on his yes.
        'Loxley Forest wrote this guide and sells packages in it.' + (' ' + PAID_LINE if PAID_LINE_ON else ''),
        'Names belong to their owners, used only to compare.',
    ],
}


def _set(x):
    """Our two prices in the running text, from the cards' own sheet."""
    if isinstance(x, str):
        return x.replace('{firelight}', L.price('firelight')).replace('{falls}', L.price('the-falls'))
    if isinstance(x, list):
        return [_set(y) for y in x]
    return {k: _set(v) for k, v in x.items()} if isinstance(x, dict) else x


WORDS = _set(WORDS)

# ---- where it is linked from, with the same yes. The words are the guide's own heading and its own small label.
LINK_WORDS, LINK_LABEL = WORDS['h1'], WORDS['eyebrow']
LINKS = {
    'elopements.html': 'under the questions, above the inquiry form',
    'elope-in-dahlonega.html': 'the last card of "Read on", at the foot',
    'eloping-from-atlanta.html': 'the last card of "Read on", at the foot',
}
LLMS_LINE = '- [%s](%s/%s)' % (LINK_WORDS, SITE, SLUG)
_LLMS_AFTER = '- [Elopements](%s/elopements)\n' % SITE


def our_rows():
    """(option, price, includes, url, label, read) for the four cards, in the page's own order, each line of the card a sentence."""
    out = []
    for c in L.CARDS:
        words = [t.rstrip('.') + '.' for t, _ in L.card_lines(c)]
        when = ', ' + L.fill('{days}', c['slug']) + ' nights' if c['slug'] == 'firelight' else ''
        out.append(['Loxley Forest, ' + c['name'], L.price(c['slug']) + ' plus tax' + when, ' '.join(words), '/elopements', 'loxleyforest.com/elopements', 'the card today'])
    return out


def words_sha256():
    return hashlib.sha256(json.dumps({'words': WORDS, 'ours': our_rows(), 'link': [LINK_LABEL, LINK_WORDS], 'linked_from': LINKS, 'llms': LLMS_LINE, 'sitemap': SITE + '/' + SLUG},
                                     ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


sha256 = words_sha256


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == words_sha256()


def on():
    return PREVIEW or approved()


def _once(t, old, new, where):
    if t.count(old) != 1:
        raise SystemExit('elope_guide_words: %s moved; the guide\'s link has no place to stand' % where)
    return t.replace(old, new, 1)


def apply(name, html):
    """The three links, with his yes."""
    if not on() or name not in LINKS:
        return html
    if name == 'elopements.html':
        i = html.find('id="fq-h"')
        end = html.find('\n      </div>\n    </section>', i)
        if i < 0 or end < 0:
            raise SystemExit('elope_guide_words: the questions on /elopements moved')
        return html[:end] + '\n        <p class="lf-body lf-rise" style="margin-top:28px"><a href="/%s" class="lf-link">%s</a></p>' % (SLUG, LINK_WORDS) + html[end:]
    return _once(html, '</a></li></ul>\n      </div>\n    </section>\n', '</a></li><li><a href="/%s"><span>%s</span><b>%s</b></a></li></ul>\n      </div>\n    </section>\n' % (SLUG, LINK_LABEL, LINK_WORDS), name + ' "Read on"')


def files():
    """llms.txt and sitemap.xml, on or off; safe to run twice."""
    for f, block, before in (('llms.txt', LLMS_LINE + '\n', None),
                             ('sitemap.xml', '  <url>\n    <loc>%s/%s</loc>\n    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>\n' % (SITE, SLUG), '  <!-- pseo -->\n')):
        path = os.path.join(ROOT, f)
        old = open(path, encoding='utf-8').read()
        new = old.replace(block, '')
        if on():
            new = _once(new, _LLMS_AFTER, _LLMS_AFTER + block, f) if before is None else _once(new, before, block + before, f)
        if new != old:
            open(path, 'w', encoding='utf-8').write(new)
            print('wrote', f)


def hash_page():
    rows = '\n'.join('| %s | %s | %s | %s | %s |' % (r[0], r[1], r[2], r[4] + (' and ' + r[7] if len(r) > 7 else ''), r[5]) for r in WORDS['rivals'] + our_rows())
    ways = '\n\n'.join('**%d. %s**\n\n%s' % (i, w[0], '\n\n'.join(x for x in (w[1], 'Good: ' + w[2], 'Harder: ' + w[3]) if x)) for i, w in enumerate(WORDS['ways'], 1))
    return '\n'.join([
        '# The elopement guide · hash page · staged dark', '',
        'Branch `elopement-guide`. Nothing here is live. The address: loxleyforest.com/%s. The words are the Writer\'s, cleared by Counsel on December 30.' % SLUG, '',
        '**The hash: `%s`**' % words_sha256(), '',
        '## What one yes does', '',
        '1. The page goes up and search engines may list it.',
        '2. It is linked from three pages, each link reading "%s":' % LINK_WORDS,
        *['   - /%s: %s' % (f.replace('.html', ''), where) for f, where in LINKS.items()],
        '   The two "Read on" cards carry a small label over the link: "%s".' % LINK_LABEL,
        '3. One line in llms.txt, the file AI assistants read: `%s`' % LLMS_LINE,
        '4. One entry in the sitemap.', '',
        '## Before it goes', '',
        'One fact is yours alone: does TR, the December officiant, work with any business named here? If yes, stop.', '',
        '## The page, word for word', '',
        'Title: ' + WORDS['title'], '', 'Description: ' + WORDS['meta'], '', '# ' + WORDS['h1'], '', WORDS['intro_1'], '', WORDS['intro_2'], '',
        '## ' + WORDS['cost_h'], '', WORDS['cost_lead'], '', '| ' + ' | '.join(WORDS['cost_cols']) + ' |', '|---|---|---|---|---|', rows, '', WORDS['after_table'], '',
        '## ' + WORDS['law_h'], '', WORDS['law_lead'], '', '\n'.join('- **%s** %s' % (a, b) for a, b in WORDS['law']), '', WORDS['law_note'], '',
        '## ' + WORDS['ways_h'], '', ways, '', WORDS['way5_walk'], '', '**' + WORDS['way5_wrong_h'] + '**', '', '\n'.join('- ' + x for x in WORDS['way5_wrong']), '',
        WORDS['way5_link'] + ' ' + WORDS['way5_link_text'] + '.', '', '## ' + WORDS['faq_h'], '', '\n\n'.join('**%s**\n\n%s' % (q, a) for q, a in WORDS['faq']), '',
        '\n\n'.join(WORDS['close']), '', 'To turn it on, Mick names this hash.', ''])


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('elope_guide_words: %s at %s' % ('ON' if on() else 'off', words_sha256()))

"""THE OPEN WEEKENDS ON /elopements, AND THE PRICE LINE ABOVE THE FORM, LIVE by Mick's yes of 2027-01-02, ONE hash (branch dark/form-question,
the Chief's orders of 2027-01-02, from the Central Intelligence Room's first fix). It does not wait for the privacy page. The
question on the same form is form_question.py, under its own hash: either can go without the other.

THE STRIP. The live banner under the hero of the home page and /elopements (holiday_banner.py) lists the open Fridays and
Saturdays of February and March. With this on, the box on /elopements lists every open WEEKEND from April to December, by month,
each by its Friday. THE HOME PAGE DOES NOT CHANGE. The dates are the booking server's own answer for The Vow at that moment
(js/holiday-banner.js): a weekend counts only when Friday and Saturday nights are both open, and one held, offered or booked is
simply not there. The title's months are the first and last that have an open weekend. The server down, slow or empty: nothing
shows, as today. No count, no price, no "+ N".

THE TAP. A weekend goes to the form with its dates and The Vow filled in, both the couple's to change, and one line above the
form says what was filled. The dates are written the way /your-day writes them, with the hidden exact day beside them.

THE PRICE LINE stands right above the form, where a phone lands after any "Inquire about your date" and after a tapped weekend. On
/elopements that button passes the prices; the search pages that copy the form print none. NO PRICE IS TYPED HERE: both figures
and the days come from the ladder's sheet, as the cards' do. The hash covers the sentence with its blanks and the rule that fills
them, so a price changed on the sheet, which needs Mick's yes of its own, moves every copy and does not turn this off.

THE CHRISTMAS PAGE does not get the price line: it sells an elopement between Christmas and New Year's, and the booking server
puts no package on Dec 24 to Jan 1 (gatehouse/firstreply.py christmas()). A "from" price there would be a price for other days.

facts() refuses to build any of it once a sentence here stops being true of the sheet or the cards.
On by LF_PREVIEW_WEEKENDS=1 or his hash. Earlier hashes acd58c25 and acc552da (June to December) are retired.
"""
import hashlib
import json
import os
import re

import holiday_banner as HB
import ladder2027 as L

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2027-01-02-open-weekends-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_WEEKENDS') == '1'
# Mick, typed to the Chief, 2027-01-02: "Yes by hash 0c20c0c1, the open weekends and the price line."
APPROVED_SHA256 = '0c20c0c1d7affc1d515d6204870317d1a08a6437fbe3d8778e51180a959d0760'

PLACES = ('elopements.html',)   # not the home page, though the live banner stands on both
FROM, TO = '2027-04-01', '2027-12-31'
WORDS = {'headline': 'Weekends open, {months} 2027',
         'dates_label': 'Choose a Friday and stay to Sunday, for The Vow. The Falls is offered two weekends a month, June to December.',
         'button': 'Inquire about your date',
         'chosen': 'You chose {weekend}, with The Vow. You can change both below.'}
MONTHS_RULE = 'The title names the first and the last month that still has an open weekend.'
WAS = 'Open in February and March 2027'

PRICE_PAGES = ('elopements.html', 'elope-in-dahlonega.html', 'eloping-from-atlanta.html')
LINE = 'Elopements from {low} {days}, and from {weekend} on weekends. Both plus tax, with your stay, officiant, photography and flowers included.'
LINE_RULE = 'The two prices and the days are the packages\' own, read from the same sheet as the cards: the lowest package and its days, and the lowest package that can take a weekend.'
INCLUDED = {'your stay': ('in the treehouse',), 'officiant': ('an officiant',), 'photography': ('photography',), 'flowers': ('flowers', 'floral')}
_FORM = '          <form class="lf-form lf-form--light" name="elopement-inquiry"'

# One line to a month: its name, then its Fridays, each big enough for a thumb. Layout only.
STYLE = ('<style>.lf-hb__months{list-style:none;margin:14px auto 0;padding:0;max-width:24rem}'
         '.lf-hb__month{display:flex;align-items:baseline;gap:8px;border-top:1px solid rgba(245,241,232,.18);text-align:left}'
         '.lf-hb__month:first-child{border-top:0}.lf-hb__label{max-width:24rem;margin:10px auto 0;font-family:\'Cormorant Garamond\',Georgia,serif;font-weight:400;font-size:1.1rem;line-height:1.35;letter-spacing:0;text-transform:none;opacity:.9}.lf-hb__m{flex:0 0 2.4rem;font-family:\'Montserrat\',sans-serif;font-weight:500;font-size:.6875rem;letter-spacing:.16em;text-transform:uppercase;opacity:.8}'
         '.lf-hb__month .lf-hb__dates{margin:0;flex:1;justify-content:flex-start;gap:0 4px}.lf-hb__month .lf-hb__dates li{padding:0;border:0}'
         '.lf-hb__month a{display:flex;align-items:center;justify-content:center;min-width:48px;min-height:44px;color:inherit;text-decoration:underline;text-decoration-color:rgba(245,241,232,.45);text-underline-offset:5px}'
         '.lf-hb__month a:hover,.lf-hb__month a:focus-visible{text-decoration-color:currentColor}</style>')


def facts():
    """The price line's blanks from the sheet, or a refusal if a sentence here is no longer true."""
    by = sorted(L.P, key=lambda s: L.P[s]['price_cents'])
    low = by[0]
    weekend = [s for s in by if {'fri', 'sat'} <= set(L.P[s].get('check_in_days') or L._DAY)][0]
    if not L.P[low].get('check_in_days') or {'fri', 'sat', 'sun'} & set(L.P[low]['check_in_days']):
        raise SystemExit('weekend_strip: the lowest package is no longer a weekday one; the price line is stale')
    for c in L.CARDS:
        items = ' '.join(i[0] for i in c['items']).lower()
        gone = [k for k, marks in INCLUDED.items() if not any(m in items for m in marks)]
        if gone:
            raise SystemExit('weekend_strip: %s no longer lists %s; the price line is stale' % (c['name'], ', '.join(gone)))
    vow, falls = L.P['the-vow'], L.P['the-falls']
    if vow['nights'] != 2 or falls['weekends_per_month'] != 2 or falls['season'] != ['2027-06', '2027-12']:
        raise SystemExit('weekend_strip: The Vow\'s nights or The Falls\' weekends changed; the line under the title is stale')
    return {'low': L.price(low), 'days': L.days(L.P[low]['check_in_days']), 'weekend': L.price(weekend)}


def line():
    return LINE.format(**facts())


def sha256():
    return hashlib.sha256(json.dumps({'strip': WORDS, 'the_title': MONTHS_RULE, 'strip_on': ['/elopements'], 'from': FROM, 'to': TO,
                                      'shows': 'one Friday to a weekend, by month, every open one', 'a_tap': 'goes to the form with the dates and The Vow filled in',
                                      'price_line': LINE, 'how_its_blanks_are_filled': LINE_RULE, 'price_line_right_above_the_form_on': ['/' + p[:-5] for p in PRICE_PAGES]},
                                     ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


_DATA = re.compile(r'<script type="application/json" id="lf-hb-words">(.*?)</script>', re.S)


def apply(name, body):
    """The strip, in the live banner's own box."""
    if not on() or name not in PLACES:
        return body
    facts()
    found = _DATA.findall(body)
    d = json.loads(found[0]) if len(found) == 1 else {}
    if d.get('headline') != WAS or d.get('button') != WORDS['button'] or d.get('package') != 'the-vow' or body.count(HB.STYLE) != 1:
        raise SystemExit('weekend_strip: %s no longer carries the live banner as it was read; this switch is stale' % name)
    d.update(WORDS, start=FROM, end=TO, only='fri', by='month')
    d.pop('show')
    data = json.dumps(d, ensure_ascii=False, sort_keys=True).replace('</', '<\\/')
    body = _DATA.sub(lambda m: '<script type="application/json" id="lf-hb-words">%s</script>' % data, body, count=1)
    return body.replace(HB.STYLE, HB.STYLE + STYLE, 1)


def price_html():
    return '          <p class="lf-body" id="el-from" style="margin:0 auto 26px;text-align:center">%s</p>\n' % line()


def price(name, html):
    """The price line, right above the form."""
    if not on() or name not in PRICE_PAGES:
        return html
    if html.count(_FORM) != 1 or 'id="el-from"' in html:
        raise SystemExit('weekend_strip: the form moved on %s, or the price line is already on it; this switch is stale' % name)
    return html.replace(_FORM, price_html() + _FORM, 1)


def hash_page():
    return '''# Open weekends on /elopements, and the price above the form

Branch `dark/form-question`. Nothing here is live. It does not wait for the privacy page.

**The hash: `%s`**

## 1. The strip under the top picture, on /elopements only

| | Today | With your yes |
|---|---|---|
| The title | %s | **%s** |
| The line under it | (none) | %s |
| The dates | Open Fridays and Saturdays in February and March, the first six, then "+ N" | Every open weekend from April to December, by month, each by its Friday |
| The button | %s | %s (the same) |

%s A row reads, for example: **Jun** Fri 4, Fri 11, Fri 18, Fri 25.

The dates are never typed. They are the booking server's own answer for The Vow at that moment. A weekend that is held, offered
or booked is not there. If the server does not answer, nothing shows. **The home page keeps February and March.**

## 2. A tap on a weekend

It goes to the form with the dates and The Vow filled in. Above the form it says, for example:

> %s

## 3. The price line, right above the form

> %s

On /elopements, /elope-in-dahlonega and /eloping-from-atlanta. It is also what a couple sees after "Inquire about your date".
%s If a package price changes, with your yes, this line changes with it.

It is not on the Christmas page: no package is sold for Dec 24 to Jan 1 without you, and that page is about those days.

To turn it on, Mick names this hash.
''' % (sha256(), WAS, WORDS['headline'].format(months='April to December'), WORDS['dates_label'], WORDS['button'], WORDS['button'], MONTHS_RULE,
       WORDS['chosen'].format(weekend='Friday, June 4 to Sunday, June 6, 2027'), line(), LINE_RULE)


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('weekend_strip: %s at %s' % ('ON' if on() else 'off', sha256()))

"""A PRICE LINE AND ONE KIND QUESTION ON THE ELOPEMENT FORM, STAGED DARK under ONE hash (branch dark/form-question, the Chief's
orders of 2027-01-02: "wording B it is, and your price finding matters more than the question ... so Mick gives one yes for both").

THE PRICE LINE stands right above the form, where a phone lands after "Inquire about your date". On /elopements that button
passes the prices; on the search pages that copy the form there is no price at all.
THE QUESTION is one optional select right above "Tell us your vision": what the couple had planned before they found us. No
right answer, nothing about money. Wording B, the Chief's pick of two.

NO PRICE IS TYPED HERE. Both figures and the days come from the ladder's sheet, as the cards' do (ladder2027.SHEET). The hash
covers the sentence with its blanks and the rule that fills them, so a price changed on the sheet, which needs Mick's yes of
its own, moves every copy of this line and does not turn it off. facts() refuses to build the line if it stops being true: the
first figure must be the cheapest package, the second the cheapest that can take a Friday and a Saturday, and every card must
still list the stay, an officiant, photography and flowers.

THE CHRISTMAS PAGE gets the question and NOT the price line. It sells an elopement between Christmas and New Year's, and the
booking server puts no package on Dec 24 to Jan 1 (gatehouse/firstreply.py christmas()): those go to Mick by hand, so a
"from" price there would be a price for other days. Waiting on a ruling.
/your-day also copies the form and gets neither; check_offer.js sets the question's row aside when it compares the two.

THE FIELD is "picturing", never required. The engine ignores it (the Forge, 2027-01-02: run through the live code with each
value, no answer moved); "just-two", not "just-us", because guest_count already says just-us. The form host keeps it with the
rest of the form.

TO TURN IT ON, with the new privacy page or after it: APPROVED_SHA256 = the hash Mick named, rebuild, checks, push.
"""
import hashlib
import json
import os

import ladder2027 as L

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2027-01-02-form-question-hash-page.md')

APPROVED_SHA256 = None
PREVIEW = os.environ.get('LF_PREVIEW_QUESTION') == '1'

PRICE_PAGES = ('elopements.html', 'elope-in-dahlonega.html', 'eloping-from-atlanta.html')
PAGES = PRICE_PAGES + ('christmas-new-years-elopement.html',)

LINE = 'Elopements from {low} {days}, and from {weekend} on weekends. Both plus tax, with your stay, officiant, photography and flowers included.'
LINE_RULE = 'The two prices and the days are the packages\' own, read from the same sheet as the cards: the lowest package and its days, and the lowest package that can take a weekend.'
LABEL = 'What was the plan before you found us?'
FIRST = 'Select...'      # the form's own first line, as on its other three selects
OPTIONS = (('big-wedding', 'A big wedding'), ('small-wedding', 'A small wedding'), ('just-two', 'Always just the two of us'),
           ('courthouse', 'The courthouse'), ('still-dreaming', 'No plan yet, still dreaming'))
FIELD = 'picturing'
INCLUDED = {'your stay': ('in the treehouse',), 'officiant': ('an officiant',), 'photography': ('photography',), 'flowers': ('flowers', 'floral')}

_FORM = '          <form class="lf-form lf-form--light" name="elopement-inquiry"'
_BEFORE = '            <div class="lf-form__row">\n              <label for="el-vision">Tell us your vision</label>\n'


def facts():
    """The line's three blanks from the sheet, or a refusal if the sentence around them is no longer true."""
    by = sorted(L.P, key=lambda s: L.P[s]['price_cents'])
    low = by[0]
    weekend = [s for s in by if {'fri', 'sat'} <= set(L.P[s].get('check_in_days') or L._DAY)][0]
    if not L.P[low].get('check_in_days') or {'fri', 'sat', 'sun'} & set(L.P[low]['check_in_days']):
        raise SystemExit('form_question: the lowest package is no longer a weekday one; the price line is stale')
    for c in L.CARDS:
        items = ' '.join(i[0] for i in c['items']).lower()
        gone = [k for k, marks in INCLUDED.items() if not any(m in items for m in marks)]
        if gone:
            raise SystemExit('form_question: %s no longer lists %s; the price line is stale' % (c['name'], ', '.join(gone)))
    return {'low': L.price(low), 'days': L.days(L.P[low]['check_in_days']), 'weekend': L.price(weekend)}


def line():
    return LINE.format(**facts())


def sha256():
    return hashlib.sha256(json.dumps({
        'price_line': LINE, 'how_its_blanks_are_filled': LINE_RULE, 'right_above_the_form_on': ['/' + p[:-5] for p in PRICE_PAGES],
        'question': LABEL, 'first_line': FIRST, 'choices': [list(o) for o in OPTIONS], 'field': FIELD, 'required': False,
        'right_above_tell_us_your_vision_on': ['/' + p[:-5] for p in PAGES]}, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def price_html():
    return '          <p class="lf-body" id="el-from" style="margin:0 auto 26px;text-align:center">%s</p>\n' % line()


def row():
    return ('            <div class="lf-form__row">\n'
            '              <label for="el-%s">%s</label>\n'
            '              <select id="el-%s" name="%s">\n'
            '                <option value="">%s</option>\n' % (FIELD, LABEL, FIELD, FIELD, FIRST)
            + ''.join('                <option value="%s">%s</option>\n' % vo for vo in OPTIONS)
            + '              </select>\n            </div>\n\n')


def apply(name, html):
    if name not in PAGES or not on():
        return html
    if html.count(_BEFORE) != 1 or html.count(_FORM) != 1 or 'name="%s"' % FIELD in html or 'id="el-from"' in html:
        raise SystemExit('form_question: the form moved on %s, or this is already on it; this switch is stale' % name)
    html = html.replace(_BEFORE, row() + _BEFORE, 1)
    return html.replace(_FORM, price_html() + _FORM, 1) if name in PRICE_PAGES else html


def hash_page():
    return '''# The elopement form: a price line and one question, one yes for both

Branch `dark/form-question`. Nothing here is live. It goes live with the new privacy page or after it.

**The hash: `%s`**

## 1. The price line, right above the form

> %s

On /elopements, /elope-in-dahlonega and /eloping-from-atlanta. It is what a couple sees after they tap "Inquire about your date".
%s If a package price changes, with your yes, this line changes with it.

## 2. The question, right above "Tell us your vision"

> **%s**
>
%s

One drop-down on those three pages and on /christmas-new-years-elopement. A couple can skip it. The answer goes into the form's
own record with the rest of what they send.

## Not on the Christmas page: the price line

That page is about the days between Christmas and New Year's, and no package is sold for Dec 24 to Jan 1 without you. A "from"
price there would be a price for other days.

To turn it on, Mick names this hash.
''' % (sha256(), line(), LINE_RULE, LABEL, '\n'.join('> - %s' % o for o in (FIRST,) + tuple(t for _, t in OPTIONS)))


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('form_question: %s at %s' % ('ON' if on() else 'off', sha256()))
    print(line())

"""THE WEEKEND STRIP, June to December 2027, STAGED under its own hash (branch dark/weekend-strip-elopements,
2026-12-30). /ELOPEMENTS ONLY: the home page keeps February and March, whose nights still need filling. Branch
dark/weekend-strip a9ff770 is the same strip on both pages, under its own hash; only one of the two is ever approved.
The live banner under the hero of the home page and /elopements (holiday_banner.py) lists the open Fridays and Saturdays
of February and March. With this switch on, the box on /elopements lists the open WEEKENDS of June to December, one Friday to a
weekend, by month, all of them. The title and the line under it came with the Chief's orders; the button is the live one. The seat wrote none.

The dates are the booking server's own at that moment (js/holiday-banner.js), so a held, offered or booked weekend is
simply not there. A weekend counts only when Friday and Saturday nights are both open: The Vow is two nights, so a Friday
is in the answer only then, and the script drops any Friday that does not leave on its Sunday. The server down, slow or empty: the box stays hidden, as today. No count, no price, no "+ N".

It works on the banner's built box, so the banner's words and approved hash are not touched. It refuses to run if the box
is not there exactly as the live banner writes it.

DARK. Off (every committed build) nothing of this shows. On only by LF_PREVIEW_WEEKENDS=1 or his hash.
"""
import hashlib
import json
import os
import re

import holiday_banner as HB

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-30-weekend-strip-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_WEEKENDS') == '1'
APPROVED_SHA256 = None   # Mick's own yes names the hash the build prints

PLACES = ('elopements.html',)   # not the home page, though the live banner stands on both
FROM, TO = '2027-06-01', '2027-12-31'
WORDS = {'headline': 'Weekends open, June to December 2027', 'dates_label': 'Friday to Sunday, for The Vow. The Falls is offered two weekends a month.', 'button': 'Inquire about your date'}
WAS = 'Open in February and March 2027'

# One line to a month: its name, then its Fridays. Layout only.
STYLE = ('<style>.lf-hb__months{list-style:none;margin:14px auto 0;padding:0;max-width:24rem}'
         '.lf-hb__month{display:flex;align-items:baseline;gap:10px;padding:7px 0;border-top:1px solid rgba(245,241,232,.18);text-align:left}'
         '.lf-hb__month:first-child{border-top:0}.lf-hb__label{max-width:24rem;margin:10px auto 0;font-family:\'Cormorant Garamond\',Georgia,serif;font-weight:400;font-size:1.1rem;line-height:1.35;letter-spacing:0;text-transform:none;opacity:.9}.lf-hb__m{flex:0 0 2.6rem;font-family:\'Montserrat\',sans-serif;font-weight:500;font-size:.6875rem;letter-spacing:.16em;text-transform:uppercase;opacity:.8}'
         '.lf-hb__month .lf-hb__dates{margin:0;flex:1;justify-content:flex-start;gap:4px 14px}.lf-hb__month .lf-hb__dates li{padding:0;border:0}</style>')


def sha256():
    return hashlib.sha256(json.dumps({'words': WORDS, 'places': PLACES, 'from': FROM, 'to': TO, 'shows': 'one Friday to a weekend, by month, every open one'},
                                     ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


_DATA = re.compile(r'<script type="application/json" id="lf-hb-words">(.*?)</script>', re.S)


def apply(name, body):
    if not on() or name not in PLACES:
        return body
    found = _DATA.findall(body)
    d = json.loads(found[0]) if len(found) == 1 else {}
    if d.get('headline') != WAS or d.get('button') != WORDS['button'] or body.count(HB.STYLE) != 1:
        raise SystemExit('weekend_strip: %s no longer carries the live banner as it was read; this switch is stale' % name)
    d.update(WORDS, start=FROM, end=TO, only='fri', by='month')
    d.pop('show')
    data = json.dumps(d, ensure_ascii=False, sort_keys=True).replace('</', '<\\/')
    body = _DATA.sub(lambda m: '<script type="application/json" id="lf-hb-words">%s</script>' % data, body, count=1)
    return body.replace(HB.STYLE, HB.STYLE + STYLE, 1)


def hash_page():
    return '''# The weekend strip, June to December 2027 · hash page · staged dark

Branch `dark/weekend-strip-elopements`. Nothing here is live. It takes the place of the strip under the top picture on
/elopements only. **The home page does not change: it keeps February and March.**

**The hash: `%s`**

| | Today | With your yes |
|---|---|---|
| The title | %s | %s |
| The line under it | (none) | %s |
| The dates | Open Fridays and Saturdays in February and March, the first six, then "+ N" | Every open weekend from June to December, by month, each shown by its Friday |
| The button | %s | %s (the same) |

A line reads, for example: **Jun** Fri 4, Fri 11, Fri 18, Fri 25.

The dates are never typed. They are the booking server's own answer for The Vow at that moment. A weekend counts only
when Friday and Saturday nights are both open. One that is held, offered or booked is simply not there. If the server does not answer, nothing shows.

February and March leave the strip on /elopements. They stay on the home page, and stay open to book and to ask for.

(The same strip on both pages is `acc552da...`, branch `dark/weekend-strip`, not approved. Name one or the other, not both.)

To turn it on, Mick names this hash.
''' % (sha256(), WAS, WORDS['headline'], WORDS['dates_label'], WORDS['button'], WORDS['button'])


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('weekend_strip: %s at %s' % ('ON' if on() else 'off', sha256()))

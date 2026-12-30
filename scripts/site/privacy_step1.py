"""COUNSEL'S STEP 1 ON /privacy, AND A PRIVACY LINK ON THE GUEST SURVEY, STAGED under ONE hash (branch dark/privacy-step1).
The Chief's order of 2026-12-30, on Mick's word that night. The words are Counsel's, letter for letter (the chief
repo's docs/briefs/2026-12-29-counsel-lino-guest-memory.md: step 1 as corrected 2026-12-30, and its two redlines; copied into
docs/briefs/2026-12-30-counsel-privacy-step1-words.md), and her unsubscribe sentence (docs/briefs/2026-12-30-counsel-
unsubscribe-words.md): a letter sent by hand carries no link, so the page may not say every email does. The seat wrote none. STEP 1 ONLY: nothing here says notes are kept.

It works on /privacy AFTER it is built and after privacy_pixel.py has put its words on. apply() refuses to run if a line
it replaces is not on the page exactly once. /your-adventure is made by hand, not by the builder: survey() puts the one
link in its foot when the switch is on and takes it out when it is off, and touches nothing else in the file.

THE DATE. The last line prints SHIP_DATE, which is not in the hash: it is set on the day the page ships. While it is
None a preview prints a marked blank, and an APPROVED build refuses to run, so the blank can never be served.

DARK. Off (every committed build) nothing of this shows. On only by LF_PREVIEW_PRIVACY_STEP1=1 or his hash.
"""
import hashlib
import json
import os
import re

import privacy_pixel as PP

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-30-privacy-step1-hash-page.md')
MEMO = os.path.join(ROOT, 'docs', 'briefs', '2026-12-30-counsel-privacy-step1-words.md')
MEMO_2 = os.path.join(ROOT, 'docs', 'briefs', '2026-12-30-counsel-unsubscribe-words.md')

PREVIEW = os.environ.get('LF_PREVIEW_PRIVACY_STEP1') == '1'
APPROVED_SHA256 = None   # Mick's own yes names the hash the build prints
SHIP_DATE = None         # the day it ships, as it reads on the page: 'January 5, 2027'

PAGE = 'privacy.html'
SURVEY = 'your-adventure.html'

COLLECT_OLD, COLLECT_NEW = PP.NEW_2, PP.NEW_2.replace('and stay preferences.', 'stay preferences, and anything else you tell us.')
USE_OLD, USE_NEW = PP.NEW_5, PP.NEW_5.replace('We use this information to write to you', 'We use this information to host you, and to write to you')
LEAVE_OLD = "If you receive emails from us and decide you'd rather not, every email includes an unsubscribe link that works immediately. No hoops."
LEAVE_NEW = 'Every letter from our list includes an unsubscribe link that works immediately. If one of us wrote to you by hand, reply "no more" and we\'ll stop.'
LAST_OLD = "If you have questions about your privacy or want us to remove the information we hold, email stay@loxleyforest.com or call 706-502-4823. We'll take care of it personally."
CLAUDE = "Claude, an AI model made by a company called Anthropic, helps us write our letters, make our stay guides and get ready for you. It works from what you've told us. We've chosen not to let Anthropic train its models on it. Anthropic's own rules cover its safety checks and how long it keeps a copy."
COMPANIES = 'The companies behind our website, email, bookings, card payments, backups and the alerts on our own phones handle your information to do that work for us.'
LAST_NEW = "If you have questions about your privacy, or want to see or erase what you've told us, email stay@loxleyforest.com or call 706-502-4823. We'll take care of it personally. We keep your booking, your payments, your signed agreement and the letters about them. Copies in our backups clear on their own within a year, unless a legal matter means we must hold them longer."
DATE_LINE = 'This page last changed on [date].'
SURVEY_LINK = 'Privacy'

# The survey's foot: the other pages' link (same word, same address, same colour, css/v2.css .lf-foot__small a), on its own line.
_FOOT = '  <div class="small">LOXLEY FOREST \u00b7 DAHLONEGA, GEORGIA</div>\n'
_LINK = '  <div class="small"><a href="/privacy" style="color:#c9c1b1 !important">%s</a></div>\n' % SURVEY_LINK
_DATE = re.compile(r'(January|February|March|April|May|June|July|August|September|October|November|December) [1-9][0-9]?, 20[0-9][0-9]')


def sha256():
    return hashlib.sha256(json.dumps({'page': '/privacy', 'collect_now': COLLECT_OLD, 'collect_staged': COLLECT_NEW, 'use_now': USE_OLD, 'use_staged': USE_NEW, 'unsubscribe_now': LEAVE_OLD, 'unsubscribe_staged': LEAVE_NEW,
                                      'last_paragraph_now': LAST_OLD, 'in_its_place_in_order': [CLAUDE, COMPANIES, LAST_NEW, DATE_LINE],
                                      'survey_page': '/your-adventure', 'survey_link_added': [SURVEY_LINK, '/privacy']},
                                     ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def _links(t):
    """The address and the number open as they do on the page today."""
    for a, h in (('stay@loxleyforest.com', 'mailto:stay@loxleyforest.com'), ('706-502-4823', 'tel:+17065024823')):
        assert t.count(a) == 1, a
        t = t.replace(a, '<a href="%s">%s</a>' % (h, a), 1)
    return t


def date_html():
    if SHIP_DATE is None:
        if approved():
            raise SystemExit('privacy_step1: approved, and SHIP_DATE is not set: the page would say "[date]". Set the day it ships')
        return '      <p class="lf-wait"><span class="lf-wait__tag">BLANK UNTIL IT SHIPS</span> %s</p>\n' % DATE_LINE
    if not _DATE.fullmatch(SHIP_DATE):
        raise SystemExit('privacy_step1: SHIP_DATE does not read like "January 5, 2027": %r' % SHIP_DATE)
    return PP.P % DATE_LINE.replace('[date]', SHIP_DATE)


def apply(name, html):
    if not on() or name != PAGE:
        return html
    P = PP.P
    for old, new, what in ((P % COLLECT_OLD, P % COLLECT_NEW, 'what we collect'), (P % USE_OLD, P % USE_NEW, 'what we use it for'),
                           (P % LEAVE_OLD, P % LEAVE_NEW, 'the unsubscribe link'),
                           (P % _links(LAST_OLD), P % CLAUDE + P % COMPANIES + P % _links(LAST_NEW) + date_html(), 'the last paragraph')):
        if html.count(old) != 1:
            raise SystemExit('privacy_step1: /privacy no longer carries the line on %s exactly once as Counsel read it; this switch is stale' % what)
        html = html.replace(old, new, 1)
    return html


def survey_html(t):
    """The survey page with the link (on) or without it (off); the same answer however often it is asked."""
    t = t.replace(_LINK, '')
    if t.count(_FOOT) != 1 or 'href="/privacy' in t:
        raise SystemExit('privacy_step1: /your-adventure\'s foot moved, or it carries another Privacy link; this switch is stale')
    return t.replace(_FOOT, _FOOT + _LINK, 1) if on() else t


def survey():
    path = os.path.join(ROOT, SURVEY)
    old = open(path, encoding='utf-8').read()
    new = survey_html(old)
    if new != old:
        open(path, 'w', encoding='utf-8').write(new)
        print('wrote', SURVEY, len(new))


def page_words():
    """The page as it will read, paragraph by paragraph, the date left blank."""
    w = [{COLLECT_OLD: COLLECT_NEW, USE_OLD: USE_NEW, LEAVE_OLD: LEAVE_NEW}.get(t, t) for t in PP.page_words()]
    assert w[-1] == LAST_OLD
    return w[:-1] + [CLAUDE, COMPANIES, LAST_NEW, DATE_LINE]


def hash_page():
    rows = [('What we collect', COLLECT_OLD, COLLECT_NEW), ('What we use it for', USE_OLD, USE_NEW), ('How to stop our letters', LEAVE_OLD, LEAVE_NEW), ('New, above the last paragraph', '(nothing)', CLAUDE),
            ('New, above the last paragraph', '(nothing)', COMPANIES), ('The last paragraph', LAST_OLD, LAST_NEW), ('New, the last line', '(nothing)', DATE_LINE),
            ('The guest survey, /your-adventure, at the foot', '(no link)', 'A link that says "%s" and opens /privacy, like the other pages\' feet' % SURVEY_LINK)]
    new = (COLLECT_NEW, USE_NEW, LEAVE_NEW, CLAUDE, COMPANIES, LAST_NEW, DATE_LINE)
    return '''# The privacy page, Counsel's step 1 · ONE hash page · PROPOSED · for Mick's own yes

Branch `dark/privacy-step1`. Staged dark: nothing here is live. Every word on /privacy is Counsel's, letter for letter
(`docs/briefs/2026-12-30-counsel-privacy-step1-words.md` and `2026-12-30-counsel-unsubscribe-words.md`). The seat wrote none. Step 1 only: it says nothing of notes
about guests, because none are kept.

**The hash: `%s`**

(The first hash, 8a045e50..., is retired and was never approved: Counsel corrected the Claude paragraph and "phone alerts". The second,
f8da175c..., is retired and was never approved: the unsubscribe sentence joined it.)

## Old and new, side by side

| Where | Today | With your yes |
|---|---|---|
%s

## Not yet: two sentences wait

**This page must not go on until both are settled.**

1. **"Copies in our backups clear on their own within a year."** False today: the laptop's backup copy is written to keep
   everything (the booking server's `tools/laptop_pull.sh`: "NO --delete"). The Forge is checking whether it still runs.
   It waits until that copy stops keeping everything.
2. **"We've chosen not to let Anthropic train its models on it."** True only if the switch "Help Improve our AI models"
   is OFF on your own Claude account, and only you can read that. Where: claude.ai, your name, Settings, Privacy (or
   claude.ai/settings/data-privacy-controls). If you use more than one Claude account for the house, each one. If there
   is no such switch, tell Counsel.

The Privacy link on the survey rides this hash, so there is one yes to give.

## The date

"[date]" is filled in on the day it ships and is not part of the hash. Until it is filled in, the site will not build
with this switch on, so the blank can never reach a guest. From then on, any change to the page changes the date.

## The whole page as it will read

%s

The heading, the line under it and the sign-off do not change.

To turn it on, Mick names this hash.
''' % (sha256(), '\n'.join('| %s | %s | %s |' % r for r in rows),
       '\n\n'.join('%d. %s%s' % (i + 1, t, '  **(new or changed)**' if t in new else '') for i, t in enumerate(page_words())))


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('privacy_step1: %s at %s' % ('ON' if on() else 'off', sha256()))

"""THE ONE PRIVACY PAGE, AND A PRIVACY LINK ON THE GUEST SURVEY, STAGED under ONE hash (branch dark/privacy-page).
The Chief's order of 2027-01-01. The words are his ruled page, letter for letter (the chief repo's
docs/drafts/2027-01-01-privacy-page-words.md at c6872df, copied into docs/briefs/2027-01-01-privacy-page-words.md): Counsel's,
with the Critic's changes. The seat wrote none. It replaces dark/privacy-step1, whose hash 44a2d922 is retired, never approved.

It works on /privacy AFTER it is built and after privacy_pixel.py has put its words on. apply() refuses to run if a line it
replaces is not on the page exactly once, and refuses to write a page that is not, paragraph for paragraph, the one
hashed. /your-adventure is made by hand, not by the builder: survey() puts the one link under its button when the switch is
on, takes it out when it is off, and touches nothing else in the file.

THE DATE. The page names one day twice: "before [the day this page goes live]" and "last changed on [date]". The hash covers
every word around the two blanks AND THE RULE THAT FILLS THEM (DATE_RULE): both print SHIP_DATE, the day the page goes live,
written like "January 5, 2027", and nothing else. So one yes covers the page on whatever day it ships; only SHIP_DATE is set
that day. While it is None a preview prints marked blanks, and an APPROVED build refuses to run, so a blank is never served.

DARK. Off (every committed build) nothing of this shows. On only by LF_PREVIEW_PRIVACY_PAGE=1 or his hash.
"""
import hashlib
import json
import os
import re

import privacy_pixel as PP

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2027-01-01-privacy-page-hash-page.md')
WORDS = os.path.join(ROOT, 'docs', 'briefs', '2027-01-01-privacy-page-words.md')

PREVIEW = os.environ.get('LF_PREVIEW_PRIVACY_PAGE') == '1'
APPROVED_SHA256 = None   # Mick's own yes names the hash the build prints
SHIP_DATE = None         # the day it goes live, as it reads on the page: 'January 5, 2027'

PAGE = 'privacy.html'
SURVEY = 'your-adventure.html'
BLANKS = ('[the day this page goes live]', '[date]')
DATE_RULE = 'Both blanks print the one day the page goes live, written like "January 5, 2027", and nothing else.'

COLLECT_OLD, COLLECT_NEW = PP.NEW_2, 'When you book a stay, submit an inquiry, or join our email list, we collect the information you provide: your name, email, phone number, stay preferences, and anything else you tell us.'
AD_OLD = "If one of our ads brought you here, your inquiry or booking also keeps that ad's click code, so we can tell which ads bring guests."
AD_NEW = "If an ad or a link brought you here, your inquiry or booking also keeps which one, with the ad's click code and the page of ours it opened, so we can tell what brings guests. We also count visits to our pages, each with a random number."
USE_OLD, USE_NEW = PP.NEW_5, 'We use this information to host you, and to write to you about your stay, your experience, and occasional updates from the forest. We never sell or rent your name, email or phone number, and we never give them to anyone for their own marketing.'
GIVEAWAY = 'If you entered our giveaway, we use your name and email only to run it and to reach the winner, unless you ticked the letters box.'
LEAVE_OLD = "If you receive emails from us and decide you'd rather not, every email includes an unsubscribe link that works immediately. No hoops."
LEAVE_NEW = 'Every letter from our list includes an unsubscribe link. If one of us wrote to you by hand, reply "no more" and we\'ll stop.'
REMEMBER = [
    "What we remember. We may write down what you tell us: your names, who is coming, what you asked for, what you loved, and the day that matters to you. It helps us host you well. We write these notes ourselves and keep them private. If you'd rather we didn't, tell us and we won't.",
    'If you tell us about an allergy, a health need or a child, we use it to look after you on that stay. Our note clears about 30 days later. Your form or message stays until you ask us to delete it.',
    "Our other notes about a stay clear about two years after it, or about a year after your dates if the stay didn't happen.",
    "If you told us something before [the day this page goes live], we'll ask before we add it to these notes."]
LAST_OLD = "If you have questions about your privacy or want us to remove the information we hold, email stay@loxleyforest.com or call 706-502-4823. We'll take care of it personally."
LAST_NEW = [
    "Claude, an AI model made by a company called Anthropic, helps us write our letters, make our stay guides and get ready for you. It works from what you've told us. We've chosen not to let Anthropic train its models on it. Anthropic's own rules cover its safety checks and how long it keeps a copy.",
    'The companies behind our website, email, bookings, card payments, backups and the alerts on our own phones handle your information to do that work for us.',
    "If you have questions about your privacy, or want to see or erase what you've told us, email stay@loxleyforest.com or call 706-502-4823. We'll make sure it's you, then take care of it within a week. Each of you can see your own words.",
    "If you ask, we'll erase our notes about you, and delete your form and messages from our website, our inbox and our phones. Your stay guide is an unlisted page. Ask and we'll take it down. We keep your booking, your payments, your signed agreement and the letters about them. We also keep the letters we wrote you, a short record that you wrote (your name, how to reach you, your dates and what you asked about), and your address if you asked us to stop writing or to keep no notes.",
    'Our backups keep older copies, some with no set end date. We open them only to restore our records, or for a legal matter. We may keep any of this longer if a legal matter requires it.',
    'This page last changed on [date]. If we change this page, we change the date.']
# Two pages are about proposals, /proposals and the guide /where-to-propose-north-georgia. The Chief, 2027-01-01: this wording only
# once the guide carries no tag either (quiet_pages.py GUIDE); an approved build refuses to run until it does.
QUIET_OLD = PP.QUIET_LINE
QUIET_NEW = 'Our proposal pages, and the page you see after a proposal inquiry, carry none of these tags, so a surprise stays a surprise.'
SWAPS = {COLLECT_OLD: [COLLECT_NEW], AD_OLD: [AD_NEW], USE_OLD: [USE_NEW, GIVEAWAY], LEAVE_OLD: [LEAVE_NEW] + REMEMBER, QUIET_OLD: [QUIET_NEW], LAST_OLD: LAST_NEW}
NEW = [t for v in SWAPS.values() for t in v]

SURVEY_LINK = 'Privacy'
# The survey's own link style is a faint line under moss; this is plain underlined text with room for a thumb.
_UNDER = "    <p>We'll build your guide from this and send it along before you arrive.</p>\n"
_LINK = '    <p style="margin-top:2px"><a href="/privacy" style="display:inline-block;padding:10px 14px;border:0;text-decoration:underline">%s</a></p>\n' % SURVEY_LINK
_DATE = re.compile(r'(January|February|March|April|May|June|July|August|September|October|November|December) [1-9][0-9]?, 20[0-9][0-9]')


def page_words(date=None):
    """The whole page as it will read, paragraph by paragraph; the two blanks as blanks unless a date is given."""
    live = PP.page_words()
    assert all(live.count(k) == 1 for k in SWAPS), 'a live paragraph moved'
    out = [t for w in live for t in SWAPS.get(w, [w])]
    for b in BLANKS:
        assert sum(t.count(b) for t in out) == 1, b
        out = [t.replace(b, date) if date else t for t in out]
    return out


def sha256():
    return hashlib.sha256(json.dumps({'page': '/privacy', 'every_paragraph_in_order': page_words(), 'the_two_blanks': list(BLANKS), 'how_they_are_filled': DATE_RULE,
                                      'survey_page': '/your-adventure', 'survey_link_under_the_button': [SURVEY_LINK, '/privacy']},
                                     ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def _html(t):
    """One paragraph as the page prints it: the address and the number open, the blanks filled or marked."""
    for a, h in (('stay@loxleyforest.com', 'mailto:stay@loxleyforest.com'), ('706-502-4823', 'tel:+17065024823')):
        assert t.count(a) <= 1, a
        t = t.replace(a, '<a href="%s">%s</a>' % (h, a))
    for b in BLANKS:
        t = t.replace(b, SHIP_DATE or '<span class="lf-wait__tag">BLANK UNTIL IT SHIPS</span> ' + b)
    return PP.P % t


def apply(name, html):
    if not on() or name != PAGE:
        return html
    if SHIP_DATE is None and approved():
        raise SystemExit('privacy_page: approved, and SHIP_DATE is not set: the page would print a blank. Set the day it goes live')
    import quiet_pages as Q
    if approved() and not (Q.on() and getattr(Q, 'GUIDE', None) in Q.PAGES):
        raise SystemExit('privacy_page: approved, and the proposal guide still carries tags: "Our proposal pages ... carry none" would be untrue')
    if SHIP_DATE is not None and not _DATE.fullmatch(SHIP_DATE):
        raise SystemExit('privacy_page: SHIP_DATE does not read like "January 5, 2027": %r' % SHIP_DATE)
    for old, new in SWAPS.items():
        was = _html(old)
        if html.count(was) != 1:
            raise SystemExit('privacy_page: /privacy no longer carries this line exactly once; this switch is stale: ' + old[:60])
        html = html.replace(was, ''.join(_html(t) for t in new), 1)
    body = html[html.index('lf-legal__text'):html.index('<p class="lf-legal-sign"')]
    import html as H
    got = [H.unescape(re.sub(r'<[^>]+>', '', p)).replace('BLANK UNTIL IT SHIPS ', '') for p in re.findall(r'<p>(.*?)</p>', body, flags=re.S)]
    if got != page_words(SHIP_DATE):
        raise SystemExit('privacy_page: the page built is not the page hashed, paragraph for paragraph; nothing was written')
    return html


def survey_html(t):
    """The survey page with the link (on) or without it (off); the same answer however often it is asked."""
    t = t.replace(_LINK, '')
    if t.count(_UNDER) != 1 or 'href="/privacy' in t:
        raise SystemExit('privacy_page: the line under /your-adventure\'s button moved, or the page carries another Privacy link; this switch is stale')
    return t.replace(_UNDER, _UNDER + _LINK, 1) if on() else t


def survey():
    path = os.path.join(ROOT, SURVEY)
    old = open(path, encoding='utf-8').read()
    new = survey_html(old)
    if new != old:
        open(path, 'w', encoding='utf-8').write(new)
        print('wrote', SURVEY, len(new))


def hash_page():
    return '''# The one privacy page · ONE hash page · PROPOSED · for Mick's own yes

Branch `dark/privacy-page`. Staged dark: nothing here is live. The words are the Chief's ruled page, letter for letter
(`docs/briefs/2027-01-01-privacy-page-words.md`). The seat wrote none.

**The hash: `%s`**

(44a2d922, f8e6de75, 0be074b6 and 840785a3, the earlier pages, are retired and were never approved.)

## The two dates, and how one yes covers them

The page names one day in two places, marked below as `%s` and `%s`. The hash covers every word around them and this rule:
**%s** So the yes holds on whatever day it ships. That day, one line is set in the code, and it is not part of the hash.
Until it is set the site will not build with this page on, so a blank can never reach a guest.

## The whole page as it will read

%s

The heading, the line under it and the sign-off do not change.

## The guest survey

/your-adventure gets one link under its button: "%s", which opens /privacy. Nothing beside any other send button.

To turn it on, Mick names this hash. It also waits on his reading of the Claude training setting.
''' % (sha256(), BLANKS[0], BLANKS[1], DATE_RULE, '\n\n'.join('%d. %s%s' % (i + 1, t, '  **(new or changed)**' if t in NEW else '') for i, t in enumerate(page_words())), SURVEY_LINK)


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('privacy_page: %s at %s' % ('ON' if on() else 'off', sha256()))

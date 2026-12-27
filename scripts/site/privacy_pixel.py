"""THE /privacy WORDS BESIDE THE ADVERTISING TAGS, STAGED, under their own hash (branch dark/privacy-pixel).
Every new sentence is Counsel's, letter for letter (docs/briefs/2026-12-26-counsel-privacy-pixel.md, section B). The
seat wrote none. PROPOSED: a licensed attorney reads first (the memo's section D), then Mick's own yes by hash.

It works on /privacy AFTER it is built, one paragraph at a time, so no other words table is touched and the
text-message paragraph staged for this page at Go 2 (a new paragraph of its own) is not in its way. apply() refuses to
run if a paragraph it replaces is not on the page exactly once: then the page moved and this is stale.

THE PROPOSAL LINE prints only while the quiet pages are on (scripts/site/quiet_pages.py). Without them it would be
untrue, so the builder cannot print it without them.

DARK. Off (every committed build) nothing of this runs and /privacy is main's. On only by LF_PREVIEW_PRIVACY=1 or his hash.
"""
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-26-privacy-pixel-hash-page.md')
MEMO = os.path.join(ROOT, 'docs', 'briefs', '2026-12-26-counsel-privacy-pixel.md')

PREVIEW = os.environ.get('LF_PREVIEW_PRIVACY') == '1'
APPROVED_SHA256 = None   # Mick's own yes names the hash the build prints

PAGE = 'privacy.html'
P = '      <p>%s</p>\n'

# What stands on the page today (HTML as built), and what Counsel proposes in its place.
OLD_2 = "When you book a stay, submit an inquiry, or join our email list, we collect the information you provide — your name, email, phone number, and stay preferences. That's it."
NEW_2 = OLD_2[:-len(" That's it.")]
OLD_5 = 'We use this information for one purpose: to communicate with you about your stay, your experience, and occasional updates from the forest. We will never sell, rent, or share your personal information with third parties. Period.'
NEW_5 = 'We use this information to write to you about your stay, your experience, and occasional updates from the forest. We never sell or rent your name, email or phone number, and we never give them to anyone for their own marketing.'
OLD_7 = 'We use cookies to understand how visitors interact with our website so we can make it better. No personal data is sold through these tools.'
NEW_7 = ['Our pages use cookies and tags from Meta (Facebook and Instagram), Google and Microsoft, which receive the page you visit, the page you came from, your device and browser, your IP address and their own cookie IDs.',
         'Meta and Google use this to measure our ads and to show you our ads after you visit. Microsoft Clarity records how you scroll and click so we can make the site easier, and Microsoft may also use it for advertising.',
         'These tags are set so they do not send them the name, email or phone number you type into our forms.',
         'To turn off ads based on your visits, use google.com/settings/ads, account.microsoft.com/privacy/ad-settings or optout.aboutads.info, or block cookies in your browser. Microsoft explains its part at privacy.microsoft.com/privacystatement.']
QUIET_LINE = 'Our proposal page, and the page you see after a proposal inquiry, carry none of these tags, so a surprise stays a surprise.'
OLD_8_PART = 'remove your information entirely'
NEW_8_PART = 'remove the information we hold'
# The four addresses in Counsel's last paragraph open as links; the words on the page are the addresses themselves.
ADDRESSES = ['google.com/settings/ads', 'account.microsoft.com/privacy/ad-settings', 'optout.aboutads.info', 'privacy.microsoft.com/privacystatement']

# What must be TRUE before these words go on, each his to confirm (Counsel's OWNER CONFIRMS notes; none prints).
CONDITIONS = ['no guest or inquiry list is ever uploaded to Meta or Google. This rules out the inquiry-seeded lookalike in the Meta plan.',
              'automatic advanced matching is off in Meta Events Manager; enhanced conversions is off in Google Ads; Clarity masks typed text.',
              'the quiet-pages switch is on and deployed first (the builder holds the proposal line back until it is).']


def sha256():
    return hashlib.sha256(json.dumps({'page': '/privacy', 'sentence_2_loses': "That's it.", 'sentence_5_now': OLD_5, 'sentence_5_staged': NEW_5,
                                      'sentence_7_now': OLD_7, 'sentence_7_staged': NEW_7, 'added_only_while_the_quiet_pages_are_on': QUIET_LINE,
                                      'sentence_8_now': OLD_8_PART, 'sentence_8_staged': NEW_8_PART, 'addresses_that_open_as_links': ADDRESSES},
                                     ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def _linked(text):
    for a in ADDRESSES:
        assert text.count(a) == 1, a
        text = text.replace(a, '<a href="https://%s" rel="noopener">%s</a>' % (a, a), 1)
    return text


def apply(name, html):
    if not on() or name != PAGE:
        return html
    import quiet_pages
    new7 = ''.join(P % t for t in NEW_7[:3]) + P % _linked(NEW_7[3]) + (P % QUIET_LINE if quiet_pages.on() else '')
    for old, new, what in ((P % OLD_2, P % NEW_2, 'the second sentence'), (P % OLD_5, P % NEW_5, 'the never-share sentence'), (P % OLD_7, new7, 'the cookies sentence'),
                           (OLD_8_PART, NEW_8_PART, 'the removal sentence')):
        if html.count(old) != 1:
            raise SystemExit('privacy_pixel: /privacy no longer carries %s exactly once as Counsel read it; this switch is stale' % what)
        html = html.replace(old, new, 1)
    for gone in ("That's it.", 'Period.', 'for one purpose', 'No personal data is sold'):
        if gone in html:
            raise SystemExit('privacy_pixel: /privacy still says "%s"' % gone)
    return html


def hash_page():
    q = lambda t: '> ' + t
    return '''# /privacy beside the advertising tags · hash page · PROPOSED

Branch `dark/privacy-pixel`. Staged dark: nothing here is live. Every new sentence is Counsel's, letter for letter
(`docs/briefs/2026-12-26-counsel-privacy-pixel.md`, section B). The seat wrote none.

**PROPOSED. A licensed attorney reads first** (Counsel's five questions, section D of the memo). Then Mick's own yes by hash.

**The hash: `%s`**

## Why

The page says today: "%s" and "%s"
Tag Manager on every page already loads the Meta Pixel, Google's ads tag and Microsoft Clarity (the container's public
file, version 8). Counsel's read: beside those tags the two sentences are untrue as a visitor would read them.

## 1. The second paragraph loses its last two words

Now: %s

Staged: %s

## 2. The never-share paragraph, replaced whole

Now: %s

Staged:

%s

## 3. The cookies paragraph, replaced by four

Now: %s

Staged:

%s

The four addresses in the last paragraph open as links (the seat's doing; the words are the addresses themselves).

## 4. One paragraph added after those, ONLY while the quiet pages are on

%s

The builder prints it only when `quiet_pages` is on, because without that switch the sentence is untrue.

## 5. The last paragraph, three words changed

Now: "... %s ..."   Staged: "... %s ..."

## What must be true before this goes on, each his to confirm (none of this prints)

%s

## What does not change

- Every other sentence on /privacy, the heading, the sign-off.
- The text-message paragraph staged for /privacy at Go 2 is a new paragraph of its own; Counsel: "the words don't conflict."
- No tag is added, moved or removed by this switch. It changes words on one page.

## Not checked by anyone yet (Counsel's own list)

- Whether optout.aboutads.info opts a visitor out of Meta specifically.
- Clarity's default masking; Google's automatic enhanced conversions.
- California's website privacy-policy law, its wiretap law, Georgia's recording law.

To turn it on, Mick names this hash, after the attorney's read.
''' % (sha256(), OLD_5.split('. ', 1)[1], OLD_7, OLD_2, NEW_2, OLD_5, q(NEW_5), OLD_7, '\n>\n'.join(q(t) for t in NEW_7), q(QUIET_LINE), OLD_8_PART, NEW_8_PART,
       '\n'.join('- ' + c for c in CONDITIONS))


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('privacy_pixel: %s at %s' % ('ON' if on() else 'off', sha256()))

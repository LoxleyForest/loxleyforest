"""THE UNIFIED /privacy PAGE, STAGED, under ONE hash (branch dark/privacy-pixel). Mick, Sun Dec 27 2026, by the Chief:
"Combine Counsel's new plain-English privacy wording with the Go 2 privacy paragraph and stage the unified update dark
for my hash review." Every new sentence is Counsel's, letter for letter (docs/briefs/2026-12-27-counsel-privacy-unified.md,
section A; it follows 2026-12-26-counsel-privacy-pixel.md). The seat wrote none. PROPOSED.

WRITTEN FOR A SITE WITHOUT MICROSOFT CLARITY (his ruling: "Kill it."). The words name Meta and Google only, so they go
on only AFTER the Clarity tag is out of Tag Manager: scripts/site/check_container.py reads the container's public file
and is red while any tag but Meta's and Google's is in it. That check is read before this hash is ever pushed.

It works on /privacy AFTER it is built, one paragraph at a time. apply() refuses to run if a paragraph it replaces is
not on the page exactly once: then the page moved and this is stale.

THE PROPOSAL LINE prints only while the quiet pages are on (scripts/site/quiet_pages.py); without them it is untrue.

THE TEXT-MESSAGE PARAGRAPH is the one staged for this page at Go 2 (checkout_hold.py on the checkout branches), the
same words. This switch prints it; if the page already carries it (Go 2 went on first), it is not printed twice. Nothing
in the checkout branches is touched, so their four hashes do not move.

DARK. Off (every committed build) nothing of this runs and /privacy is main's. On only by LF_PREVIEW_PRIVACY=1 or his hash.
"""
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-27-privacy-unified-hash-page.md')
MEMO = os.path.join(ROOT, 'docs', 'briefs', '2026-12-27-counsel-privacy-unified.md')

PREVIEW = os.environ.get('LF_PREVIEW_PRIVACY') == '1'
APPROVED_SHA256 = '95b7c64cf0306e2e50f24c2c653bde8da34ef30d9562216ec4539d2e87f04835'   # Mick's own yes by hash, 2026-12-28 (chief docs/log.md at af36b35: "Yes by hash 95b7c64c, the privacy page.")

PAGE = 'privacy.html'
P = '      <p>%s</p>\n'

# What stands on the page today (HTML as built), and what Counsel proposes in its place.
OLD_2 = "When you book a stay, submit an inquiry, or join our email list, we collect the information you provide \u2014 your name, email, phone number, and stay preferences. That's it."
NEW_2 = 'When you book a stay, submit an inquiry, or join our email list, we collect the information you provide: your name, email, phone number, and stay preferences.'
OLD_5 = 'We use this information for one purpose: to communicate with you about your stay, your experience, and occasional updates from the forest. We will never sell, rent, or share your personal information with third parties. Period.'
NEW_5 = 'We use this information to write to you about your stay, your experience, and occasional updates from the forest. We never sell or rent your name, email or phone number, and we never give them to anyone for their own marketing.'
OLD_7 = 'We use cookies to understand how visitors interact with our website so we can make it better. No personal data is sold through these tools.'
NEW_7 = ['Our pages use cookies and tags from Meta (Facebook and Instagram) and Google, which receive the page you visit, the page you came from, your device and browser, your IP address and their own cookie IDs.',
         'Meta and Google use this to measure our ads and to show you our ads after you visit.',
         'These tags are set so they do not send them the name, email or phone number you type into our forms.',
         'To turn off ads based on your visits, use google.com/settings/ads for Google or optout.aboutads.info for Meta and other ad companies, or block cookies in your browser.']
QUIET_LINE = 'Our proposal page, and the page you see after a proposal inquiry, carry none of these tags, so a surprise stays a surprise.'
# Counsel's paragraph of Dec 21, the one the checkout branches hold for this page (their WORDS['privacy']); the same letters.
TEXTS = 'Text messages. If you tick a box to get texts from us, we use your mobile number only for the texts you chose. We do not share mobile numbers or text message consent with third parties or affiliates for marketing or promotional purposes.'
OLD_8_PART = 'remove your information entirely'
NEW_8_PART = 'remove the information we hold'
LAST_START = '      <p>If you have questions about your privacy'
# The two addresses in Counsel's opt-out paragraph open as links; the words on the page are the addresses themselves.
ADDRESSES = ['google.com/settings/ads', 'optout.aboutads.info']

# What must be TRUE before these words go on, each his to confirm (Counsel's list; none prints).
CONDITIONS = ['No guest or inquiry list is ever uploaded to Meta or Google. That rules out the lookalike audience built from inquiries.',
              'Automatic advanced matching is off in Meta Events Manager, and enhanced conversions is off in Google Ads.',
              'The Clarity tag is gone and the container is published before the push.',
              'The quiet-pages switch is on and deployed before paragraph 11 prints.',
              'No new tag goes into Tag Manager unless this page changes first.']


def sha256():
    return hashlib.sha256(json.dumps({'page': '/privacy', 'paragraph_2_now': OLD_2, 'paragraph_2_staged': NEW_2, 'never_share_now': OLD_5, 'never_share_staged': NEW_5,
                                      'cookies_now': OLD_7, 'cookies_staged': NEW_7, 'added_only_while_the_quiet_pages_are_on': QUIET_LINE,
                                      'text_messages_added_before_the_last_paragraph': TEXTS,
                                      'last_paragraph_now': OLD_8_PART, 'last_paragraph_staged': NEW_8_PART, 'addresses_that_open_as_links': ADDRESSES},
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
    for old, new, what in ((P % OLD_2, P % NEW_2, 'the second paragraph'), (P % OLD_5, P % NEW_5, 'the never-share paragraph'), (P % OLD_7, new7, 'the cookies paragraph'),
                           (OLD_8_PART, NEW_8_PART, 'the removal words')):
        if html.count(old) != 1:
            raise SystemExit('privacy_pixel: /privacy no longer carries %s exactly once as Counsel read it; this switch is stale' % what)
        html = html.replace(old, new, 1)
    # The text-message paragraph: printed here, once. If Go 2 has already put it on the page, it is left as it stands.
    if html.count(TEXTS) > 1 or html.count(LAST_START) != 1:
        raise SystemExit('privacy_pixel: /privacy carries the text-message paragraph twice, or its last paragraph moved; this switch is stale')
    if TEXTS not in html:
        html = html.replace(LAST_START, P % TEXTS + LAST_START, 1)
    if not html.replace('\n', '').count((P % TEXTS + LAST_START).replace('\n', '')) == 1:
        raise SystemExit('privacy_pixel: the text-message paragraph is not directly above the last paragraph')
    for gone in ("That's it.", 'Period.', 'for one purpose', 'No personal data is sold', 'Microsoft', 'Clarity'):
        if gone in html[html.index('lf-legal__text'):html.index('lf-legal-sign')]:
            raise SystemExit('privacy_pixel: /privacy still says "%s"' % gone)
    return html


def page_words():
    """The page as it will read, paragraph by paragraph (the proposal line marked)."""
    return ['We keep this simple because we believe it should be.', NEW_2,
            'If you type your email at checkout and leave before paying, we keep it with the dates you chose so we can write to you personally about them, and it never joins our email list unless you tick the box.',
            "If one of our ads brought you here, your inquiry or booking also keeps that ad's click code, so we can tell which ads bring guests.", NEW_5,
            "If you receive emails from us and decide you'd rather not, every email includes an unsubscribe link that works immediately. No hoops."] + NEW_7 + [
            QUIET_LINE, TEXTS, "If you have questions about your privacy or want us to %s, email stay@loxleyforest.com or call 706-502-4823. We'll take care of it personally." % NEW_8_PART]


def hash_page():
    marks = {NEW_2: 'CHANGED: "That\'s it." leaves, and the long dash becomes a colon', NEW_5: 'NEW, in place of the never-share paragraph', NEW_7[0]: 'NEW', NEW_7[1]: 'NEW', NEW_7[2]: 'NEW',
             NEW_7[3]: 'NEW; the two addresses open as links', QUIET_LINE: 'NEW; PRINTS ONLY WHILE THE QUIET PAGES ARE ON', TEXTS: 'NEW HERE: the Go 2 text-message paragraph, the same letters',
             page_words()[-1]: 'CHANGED: "%s" was "%s"' % (NEW_8_PART, OLD_8_PART)}
    body = '\n\n'.join('%d. %s%s' % (i + 1, t, ('\n   ← ' + marks[t]) if t in marks else '') for i, t in enumerate(page_words()))
    return '''# The unified /privacy page · ONE hash page · PROPOSED · for Mick's own yes

Branch `dark/privacy-pixel`. Staged dark: nothing here is live. His order of Sun Dec 27: "Combine Counsel's new
plain-English privacy wording with the Go 2 privacy paragraph and stage the unified update dark for my hash review."
Every new sentence is Counsel's, letter for letter (`docs/briefs/2026-12-27-counsel-privacy-unified.md`, section A).
The seat wrote none.

**The hash: `%s`**

(The hash of last night's page, 9a4a78cd..., is retired: those words named Microsoft Clarity. It sets nothing.)

## The page as it will read, whole

%s

The heading, the line under it and the sign-off do not change.

## What leaves the page

- "%s"
- "%s"
- "That's it."

## Three things that decide WHEN this can go on

1. **Clarity first.** These words name Meta and Google only. They go on only after the Clarity tag is out of Tag
   Manager and published. `scripts/site/check_container.py` reads the container's public file and is red while any tag
   but Meta's and Google's is in it; it is read before this hash is pushed.
2. **The quiet pages before paragraph 11.** The builder prints paragraph 11 only while the quiet pages are on.
3. **A licensed attorney's read**, if he wants it first: Counsel's questions are in the two memos.

## What must be true, each his to confirm in his own accounts (none of this prints)

%s

## The text-message paragraph and the checkout's four hashes

Paragraph 12 is the paragraph staged for /privacy at Go 2, the same letters. Here it rides THIS hash. Nothing in the
checkout branches is changed, so the four checkout hashes (0db0247c, 2806f888, 6f338c6f, 3dbfbaf4) do not move, and
each still carries the same paragraph. Whichever goes on first prints it; the other finds it there and prints it once.
Counsel: it may go on before any text box exists ("If you tick a box" promises nothing until there is a box).

## What does not change

- No tag is added, moved or removed by this switch. It changes words on one page.
- /terms is not touched here; its text-message section still rides Go 2.

To turn it on, Mick names this hash.
''' % (sha256(), body, OLD_5.split('. ', 1)[1], OLD_7, '\n'.join('- ' + c for c in CONDITIONS))


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('privacy_pixel: %s at %s' % ('ON' if on() else 'off', sha256()))

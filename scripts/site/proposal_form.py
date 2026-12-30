"""THE PROPOSAL PAGE'S OWN FORM, STAGED, under its own hash (branch dark/proposal-form). The Chief's order of 2026-12-29 on
Mick's word that morning: /proposals borrows the plain stay form and asks a person planning a surprise "Which
treehouse?" with "Treehouse 2 (Coming Soon)" and "What brings you to Loxley?".

THE WORDS are the Writer's, from the voice canon that morning, relayed by the Chief; the seat wrote none: five
questions in order, two helper lines, the button, the line after sending, and the line above the form.

It works on /proposals AFTER it is rendered: the lifted stay form is replaced whole by the proposal form, and the one
line above it changes. On the proposal form's own confirmation page (/success-proposal, which the quiet pages make from
/success) the line after sending changes. /book, the two landing pages that lift the stay form, and /success keep theirs.
apply() refuses to run if the page no longer carries what it replaces exactly once.

THE PAGE STAYS QUIET: no advertising or analytics tag (quiet_pages.py), no newsletter box, no text-message box.
WHAT THE ENGINE READS is the Forge's to name (FORM_NAME, the field names, MARKER): see the constants below.

DARK. Off (every committed build) nothing of this runs. On only by LF_PREVIEW_PROPOSAL_FORM=1 or his hash.
"""
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-29-proposal-form-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_PROPOSAL_FORM') == '1'
APPROVED_SHA256 = None   # Mick's own yes names the hash the build prints

PAGE = 'proposals.html'
LANDING = 'success-proposal.html'

# ---- THE WRITER'S WORDS, exactly as the Chief relayed them (2026-12-29); after_sending is Counsel's (2026-12-30).
WORDS = {
    'above_the_form': "Tell us the nights you have in mind. We'll keep the secret.",
    'q1_name': 'Your name',
    'q2_email': 'Email',
    'q3_phone': 'Phone',
    'q4_nights': 'The nights you have in mind',
    'q4_arriving': 'Arriving',
    'q4_leaving': 'Leaving',
    'q4_helper': 'A rough idea is fine.',
    'q5_secret': 'The secret, and the scene',
    'q5_helper': "Who knows, who doesn't, the quiet way to reach you, and anything that would make the moment.",
    'button': 'Send it quietly',
    'after_sending': "It reached us, and we'll keep the secret. We answer fast.",   # Counsel, 2026-12-30: "it stays between us" promised too much (the note passes through the form company and the mailbox)
}
# What leaves the page (the stay form's own labels), for the hash page and the check.
OUT = ['Which treehouse?', 'Treehouse 2 (Coming Soon)', 'What brings you to Loxley?', 'How did you hear about us?', 'Preferred check-in', 'Preferred check-out', 'Anything else?', 'Send your request']
OLD_ABOVE = "Tell us the night you have in mind. We'll keep the secret."
OLD_AFTER = "We'll be in touch soon."

# ---- WHAT THE ENGINE AND THE BELL READ (not words a visitor sees; not in the hash). The Forge names these.
FORM_NAME = 'booking-inquiry'          # the Netlify form the inquiry lands in, as today
# The Forge, 2026-12-29, from the engine's code on its main (748e9df): keep the name "booking-inquiry" (the stay first reply
# reads exactly that name); keep the field names; a hidden occasion is the right marker (the engine lowercases it to the
# slug "proposal", one of the four occasions it knows); leave treehouse out (a missing one reads as blank); keep the hidden
# ad-click fields. The engine does nothing automatic with the phone field.
MARKER = [('occasion', 'proposal')]    # hidden: says it is a proposal now that the occasion question is gone (the value today's select sends)
FIELDS = {'name': 'name', 'email': 'email', 'phone': 'phone', 'arriving': 'checkin', 'leaving': 'checkout', 'secret': 'message'}

_FORM = re.compile(r'<form class="lf-bk-form" name="booking-inquiry".*?</form>', re.S)
_HIDDEN_KEEP = re.compile(r'(<input type="hidden" name="form-name".*?<p style="display:none;"><label>Don\'t fill this out: <input name="bot-field"></label></p>\n)', re.S)
STYLE = ('<style>.pr-form .lf-bk-legend{margin:0 0 10px;font-family:\'Montserrat\',sans-serif;font-weight:500;font-size:0.6875rem;letter-spacing:0.18em;text-transform:uppercase;color:var(--stone)}'
         '.pr-form .lf-bk-help{margin:8px 0 0;font-family:\'Cormorant Garamond\',Georgia,serif;font-style:italic;font-size:1.05rem;line-height:1.4;color:var(--stone)}'
         '.pr-form fieldset{border:0;margin:0;padding:0;min-width:0}</style>')


def sha256():
    return hashlib.sha256(json.dumps({'page': '/proposals', 'words': WORDS, 'leaves_the_page': OUT, 'above_the_form_now': OLD_ABOVE, 'after_sending_now': OLD_AFTER},
                                     ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def _e(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def form_html(old_form):
    """The proposal form. The hidden fields the stay form carries (the form's name, the page, the ad click, the road in,
    the honeypot) are kept exactly as they stand in the form it replaces; the marker is added after them."""
    m = _HIDDEN_KEEP.search(old_form)
    if not m:
        raise SystemExit('proposal_form: the stay form\'s hidden fields are not where they were; this switch is stale')
    hidden = m.group(1).replace('name="form-name" value="booking-inquiry"', 'name="form-name" value="%s"' % FORM_NAME)
    marker = ''.join('          <input type="hidden" name="%s" value="%s">\n' % kv for kv in MARKER)
    w, f = WORDS, FIELDS
    return f'''<form class="lf-bk-form pr-form" name="{FORM_NAME}" method="POST" data-netlify="true" data-netlify-honeypot="bot-field" action="/success.html">
          {hidden}{marker}
          {STYLE}
          <div class="lf-bk-field">
            <label for="name">{_e(w["q1_name"])}</label>
            <input type="text" id="name" name="{f["name"]}" required autocomplete="name">
          </div>
          <div class="lf-bk-field">
            <label for="email">{_e(w["q2_email"])}</label>
            <input type="email" id="email" name="{f["email"]}" required autocomplete="email">
          </div>
          <div class="lf-bk-field">
            <label for="phone">{_e(w["q3_phone"])}</label>
            <input type="tel" id="phone" name="{f["phone"]}" autocomplete="tel">
          </div>
          <fieldset>
            <legend class="lf-bk-legend">{_e(w["q4_nights"])}</legend>
            <div class="lf-bk-row">
              <div class="lf-bk-field">
                <label for="checkin">{_e(w["q4_arriving"])}</label>
                <input type="date" id="checkin" name="{f["arriving"]}">
              </div>
              <div class="lf-bk-field">
                <label for="checkout">{_e(w["q4_leaving"])}</label>
                <input type="date" id="checkout" name="{f["leaving"]}">
              </div>
            </div>
            <p class="lf-bk-help">{_e(w["q4_helper"])}</p>
          </fieldset>
          <div class="lf-bk-field">
            <label for="message">{_e(w["q5_secret"])}</label>
            <textarea id="message" name="{f["secret"]}" rows="5" aria-describedby="pr-secret-help"></textarea>
            <p class="lf-bk-help" id="pr-secret-help">{_e(w["q5_helper"])}</p>
          </div>
          <button type="submit" class="lf-bk-send">{_e(w["button"])}</button>
        </form>'''


def apply(name, html):
    """The rendered /proposals page: the ladder's own page only (known by its card)."""
    if not on() or name != PAGE or 'id="pr-stay-h"' not in html:
        return html
    forms = _FORM.findall(html)
    above = '<div class="lf-lead ps-intro"><p>%s</p></div>' % OLD_ABOVE
    if len(forms) != 1 or html.count(above) != 1:
        raise SystemExit('proposal_form: /proposals no longer carries the stay form once, or the line above it; this switch is stale')
    html = html.replace(forms[0], form_html(forms[0]), 1)
    html = html.replace(above, '<div class="lf-lead ps-intro"><p>%s</p></div>' % _e(WORDS['above_the_form']), 1)
    for gone in OUT:
        if gone in html:
            raise SystemExit('proposal_form: /proposals still says "%s"' % gone)
    return html


def landing(page):
    """(file name, page) of the proposal form's own confirmation page, as the quiet pages made it: its one line changes."""
    if not on() or page is None or page[0] != LANDING:
        return page
    old = '<p class="lf-lead">%s</p>' % OLD_AFTER
    if page[1].count(old) != 1:
        raise SystemExit('proposal_form: the proposal confirmation page no longer carries its line once; this switch is stale')
    return page[0], page[1].replace(old, '<p class="lf-lead">%s</p>' % _e(WORDS['after_sending']), 1)


def hash_page():
    w = WORDS
    return '''# The proposal page's own form · hash page

Branch `dark/proposal-form`. Staged dark: nothing here is live. /proposals borrows the plain stay form today and asks a
person planning a surprise "Which treehouse?", with "Treehouse 2 (Coming Soon)", and "What brings you to Loxley?". This
gives the page a form of its own. The words are the Writer's, from the voice canon, relayed by the Chief on Dec 29,
but for the line after sending, which is Counsel's of Dec 30. The seat wrote none.

**The hash: `%s`**

(Yesterday's hash, 56569e14..., is retired and was never approved. One line differs: it said "It reached us, and it
stays between us. We answer fast." The note passes through the company behind our forms and the mailbox, so that promised
too much. "We'll keep the secret" promises what we control: the one being surprised won't hear it from us.)

## The form as it will read, top to bottom

Above it, under "The one step.":

> %s

(Today: "%s")

1. **%s**   (a line to type in; required)
2. **%s**   (required)
3. **%s**
4. **%s**, with two date boxes: **%s** and **%s**. Under them: *%s*
5. **%s**, a box to write in. Under it: *%s*

The button: **%s**

## After sending, on the proposal form's own page

> %s

(Today: "%s". The heading above it, "Your note has reached us.", does not change. /success, where every other
form lands, keeps its line.)

## What leaves /proposals

%s

## What does not change

- The Question's card above the form: its two prices, its six lines. Not a word of it.
- The page stays QUIET: no advertising or analytics tag on /proposals or on its confirmation page, and the next page a
  visitor opens is told nothing of where they came from. No newsletter box. No text-message box.
- /book and the two landing pages that lift the stay form keep that form, every question of it.

## What the booking server reads, none of it seen by a visitor (the Forge's answers of Dec 29)

- The inquiry lands in the same Netlify form as today, "%s", so the bell and the reader that know that name keep working.
- The field names stay: name, email, phone, checkin, checkout, message. "The secret, and the scene" goes in message.
- One hidden field says it is a proposal, now that the occasion question is gone: occasion = proposal, the value today's
  list sends. No treehouse field is sent.
- The hidden fields that carry an ad click and the road in stay as they are.
- The Forge: the engine does nothing automatic with the phone number; no text, no calendar invite, no call.

## For your eye, three things the words lean on

- "We answer fast." and "we'll keep the secret" are promises, and yours to keep. The Forge says no machine letter goes to a /proposals inquiry
  today (the stay first reply is in shadow). If that reply is ever switched on, a proposal inquiry with dates would get
  it unless proposals are held out. The Chief is carrying the question of texts and calendar invites to you.
- The card above the form still says "Two nights in the treehouse." and two prices. The Question's restaged sheet (one
  night, one price) is not on this hash; if it changes the card to one night, the line above the form ("the nights")
  should be read again with it.
- The confirmation page's hidden description for search engines still reads "We'll be in touch soon."; the page is
  noindex and no visitor sees that line. Say if you want it changed too.

To turn it on, Mick names this hash.
''' % (sha256(), w['above_the_form'], OLD_ABOVE, w['q1_name'], w['q2_email'], w['q3_phone'], w['q4_nights'], w['q4_arriving'], w['q4_leaving'], w['q4_helper'],
       w['q5_secret'], w['q5_helper'], w['button'], w['after_sending'], OLD_AFTER, '\n'.join('- "%s"' % o for o in OUT), FORM_NAME)


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('proposal_form: %s at %s' % ('ON' if on() else 'off', sha256()))

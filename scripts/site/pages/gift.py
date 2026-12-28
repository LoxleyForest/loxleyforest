"""/gift and /gift/card: The Golden Arrow, the house's gift of three nights and the Dawn Table.

Ruled by Mick 2026-10-25 (loxley-rescue docs/lantern-log.md, "The Golden Arrow" and "The Golden
Arrow never expires"). The card is loxley-rescue docs/gift-card/golden-arrow/card.html, its
digital face (#digital) drawn here in units of its own width, so it is the same card on a phone,
on a desk and on paper.

/gift        what it is, the window and the never-expires line, how the couple picks dates, and
             the purchase panel (js/gift.js): their names, the giver's, the buyer's email and an
             optional address for the printed card. The amount appears only in the purchase
             step, from the engine, right before Stripe; never in the page's prose (no prices on
             the site, Mick 2026-10-19). While the engine's gift route answers 404, the panel
             says plainly to call or text Mick.
/gift/card   the card from GET /v1/gift (names filled), printable from the browser, a link to
             send. The code rides after # and the keys script in the head (build_v2.KEYS_SCRIPT)
             lifts it out of the address bar before Tag Manager loads; it goes to our own booking
             server and nowhere else. Served at /gift/card by a rewrite in netlify.toml; the file
             is gift-card.html so scripts/ensure_gtm.py and the other root checks see it. Noindex.

/gift/thanks where Stripe returns the buyer (?session_id=..., lifted out of the address bar before
             Tag Manager like every key): a thank-you, the card and its link on their way by email,
             Mick's number. Noindex. Served by a rewrite like the card.

Linked once, "The Golden Arrow" beside "Questions" in the menu and the footer of every page
(build_v2.GIFT_LINK, 2026-10-26); that link goes live only with Mick's yes to these words.
Nothing else links to the gift pages. Not in sitemap.xml.

Every sentence on both pages, and the Golden Arrow's lines on /book, lives in WORDS below and
only there. js/gift.js and js/gatehouse.js read their part from a JSON block the builder writes
into each page (id lf-gift-words); the two that say the engine could not be reached ride in
js/gift.js itself (OWN_KEYS below).
"""
import json
import os
import re
from html import escape

import build_v2 as B

PHONE = '706-502-4823'

# The gift's sizes switch is one line in js/gift.js (SIZES). The page's own lines follow it at build
# (the three-night lines while it is off, the lines that fit every size while it is on), so one
# line flips both and a rebuild carries the words with it.
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'js', 'gift.js'), encoding='utf-8') as _f:
    SIZES_ON = 'var SIZES = true;' in _f.read()

# ---------------------------------------------------------------------------------------------
# THE CARD'S OWN WORDS · RATIFIED (Mick, 2026-10-25, read to him by phone; the never-expires
# line ~02:20 ET). Copied from loxley-rescue docs/gift-card/golden-arrow/card.html. Never edit
# here without the card.
# ---------------------------------------------------------------------------------------------
CARD = {
    'title': 'The Golden Arrow',
    'subtitle': 'A gift of three nights in the trees',
    'for': 'For',
    'from': 'With love from',
    'giftno': 'Gift no.',
    'gift': 'Three nights in the treehouse, and the Dawn Table: champagne brunch carried across the bridge to your door.',
    # Mick, 2026-10-26: "eliminate the whole until May 31st and make it 12 months from date of purchase
    # for everyone"; the CEO kept "never expires" behind it (gift-card law), the difference only after.
    'nights': ('Good for any three nights, weekends included, within twelve months of purchase. '
               'After that it never expires; we ask only the difference if rates have risen.'),
    'call': 'To choose your dates, call or text Mick at',
    'foot': 'loxleyforest.com · Dahlonega, Georgia',
}

# =============================================================================================
# WORDS · AWAITING MICK
# Drafted 2026-10-25 by the Foreman from canon/voice.md and the card's ratified words; three
# lines are the CEO's own (marked). None is ratified yet. No price in any of them. Facts used:
# the treehouse (canvas peak, sixty feet up, the hundred-foot bridge with small warm lights,
# Dahlonega), the Dawn Table (the house's breakfast, carried across the bridge; never "Livy's breakfast", Mick 2026-10-25), the card's own
# terms and phone line, and the engine's behaviour (loxley-rescue ceo/golden-arrow, cdb68bc).
# Lines marked ENGINE are true only once the engine's gift doors are on; LETTER, only once Mick
# approves the engine's gift_issued letter (a skeleton today, so it cannot send).
# =============================================================================================
WORDS = {
    # ---- /gift: the page -------------------------------------------------------------------
    'title': 'The Golden Arrow | Loxley Forest',
    'description': 'A gift of three nights in the treehouse at Loxley Forest, and the Dawn Table.',
    'eyebrow': 'A gift from Loxley Forest',
    'lead': 'Three nights in the treehouse, and the Dawn Table: champagne brunch carried across the bridge to their door.',
    'to_give': 'Give it',
    'sample_names': 'Sarah & Tom',          # the sample card's names, plainly an example
    'sample_giver': 'Mom & Dad',
    'card_caption': 'The card, as it reaches them. Their names and yours go where these are.',
    'what_eyebrow': 'What it is',
    'what_h': 'Three nights <em>in the trees</em>',
    'what': [
        'A hand-built treehouse with a canvas peak, sixty feet up in the forest above Dahlonega, Georgia. '
        'The way in is a hundred-foot bridge strung with small warm lights.',
        'And the Dawn Table: champagne and fresh-squeezed orange juice first, then a table made from scratch, carried across the bridge to their door.',
        'One evening is pizza night: we bring fresh dough, made from scratch, to their door, and the oven on the Sky Deck is ready to fire. They make their own, sixty feet up in the trees.',
    ],
    'when_h': 'When',
    'choose_h': 'Choosing their nights',
    'choose': 'When they know their dates, they book their nights from the card’s link, or call or text Mick at ' + PHONE + '.',
    'card_h': 'The card',
    'card_how': 'Their names and yours on the card. Have it sent to you, to give by hand or print at home, or have us '   # LETTER
                'email it to them on a day you choose, Christmas morning if you like. We can mail you the printed card as well.',
    # The words "gift card" where the page explains the gift (the Critic's site-audit sheet, 2026-11-08:
    # no page said them), built in only while build_v2.GIVE_A_STAY is on; for Mick's ear.
    'gift_card': 'The Golden Arrow is our gift card: nights in the treehouse, given.',
    'give_h': 'Give The Golden Arrow',
    'give_lead': 'Their names, yours, and your email. You see the whole price, taxes and fees included, before you pay.',

    # ---- /gift: the purchase panel (js/gift.js) --------------------------------------------
    'opening': 'One moment…',
    'off': 'The Golden Arrow can’t be bought online just yet. Call or text Mick at ' + PHONE + ' and he will take it from there.',
    'down': 'We couldn’t reach our booking system just now. Nothing was charged. Call or text Mick at ' + PHONE + ', or try again in a moment.',
    'call_mick': 'Call Mick',
    'text_mick': 'Text Mick',
    'for_label': 'Their names',
    'for_hint': 'The card reads “For” and then these.',
    'from_label': 'Your name',
    'from_hint': 'The card reads “With love from” and then this.',
    'email_label': 'Your email',
    'mail_label': 'Mail me the printed card as well',
    'mail_hint': 'Mick hand-writes it and mails it to you.',      # no time promised until the printing is set up (Mick, 2026-10-26)
    'ship_name': 'Name on the envelope',
    'ship_line1': 'Street address',
    'ship_line2': 'Apartment or suite',
    'ship_city': 'City',
    'ship_state': 'State',
    'ship_zip': 'ZIP code',
    'optional': '(optional)',
    'need_for': 'Please add their names, as the card should read.',
    'need_from': 'Please add your name, as the card should sign it.',
    'need_email': 'Please add a working email.',
    'need_address': 'Please add the full address for the printed card, or untick the box.',
    'need_state': 'Please give the state as two letters, like GA.',
    'need_zip': 'Please give the five-digit ZIP code.',
    'continue': 'Continue',
    'adding': 'Adding it up…',
    'confirm_eyebrow': 'Your gift',
    'confirm_mail': 'The printed card goes to',
    'confirm_to_me': 'Your card goes to {email}.',                                   # the Critic's words; LETTER
    'confirm_to_you': 'We write to you at {email}, with a link to change the day.',  # LETTER
    'confirm_change': 'Change',
    'total_label': 'Total',
    'all_in': 'Taxes and fees included.',
    'total_at_stripe': 'Stripe shows the whole price, taxes and fees included, before you pay.',
    'pay': 'Pay securely with Stripe',
    'leaving': 'Opening secure payment…',
    'change': '‹ Change the details',
    'pay_fine': 'Payment is by Stripe. Questions? Call or text Mick at ' + PHONE + '.',
    'no_payment': 'Secure payment could not open. Nothing was charged. Please try again, or call or text Mick at ' + PHONE + '.',
    'questions': 'Questions? Call or text Mick at ' + PHONE + '.',
    # round two (Mick, 2026-10-25: "as good as a Disney gift card"): when and how the card arrives
    'deliver_legend': 'How should the card arrive?',
    'deliver_me': 'Send the card to me',                                  # the CEO's words
    'deliver_them': 'Email it to them on a day I choose',                 # the CEO's words
    'their_email_label': 'Their email',
    'their_email_hint': 'One of them is enough.',
    'day_label': 'The day',
    'hour_label': 'The hour, Eastern time',
    'picks_label': 'Or choose',
    'pick_christmas': 'Christmas morning, 7 AM',                          # the CEO's words
    'pick_valentine': 'Valentine\u2019s Day, 7 AM',                       # the CEO's words
    'note_label': 'A note to them',
    'note_hint': 'It comes with the card, under your names.',
    'note_count': '{n} of 500',
    'need_their_email': 'Please add their email, so the card reaches them.',
    'need_day': 'Please choose a day within the next 12 months.',
    'need_future': 'Please choose a time that has not come yet.',
    # The gift in its sizes (js/gift.js SIZES, in shadow; the Chief's route, 2026-11-08): the one
    # line above the size cards, the Writer's pick (for Mick's ear), and the ask when none is chosen.
    # Each card's own line, price and terms come from the engine, never from here.
    'size_legend': 'How many nights?',
    'need_size': 'Please choose how many nights.',
    # The page's own lines once the gift comes in sizes: the Writer's words, 2026-11-08, for Mick's
    # ear (chief docs/briefs/2026-11-08-writer-gift-page-sizes.md); built into the page only while
    # js/gift.js has SIZES true (page_gift reads the switch), so they flip with it.
    'description_sizes': 'A gift of nights in the treehouse at Loxley Forest, and the Dawn Table.',
    'lead_sizes': 'Nights in the treehouse, and the Dawn Table: champagne brunch carried across the bridge to their door.',
    'what_h_sizes': 'Nights <em>in the trees</em>',
    # The "When" row's one sentence for every size: js/gift.js shows it only while all three sell.
    'when_sizes': 'Any weeknight for one night, Monday to Thursday; any two or three nights, weekends included. '
                  'Good within twelve months of purchase. After that it never expires; we ask only the difference if rates have risen.',
    # A card of one night or two. Its line and its terms are the printed card's own words (ruled
    # 2026-10-27, the engine's gifts.PRODUCTS): the engine sends them with the card, and these are
    # the fallback when it does not. Its gift line and its status while unused are the Writer's,
    # shown only once js/gift.js SIZE_WORDS is on (Mick's ear); until then a card of another size
    # shows neither, never the 3-night card's.
    'card_subtitle_1': 'A gift of a night in the trees',
    'card_subtitle_2': 'A gift of two nights in the trees',
    'card_gift_1': 'A night in the treehouse, and the Dawn Table: champagne brunch carried across the bridge to your door.',
    'card_gift_2': 'Two nights in the treehouse, and the Dawn Table: champagne brunch carried across the bridge to your door.',
    'card_nights_1': 'Good for any weeknight, Monday to Thursday, within twelve months of purchase. After that it never expires; we ask only the difference if rates have risen.',
    'card_nights_2': 'Good for any two nights, weekends included, within twelve months of purchase. After that it never expires; we ask only the difference if rates have risen.',
    'state_unused_1': 'Unused, ready for one night',
    'state_unused_2': 'Unused, ready for two nights',
    'when_christmas': 'Christmas morning',
    'when_valentine': 'Valentine\u2019s Day',
    'when_at': '{day} at {hour}',
    'confirm_them': 'We will email it to {email} on {when}.',
    'confirm_note': 'Your note',

    # ---- /gift/thanks: where Stripe returns the buyer --------------------------------------
    'thanks_title': 'Thank you | Loxley Forest',
    'thanks_eyebrow': 'The Golden Arrow',
    'thanks_h1': 'Thank you.',
    'thanks_lead': 'Your card and its link are on their way by email.',     # the CEO's words; LETTER
    'thanks_me': 'Your card is on its way to {email}.',                     # the Critic's words; LETTER
    'thanks_me_inbox': 'Your card is on its way to your inbox.',             # the CEO's words; LETTER
    'thanks_them': 'We\u2019ll email it to them on {when}.',                # the CEO's words; LETTER
    'thanks_you_at': 'We have written to you at {email}, with a link to change the day.',   # LETTER
    'thanks_body_me': 'Send them the link when the moment is right, or print the card at home.',
    'thanks_printed': 'Mick hand-writes your printed card and mails it to you.',
    'thanks_printed_if': 'If you asked for the printed card, Mick hand-writes it and mails it to you.',
    'thanks_choose': 'When they know their dates, they book their nights from the card’s link, or call or text Mick at ' + PHONE + '.',
    'thanks_help': 'Anything at all, call or text Mick at ' + PHONE + '.',

    # ---- /gift/card (js/gift.js); the engine's own sentence is shown as is for a code it cannot find
    'card_title': 'Your Golden Arrow | Loxley Forest',
    'card_eyebrow': 'A gift from Loxley Forest',
    'card_opening': 'Opening the card…',
    'card_none': 'This link has no gift on it.',
    'card_unknown': 'We could not find a gift on this link. Call or text Mick at ' + PHONE + ' and he will sort it out.',
    'card_off': 'The card can’t be shown online just yet. Call or text Mick at ' + PHONE + '.',
    'card_down': 'We couldn’t reach the card just now. Please try again in a moment, or call or text Mick at ' + PHONE + '.',
    'card_void': 'This gift is no longer active. Questions? Call or text Mick at ' + PHONE + '.',
    'state_unused': 'Unused, ready for three nights',                     # the CEO's words
    'state_booked': 'Booked for {month}',                                 # the CEO's words
    'state_used': 'Enjoyed in {month}',                                   # the CEO's words
    'note_from': 'A note from {giver}',
    'choose_dates': 'Book your nights',                                   # the CEO's words; ENGINE
    'print': 'Print this card',                                           # the CEO's words
    'share': 'Send the link',
    'share_copied': 'The link is copied. Paste it into a message to them.',
    'share_manual': 'Copy this link and send it to them:',
    'keep': 'Anyone with this link can use the gift. Send it to them, and keep it close.',
    'lost_h': 'Lost your card? Enter the email that bought it.',          # the CEO's words
    'lost_label': 'The email that bought it',
    'lost_send': 'Send it again',
    'lost_sending': 'Sending\u2026',
    'lost_need': 'Please add the email that bought the gift.',
    'lost_off': 'This can\u2019t be done online just yet. Call or text Mick at ' + PHONE + '.',
    'lost_sent': 'If that email bought a gift, its card is on its way there now.',   # only if the engine sends no sentence

    # ---- /gift/manage#token=: the buyer's change page for a card emailed on a day (js/gift.js)
    'manage_title': 'Your gift\u2019s delivery | Loxley Forest',
    'manage_eyebrow': 'The Golden Arrow',
    'manage_h1': 'Your gift\u2019s delivery',
    'manage_opening': 'Opening the delivery\u2026',
    'manage_goes': 'Their card is emailed to {email} on {when}.',
    'manage_went': 'Their card was emailed to {email} on {when}.',
    'manage_note_h': 'Your note',
    'manage_note_fixed': 'The note stays as you wrote it.',
    'manage_change_h': 'Change the day, the hour or their email',
    'manage_save': 'Save the change',
    'manage_saving': 'Saving\u2026',
    'manage_saved': 'Saved. Their card is now emailed to {email} on {when}.',
    'manage_none': 'This link is missing its key. Use the link in your email, or call or text Mick at ' + PHONE + '.',
    'manage_off': 'Changing the day online isn\u2019t open yet. Call or text Mick at ' + PHONE + ' and he will change it.',
    'manage_down': 'We couldn\u2019t reach our booking system just now. Please try again in a moment, or call or text Mick at ' + PHONE + '.',

    # ---- /book, when a Golden Arrow rides the link (js/gatehouse.js) -----------------------
    'book_name': 'The Golden Arrow',
    'book_with': 'The Golden Arrow is with you. Choose your nights, and you will see what it covers before you book.',
    'book_covers': 'The Golden Arrow covers these nights.',             # the CEO's words
    'book_covers_some': 'The Golden Arrow covers {n} of these nights.',
    'book_includes': '{x} comes with it.',
    # Nights past the card's twelve months: the engine's own sentence rides the quote
    # (gift_card.after_window_line, with the card's last night); the site keeps no words of its own.
    'book_left': 'Left to pay',
    'book_nothing_left': 'Nothing left to pay, today or later.',
    'book_extend_free': 'covered by The Golden Arrow',
    'book_full_price': 'These dates are at full price. Call or text Mick at ' + PHONE + ' before you book.',
    'book_missing': 'We could not find a Golden Arrow on your link, so these dates are at full price. '
                    'If you expected one, call or text Mick at ' + PHONE + ' before you book.',
    'book_used': 'The Golden Arrow on your link has been used already, so these dates are at full price. '
                 'Questions? Call or text Mick at ' + PHONE + '.',
    'book_void': 'The Golden Arrow on your link is no longer valid, so these dates are at full price. '
                 'Questions? Call or text Mick at ' + PHONE + '.',
    'book_off': 'The Golden Arrow can’t be used online just yet, so these dates are at full price. '
                'To use it, call or text Mick at ' + PHONE + '.',
    'book_cta': 'Book with The Golden Arrow',
    'book_booking': 'Booking with The Golden Arrow…',
    'book_covered_title': 'Covered by The Golden Arrow',

    # ---- /booked and /manage, a stay the gift paid for (js/gatehouse-stay.js) --------------
    'stay_gift_includes': '{x} included',
    'stay_gift_move': 'To move or change a gift stay, call or text Mick at ' + PHONE + '.',   # the CEO's words
    'stay_booked_now': 'Your nights are booked. For anything at all, call or text Mick at ' + PHONE + '.',
}

# Which words each page's script reads (the JSON block the builder writes into the page).
# 'down' and 'no_payment' are NOT in /gift's block: a sentence that says the booking system could
# not be reached must not ship in the HTML of a public page, where a reader that does not run the
# page takes it for the state of the house (the Chief's route of 2026-12-20). js/gift.js carries
# the two itself (OWN); they stay in WORDS as the record, and the build stops if the two differ.
OWN_KEYS = ('down', 'no_payment')
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'js', 'gift.js'), encoding='utf-8') as _f:
    _own = dict(re.findall(r"^    (\w+): '((?:[^'\\]|\\.)*)',?$", re.search(r'var OWN = \{\n(.*?)\n  \};', _f.read(), re.S).group(1), re.M))
for _k in OWN_KEYS:
    if json.loads('"' + _own.get(_k, '').replace('"', '\\"') + '"') != WORDS[_k]:
        raise SystemExit(f"gift: js/gift.js OWN.{_k} is not WORDS['{_k}'], to the letter")
if set(_own) != set(OWN_KEYS):
    raise SystemExit('gift: js/gift.js OWN holds other keys than ' + ', '.join(OWN_KEYS))
PANEL_KEYS = ('opening', 'off', 'call_mick', 'text_mick', 'for_label', 'for_hint', 'from_label', 'from_hint',
              'email_label', 'mail_label', 'mail_hint', 'confirm_to_me', 'confirm_to_you', 'confirm_change', 'ship_name', 'ship_line1', 'ship_line2', 'ship_city', 'ship_state', 'ship_zip',
              'optional', 'need_for', 'need_from', 'need_email', 'need_address', 'need_state', 'need_zip', 'continue',
              'adding', 'confirm_eyebrow', 'confirm_mail', 'total_label', 'all_in', 'total_at_stripe',
              'pay', 'leaving', 'change', 'pay_fine', 'questions', 'deliver_legend', 'deliver_me',
              'deliver_them', 'their_email_label', 'their_email_hint', 'day_label', 'hour_label', 'picks_label',
              'pick_christmas', 'pick_valentine', 'note_label', 'note_hint', 'note_count', 'need_their_email', 'need_day',
              'need_future', 'when_christmas', 'when_valentine', 'when_at', 'confirm_them', 'confirm_note',
              'size_legend', 'need_size', 'card_gift_1', 'card_gift_2', 'when_sizes')
CARD_KEYS = ('card_none', 'card_unknown', 'card_off', 'card_down', 'card_void', 'state_unused', 'state_booked', 'state_used',
             'note_from', 'choose_dates', 'print', 'share', 'share_copied', 'share_manual', 'keep', 'questions',
             'lost_h', 'lost_label', 'lost_send', 'lost_sending', 'lost_need', 'lost_off', 'lost_sent',
             'card_subtitle_1', 'card_subtitle_2', 'card_gift_1', 'card_gift_2', 'card_nights_1', 'card_nights_2',
             'state_unused_1', 'state_unused_2')
MANAGE_KEYS = ('manage_opening', 'manage_goes', 'manage_went', 'manage_note_h', 'manage_note_fixed', 'manage_change_h',
               'manage_save', 'manage_saving', 'manage_saved', 'manage_none', 'manage_off', 'manage_down',
               'their_email_label', 'day_label', 'hour_label', 'picks_label', 'pick_christmas', 'pick_valentine',
               'need_their_email', 'need_day', 'need_future', 'questions', 'when_christmas', 'when_valentine', 'when_at')
THANKS_KEYS = ('thanks_lead', 'thanks_me', 'thanks_me_inbox', 'thanks_them', 'thanks_you_at', 'thanks_printed',
               'when_christmas', 'when_valentine', 'when_at')
# The six lines without the champagne words, STAGED (scripts/site/gift_lines.py, branch dark/gift-lines): off, nothing
# runs; on (LF_PREVIEW_GIFT=1 or Mick's hash), Counsel's six lines stand in the two tables above.
import gift_lines as GL
GL.apply({'CARD': CARD, 'WORDS': WORDS})
BOOK_KEYS = tuple(k for k in WORDS if k.startswith('book_'))
STAY_KEYS = ('book_name', 'stay_gift_includes', 'stay_gift_move', 'stay_booked_now')


def words_block(keys):
    """The words a page's script reads, as JSON in the page, with the card's own name and its
    two ratified openings. '</' is escaped so nothing in it can close the tag."""
    data = {k: WORDS[k] for k in keys}
    data.update({'card_name': CARD['title'], 'card_for': CARD['for'], 'card_from': CARD['from']})
    # Where a script keys the card's lines by nights (the panel and the card page), the 3-night card's
    # own ratified lines ride with the per-size ones, so all three sizes are at hand.
    if 'card_gift_1' in keys:
        data.update({'card_subtitle_3': CARD['subtitle'], 'card_gift_3': CARD['gift'], 'card_nights_3': CARD['nights']})
    body = json.dumps(data, ensure_ascii=False, sort_keys=True).replace('</', '<\\/')
    return f'<script type="application/json" id="lf-gift-words">{body}</script>'


URL = 'https://loxleyforest.com/gift'
CARD_URL = 'https://loxleyforest.com/gift/card'
PHOTO = 'images/v2/gift-treehouse-dusk-1200.webp'
ARROW = B.ARROW.replace('class="lf-arrow"', 'class="ga-arrow"', 1)
assert 'class="ga-arrow"' in ARROW


def _sub(head, pattern, new):
    head, n = re.subn(pattern, lambda m: new, head, count=1)
    assert n == 1, pattern
    return head


def head_for(title, desc, url, noindex=False):
    """The terms page's head (Tag Manager, icons, fonts, stylesheets) with this page's own title,
    description, canonical and og: tags, as pages/reviews.py does."""
    h, gtm = B.head_from('terms.html')
    h = _sub(h, r'<title>[^<]*</title>', f'<title>{escape(title, quote=False)}</title>')
    h = _sub(h, r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{escape(desc)}">')
    h = _sub(h, r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{escape(title)}">')
    h = _sub(h, r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{escape(desc)}">')
    h = _sub(h, r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">')
    h = _sub(h, r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">')
    if noindex:
        h = h.replace(f'<link rel="canonical" href="{url}">',
                      f'<link rel="canonical" href="{url}">\n  <meta name="robots" content="noindex, nofollow, noarchive">', 1)
    # head_from leaves a blank line before </head> when there is no preload; keep it at one.
    return re.sub(r'\s*</head>\n$', '\n</head>\n', h), gtm


def card(names='', giver='', fill=False):
    """The digital card (card.html #digital). fill: the card page's card, which js/gift.js fills
    from GET /v1/gift (names, giver, and the gift number when the engine sends one)."""
    e = lambda s: escape(s, quote=False)
    giftno = (f'\n            <p class="ga-label ga-giftno" data-ga-giftno hidden>{CARD["giftno"]} <span data-fill="giftno"></span></p>'
              if fill else '')
    return f'''<div class="ga-stage">
      <article class="ga-card" aria-label="The Golden Arrow, the gift card">
        <div class="ga-frame" aria-hidden="true"></div>
        <div class="ga-top">
          <div class="ga-plate"><div class="ga-arch"><img src="{PHOTO}" width="1200" height="800" alt="The treehouse glowing at dusk beside the lit bridge" decoding="async"></div><span class="ga-finial">{B.ACORN}</span></div>
          <div class="ga-side">
            <img class="ga-wordmark" src="images/brand/logo/loxley-wordmark-on-light.svg" width="812" height="109" alt="Loxley Forest">
            <p class="ga-title">{CARD["title"]}</p>
            <p class="ga-subtitle">{CARD["subtitle"]}</p>
            <div class="ga-sig">
              <div class="ga-rule"></div>
              <p class="ga-for">{CARD["for"]} <span data-fill="names">{e(names)}</span></p>
              <p class="ga-from">{CARD["from"]} <span data-fill="giver">{e(giver)}</span></p>{giftno}
            </div>
          </div>
        </div>
        <div class="ga-body">
          {ARROW}
          <p class="ga-gift">{e(CARD["gift"])}</p>
          <p class="ga-nights">{e(CARD["nights"])}</p>
          <p class="ga-call">{CARD["call"]} <span class="ga-tel">{PHONE}</span>.</p>
        </div>
        <div class="ga-foot"><span class="ga-label">{CARD["foot"]}</span></div>
      </article>
    </div>'''


def head_section(eyebrow, h1, lead='', actions=''):
    lead = f'\n        <p class="lf-lead">{lead}</p>' if lead else ''
    return f'''
    <section class="lf-sec lf-dark lf-center ga-head" aria-labelledby="ga-h">
      <div class="lf-wrap">
        <p class="lf-eyebrow">{eyebrow}</p>
        <h1 class="lf-h1" id="ga-h">{h1}</h1>{lead}{actions}
      </div>
    </section>
'''


CALL = (f'<a href="tel:+17065024823">{WORDS["call_mick"]}</a> or <a href="sms:+17065024823">{WORDS["text_mick"]}</a> '
        f'at <span class="ga-tel">{PHONE}</span>.')


def description():
    """The pages' description: of three nights, or of nights once the gift comes in sizes."""
    return WORDS['description_sizes'] if SIZES_ON else WORDS['description']


def page_gift():
    W = WORDS
    # The lines that name the nights follow the sizes switch (SIZES_ON above). The "When" row keeps
    # the 3-night card's words as built; js/gift.js puts the one sentence for every size in its place
    # only while the engine sells all three (it names the one-night card's weeknights).
    lead = W['lead_sizes'] if SIZES_ON else W['lead']
    what_h = W['what_h_sizes'] if SIZES_ON else W['what_h']
    h, gtm = head_for(W['title'], description(), URL)
    what = ''.join(f'\n            <p>{escape(p, quote=False)}</p>' for p in W['what'])
    if getattr(B, 'GIVE_A_STAY', False):
        what = f'\n            <p class="ga-what__gift">{escape(W["gift_card"], quote=False)}</p>' + what
    body = head_section(W['eyebrow'], CARD['title'], escape(lead, quote=False),
                        f'\n        <div class="lf-actions" style="justify-content:center"><a href="#give" class="lf-link">{W["to_give"]}</a></div>') + f'''
    <section class="lf-sec lf-parch ga-show" aria-label="The card">
      <figure class="ga-figure">
        {card(W["sample_names"], W["sample_giver"])}
        <figcaption>{escape(W["card_caption"], quote=False)}</figcaption>
      </figure>
    </section>

    <section class="lf-sec lf-light ga-what" aria-labelledby="ga-what-h">
      <div class="lf-wrap ga-cols">
        <div>
          <p class="lf-eyebrow">{W["what_eyebrow"]}</p>
          <h2 class="lf-h2" id="ga-what-h">{what_h}</h2>
          <div class="lf-body ga-what__body">{what}
          </div>
        </div>
        <dl class="ga-terms">
          <div><dt>{W["when_h"]}</dt><dd data-ga-when>{escape(CARD["nights"], quote=False)}</dd></div>
          <div><dt>{W["choose_h"]}</dt><dd>{escape(W["choose"], quote=False)}</dd></div>
          <div><dt>{W["card_h"]}</dt><dd>{escape(W["card_how"], quote=False)}</dd></div>
        </dl>
      </div>
    </section>

    <!-- ========== THE PURCHASE PANEL (js/gift.js): POST /v1/gift/checkout, then Stripe ==========
         The amount shows here only, from the engine, right before payment. While the engine's
         gift route answers 404, the panel says to call or text Mick. -->
    <section class="lf-sec lf-parch ga-give" id="give" aria-labelledby="ga-give-h">
      <div class="ga-give__in">
        <h2 class="lf-h3" id="ga-give-h">{W["give_h"]}</h2>
        <p class="ga-give__lead">{escape(W["give_lead"], quote=False)}</p>
        <div id="ga-buy" class="ga-buy" data-api="{B.API}" data-product="golden-arrow" aria-live="polite">
          <p class="ga-wait" role="status">{W["opening"]}</p>
          <noscript><p class="ga-panel__lead">{CALL}</p></noscript>
        </div>
        <p class="ga-terms-line">{escape(CARD["nights"], quote=False)}</p>
      </div>
    </section>
    {words_block(PANEL_KEYS)}
'''
    return 'gift.html', h, gtm, body, '/book', True


def page_gift_card():
    W = WORDS
    h, gtm = head_for(W['card_title'], description(), CARD_URL, noindex=True)
    body = head_section(W['card_eyebrow'], CARD['title']) + f'''
    <section class="lf-sec lf-parch ga-cardpage" id="ga-card-page" data-api="{B.API}" aria-label="The card">
      <div class="ga-cardpage__in">
        <p class="ga-wait" role="status" data-ga-wait>{W["card_opening"]}</p>
        <noscript><p class="ga-note">This page needs JavaScript to show the card. {CALL}</p></noscript>
        <figure class="ga-figure" data-ga-card hidden>
          {card(fill=True)}
          <figcaption class="ga-message" data-ga-message hidden><span class="ga-message__from" data-ga-message-from></span><span class="ga-message__text" data-ga-message-text></span></figcaption>
        </figure>
        <p class="ga-status" data-ga-status hidden></p>
        <p class="ga-note" role="status" data-ga-note hidden></p>
        <!-- Lost card (no code, or one the engine cannot find): POST /v1/gift/resend {{email}}, then the
             engine's one sentence, whatever the answer. -->
        <form class="ga-lost" data-ga-lost novalidate hidden>
          <h2 class="ga-lost__h" id="ga-lost-h">{escape(W["lost_h"], quote=False)}</h2>
          <div class="gh-field"><label for="ga-lost-email">{W["lost_label"]}</label><input id="ga-lost-email" name="email" type="email" autocomplete="email" inputmode="email" required></div>
          <p class="gh-error" id="ga-lost-error" role="alert"></p>
          <button type="submit" class="lf-btn gh-btn--dark">{W["lost_send"]}</button>
          <p class="ga-lost__said" role="status" data-ga-lost-said hidden></p>
          <p class="gh-fine">{escape(W["questions"], quote=False)}</p>
        </form>
        <div class="ga-actions" data-ga-actions hidden>
          <button type="button" class="lf-btn" data-ga-dates hidden>{B.ACORN}{W["choose_dates"]}</button>
          <button type="button" class="lf-btn gh-btn--quiet" data-ga-print>{W["print"]}</button>
          <button type="button" class="lf-btn gh-btn--quiet" data-ga-share>{W["share"]}</button>
        </div>
        <div class="ga-share" data-ga-share-out hidden></div>
        <p class="ga-keep" data-ga-keep hidden>{escape(W["keep"], quote=False)}</p>
      </div>
    </section>
    {words_block(CARD_KEYS)}
'''
    return 'gift-card.html', h, gtm, body, '/book', True


def page_gift_thanks():
    """/gift/thanks?session_id=...: where Stripe returns the buyer (the engine's success_url). The
    session id is lifted out of the address bar by the keys script before Tag Manager loads; the
    page uses it only as a one-way hash. js/gift.js reads back how the card arrives, the buyer's email and the
    printed card from this tab's sessionStorage (ga_deliver: kept by the purchase panel before
    Stripe, never the note, never sent anywhere) and clears it once shown; with none, the general
    lines stand. It also pushes the sale for Google Ads, once per session and only on the engine's
    paid answer (js/gift.js Sold: GET /v1/gift/sold, the session sent to our own booking server and
    nowhere else; gift_purchase, transaction_id a hash of the session); the conversion action and
    its tag are Mick's clicks (loxley-rescue docs/site-tags.md, "Gift - Golden Arrow").
    Noindex."""
    W = WORDS
    h, gtm = head_for(W['thanks_title'], description(), URL + '/thanks', noindex=True)
    e = lambda t: escape(t, quote=False)
    body = f'''
    <section class="lf-sec lf-dark lf-note ga-thanks" id="ga-thanks" data-api="{B.API}" aria-labelledby="nt-h">
      <div class="lf-wrap lf-split">
        <div>
          <p class="lf-eyebrow">{W["thanks_eyebrow"]}</p>
          <h1 class="lf-h1" id="nt-h">{W["thanks_h1"]}</h1>
          <p class="lf-lead" data-ga-thanks-lead>{e(W["thanks_lead"])}</p>
          <div class="lf-body">
          <p data-ga-thanks-me>{e(W["thanks_body_me"])}</p>
          <p data-ga-thanks-you hidden></p>
          <p data-ga-thanks-printed>{e(W["thanks_printed_if"])}</p>
          <p>{e(W["thanks_choose"])}</p>
          <p>{e(W["thanks_help"])}</p>
          </div>
          <p class="lf-note__sign">Mick &amp; Livy</p>
          <div class="lf-actions"><a href="/" class="lf-link">Return home</a><a href="/treehouses" class="lf-link">See the treehouse</a></div>
        </div>
        <figure class="lf-photo">{B.pic('eq3a0907', 'The treehouse at dusk, its canvas glowing, the rope bridge strung with lights', '(min-width: 900px) 50vw, 100vw', eager=True)}</figure>
      </div>
    </section>
    {words_block(THANKS_KEYS)}
'''
    return 'gift-thanks.html', h, gtm, body, '/book', True


def page_gift_manage():
    """/gift/manage#token=...: the buyer's change page for a card emailed on a day they chose (engine
    ceo/golden-arrow-2: GET and POST /v1/gift/delivery). The token arrives after # in the buyer's
    letter and the keys script lifts it out of the address bar before Tag Manager loads; it goes to
    our own booking server and nowhere else. The note is shown and never changed. Noindex."""
    W = WORDS
    h, gtm = head_for(W['manage_title'], description(), URL + '/manage', noindex=True)
    body = head_section(W['manage_eyebrow'], W['manage_h1']) + f'''
    <section class="lf-sec lf-parch ga-cardpage ga-manage" id="ga-manage" data-api="{B.API}" aria-label="{W['manage_h1']}">
      <div class="ga-cardpage__in">
        <p class="ga-wait" role="status" data-ga-wait>{W["manage_opening"]}</p>
        <noscript><p class="ga-note">This page needs JavaScript. {CALL}</p></noscript>
        <p class="ga-note" role="status" data-ga-note hidden></p>
        <div class="ga-letter" data-ga-letter hidden>
          {ARROW}
          <p class="ga-letter__for">{CARD["for"]} <span data-v="names"></span></p>
          <p class="ga-letter__from">{CARD["from"]} <span data-v="giver"></span></p>
          <p class="ga-letter__when" data-v="when"></p>
          <div data-ga-letter-note hidden>
            <span class="ga-message__from">{W["manage_note_h"]}</span>
            <span class="ga-message__text" data-v="message"></span>
            <p class="ga-letter__fixed">{W["manage_note_fixed"]}</p>
          </div>
        </div>
        <p class="ga-saved" role="status" data-ga-saved></p>
        <div data-ga-change></div>
      </div>
    </section>
    {words_block(MANAGE_KEYS)}
'''
    return 'gift-manage.html', h, gtm, body, '/book', True


PAGES = [page_gift, page_gift_card, page_gift_thanks, page_gift_manage]

# 'u' is one unit of the card's 1080-wide design: every size below is the card's own, times u,
# so the card scales with its frame (a phone, a desk, a printed page) and stays the same card.
CSS = '''
.ga-head { padding-top: calc(var(--hdr-h) + clamp(44px, 8vw, 96px)); padding-bottom: clamp(48px, 7vw, 80px); }
.ga-head .lf-h1 { font-size: clamp(2.6rem, 9vw, 4.8rem); font-style: italic; }
.ga-head .lf-lead { margin-left: auto; margin-right: auto; }

.ga-show { padding-top: clamp(48px, 7vw, 88px); padding-bottom: clamp(48px, 7vw, 88px); }
/* width 100%: the stage has size containment, so a shrink-to-fit parent (a grid item with auto
   margins) would give it no width at all */
.ga-figure { margin: 0 auto; width: 100%; max-width: 540px; }
.ga-figure[hidden] { display: none; }
.ga-figure figcaption { margin-top: 18px; text-align: center; font-size: 1.1rem; line-height: 1.5; color: var(--stone); }

.ga-what .lf-h2 { color: var(--forest-deep); }
.ga-what__body { margin-top: 22px; }
.ga-what__gift { font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: 1.3rem; color: var(--forest-deep); }
/* the engine's price above the names (js/gift.js PRICE, in shadow): its figure, never typed here */
.ga-price { margin: 0 0 4px; font: 600 17px/1.3 'Montserrat', Arial, sans-serif; color: var(--forest-deep); font-variant-numeric: lining-nums; }
.ga-price small { font-weight: 400; font-size: 14px; color: var(--stone); }
.ga-cols { display: grid; gap: 44px; }
@media (min-width: 900px) { .ga-cols { grid-template-columns: 1.1fr 1fr; gap: 72px; align-items: start; } }
.ga-terms { margin: 0; display: grid; gap: 0; }
.ga-terms > div { padding: 20px 0; border-top: 1px solid rgba(44, 34, 25, 0.14); }
.ga-terms > div:last-child { border-bottom: 1px solid rgba(44, 34, 25, 0.14); }
.ga-terms dt { font-family: 'Montserrat', sans-serif; font-weight: 500; font-size: 0.6875rem; letter-spacing: 0.28em; text-transform: uppercase; color: var(--stone); }
.ga-terms dd { margin: 8px 0 0; font-size: 1.2rem; line-height: 1.6; color: var(--bark); }

.ga-give { scroll-margin-top: var(--hdr-h); padding-top: clamp(56px, 8vw, 96px); padding-bottom: clamp(56px, 8vw, 96px); }
.ga-give__in { max-width: 34rem; margin: 0 auto; }
.ga-give .lf-h3 { color: var(--forest-deep); font-size: clamp(1.75rem, 5vw, 2.3rem); text-align: center; }
.ga-give__lead { margin: 10px 0 28px; text-align: center; font-size: 1.2rem; line-height: 1.5; color: var(--stone); }
.ga-buy { background: var(--linen); border: 1px solid rgba(44, 34, 25, 0.12); padding: clamp(20px, 5vw, 32px); }
.ga-wait { margin: 0; font-size: 1.15rem; color: var(--stone); text-align: center; }
.ga-form { display: grid; gap: 16px; }
.ga-form .gh-field small { display: block; margin-top: 6px; font-size: 15px; line-height: 1.4; color: var(--stone); }
.ga-ship { border: 0; margin: 0; padding: 0; display: grid; gap: 14px; min-width: 0; }
.ga-ship[hidden] { display: none; }
.ga-ship legend { padding: 0; margin-bottom: 4px; }
.ga-row2 { display: grid; gap: 14px; grid-template-columns: 1fr 1fr; }
.ga-panel__lead { margin: 0; font-family: 'Cormorant Garamond', Georgia, serif; font-size: 1.35rem; line-height: 1.45; color: var(--forest-deep); }
.ga-calls { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 20px; }
.ga-calls .lf-btn { padding: 0 12px; }
.ga-panel__lead a, .ga-note a { color: var(--forest-deep); text-decoration: underline; text-underline-offset: 3px; }
.ga-tel { white-space: nowrap; font-variant-numeric: lining-nums; }
.ga-confirm { display: grid; gap: 14px; }
.ga-confirm .gh-eyebrow { margin: 0; }
.ga-confirm__names { margin: 0; font-family: 'Cormorant Garamond', Georgia, serif; font-size: 1.45rem; line-height: 1.3; color: var(--forest-deep); overflow-wrap: anywhere; }
.ga-confirm__names span { display: block; font-style: italic; font-size: 1.2rem; color: var(--stone); }
.ga-confirm .gh-lines { margin: 4px 0 0; }
.ga-confirm .gh-fine { margin: 0; overflow-wrap: anywhere; }
.ga-confirm .lf-btn { width: 100%; }
.ga-terms-line { margin: 22px 0 0; text-align: center; font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-size: 1.15rem; line-height: 1.5; color: var(--stone); }

.ga-cardpage { padding-top: clamp(40px, 7vw, 80px); }
.ga-cardpage__in { max-width: 540px; margin: 0 auto; display: grid; gap: 22px; }
.ga-note { margin: 0; font-family: 'Cormorant Garamond', Georgia, serif; font-size: 1.35rem; line-height: 1.45; color: var(--forest-deep); text-align: center; }
.ga-note[hidden], .ga-actions[hidden], .ga-keep[hidden], .ga-share[hidden], .ga-actions [hidden] { display: none; }
.ga-actions { display: grid; gap: 12px; }
.ga-actions .lf-btn { width: 100%; }
.ga-keep { margin: 0; text-align: center; font-size: 1.05rem; line-height: 1.5; color: var(--stone); }
.ga-share { display: grid; gap: 8px; }
.ga-share p { margin: 0; font-size: 1.05rem; color: var(--stone); text-align: center; }
.ga-share input { width: 100%; min-height: 48px; padding: 10px 12px; border: 1px solid var(--driftwood); background: var(--cream); font: 15px/1.3 'Montserrat', sans-serif; color: var(--bark); }

/* ---- the card ---- */
.ga-stage { container-type: inline-size; width: 100%; max-width: 540px; margin: 0 auto; }
.ga-card {
  --u: calc(100cqw / 1080); position: relative; overflow: hidden; width: 100%; aspect-ratio: 1080 / 1350;
  background: var(--linen); color: var(--bark); box-shadow: 0 18px 50px rgba(20, 36, 24, 0.18);
  font-size: calc(16 * var(--u)); line-height: normal;   /* the card's own page: 16 px on 1080, so no line box grows from the site's type */
  -webkit-font-smoothing: antialiased; font-kerning: normal; -webkit-print-color-adjust: exact; print-color-adjust: exact;
}
.ga-card p { margin: 0; }
.ga-card img { display: block; max-width: none; }
.ga-card .ga-frame { position: absolute; inset: calc(34 * var(--u)); border: max(1px, calc(1.5 * var(--u))) solid rgba(196, 162, 101, 0.75); pointer-events: none; }
.ga-card .ga-top { position: absolute; left: calc(96 * var(--u)); right: calc(96 * var(--u)); top: calc(116 * var(--u)); display: flex; gap: calc(64 * var(--u)); align-items: stretch; }
.ga-card .ga-plate { --w: calc(384 * var(--u)); position: relative; flex: none; width: var(--w); align-self: flex-start; }
.ga-card .ga-arch { width: var(--w); height: calc(var(--w) * 10 / 7); border-radius: calc(var(--w) / 2) calc(var(--w) / 2) 0 0; overflow: hidden; background: var(--ink); }
.ga-card .ga-arch img { width: 100%; height: 100%; object-fit: cover; object-position: 35% 50%; }
.ga-card .ga-plate::before {
  content: ''; position: absolute; left: calc(var(--w) * -0.034); top: calc(var(--w) * -0.034);
  width: calc(var(--w) * 1.068); height: calc(var(--w) * 10 / 7 + var(--w) * 0.068);
  border: max(0.75px, calc(1.6 * var(--u))) solid var(--gold); border-radius: calc(var(--w) * 0.534) calc(var(--w) * 0.534) 0 0; pointer-events: none;
}
.ga-card .ga-finial { position: absolute; z-index: 1; left: 50%; top: calc(var(--w) * -0.106); width: calc(var(--w) * 0.058); height: calc(var(--w) * 0.0725); transform: translateX(-50%); color: var(--gold); }
.ga-card .ga-finial svg { display: block; width: 100%; height: 100%; }
.ga-card .ga-side { flex: 1; min-width: 0; display: flex; flex-direction: column; padding-top: calc(14 * var(--u)); }
.ga-card .ga-wordmark { width: 100%; height: auto; margin-left: -1%; }
.ga-card .ga-title { font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-weight: 400; font-size: calc(68 * var(--u)); line-height: 1.04; color: var(--forest-deep); margin-top: calc(44 * var(--u)); text-wrap: balance; letter-spacing: -0.005em; }
.ga-card .ga-subtitle { font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-weight: 500; font-size: calc(36 * var(--u)); line-height: 1.2; color: var(--stone); margin-top: calc(14 * var(--u)); }
.ga-card .ga-sig { margin-top: auto; }
.ga-card .ga-rule { width: calc(72 * var(--u)); height: 0; border-top: max(1px, calc(1.5 * var(--u))) solid var(--gold); margin: 0 0 calc(34 * var(--u)); }
.ga-card .ga-for { font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: calc(47 * var(--u) * var(--ns, 1)); line-height: 1.1; color: var(--forest-deep); overflow-wrap: break-word; text-wrap: balance; }
.ga-card .ga-from { font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-weight: 500; font-size: calc(37 * var(--u) * var(--ns, 1)); line-height: 1.2; color: var(--stone); margin-top: calc(12 * var(--u)); overflow-wrap: break-word; text-wrap: balance; }
.ga-card .ga-label { font-family: 'Montserrat', sans-serif; font-weight: 500; text-transform: uppercase; letter-spacing: 0.28em; }
.ga-card .ga-giftno { font-size: calc(22 * var(--u)); letter-spacing: 0.24em; color: var(--gold-text); margin-top: calc(34 * var(--u)); }
.ga-card .ga-giftno[hidden] { display: none; }
/* --ns: long names step down (js/gift.js fit) until the dedication sits beside the photo */
.ga-card .ga-body { position: absolute; left: calc(96 * var(--u)); right: calc(96 * var(--u)); top: calc(728 * var(--u)); }
.ga-card .ga-arrow { display: block; width: calc(440 * var(--u)); height: calc(23.5 * var(--u)); margin: 0; color: var(--gold); opacity: 1; }
.ga-card .ga-gift { font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: calc(43 * var(--u)); line-height: 1.32; color: var(--bark); margin-top: calc(38 * var(--u)); text-wrap: pretty; }
.ga-card .ga-nights { font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-weight: 500; font-size: calc(35 * var(--u)); line-height: 1.3; color: var(--stone); margin-top: calc(28 * var(--u)); }
.ga-card .ga-call { font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: calc(37 * var(--u)); line-height: 1.3; color: var(--bark); margin-top: calc(20 * var(--u)); }
.ga-card .ga-tel { font-variant-numeric: lining-nums; white-space: nowrap; }
.ga-card .ga-foot { position: absolute; left: calc(96 * var(--u)); right: calc(96 * var(--u)); bottom: calc(84 * var(--u)); text-align: center; border-top: max(1px, calc(1 * var(--u))) solid rgba(196, 162, 101, 0.6); padding-top: calc(26 * var(--u)); }
.ga-card .ga-foot .ga-label { font-size: calc(23 * var(--u)); letter-spacing: 0.24em; color: var(--stone); }

/* ---- round two: how the card arrives (the purchase panel) ---- */
.ga-deliver { border: 0; margin: 0; padding: 0; min-width: 0; display: grid; gap: 10px; }
.ga-deliver legend { padding: 0; margin-bottom: 8px; font-family: 'Montserrat', Arial, sans-serif; font-size: 12px; font-weight: 600; letter-spacing: 1px; color: var(--forest); }
.ga-choice { display: flex; gap: 12px; align-items: center; min-height: 52px; padding: 12px 14px; border: 1px solid var(--driftwood); background: var(--cream); cursor: pointer; font-size: 17px; line-height: 1.35; color: var(--bark); }
.ga-choice:has(input:checked) { border-color: var(--forest-deep); background: var(--white); }
.ga-choice input { flex: none; width: 22px; height: 22px; margin: 0; accent-color: var(--forest-deep); }
.ga-them { display: grid; gap: 14px; padding: 4px 0 0 14px; border-left: 2px solid rgba(26, 46, 26, 0.18); }
.ga-them[hidden] { display: none; }
.ga-picks { display: flex; flex-wrap: wrap; gap: 8px; }
.ga-picks > span { width: 100%; font-family: 'Montserrat', Arial, sans-serif; font-size: 12px; font-weight: 600; letter-spacing: 1px; color: var(--forest); }
.ga-pick { min-height: 44px; padding: 0 16px; border: 1px solid var(--driftwood); border-radius: 999px; cursor: pointer; background: var(--cream); color: var(--bark); font: 14px/1.2 'Montserrat', Arial, sans-serif; }
.ga-pick[aria-pressed="true"] { background: var(--forest-deep); border-color: var(--forest-deep); color: var(--on-dark); }
.ga-form .gh-field textarea { width: 100%; min-height: 128px; padding: 12px 14px; border: 1px solid var(--driftwood); background: var(--cream); border-radius: 0; resize: vertical;
  font: 400 17px/1.5 'Cormorant Garamond', Georgia, serif; color: var(--bark); }
.ga-form .gh-field textarea:focus { outline: 2px solid var(--gold); border-color: var(--gold); }
.ga-count { display: block; margin-top: 6px; text-align: right; font: 13px/1.3 'Montserrat', Arial, sans-serif; color: var(--stone); font-variant-numeric: tabular-nums; }
.ga-confirm__note { margin: 0; padding: 12px 14px; border-left: 2px solid var(--gold); background: var(--cream); font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-size: 1.15rem; line-height: 1.5; color: var(--bark); white-space: pre-line; overflow-wrap: anywhere; }

/* ---- the gift in its sizes (in shadow, js/gift.js SIZES): one card per size the engine sells ---- */
.ga-sizes { border: 0; margin: 0; padding: 0; min-width: 0; display: grid; gap: 12px; }
.ga-sizes legend { padding: 0; margin-bottom: 8px; font-family: 'Montserrat', Arial, sans-serif; font-size: 12px; font-weight: 600; letter-spacing: 1px; color: var(--forest); }
.ga-size { position: relative; display: grid; grid-template-columns: 84px minmax(0, 1fr); gap: 14px; align-items: start; padding: 12px 14px; border: 1px solid var(--driftwood); background: var(--cream); cursor: pointer; color: var(--bark); }
.ga-size:has(input:checked) { border-color: var(--forest-deep); background: var(--white); box-shadow: inset 0 0 0 1px var(--forest-deep); }
.ga-size:has(input:focus-visible) { outline: 2px solid var(--forest-deep); outline-offset: 3px; }
/* the card is the control: its radio stays for the keyboard and the screen reader, out of sight */
.ga-size input { position: absolute; width: 1px; height: 1px; margin: -1px; padding: 0; border: 0; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.ga-size__front { display: block; width: 84px; height: auto; aspect-ratio: 5 / 7; object-fit: cover; box-shadow: 0 6px 18px rgba(20, 36, 24, 0.18); }
.ga-size__text { display: grid; gap: 5px; min-width: 0; }
.ga-size__name { font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: 1.3rem; line-height: 1.2; color: var(--forest-deep); }
.ga-size__price { font: 600 15px/1.3 'Montserrat', Arial, sans-serif; color: var(--bark); font-variant-numeric: lining-nums; }
.ga-size__price small { font-weight: 400; font-size: 13px; color: var(--stone); }
.ga-size__terms { font-size: 15px; line-height: 1.45; color: var(--stone); }
.ga-size__out { font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-size: 1.1rem; line-height: 1.4; color: var(--forest-deep); }
.ga-size--out { cursor: default; }
.ga-size--out .ga-size__front { filter: grayscale(1); opacity: 0.6; }
.ga-size--noart { grid-template-columns: minmax(0, 1fr); }   /* a size the page has no front for yet: its words take the width */
.ga-chosen { margin: 0; display: flex; flex-wrap: wrap; gap: 4px 10px; align-items: baseline; font-size: 15px; line-height: 1.4; color: var(--stone); }
.ga-chosen strong { font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: 1.25rem; color: var(--forest-deep); }
.ga-confirm__size { margin: 0; font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-size: 1.2rem; color: var(--stone); }
.ga-card .ga-gift[hidden], .ga-card .ga-subtitle[hidden], .ga-card .ga-nights[hidden] { display: none; }   /* a card of another size: a line not yet heard, or words the engine sends none of */
.ga-terms-line[hidden] { display: none; }

.ga-mail-hint { margin: 6px 0 0 34px; font-size: 15px; line-height: 1.45; color: var(--stone); }
.ga-mine { overflow-wrap: anywhere; }
.ga-inline { display: inline; padding: 12px 6px; margin: -12px -6px; border: 0; background: none; cursor: pointer;
  font: inherit; color: var(--forest-deep); text-decoration: underline; text-underline-offset: 3px; }
.ga-inline:focus-visible { outline: 2px solid var(--forest-deep); outline-offset: 0; }

/* ---- round two: the card page ---- */
.ga-message { display: block; margin: 0; padding: 22px 24px 26px; background: var(--linen); border-top: 1px solid rgba(196, 162, 101, 0.6);
  box-shadow: 0 18px 50px rgba(20, 36, 24, 0.12); text-align: center; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.ga-message[hidden] { display: none; }
.ga-message__from { display: block; font-family: 'Montserrat', sans-serif; font-weight: 500; font-size: 0.6875rem; letter-spacing: 0.24em; text-transform: uppercase; color: var(--gold-text); }
.ga-message__text { display: block; margin-top: 12px; font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-weight: 500; font-size: 1.3rem; line-height: 1.5; color: var(--forest-deep); white-space: pre-line; overflow-wrap: anywhere; text-wrap: pretty; }
.ga-status { margin: 0; text-align: center; font-family: 'Montserrat', sans-serif; font-weight: 500; font-size: 0.75rem; letter-spacing: 0.22em; text-transform: uppercase; color: var(--gold-text); }
.ga-status[hidden], .ga-lost[hidden], .ga-lost [hidden] { display: none; }
.ga-lost { display: grid; gap: 14px; padding: clamp(20px, 5vw, 28px); background: var(--linen); border: 1px solid rgba(44, 34, 25, 0.12); }
.ga-lost__h { margin: 0; font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: 1.45rem; line-height: 1.3; color: var(--forest-deep); }
.ga-lost .lf-btn { width: 100%; }
.ga-lost__said { margin: 0; font-family: 'Cormorant Garamond', Georgia, serif; font-size: 1.3rem; line-height: 1.45; color: var(--forest-deep); }
.ga-lost .gh-fine { margin: 0; }

/* The reveal, on a card's first open on this device: the arch's two doors part onto the photo in
   under a second. Nothing else moves; the gift number is never covered. None with reduced motion. */
.ga-card .ga-arch { position: relative; }
.ga-card.is-opening .ga-arch::before, .ga-card.is-opening .ga-arch::after {
  content: ''; position: absolute; z-index: 1; top: 0; bottom: 0; width: 50.5%; background: var(--ink);
  animation: ga-door-l 0.75s cubic-bezier(0.65, 0, 0.35, 1) 0.1s both;
}
.ga-card.is-opening .ga-arch::before { left: 0; border-right: max(1px, calc(1.5 * var(--u))) solid var(--gold); }
.ga-card.is-opening .ga-arch::after { right: 0; border-left: max(1px, calc(1.5 * var(--u))) solid var(--gold); animation-name: ga-door-r; }
@keyframes ga-door-l { to { transform: translateX(-102%); } }
@keyframes ga-door-r { to { transform: translateX(102%); } }
@media (prefers-reduced-motion: reduce) { .ga-card.is-opening .ga-arch::before, .ga-card.is-opening .ga-arch::after { content: none; animation: none; } }

/* ---- the buyer's change page, in the card's look ---- */
.ga-letter { position: relative; padding: clamp(28px, 7vw, 44px) clamp(22px, 6vw, 40px); background: var(--linen); text-align: center;
  box-shadow: 0 18px 50px rgba(20, 36, 24, 0.18), inset 0 0 0 10px var(--linen), inset 0 0 0 11px rgba(196, 162, 101, 0.75); }
.ga-letter[hidden] { display: none; }
.ga-letter .ga-arrow { display: block; width: min(220px, 60%); height: auto; margin: 0 auto 22px; color: var(--gold); }
.ga-letter__for { margin: 0; font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: 1.7rem; line-height: 1.15; color: var(--forest-deep); overflow-wrap: anywhere; }
.ga-letter__from { margin: 6px 0 0; font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-weight: 500; font-size: 1.3rem; color: var(--stone); overflow-wrap: anywhere; }
.ga-letter__when { margin: 22px 0 0; padding-top: 18px; border-top: 1px solid rgba(196, 162, 101, 0.6); font-size: 1.2rem; line-height: 1.5; color: var(--bark); overflow-wrap: anywhere; }
.ga-letter .ga-message__from { margin-top: 22px; }
.ga-letter__fixed { margin: 10px 0 0; font-size: 0.95rem; color: var(--stone); }
.ga-change { display: grid; gap: 14px; padding: clamp(20px, 5vw, 28px); background: var(--linen); border: 1px solid rgba(44, 34, 25, 0.12); }
.ga-change__h { margin: 0; font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 500; font-size: 1.45rem; line-height: 1.3; color: var(--forest-deep); }
.ga-change .lf-btn { width: 100%; }
.ga-saved { margin: 0; font-family: 'Cormorant Garamond', Georgia, serif; font-size: 1.25rem; line-height: 1.45; color: var(--forest-deep); }
.ga-saved:empty { display: none; }
.ga-manage .lf-btn:focus-visible, .ga-manage .ga-pick:focus-visible { outline: 2px solid var(--forest-deep); outline-offset: 3px; }

/* The floating Book button stays off the gift's pages: on a phone it sat over the purchase panel's
   fields (2026-10-25), and every one of these pages carries its own way on. */
body:has(#ga-buy, #ga-card-page, #ga-manage, #ga-thanks) .book-fab { display: none !important; }

/* Keyboard focus, seen on the light panels too (the site's button ring is linen, for dark ground). */
.ga-give .lf-btn:focus-visible, .ga-cardpage .lf-btn:focus-visible, .ga-buy .gh-back:focus-visible,
.ga-pick:focus-visible, .ga-choice:has(input:focus-visible), .ga-buy .gh-optin:has(input:focus-visible) { outline: 2px solid var(--forest-deep); outline-offset: 3px; }

/* Printed from the browser: the card alone, centred, 7 inches wide (fits Letter and A4); with a
   note, 6 inches, so the card and its note share one page. */
@media print {
  body:has(#ga-card-page) .lf-hdr, body:has(#ga-card-page) .lf-menu, body:has(#ga-card-page) .lf-foot,
  body:has(#ga-card-page) .book-fab, body:has(#ga-card-page) .skip-link, body:has(#ga-card-page) .ga-head,
  body:has(#ga-card-page) .ga-wait, body:has(#ga-card-page) .ga-note, body:has(#ga-card-page) .ga-actions,
  body:has(#ga-card-page) .ga-share, body:has(#ga-card-page) .ga-keep, body:has(#ga-card-page) .ga-status,
  body:has(#ga-card-page) .ga-lost { display: none !important; }
  body:has(#ga-card-page), body:has(#ga-card-page) main, .ga-cardpage { background: #fff !important; }
  .ga-cardpage { padding: 0 !important; }
  .ga-cardpage__in, .ga-cardpage .ga-figure, .ga-cardpage .ga-stage { max-width: 7in; }
  .ga-cardpage .ga-card, .ga-cardpage .ga-message { box-shadow: none; break-inside: avoid; }
  .ga-cardpage .ga-figure:has(.ga-message:not([hidden])), .ga-cardpage .ga-figure:has(.ga-message:not([hidden])) .ga-stage { max-width: 6in; }
  .ga-cardpage .ga-message { padding: 0.18in 0.3in 0.22in; }
  .ga-cardpage .ga-message__text { font-size: 12.5pt; }
}
'''

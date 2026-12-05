"""/anniversary: a founding couple's yearly night (loxley-rescue GATEHOUSE-SPEC 40; the Chief's route of
2026-12-05, chief docs/routes/loxleyforest/2026-12-05-anniversary-and-bundle-pages.md). DARK: the words
are the Writer's (slots a1 to a13 below, sent to the Chief 2026-12-05) by Mick's hash; until APPROVED_SHA256
names that hash the page shows /book's own line and asks the engine nothing.

The couple opens https://loxleyforest.com/anniversary#token=<token> from the yearly letter; the token rides
the fragment, lifted by the head's keys script before anything loads (scripts/site/build_v2.py KEYS_SCRIPT
lifts "token"), exactly as /manage keeps it; the engine refuses to raise the letter's card for any other
link shape. No name on the page: the letter greets them.

The engine (the Forge's contract, read from its code 2026-12-05; served at 4da6df1, off):
  GET  /v1/anniversary?token=   200 only for state "held" or "offered_other": {state, year 1..5,
       anniversary (their own night), night (the night this link books), check_out, nights 1, price_cents
       (their wedding night's rate), taxes_cents, total_cents, lines (quote's own), held_until, last_day
       (the date to print), modes ["deposit", "full"] by /book's rule}; everything else 404 {"error":
       "not found"} (claimed, released, waiting, skipped, unknown, the switch off): the closed line.
  GET  /v1/agreement             the stay agreement, read exactly as /book reads it.
  POST /v1/anniversary/claim    {token, mode, guests, dogs, agreement_version, typed_name} -> /book's
       checkout shape {stay, hold_until, total_cents, later, summary, client_secret, confirmed false,
       due_now_cents}: Stripe's embedded checkout in place. Refusals {error}: 404 not found; 409 the
       night taken meanwhile; 422 "That anniversary night cannot be booked this way." or an agreement or
       party error (400 for guests or dogs missing); 503 the agreement not published.
  Stripe returns them to /booked?session_id=, whose reply carries occasion "anniversary" for these stays,
  so /booked's heading and line are this page's paid words (pages/guest.py carries this module's block).

Reused, already approved on /book, no new words: the guests and dogs fields and their ceilings, the pay
modes' titles and lines, the booking summary's labels, the stay agreement's short box and fine line, the
tick line, "Type your full name to sign", the validation sentences, the Stripe fine print. The seat's own:
the browser title (the Chief, 2026-12-05: stands unless Mick says otherwise).

Architecture settled by the Chief 2026-12-05: one whole all-in total per plan; nothing else here.
"""
import hashlib
import json
import sys
from html import escape

import build_v2 as B

PHONE = '706-502-4823'
URL = B.SITE + '/anniversary'
TITLE = 'Your night · Loxley Forest'
# /book's own line, live and ratified as the site's: what the page says while its words wait for Mick,
# and without JavaScript.
NOT_READY = 'Questions? Call or text 706-502-4823, or write to stay@loxleyforest.com.'

# =============================================================================================
# WORDS, the Writer's slots (a1 to a13 as sent to the Chief 2026-12-05). Each placeholder names its
# slot; the Writer's words replace them verbatim, then Mick's yes by the hash the build prints.
# {{...}} is filled by the engine's figures: night_long, check_out_long, year, price (the wedding
# night's rate), all_in (the total), last_day_long, today_amount.
# =============================================================================================
# The Writer's words of 2026-12-05 (chief docs/drafts/2026-12-05-anniversary-page-and-plan-words.md), verbatim,
# the Chief's working copy for the dark build, with the Forge's five answers of the same day (chief d18aa31):
#   (1) a3 carries {{year_word}}, "first" to "fifth", which the engine sends (loxley-rescue 79c04bd);
#   (2) a9's {{today_amount}} is what is charged today for the way they pick, from the engine's summary per mode
#       (summary[mode].today_cents, as /v1/quote's), so with a deposit the button reads the deposit;
#   (3) a12 "Nothing was charged." is true: the claim is posted before Stripe mounts, so a 409 comes before any card;
#   (4) a5's 3:00 PM in and 11:00 AM out hold for an anniversary night;
#   (5) nights print as a digit (spec 41's b1 and b2, not this page).
WORDS = {
    'held_h1': 'Your night came back around',
    'offered_h1': 'A night for your anniversary week',
    'held_lead': ('The bridge still has its small warm lights, and the treehouse is still waiting at the far end. Your {{year_word}} '
                  'anniversary comes around on {{night_long}}. It\'s open, and it\'s yours first. We keep the ledger. You just come home.'),
    'offered_lead': ('The bridge still has its small warm lights, and the treehouse is still waiting at the far end. Your own night '
                     'was already booked by the time it came around. So we\'d like to offer you the nearest open night that week: '
                     '{{night_long}}. It isn\'t held, so it\'s open to anyone until it\'s booked.'),
    'night_line': '{{night_long}}. One night: in at 3:00 PM, out by 11:00 AM the next morning.',
    'price_line': ('{{price}} plus tax, {{all_in}} all in. That\'s what the treehouse cost the night you married. It isn\'t a free '
                   'night. It\'s your night, at your price.'),
    'held_until': ('Held for you through {{last_day_long}}. Until then it\'s yours before anyone\'s. If you let it pass, it goes '
                   'back on the calendar, and that\'s alright.'),
    'offer_until': 'The offer runs through {{last_day_long}}, as long as the night is still open.',
    'pay': 'Book this night for {{today_amount}}',
    'paid_h1': 'Your night is booked.',
    'paid': 'We\'ll see you on {{night_long}}. The same bridge will be waiting. Your confirmation is on its way by email.',
    'closed': ('This night isn\'t open here anymore. If you\'ve already booked it, your confirmation email has everything. If not, '
               'call or text 706-502-4823 and we\'ll tell you what\'s open. The forest isn\'t going anywhere.'),
    'taken': 'That night was booked a moment before you. Nothing was charged. Call or text 706-502-4823 and we\'ll tell you what\'s open.',
    'cannot': 'This night can\'t be booked here. Call or text 706-502-4823 and we\'ll tell you what\'s open.',
}
# The SHA-256 of WORDS (words_sha256) once Mick has approved every word. None: not yet.
APPROVED_SHA256 = None

# Approved on /book already (js/gatehouse.js), repeated here word for word so js/anniversary.js reads them
# from one block. Not in the hash: they are not new words.
REUSED = {
    'loading': 'One moment…',
    'failure': 'Something went wrong just now. Please try again in a moment.',
    'questions': 'Questions? Call or text Mick at 706-502-4823.',
    'guests_label': 'Guests, up to 6',
    'dogs_label': 'Dogs, up to 2',
    'who_h': 'Who is coming',
    'summary_h': 'Your booking summary',
    'total': 'Total',
    'due_today': 'Due today',
    'balance_on': 'Balance, will be charged on {{balance_date}}',
    'deposit_title': 'Reserve with {{today_amount}} today',
    'deposit_sub': 'A retainer deposit, non-refundable.',
    'deposit_rest': 'The rest, {{balance}}, will be charged on {{balance_date}}.',
    'full_title': 'Pay in full, {{all_in}}',
    'full_sub': 'Nothing more to pay.',
    'agreement_h': 'Your stay agreement',
    'agreement_brief': "In short, in the agreement's own words. The full text covers payment, changes, cancellations and the risks of the forest.",
    'agreement_full': 'Shown in full. It covers payment, changes, cancellations and the risks of the forest.',
    'agreement_more': 'Read the full agreement',
    'agreement_missing': 'The stay agreement could not load, so we cannot take a booking on this page just now. Please refresh, or call or text 706-502-4823.',
    'tick_release': "I'm 18 or older and have read and agree to the stay agreement, liability waiver included.",
    'tick_plain': 'I have read the stay agreement above and agree to it.',
    'sign_label': 'Type your full name to sign',
    'need_guests': 'Please choose how many guests are coming, up to 6.',
    'need_dogs': 'Please choose how many dogs are coming, up to 2.',
    'need_tick': 'Please tick the box to accept the stay agreement.',
    'need_sign': 'Please type your full name to sign the agreement.',
    'stripe_fine': 'Payment is by Stripe, on this page. Questions? Call or text 706-502-4823.',
    'paying_h': 'Secure payment',
    'paying_line': '{{today_amount}} due today, of {{all_in}}.',
    'paying_back': '‹ Back to your details',
}


def words_sha256(words=None):
    """The hash Mick's approval names: WORDS as canonical JSON."""
    return hashlib.sha256(json.dumps(words or WORDS, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def ready():
    return APPROVED_SHA256 is not None and words_sha256() == APPROVED_SHA256


def words_block():
    """The words js/anniversary.js (and js/gatehouse-stay.js on /booked) read, as JSON in the page; `ready`
    only when they are the words Mick approved. '</' is escaped so nothing in it can close the tag."""
    data = dict(WORDS, ready=ready(), not_ready=NOT_READY, reused=REUSED, title=TITLE)
    body = json.dumps(data, ensure_ascii=False, sort_keys=True).replace('</', '<\\/')
    return f'<script type="application/json" id="lf-anniversary-words">{body}</script>'


def _book():
    mod = sys.modules.get('lfpage_book')
    assert mod is not None and hasattr(mod, 'HERO_PHOTO'), 'pages/book.py loads before pages/anniversary.py'
    return mod


def page_anniversary():
    book = _book()
    # The terms page's head with this page's own title and canonical, noindex (pages/gift.py head_for),
    # Tag Manager as /manage has it (the keys script runs first), and /book's hero preload.
    h, gtm = sys.modules['lfpage_gift'].head_for(TITLE if ready() else 'Loxley Forest',
                                                 'Loxley Forest, Dahlonega, Georgia.', URL, noindex=True)
    h = h.replace('</head>', '  ' + book.HERO_PRELOAD + '\n</head>', 1)
    body = f'''
    <!-- ========== YOUR NIGHT: the bridge at dusk; the words come with the script, once approved ========== -->
    <section class="lf-sec lf-dark lf-center lf-bk-top eo-top" aria-labelledby="an-h">
      {book.HERO_PHOTO}
      <div class="lf-wrap">
        <p class="lf-eyebrow" data-an-eyebrow>Dahlonega, Georgia</p>
        <h1 class="lf-h1" id="an-h" data-an-h1>Loxley Forest</h1>
        <p class="lf-lead" data-an-lead hidden></p>
      </div>
    </section>

    <!-- ========== THE NIGHT (js/anniversary.js): GET /v1/anniversary, the stay agreement as /book reads it,
         POST /v1/anniversary/claim and Stripe's embedded checkout in place. The token never rides a URL a
         server logs. ========== -->
    <section class="lf-sec lf-parch eo an" id="an" data-api="{B.API}" data-stripe-key="{B.STRIPE_KEY}" data-phone="{PHONE}" aria-live="polite">
      <div class="eo__in">
        <p class="eo-wait" role="status" data-an-wait></p>
        <noscript><p class="eo-noscript">{escape(NOT_READY, quote=False)}</p></noscript>
        <div class="eo-body" data-an-body hidden></div>
      </div>
    </section>
    {words_block()}
'''
    return 'anniversary.html', h, gtm, body, '/book', True


CSS = '''
/* ---- /anniversary (pages/anniversary.py): the offer page's clothes (eo-*) and the booking page's (gh-*) ---- */
.an .eo-night { margin: 0 0 6px; font-family: var(--serif, Georgia, serif); font-size: 1.45rem; line-height: 1.3; }
.an .gh-fields { margin-top: 26px; }
.an .gh-booking { margin-top: 26px; }
.an .an-until { margin: 10px 0 0; font-size: 1rem; color: var(--stone, #6b6357); }
'''

print(f"anniversary: words sha256 {words_sha256()} ({'approved' if ready() else 'the Writer\'s slots, not yet Mick\'s'})")
PAGES = [page_anniversary]

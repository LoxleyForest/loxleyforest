"""The $750 hold, the 30% retainer and the text opt-in box, STAGED, under ONE hash.
Branch dark/checkout-hold (the Chief's route of 2026-12-21, ticket W3, on Mick's "Green light" and "Run it";
his ruling 5). NOTHING MERGES before his Dec 26 to 28 review.

DARK, twice over. (1) The words: nothing is written into any page until APPROVED_SHA256 names sha256(), Mick's own
yes, or LF_PREVIEW_HOLD=1 is set at build for the private preview. Off (every committed build), every built page is
main's byte for byte. (2) The engine: js/offer.js shows a hold or a 30% screen only when the engine itself sends
`staged_terms` (the Forge's F5, behind its own switch, off as shipped) AND those numbers equal the ones Counsel's
sentences were written for. If the engine sends staged terms this page has no approved words for, or other numbers,
the page shows only its "Questions?" line and never the old "Half today" beside a 30% amount.

THE WORDS are Counsel's, to the letter (scripts/site/counsel_hold.json). Since Mick's rulings of the morning of
2026-12-21 (the $750 hold is APPLIED to the retainer; the retainer is 30% of the package price BEFORE taxes and fees)
they are Counsel's second memo, chief docs/briefs/2026-12-21-counsel-gift-wording-and-retainer.md, section 1: its
"Hold screen" pair and its "Retainer screen" pair, each word for word, the second under the label "Retainer deposit
(non-refundable)". For a booking made inside thirty days of arrival (staged terms on, the engine offering no
retainer) the retainer pair's twin stands instead: Counsel's thirty-day memo, chief docs/briefs/
2026-12-21-counsel-thirty-day-sentence.md, the Forge's block retainer-screen-inside-30 (the Chief's word, Dec 21). (The first build printed the first memo's paragraph, sentences 1 to 4; that draft is kept in the
file only so the check can tell "the Forge has not restaged yet" from a real difference.) Counsel's sentences name
$750, 48 hours and 30% in their own words; the page never computes an amount, and the one figure it prints, on the
pay button, is the engine's. scripts/site/check_hold.js holds all of it.
The seat wrote TWO LABELS of its own, both marked for his ear, because a field and a section need a name:
SEAT_WORDS below.

THE TEXT BOX (Twilio's rules, chief docs/v2/scout-twilio-a2p-2026-12-21.md): Version A only, one box, EMPTY when the
page opens, never required, never ticked by script, apart from the agreement's own tick and from the email list.
Version B's second box (offers) is behind SMS_B, off, and an attorney reads it before it is ever on.
It stands in three places with the switch on: the public inquiry forms (/elopements and /book, and every landing
page that lifts them), posting sms_opt_in=yes only when ticked; the Invitation's hold step; and the made offer's
sign step.

THE ENGINE'S HALF, proposed to the Forge (its names win; this page follows):
  on GET /v1/invitation, POST /v1/your-day and POST /v1/offer, with its switch on:
      staged_terms {deposit_pct, hold_cents, hold_hours}; retainer_cents then is the 30%; due_today_cents for the
      retainer (the retainer less a hold already paid), else retainer_cents is charged.
  POST /v1/invitation/hold {token, names, sms_opt_in, sms_phone?} -> {token} as today, or {token, client_secret}
      when the hold is taken on a card: Stripe is mounted in place, and on return GET /v1/booked reads
      {status: "hold", offer_token}.
  POST /v1/offer/checkout gains sms_opt_in (true or false) and sms_phone (when typed).
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
COUNSEL_PATH = os.path.join(HERE, 'counsel_hold.json')
MEMOS = [os.path.join(os.path.dirname(ROOT), 'chief', 'docs', 'briefs', n) for n in
         ('2026-12-21-counsel-gift-wording-and-retainer.md', '2026-12-21-counsel-deposit-texts-alcohol.md',
          '2026-12-21-counsel-thirty-day-sentence.md', '2026-12-22-writer-checkout-screen-lines.md')]
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-21-checkout-hold-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_HOLD') == '1'
APPROVED_SHA256 = '3dbfbaf47b6b67cbfc7c61941fd05dbf2194b43ced8bd5e0d875a0af31a531f1'   # Mick's own yes by hash, 2026-12-28, pick D (chief docs/log.md at 2619c43: "Yes by hash 3dbfbaf4, the checkout with Counsel's hold line and the payment paragraph.")
SMS_B = False            # Version B's second box (offers). Off. A TCPA attorney reads it before it is ever on.
# THE FIRST TEXT BOX IS HELD BACK (the Chief, 2026-12-28, on the Forge's word that tonight's engine keeps no tick from the
# inquiry forms, the hold step or the sign step). While SMS_A is False the box is drawn NOWHERE: not on an inquiry form,
# not at the hold step, not at the sign step; its fine print and the "Mobile number" field cannot show; no page posts
# sms_opt_in. Its words stay in WORDS, approved under the same hash and unprinted: the hash covers the words, not whether
# the box is drawn, so turning this on later moves no hash. It goes on only when the engine keeps each tick with its time
# and the words shown. LF_PREVIEW_SMS=1 draws it in a private copy, for the check that proves both states.
SMS_A = os.environ.get('LF_PREVIEW_SMS') == '1'
# THE CALM SUMMARY (Mick, 2026-12-22, by the Chief; chief docs/briefs/2026-12-22-checkout-polish-words.md): part of
# these words and of their one hash since the restage of Dec 22 (it was built behind LF_PREVIEW_POLISH until Counsel's
# three-sentence hold screen came through the Forge's block, so the hash moved once, with all of it).
POLISH = True
POLISH_WORDS = {
    'total_label': 'Total',            # for "All in" (the Chief's pick of the Writer's two; not approved)
    'see_each_tax': 'See each tax',    # the Chief's three words for the closed list of the engine's own tax rows; not approved
}

C = json.load(open(COUNSEL_PATH, encoding='utf-8'))
N = C['numbers']

# The seat's own two labels, for his ear. Everything else is Counsel's or already live and approved.
SEAT_WORDS = {
    'sms_phone_label': 'Mobile number',        # the field that opens when the box is ticked and the engine has no number
    'terms_heading': 'Text Messages',          # the heading over Counsel's paragraph on /terms (its sections each have one)
}

WORDS = {k: C[k] for k in ('hold_screen', 'retainer_screen', 'retainer_screen_inside_30', 'line_payment_unanswered', 'line_card_declined',
                         'line_rest_page_open', 'opening_hold', 'opening_was', 'day_page', 'day_page_inside_30', 'retainer_screen_inside_30_parity', 'day_page_inside_30_parity', 'payment_label', 'payment_later_heading', 'agreement_label', 'retainer_label', 'sms_a_box', 'sms_a_disclosure', 'privacy', 'terms')}
WORDS.update(SEAT_WORDS)
if SMS_B:
    WORDS.update(sms_b_box=C['sms_b_box'], sms_b_disclosure=C['sms_b_disclosure'])

# THE HOLD LINE IS HIS PICK BY HASH (2026-12-24). Two are staged, each the Forge's own block copied by script: the
# STANDING one (hold-screen) and Counsel's ALTERNATIVE (hold-screen-alt: the same three sentences with the second one
# replaced). The page prints one of them at the Hold button. Each choice has its own hash and its own hash page; the
# hash he types decides which is built (no second value to set). LF_PREVIEW_HOLD_LINE=alt, with LF_PREVIEW_HOLD=1,
# builds the alternative in a private copy. The standing words and their hash are exactly as before this was added.
HOLD_LINES = {'standing': C['hold_screen'], 'alt': C.get('hold_screen_alt')}
HASH_PAGE_ALT = os.path.join(ROOT, 'docs', 'briefs', '2026-12-24-checkout-hold-alt-line-hash-page.md')


def _hash_of(words):
    held = {'words': words, 'numbers': N}
    if POLISH:
        held['polish'] = POLISH_WORDS
    return hashlib.sha256(json.dumps(held, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def sha256_for(pick):
    """The hash of the words with that hold line: 'standing' or 'alt' (None while no alternative is staged)."""
    return _hash_of(dict(WORDS, hold_screen=HOLD_LINES[pick])) if HOLD_LINES.get(pick) else None


HOLD_LINE = 'standing'
if HOLD_LINES['alt'] and ((PREVIEW and os.environ.get('LF_PREVIEW_HOLD_LINE') == 'alt') or (APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256_for('alt'))):
    HOLD_LINE = 'alt'
    WORDS['hold_screen'] = HOLD_LINES['alt']

HIS_TO_RULE = [
    'RULED Dec 21 and built in: the $750 hold is applied to the retainer (not released and billed again); the retainer is 30% of the package price before taxes and fees ($3,150 on The Falls); the balance carries all taxes and fees.',
    'RULED Dec 21, 11:44 AM, his words: "seven days, and whole amount inside 30." Seven days on a failed balance charge stands in the agreement paragraph. A booking made inside thirty days of arrival pays the whole amount at once: when the engine offers no retainer, the page shows only "All of it today" (the live label) with Counsel\'s inside-thirty-days pair under it (section 2b).',
    'FOR THE ACCOUNTANT, a flag only (Counsel): whether tax is due when the 30% is collected or only on a retainer that is kept.',
    'THE ENGINE DOES NOT TAKE A $750 HOLD OR A 30% RETAINER YET: the live checkout still charges half. The Forge is building that wiring (its F16) for his go; it has never captured a hold into a charge before, and the Chief advises it goes live on its own yes after one test booking end to end. Until the engine sends the staged terms these screens show nothing, so approving these words alone changes no charge.',
    'The pay button prints the engine\'s own figure for today (the rest of the retainer after the $750). The page works out nothing.',
    'THE ENGINE\'S 2027 CHECKOUT (the Forge\'s F16, written dark on Dec 22): a made offer whose $750 is not yet held shows the Hold step (the live heading "Hold your date", Counsel\'s hold pair, the live button "Hold our date") in place of the sign step. When the rest goes on the held card the page ends on the live "The date is yours." with no card form.',
    'THE ENGINE\'S THREE REFUSALS now have the Writer\'s lines after Counsel\'s read (section 2c), copied from the Forge\'s staged blocks. hold_opening and hold_unavailable keep the live line "Something went wrong just now. Please try again in a moment."',
    'A RELOAD while a card charge is unanswered shows the same "confirming your payment" line, not the live bank-payment line: the page reads the engine\'s field clearing_of "card" (the Forge writes it in the pass after its checkout; until then a reload would still show the bank line).',
    'A TICKED BOX IS NOT YET RECORDED ANYWHERE. The engine keeps no text consent today and has no text rail (the Forge). The box must stay behind this switch until the engine can keep each consent with its time and its words.',
    'Version B, a second empty box "Also text me occasional offers.", is built and OFF (SMS_B). A TCPA attorney reads it before it is ever on.',
    'The box also stands on the public inquiry forms (/elopements, /book and the landing pages that lift them), so the people who review a texting registration can see it without a private link. It posts a new field, sms_opt_in, that the Forge must keep. Say if it should be at checkout only.',
    'Where the engine has no mobile number for the couple, a field opens under the ticked box. Its label, "Mobile number", is the seat\'s.',
    'On /terms Counsel\'s paragraph needs a heading like every section there. "Text Messages" is the seat\'s.',
    'The live privacy page says "We will never sell, rent, or share your personal information with third parties. Period." Counsel\'s paragraph sits beside it and does not change it.',
    'The Invitation\'s and /your-day\'s money line ("Half, {{retainer}}, holds the date once Mick sends your agreement and you sign...") is replaced, when the staged terms are on, by Counsel\'s own sentence for a couple who has held nothing (section 2f), as the engine sends it for the day asked. On the made offer the live "Half today" label and its line are replaced by "Retainer deposit (non-refundable)" and the retainer pair.',
    'THE FALLS AND THE QUESTION show their PRICE ONLY on /your-day and on an Invitation (Counsel\'s ruling of Dec 22, while the engine cannot fill an agreement for them): the price rows and the button, no money line, no retainer figure.',
    'THE PAYMENT PART OF THE AGREEMENT above the Hold button is built (section 2g), for the second go: on a Hold Invitation and on a made offer\'s Hold step, with the second piece ("If you sign on or after ...") when the engine sends it. On the made offer\'s Hold step the paragraph then reads twice (the whole agreement is above it); one value in the script (PAY_PART_ON_OFFER) drops it there without touching the Invitation.',
    'The hold step keeps the live heading "Hold your date" and the live button "Hold our date"; the pay button keeps "Sign and pay {{today_amount}}".',
    'The agreement itself is the engine\'s text. The page shows what the engine sends; the check compares these sentences with the Forge\'s staged agreement the day its branch holds one.',
]


def sha256():
    return _hash_of(WORDS)


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return approved() or PREVIEW


def words_block():
    """What js/offer.js reads, written into the offer page and /your-day only when on. '</' is escaped."""
    data = dict(WORDS, numbers=N, sms_a=SMS_A, sms_b=SMS_B, preview=PREVIEW and not approved())
    if POLISH:
        data['polish'] = POLISH_WORDS
    body = json.dumps(data, ensure_ascii=False, sort_keys=True).replace('</', '<\\/')
    return f'<script type="application/json" id="lf-hold-words">{body}</script>'


def _linked(disclosure):
    """Counsel's disclosure with its closing "Privacy · Terms" made the two links."""
    tail = 'Privacy · Terms'
    assert disclosure.endswith(tail), 'the disclosure ends with "Privacy · Terms"'
    return disclosure[:-len(tail)] + '<a href="/privacy">Privacy</a> · <a href="/terms">Terms</a>'


def form_row(prefix):
    """The box for a public inquiry form: empty, not required, its own field, after the phone field."""
    if not SMS_A:
        return ''          # held back: no box, no fine print, no field, on any inquiry form
    rows = [('sms_opt_in', WORDS['sms_a_box'], WORDS['sms_a_disclosure'])]
    if SMS_B:
        rows.append(('sms_offers', WORDS['sms_b_box'], WORDS['sms_b_disclosure']))
    return ''.join(
        f'''<div class="lf-sms">
              <label class="lf-sms__box" for="{prefix}-{name}"><input type="checkbox" id="{prefix}-{name}" name="{name}" value="yes"> <span>{box}</span></label>
              <p class="lf-sms__fine">{_linked(fine)}</p>
            </div>''' for name, box, fine in rows)


def privacy_html():
    return f'      <p>{WORDS["privacy"]}</p>\n'


def terms_html():
    return f'      <h2>{WORDS["terms_heading"]}</h2>\n      <p>{WORDS["terms"]}</p>\n\n'


CSS = '''
/* The hold, the 30% and the text box, staged (scripts/site/checkout_hold.py) */
.lf-sms { margin: 4px 0 18px; text-align: left; }
.lf-sms__box { display: flex; align-items: flex-start; gap: 12px; cursor: pointer; font-family: 'Cormorant Garamond', Georgia, serif !important; font-size: 1.15rem !important; font-weight: 400 !important; letter-spacing: 0 !important; text-transform: none !important; line-height: 1.4; color: inherit; }
.lf-sms__box input { flex: none; width: 24px !important; height: 24px; min-height: 0 !important; margin: 2px 0 0; padding: 0; accent-color: var(--forest-deep); }
.lf-sms__fine { margin: 8px 0 0 36px; font-size: 0.9rem; line-height: 1.5; color: var(--stone); }
.lf-sms__fine a { color: inherit; text-decoration: underline; }
.lf-sms__phone { margin: 10px 0 0 36px; }
.eo-way__line strong, .eo-hold strong, .eo-sub strong { font-weight: 600; }
.gh-error.eo-note { padding: 14px 16px; border-left: 3px solid var(--gold, #c4a265); background: var(--cream); line-height: 1.5; color: var(--bark); }
/* The calm note borrows the offer page's note box, which opens with a large quotation mark for Mick's own quoted note.
   A payment line is not a quote, and the mark sat on its first letter (seen in the walk pictures, 2026-12-28). */
.gh-error.eo-note::before { content: none; }
.eo-each { margin: 2px 0 0; }
.eo-each > summary { cursor: pointer; min-height: 44px; display: flex; align-items: center; font-size: 0.95rem; color: var(--stone); text-decoration: underline; text-underline-offset: 3px; list-style: none; }
.eo-each > summary::-webkit-details-marker { display: none; }
.eo-each[open] > summary { margin-bottom: 6px; }
'''


def branch():
    """The branch this page is written on, read from git: dark/checkout-hold, or dark/checkout-paragraph which holds it."""
    import subprocess
    r = subprocess.run(['git', '-C', ROOT, 'rev-parse', '--abbrev-ref', 'HEAD'], capture_output=True, text=True)
    name = r.stdout.strip()
    return name if r.returncode == 0 and name.startswith('dark/checkout-') else 'dark/checkout-hold'


def hash_page(pick=None):
    pick = pick or HOLD_LINE
    w = dict(WORDS, hold_screen=HOLD_LINES[pick])
    mine, other = sha256_for(pick), sha256_for('alt' if pick == 'standing' else 'standing')
    L = ['# The $750 hold, the 30% retainer and the text box · the one hash page · for Mick\'s own yes', '',
         f'Branch {branch()}. Nothing here is live. **The hash: `{mine}`.**', '',
         *(['**THE HOLD LINE IS YOUR PICK, AND THE HASH YOU TYPE MAKES IT.** This page is the checkout with ' + ('the STANDING hold line' if pick == 'standing' else 'COUNSEL\'S ALTERNATIVE hold line') + ' (section 1). '
            'The same checkout with ' + ('Counsel\'s alternative' if pick == 'standing' else 'the standing line') + f' is hash `{other}`, on its own page (' + os.path.basename(HASH_PAGE_ALT if pick == 'standing' else HASH_PAGE) + '). '
            'The two differ in one sentence and nothing else:', '',
            'Standing: ' + ' '.join(HOLD_LINES['standing']), '',
            'Alternative: ' + ' '.join(HOLD_LINES['alt']), ''] if other else []),
         'Every money sentence is Counsel\'s or the Writer\'s, PROPOSED, copied by script from the Forge\'s staged blocks (Counsel\'s card sentences of Dec 22), except two labels marked as the seat\'s. '
         'The amounts in bold are whatever the engine sends; the page computes nothing.', '',
         '**With the switch off, what is different on the live site if this branch merged? Nothing a visitor meets.** One script, '
         'js/offer.js (the private offer page\'s), carries the new screens inside it. Until these words are approved AND the engine sends '
         'the staged terms, it does exactly what the live script does; the old check of that page passes unchanged.', '',
         'The retainer pair and its inside-thirty-days twin are Counsel\'s card sentences of Dec 22; the hold screen is his three sentences of the same day; the declined-card line allows a second card (your ruling of Dec 22). Added the evening of Dec 22: Counsel\'s own sentences for /your-day and the Invitation (2f) and the opening\'s last sentence while the Hold is ahead (2e). The hash moved with them; 5ebe3d9c..., 7dbbc885..., 043d5bbd..., 8a23bec2... and 318cc207... are retired.', '',
         '## 1. The hold step (the Invitation, when the engine offers a hold)', '',
         '**Hold your date** (the live heading)', '', ' '.join(w['hold_screen']), '',
         '[the text box, below] [Hold our date] (the live button), then the card.', '',
         '## 2. The retainer step (the made offer, the ways to pay)', '',
         f'( ) **{w["retainer_label"]}**', '', w['retainer_screen'][0] + ' ' + w['retainer_screen'][1], '',
         '( ) **All of it today** (live, unchanged)', '',
         'These two sentences are for the made offer\'s sign step alone. The Invitation and /your-day have Counsel\'s own (section 2f).', '',
         '## 2b. The same step for a booking made inside thirty days of arrival (the engine offers no retainer)', '',
         '(•) **All of it today** (the live label, the only way to pay)', '', w['retainer_screen_inside_30'][0] + ' ' + w['retainer_screen_inside_30'][1], '',
         'Counsel\'s twin of the retainer pair (memo of Dec 21, the thirty-day sentence). It stands in place of the live lines '
         '"{{today_amount}} by card, Link or Klarna, and no balance later." and "Inside thirty days the whole of it, {{total}}, is paid when you sign." '
         'only when the staged terms are on, on the made offer. The Invitation and /your-day have Counsel\'s own for such a day (section 2f).', '',
         '## 2c. Three lines for when the payment does not go straight through (the Writer\'s, after Counsel\'s read, Dec 22)', '',
         '**We sent the charge and have no answer yet** (the pay button is taken away; this line and the "Questions?" line show):', '', w['line_payment_unanswered'], '',
         '**The card was declined** (under the pay button, which works again):', '', w['line_card_declined'], '',
         '**A payment page for the date is already open** (under the Hold button):', '', w['line_rest_page_open'], '',
         '## 2d. The calm summary (yours of Dec 22), on a 2027 offer, when the engine sends its three rows', '',
         'No heading (today: "The price, to the dollar"). The engine\'s rows in its own labels: the package and its price, then "Taxes & fees". '
         f'Then **{POLISH_WORDS["total_label"]}** (today: "All in") and the engine\'s total. Under it a closed line, **{POLISH_WORDS["see_each_tax"]}**   ← THE CHIEF\'S THREE WORDS, his to confirm; '
         'tapped, it lists the engine\'s own tax rows. "Taxes and fees included." and "All in: taxes and fees counted, nothing added later." are cut. '
         'Every amount is the engine\'s to the cent; ".00" is left off only when the cents are zero, here, on the pay button and in the lines beside it; the agreement keeps its cents. '
         'The four photographs under "Where it happens" load at once.', '',
         '## 2e. The page\'s opening, while the Hold is still ahead (the Writer\'s sentence, the Chief\'s pick of three, Dec 22)', '',
         f'On a 2027 offer whose card is not yet held, and on a 2027 Invitation that offers a hold, the opening\'s last sentence reads: "{w["opening_hold"]}"', '',
         f'in place of the live "{w["opening_was"]}" Every other word of the opening stays. Once the card is held and the page shows the sign step, the live sentence stands again, '
         'because signing is then at the bottom. An offer with no hold, and an opening Mick wrote himself for a couple, are never touched.', '',
         '## 2f. The money line on /your-day and on the Invitation (both kinds), for a couple who has held nothing yet (Counsel\'s own, Dec 22)', '',
         'A day more than thirty days out:', '', w['day_page'], '',
         'A day inside thirty days:', '', w['day_page_inside_30'], '',
         'The engine picks which and sends it with the day (its answer\'s day_page_words); the page prints it only when it is one of these two, letter for letter, and prints no money line at all when it is not. '
         'On an Ask Invitation it stands above the ask line and its button; on a Hold Invitation it is the money line, and the hold-screen sentences (section 1) stay at the button. '
         'The engine sends it on /your-day now and on the Invitation from its next tip; until then a 2027 Invitation shows its price and its button and no money line.', '',
         '## 2g. The payment part of the agreement, directly above the Hold button (Counsel, Dec 22; for the second go)', '',
         'On a Hold Invitation and on a made offer\'s Hold step, read-only. First Counsel\'s line:', '', w['payment_label'], '',
         'then the agreement\'s own payment paragraph, as the engine fills it from that day\'s money (the engine\'s text, like the agreement itself; the page prints it as sent). '
         'The page shows the paragraph only when the engine sends it WITH this line, and the line is this one letter for letter; otherwise nothing of it shows.', '',
         'When a couple would not pay the whole today but would if they signed a day or two into the 48-hour hold, the engine sends a second piece and it shows directly under the first, under Counsel\'s heading with the engine\'s date in it:', '',
         w['payment_later_heading'], '',
         'then the paragraph as it would read from that day. The heading is printed only when it is this one, letter for letter, with a date where {{date}} stands.', '',
         'ON A MADE OFFER\'S HOLD STEP it is different (Counsel, Dec 23: the whole agreement already stands there, so the payment paragraph is not shown a second time). Above the whole agreement, one line:', '',
         w['agreement_label'], '',
         'and below the agreement, directly above the Hold button, only when the engine sends it, the same heading with the engine\'s date and the paragraph as it would read from that day. '
         'No label-and-paragraph piece on that step. The line is printed only when the engine sends it and it is this one, letter for letter; otherwise nothing stands above the agreement.', '',
         '## 2r. The refund words inside thirty days: two sets, and they FOLLOW THE BOOKING SERVER, they are not a pick here', '',
         'Counsel has written new words for a couple who arrive within thirty days (the Forge\'s four blocks, Dec 24). Until all four are approved on the booking server, it serves the standing words; '
         'the moment they are approved it serves the new ones, in the agreement, the payment paragraph, the day line and the pay screen\'s line alike. '
         'This page prints whichever the booking server sends, and only when it is one of the lines below, letter for letter. So both sets are under this one hash and are shown here for your reading; '
         'approving this hash does not choose between them, and nothing has to be done on the website the day the four are approved.', '',
         'The pay screen\'s line, a couple inside thirty days. Standing:', '', ' '.join(w['retainer_screen_inside_30']), '',
         'New (after the four are approved):', '', ' '.join(w['retainer_screen_inside_30_parity']), '',
         'The money line on /your-day and the Invitation, a day inside thirty days. Standing:', '', w['day_page_inside_30'], '',
         'New (after the four are approved):', '', w['day_page_inside_30_parity'], '',
         'The booking server sends the pay screen\'s line itself (its retainer_screen_words) once that line\'s block is approved; while it sends none, the page prints the standing line as it does today. '
         'If it ever sends a line that is none of these, the page prints no line there: the amounts and the button stand, and nothing unapproved shows.', '',
         '## 3. The text box, Version A: one box, empty when the page opens, never required', '',
         f'[ ] {w["sms_a_box"]}', '', w['sms_a_disclosure'] + '   ("Privacy" and "Terms" are links)', '',
         f'If ticked and the engine has no number for them, a field opens: "{w["sms_phone_label"]}"   ← THE SEAT\'S LABEL, his to confirm', '',
         'Where: the public inquiry forms on /elopements and /book (and the landing pages that lift them), the hold step, the sign step.', '',
         '## 4. /privacy, a new paragraph before "If you have questions about your privacy..."', '', w['privacy'], '',
         '## 5. /terms, a new section before "Changes to These Terms"', '',
         f'**{w["terms_heading"]}**   ← THE SEAT\'S HEADING, his to confirm', '', w['terms'], '',
         '## Not on a screen: the whole agreement paragraph these come from (the engine\'s to carry, the Forge\'s F5)', '',
         '> ' + C['agreement_paragraph'], '',
         '## Built and OFF: Version B, the second box', '', f'[ ] {C["sms_b_box"]}', '', C['sms_b_disclosure'], '',
         '## For his ruling, in one pass', '']
    L += [f'{i}. {q}' for i, q in enumerate(HIS_TO_RULE, 1)]
    L += ['', f'The hash, again: {mine}']      # this page's own hash (the pick's), never the other choice's
    return '\n'.join(L) + '\n'


def state():
    return f'checkout hold: words sha256 {sha256()} ({"ON" if on() else "off: every page is main\'s"}{", preview" if PREVIEW else ""}; Version B {"on" if SMS_B else "off"})'


FORGE_REPO = os.path.join(os.path.dirname(ROOT), 'loxley-rescue')
FORGE_FILES = {'agreement': 'canon/agreements/PROPOSED-elopement-hosting-2027-payment.md', 'lines': 'canon/agreements/PROPOSED-checkout-2027-screen-lines.md'}


def sync(ref):
    """Copy every staged sentence from the Forge's marked blocks at `ref` into counsel_hold.json, byte for byte (never
    retyped, never from a memo). A screen is kept as its sentences, split at each full stop, and must join back to the
    block exactly. Returns the block hashes it read."""
    import re
    import subprocess

    def blocks(path):
        t = subprocess.run(['git', '-C', FORGE_REPO, 'show', f'{ref}:{path}'], capture_output=True)
        if t.returncode:
            raise SystemExit(f'checkout hold: {ref} has no {path}')
        t = t.stdout.decode('utf-8')
        return {n: re.search(r'<!-- %s:begin -->\n([\s\S]*?)\n<!-- %s:end -->' % (n, n), t).group(1) for n in re.findall(r'<!-- ([a-z0-9_-]+):begin -->', t)}

    def sentences(s):
        parts = re.split(r'(?<=\.) ', s)
        assert ' '.join(parts) == s and len(parts) >= 2, s
        return parts
    a, l = blocks(FORGE_FILES['agreement']), blocks(FORGE_FILES['lines'])
    c = json.load(open(COUNSEL_PATH, encoding='utf-8'))
    if a['payment'] != c['agreement_paragraph']:
        c['agreement_paragraph_previous'] = c['agreement_paragraph']
    c['agreement_paragraph'] = a['payment']
    c['hold_screen'] = sentences(a['hold-screen'])
    if 'hold-screen-alt' in a:      # Counsel's alternative hold line (the Forge's dark/hold-alt, 2026-12-23): kept beside the standing one, his pick by hash
        c['hold_screen_alt'] = sentences(a['hold-screen-alt'])
    c['retainer_screen'] = sentences(a['retainer-screen'])
    c['retainer_screen_inside_30'] = sentences(a['retainer-screen-inside-30'])
    # Counsel's own pair for /your-day (a public page, before any card is held), each one paragraph, kept whole.
    c['day_page'] = a['day-page']
    c['day_page_inside_30'] = a['day-page-inside-30']
    if 'payment-as-of-today' in a:      # Counsel's line over the payment paragraph (the Forge's sixth piece); kept as it stands until that block is on the branch read
        c['payment_label'] = a['payment-as-of-today']
    if 'payment-if-signed-after' in a:
        c['payment_later_heading'] = a['payment-if-signed-after']
    if 'agreement-as-of-today' in a:    # Counsel's line over the WHOLE agreement on a made offer's Hold step (2026-12-23)
        c['agreement_label'] = a['agreement-as-of-today']
    # Counsel's inside-thirty REFUND words (the Forge's dark/refund-words, 2026-12-24), staged BESIDE the standing ones.
    # Both sets are under the one hash; the page prints whichever the engine's own answer carries, on a letter-for-letter
    # match, so it follows the engine's approval of its four blocks with no step here.
    if 'retainer-screen-inside-30-parity' in a:
        c['retainer_screen_inside_30_parity'] = sentences(a['retainer-screen-inside-30-parity'])
    if 'day-page-inside-30-parity' in a:
        c['day_page_inside_30_parity'] = a['day-page-inside-30-parity']
    for code in ('payment_unanswered', 'card_declined', 'rest_page_open'):
        c['line_' + code] = l[code]
    open(COUNSEL_PATH, 'w', encoding='utf-8').write(json.dumps(c, ensure_ascii=False, indent=2) + '\n')
    return {n: hashlib.sha256(v.encode('utf-8')).hexdigest()[:8] for n, v in list(a.items()) + list(l.items())}


if __name__ == '__main__':
    if '--sync' in sys.argv:        # python3 scripts/site/checkout_hold.py --sync [ref]   (default: the Forge's pushed branch)
        ref = ([x for x in sys.argv[2:] if not x.startswith('--')] or ['origin/dark/ladder-2027'])[0]
        print('copied from', ref, sync(ref))
        # ONE STEP (the Chief, 2026-12-24: the Forge restages Counsel's words again): the words are re-read in a fresh
        # process, both choices' hash pages rewritten, both hashes printed. Then rebuild and run check_hold.js.
        import subprocess as _sp
        print(_sp.run([sys.executable, os.path.abspath(__file__), '--page', '--hashes'], capture_output=True, text=True).stdout.rstrip())
        print('now: rebuild, check_hold.js (and with LF_PREVIEW_HOLD_LINE=alt); a hash has moved if a word did')
        sys.exit(0)
    if '--page' in sys.argv:        # both choices' pages, each from the words as they stand
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page('standing'))
        print('wrote', os.path.relpath(HASH_PAGE, ROOT), sha256_for('standing'))
        if HOLD_LINES['alt']:
            open(HASH_PAGE_ALT, 'w', encoding='utf-8').write(hash_page('alt'))
            print('wrote', os.path.relpath(HASH_PAGE_ALT, ROOT), sha256_for('alt'))
    if '--hashes' in sys.argv:
        print('the hold line, standing:   ', sha256_for('standing'))
        print('the hold line, alternative:', sha256_for('alt'))
        sys.exit(0)
    print(state())

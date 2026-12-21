"""The $750 hold, the 30% retainer and the text opt-in box, STAGED, under ONE hash.
Branch dark/checkout-hold (the Chief's route of 2026-12-21, ticket W3, on Mick's "Green light" and "Run it";
his ruling 5). NOTHING MERGES before his Dec 26 to 28 review.

DARK, twice over. (1) The words: nothing is written into any page until APPROVED_SHA256 names sha256(), Mick's own
yes, or LF_PREVIEW_HOLD=1 is set at build for the private preview. Off (every committed build), every built page is
main's byte for byte. (2) The engine: js/offer.js shows a hold or a 30% screen only when the engine itself sends
`staged_terms` (the Forge's F5, behind its own switch, off as shipped) AND those numbers equal the ones Counsel's
sentences were written for. If the engine sends staged terms this page has no approved words for, or other numbers,
the page shows only its "Questions?" line and never the old "Half today" beside a 30% amount.

THE WORDS are Counsel's, to the letter (scripts/site/counsel_hold.json, copied from chief
docs/briefs/2026-12-21-counsel-deposit-texts-alcohol.md): the hold screen prints the agreement paragraph's
sentences 1 and 2, the retainer screen its sentences 3 and 4, under the label "Retainer deposit (non-refundable)".
Counsel's sentences name $750, 48 hours and 30% in their own words; the page never computes an amount and prints the
merged amounts only as the engine sends them. scripts/site/check_hold.js holds all of it.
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
MEMO = os.path.join(os.path.dirname(ROOT), 'chief', 'docs', 'briefs', '2026-12-21-counsel-deposit-texts-alcohol.md')
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-21-checkout-hold-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_HOLD') == '1'
APPROVED_SHA256 = None   # Mick's own yes names the hash the build prints
SMS_B = False            # Version B's second box (offers). Off. A TCPA attorney reads it before it is ever on.

C = json.load(open(COUNSEL_PATH, encoding='utf-8'))
N = C['numbers']

# The seat's own two labels, for his ear. Everything else is Counsel's or already live and approved.
SEAT_WORDS = {
    'sms_phone_label': 'Mobile number',        # the field that opens when the box is ticked and the engine has no number
    'terms_heading': 'Text Messages',          # the heading over Counsel's paragraph on /terms (its sections each have one)
}

WORDS = {k: C[k] for k in ('hold_screen', 'retainer_screen', 'retainer_label', 'sms_a_box', 'sms_a_disclosure', 'privacy', 'terms')}
WORDS.update(SEAT_WORDS)
if SMS_B:
    WORDS.update(sms_b_box=C['sms_b_box'], sms_b_disclosure=C['sms_b_disclosure'])

HIS_TO_RULE = [
    'The $750: taken as a card authorization and RELEASED if they do not go on (Counsel\'s draft), or kept. If kept, sentence 2 ends "...and keep the $750".',
    'Whether the $750 counts toward the 30% (the draft: "your $750 is part of it").',
    'Seven days on a failed balance charge before the dates may be released and the retainer kept (sentence 5; in the agreement, not on a screen).',
    '"30% of your total" with tax or without: The Falls reads $3,658.50 with tax, $3,150 without. The page prints whichever the engine sends.',
    'THE ENGINE DOES NOT TAKE A $750 HOLD OR A 30% RETAINER YET, and will not this week (the Forge, Dec 21): the live checkout still charges half. These screens can show nothing until the engine is rewired after his rulings, so approving these words alone changes no charge.',
    'The pay button prints the engine\'s own figure for today. Whether that is the retainer less the $750 or the whole retainer with the hold let go is not settled: the hold today is an authorization the engine never captures (the Forge). The sentence "your $750 is part of it" rests on that ruling.',
    'A TICKED BOX IS NOT YET RECORDED ANYWHERE. The engine keeps no text consent today and has no text rail (the Forge). The box must stay behind this switch until the engine can keep each consent with its time and its words.',
    'Version B, a second empty box "Also text me occasional offers.", is built and OFF (SMS_B). A TCPA attorney reads it before it is ever on.',
    'The box also stands on the public inquiry forms (/elopements, /book and the landing pages that lift them), so the people who review a texting registration can see it without a private link. It posts a new field, sms_opt_in, that the Forge must keep. Say if it should be at checkout only.',
    'Where the engine has no mobile number for the couple, a field opens under the ticked box. Its label, "Mobile number", is the seat\'s.',
    'On /terms Counsel\'s paragraph needs a heading like every section there. "Text Messages" is the seat\'s.',
    'The live privacy page says "We will never sell, rent, or share your personal information with third parties. Period." Counsel\'s paragraph sits beside it and does not change it.',
    'The Invitation\'s and /your-day\'s money line ("Half, {{retainer}}, holds the date once Mick sends your agreement and you sign...") is replaced by Counsel\'s sentences 3 and 4 when the staged terms are on. The live "Half today" label and its line are replaced by "Retainer deposit (non-refundable)" and the same two sentences.',
    'The hold step keeps the live heading "Hold your date" and the live button "Hold our date"; the pay button keeps "Sign and pay {{today_amount}}".',
    'The agreement itself is the engine\'s text. The page shows what the engine sends; the check compares these sentences with the Forge\'s staged agreement the day its branch holds one.',
]


def sha256():
    return hashlib.sha256(json.dumps({'words': WORDS, 'numbers': N}, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return approved() or PREVIEW


def words_block():
    """What js/offer.js reads, written into the offer page and /your-day only when on. '</' is escaped."""
    data = dict(WORDS, numbers=N, sms_b=SMS_B, preview=PREVIEW and not approved())
    body = json.dumps(data, ensure_ascii=False, sort_keys=True).replace('</', '<\\/')
    return f'<script type="application/json" id="lf-hold-words">{body}</script>'


def _linked(disclosure):
    """Counsel's disclosure with its closing "Privacy · Terms" made the two links."""
    tail = 'Privacy · Terms'
    assert disclosure.endswith(tail), 'the disclosure ends with "Privacy · Terms"'
    return disclosure[:-len(tail)] + '<a href="/privacy">Privacy</a> · <a href="/terms">Terms</a>'


def form_row(prefix):
    """The box for a public inquiry form: empty, not required, its own field, after the phone field."""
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
'''


def hash_page():
    w = WORDS
    L = ['# The $750 hold, the 30% retainer and the text box · the one hash page · for Mick\'s own yes', '',
         f'Branch dark/checkout-hold. Nothing here is live. **The hash: `{sha256()}`.**', '',
         'Every sentence is Counsel\'s, PROPOSED (memo of Dec 21), copied to the letter, except two labels marked as the seat\'s. '
         'The amounts in bold are whatever the engine sends; the page computes nothing.', '',
         '**With the switch off, what is different on the live site if this branch merged? Nothing a visitor meets.** One script, '
         'js/offer.js (the private offer page\'s), carries the new screens inside it. Until these words are approved AND the engine sends '
         'the staged terms, it does exactly what the live script does; the old check of that page passes unchanged.', '',
         '## 1. The hold step (the Invitation, when the engine offers a hold)', '',
         '**Hold your date** (the live heading)', '', w['hold_screen'][0] + ' ' + w['hold_screen'][1], '',
         '[the text box, below] [Hold our date] (the live button), then the card.', '',
         '## 2. The retainer step (the made offer, the ways to pay)', '',
         f'( ) **{w["retainer_label"]}**', '', w['retainer_screen'][0] + ' ' + w['retainer_screen'][1], '',
         '( ) **All of it today** (live, unchanged)', '',
         'The same two sentences stand as the money line on the Invitation and on /your-day.', '',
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
    L += ['', f'The hash, again: {sha256()}']
    return '\n'.join(L) + '\n'


def state():
    return f'checkout hold: words sha256 {sha256()} ({"ON" if on() else "off: every page is main\'s"}{", preview" if PREVIEW else ""}; Version B {"on" if SMS_B else "off"})'


if __name__ == '__main__':
    if '--page' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
        print('wrote', os.path.relpath(HASH_PAGE, ROOT))
    print(state())

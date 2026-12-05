"""A stay with the Dawn Table inside (loxley-rescue GATEHOUSE-SPEC 41; the Chief's route of 2026-12-05,
chief docs/routes/loxleyforest/2026-12-05-anniversary-and-bundle-pages.md). No page of its own: the words
for /book's two plans, /booked's line and /manage's "Choose your morning" panel, read by js/gatehouse.js and
js/gatehouse-stay.js from the block this module writes into those three pages. DARK: until APPROVED_SHA256
names the hash the build prints, /book asks for no second plan and shows none, and /manage shows a bundle
stay nothing of the panel.

The engine (the Forge's contract, 2026-12-05; on its main at 053719a, dark behind bundle_live):
  /v1/quote and /v1/checkout take plan "dawn" on stays of two nights or more: the quote carries one extra
  line, "The Dawn Table", 24537 cents inside the lodging base so both 8% lines apply, the total the plain
  total plus 28463 cents; refused for one night, packages, Christmas, comps, Airbnb, Hostfully and while the
  switch is off; the stay records plan "dawn".
  GET /v1/stay/extras?token= for a bundle stay returns the mornings with their state and included true, no
  price to pay; POST /v1/stay/extras/choose {token, morning} sets the morning at no charge, by the same
  rules (10:00 AM, never a Sunday, by 72 hours before, one table a morning); refusals as the extras routes.
  Booked bundle stays keep their page after a switch-off.

The Chief's calls of 2026-12-05 (architecture, no new words): each plan shows its own whole all-in total,
never "+$285"; a bundle stay keeps the Sunday ask on /manage; the panel's lead says four days before
arrival for the house's default and 72 hours before the morning for the lock; a stay already holding a
stand-alone Dawn Table keeps its panel (the engine's included flag decides); nights print as /book prints
them ("2 nights"); no line under the plain plan.
"""
import hashlib
import json

# The Writer's words of 2026-12-05 (chief docs/drafts/2026-12-05-anniversary-page-and-plan-words.md),
# verbatim; {{nights}} is the count as /book prints it (2, 3), {{morning_long}} the morning in words.
WORDS = {
    # /book: the two plans (b1, b2, b3; b4 none)
    'plan_plain': '{{nights}} nights',
    'plan_dawn': '{{nights}} nights with the Dawn Table',
    'plan_dawn_line': ('Breakfast made from scratch, carried by hand across the bridge to your door at 10:00 AM, on one '
                       'morning of your stay. You choose the morning on your stay\'s page after you book.'),
    # /book, the summary above the agreement (b5); /booked (b6)
    'summary_line': 'With the Dawn Table: breakfast at your door at 10:00 AM on one morning. You choose the morning after you book.',
    'booked_line': ('Your stay has the Dawn Table inside. Choose your morning on your stay\'s page, any morning but a Sunday, '
                    'up to 72 hours before it.'),
    # /manage: the panel (c1 to c6)
    'panel_h': 'Choose your morning',
    'lead': ['It\'s in your stay\'s price, so there\'s nothing to pay when you choose.',
             'Pick one morning. It comes at 10:00 AM, carried by hand across the bridge.',
             'Any morning but a Sunday, up to 72 hours before it.',
             'If you haven\'t chosen four days before you arrive, we\'ll set the first morning that isn\'t a Sunday and tell you which.'],
    'set_button': 'Set this morning',
    'change_line': 'Want a different morning? Change it here at no charge, up to 72 hours before your morning.',
    'change_button': 'Change my morning',
    'house_set': ('We set your Dawn Table for {{morning_long}} at 10:00 AM, the first morning of your stay that isn\'t a Sunday. '
                  'If another morning suits you better, change it here, at no charge, up to 72 hours before your morning.'),
    'taken': 'That morning was just taken. It\'s one table a morning, so here are the ones still open.',
}
# The SHA-256 of WORDS (words_sha256) once Mick has approved every word. None: not yet.
APPROVED_SHA256 = None

# Reused, approved already: the plan picker's legend is /book's own "Your stay"; the mornings' label "Which
# morning?", the closed-morning line and the set line are the Dawn Table page's (pages/guest.py DAWN_WORDS).


def words_sha256(words=None):
    return hashlib.sha256(json.dumps(words or WORDS, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def ready():
    return APPROVED_SHA256 is not None and words_sha256() == APPROVED_SHA256


def words_block():
    """The block js/gatehouse.js and js/gatehouse-stay.js read; `ready` only on Mick's hash."""
    data = dict(WORDS, ready=ready())
    body = json.dumps(data, ensure_ascii=False, sort_keys=True).replace('</', '<\\/')
    return f'<script type="application/json" id="lf-bundle-words">{body}</script>'


print(f"dawn table bundle: words sha256 {words_sha256()} ({'approved' if ready() else 'the Writer\'s, not yet Mick\'s'})")
PAGES = []

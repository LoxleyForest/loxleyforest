"""The guest's pages after booking, in the new design: /booked and /manage (both noindex).

/booked is where Stripe returns the guest: the welcome. js/gatehouse-stay.js fills in "You're
booked", the dates and times, the payments to the cent, what happens next and add to calendar.
The things a guest can ask for are the experiences page's own list (experiences.py ADDONS), by
name and words only: no prices on the site (Mick, 2026-10-19).

/manage is the guest's own page: what is paid and what will be charged, a move with the live
calendar and its price before anything changes, cancel and keep it as credit, pay the rest now.
"""
import hashlib
import json
import os
import re

import build_v2 as B

HERE = os.path.dirname(os.path.abspath(__file__))


def _addons():
    """The add-ons, from the experiences page module, so the two lists never drift."""
    import importlib.util
    spec = importlib.util.spec_from_file_location('lfpage_experiences_addons', os.path.join(HERE, 'experiences.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.ADDONS


def _extras_line():
    """The general extras line, from the experiences page module (Mick's yes, 2026-12-03: /booked, which only a
    booked guest is sent, keeps the Dawn Table line and carries this line under it)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location('lfpage_experiences_extras', os.path.join(HERE, 'experiences.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EXTRAS_LINE


def _gift_words():
    """The Golden Arrow's lines for a stay it paid for, from scripts/site/pages/gift.py WORDS
    (awaiting Mick), as the JSON block js/gatehouse-stay.js reads."""
    import importlib.util
    spec = importlib.util.spec_from_file_location('lfpage_gift_for_guest', os.path.join(HERE, 'gift.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.words_block(mod.STAY_KEYS)


# THE DAWN TABLE on /manage (the Chief's route of 2026-12-04, chief docs/routes/loxleyforest/2026-12-04-dawn-table-page.md;
# Mick's ruling "Yes, yes, yes, and go"; the Forge's API on loxley-rescue forge/dawn-table-sale, dark behind its switch:
# GET /v1/stay/extras?token= answers 404 while off, and the page then shows nothing). The words are the Writer's drafts
# of 2026-12-04 (chief docs/briefs/2026-12-04-writer-dawn-table-words.md), verbatim, as the working copy; the hashed
# words come after Mick's sitting (aim Tue Dec 8). Change no word here: wording problems go to the Chief. His answers of
# 2026-12-04 (the Forge's sitting, spec 37) applied by the Chief's word: "10:00 AM" everywhere, and the Sunday line's "We'll
# let you know either way."; one table a morning, family style for everyone on the stay, so no line says "for two". Left out on
# purpose, open with Mick: who the $265 covers, cocoa, champagne and juice. The few lines marked "seat" are the
# page's own joins (a bought morning's line, button labels, the engine's refusals as sentences), listed for the Chief.
DAWN_WORDS = {
    'title': 'The Dawn Table',
    'lead_1': 'Breakfast made from scratch, carried by hand across the bridge to your door.',
    'lead_2': 'Pick a morning of your stay. It comes at 10:00 AM.',
    'lead_3': 'All you do is open the door.',
    'label': 'Which morning?',
    'pay': 'Pay $265',
    'fine': '$265, tax included.',
    'policy': "Cancel up to 72 hours before your morning for a full refund. After that we can't refund it, because the food is bought three days ahead.",
    'sunday': "Hoping for a Sunday? The table isn't set on Sundays, but tell us the occasion and we'll do everything we can. We can't promise it. We'll let you know either way.",
    'occasions': [['anniversary', 'Anniversary'], ['birthday', 'Birthday'], ['proposal', 'Proposal'], ['honeymoon', 'Honeymoon'], ['other', 'Other']],
    'ask': 'Ask about Sunday',
    'asked': 'Thank you. Your ask is with us, and nothing is charged for asking.',
    'cancel_refused': "Your morning is less than 72 hours away, and the food is bought three days ahead, so this one can't be refunded. Your table is still set for {morning} at 10:00 AM.",
    'refund_made': 'Done. Your Dawn Table is cancelled, and $265 is on its way back to you, the way you paid.',
    # the seat's joins, not the Writer's (flagged to the Chief for his sitting):
    'seat_set': 'Your Dawn Table is set for {morning} at 10:00 AM.',
    'seat_cancel': 'Cancel my Dawn Table',
    'seat_cancel_yes': 'Yes, cancel it',
    'seat_cancel_no': 'No, keep it',
    'seat_inside': 'Orders for this morning have closed.',   # Mick's pick, "Yes and B", 2026-12-04 night, by the Chief
    'seat_busy': 'This morning is being booked right now. Try again in a few minutes.',
    'seat_bought_h1': 'Your Dawn Table is set.',
    'seat_bought_title': 'Your Dawn Table is set',
    'seat_confirming': 'Your payment is in. We are confirming your morning now; this takes a few seconds.',
}
DAWN_APPROVED_SHA256 = '01ef1f66cb51bc70a5fac68eb94d1e8cd6c4c48b46fc67a5ae1201b6dd1641b5'   # Mick's yes, 2026-12-04 night, by the Chief: "Yes and B" on the page read to him in its four states, then in his own words, "yes to the Dawn Table page", against this hash


def dawn_words_sha256():
    return hashlib.sha256(json.dumps(DAWN_WORDS, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def dawn_words_block():
    """The Dawn Table's words as JSON in the page for js/gatehouse-stay.js, with the mark that says whose they
    are. '</' is escaped so nothing in it can close the tag."""
    data = dict(DAWN_WORDS, mark='approved' if DAWN_APPROVED_SHA256 == dawn_words_sha256() else 'writer')
    return ('<script type="application/json" id="lf-dawn-words">'
            + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + '</script>')


ICONS = ('<link rel="icon" type="image/svg+xml" href="/favicon.svg">\n'
         '    <link rel="icon" type="image/png" sizes="32x32" href="/images/brand/logo/kit/favicon-32.png">\n'
         '    <link rel="apple-touch-icon" href="/apple-touch-icon.png">')
FONTS_LINK = f'<link rel="stylesheet" href="{B.FONTS}">'


def head_for(page, title):
    """The page's own head (Tag Manager, noindex, canonical), brought to the new design's:
    its title, the fonts and the icons. Each step checks first, so a rebuild writes the same file."""
    head, gtm = B.head_from(page)
    head = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', head, count=1)
    if '/apple-touch-icon.png' not in head:
        head = head.replace('<link rel="icon" type="image/svg+xml" href="/favicon.svg">', ICONS, 1)
    if FONTS_LINK not in head:
        head = head.replace('  <link rel="stylesheet" href="css/global.css">', '  ' + FONTS_LINK + '\n  <link rel="stylesheet" href="css/global.css">', 1)
    head = re.sub(r'\s*</head>\n$', '\n</head>\n', head)
    return head, gtm


def top(h1):
    return f'''
    <section class="lf-sec lf-dark lf-stay-top" aria-labelledby="gh-title">
      <div class="lf-wrap">
        <p class="lf-eyebrow">Loxley Forest · Dahlonega, Georgia</p>
        <h1 class="lf-h1" id="gh-title">{h1}</h1>
      </div>
    </section>
'''


NOSCRIPT = ('<noscript><p class="gh-lead">This page needs JavaScript to show your stay. Your confirmation email has '
            'everything, or call or text <a href="tel:+17065024823">706-502-4823</a>.</p></noscript>')


def _anniversary_words():
    """The anniversary page's words on /booked (pages/anniversary.py, GATEHOUSE-SPEC 40): its paid heading and
    line stand in for the welcome when the engine marks the stay occasion "anniversary", once Mick's."""
    import sys as _sys
    mod = _sys.modules.get('lfpage_anniversary')
    return mod.words_block() if mod is not None else ''


def page_booked():
    head, gtm = head_for('booked.html', 'Your booking | Loxley Forest')
    addons = ''.join(f'<li><b>{n}.</b> {d}</li>' for n, d in _addons())
    body = top('Confirming your booking') + f'''
    <section class="lf-sec lf-light lf-stay" aria-label="Your stay">
      <div class="lf-stay__in">
        <div id="gatehouse-stay" data-api="{B.API}" data-page="booked" aria-busy="true">
          <div class="gh-summary"><p class="gh-lead gh-pulse">Confirming your booking with the payment, a few seconds…</p></div>
          {NOSCRIPT}
        </div>
        {_gift_words()}
        {dawn_words_block()}
        {_anniversary_words()}
      </div>
    </section>

    <!-- ========== MAKE IT YOURS: the experiences page's add-ons, names only, no prices ========== -->
    <section class="lf-sec lf-parch" id="add" aria-labelledby="add-h">
      <div class="lf-wrap lf-split">
        <div>
          <p class="lf-eyebrow">Make it yours</p>
          <h2 class="lf-h2" id="add-h">Things you can <em>ask us for</em></h2>
          <p class="lf-lead">Reply to your confirmation email, or write to <a class="lf-stay__mail" href="mailto:stay@loxleyforest.com">stay@loxleyforest.com</a>, with any you would like, and we'll arrange them before you arrive.</p>
          <ul class="lf-acorns lf-addons">{addons}</ul>
          <p class="lf-body">{_extras_line()}</p>
        </div>
        <figure class="lf-photo lf-photo--tall">{B.pic('img_2546', 'A treehouse deck with chairs above the forest', '(min-width: 900px) 50vw, 100vw')}</figure>
      </div>
    </section>
'''
    return 'booked.html', head, gtm, body, '/book', 'stay'


def page_manage():
    head, gtm = head_for('manage.html', 'Your stay | Loxley Forest')
    print(f"dawn table words sha256: {dawn_words_sha256()} ({'approved' if DAWN_APPROVED_SHA256 == dawn_words_sha256() else 'the Writer\'s drafts, not yet Mick\'s'})")
    # data-stripe-key is B.STRIPE_KEY (scripts/site/build_v2.py), the same key as /book.
    body = top('Your stay') + f'''
    <section class="lf-sec lf-light lf-stay" aria-label="Your stay">
      <div class="lf-stay__in">
        <div id="gatehouse-stay" data-api="{B.API}" data-unit="{B.UNIT}" data-stripe-key="{B.STRIPE_KEY}" data-page="manage" aria-busy="true">
          <div class="gh-summary"><p class="gh-lead gh-pulse">Opening your stay…</p></div>
          {NOSCRIPT}
        </div>
        {_gift_words()}
        {dawn_words_block()}
      </div>
    </section>
'''
    return 'manage.html', head, gtm, body, '/book', 'stay'


PAGES = [page_booked, page_manage]

CSS = '''
.lf-stay-top { padding-top: calc(var(--hdr-h) + clamp(40px, 7vw, 80px)); padding-bottom: clamp(36px, 6vw, 64px); }
.lf-stay-top .lf-h1 { font-size: clamp(2.6rem, 9vw, 4.4rem); }
.lf-stay { padding-top: clamp(40px, 6vw, 72px); }
.lf-stay__in { max-width: 720px; margin: 0 auto; }
.lf-stay__mail { color: inherit; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
/* The Dawn Table on /manage (2026-12-04): the mornings as a list of radios, a Sunday's row with its ask. */
.gh-mornings { list-style: none; margin: 12px 0 0; padding: 0; display: grid; gap: 8px; }
.gh-mornings label { display: flex; gap: 12px; align-items: baseline; padding: 12px 14px; border: 1px solid rgba(30,30,27,.14); border-radius: 10px; background: #fff; cursor: pointer; }
.gh-mornings label.is-off { opacity: .55; cursor: default; }
.gh-mornings input[type="radio"] { width: 20px; height: 20px; accent-color: #1C2E22; flex: none; position: relative; top: 3px; }
.gh-mornings b { font-weight: 600; }
.gh-mornings small { display: block; font-size: .9em; opacity: .8; }
.gh-sunday { padding: 12px 14px; border: 1px dashed rgba(30,30,27,.25); border-radius: 10px; }
.gh-occasions { display: flex; flex-wrap: wrap; gap: 8px 18px; margin: 10px 0 12px; }
.gh-occasions label { display: inline-flex; align-items: center; gap: 8px; cursor: pointer; }
.gh-occasions input[type="radio"] { width: 18px; height: 18px; accent-color: #1C2E22; }
.gh-dawn .gh-cta { margin-top: 14px; }
.gh-dawn .gh-fine { margin-top: 8px; }
'''

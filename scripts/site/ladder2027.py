"""The 2027 ladder, STAGED: the new /elopements cards and the new /proposals page, under ONE hash.
Branch dark/elopements-2027 (the Chief's route of 2026-12-21, ticket W1, on Mick's "Green light" and "Run it";
chief docs/routes/loxleyforest/2026-12-21-dark-build.md). NOTHING MERGES before his Dec 26 to 28 review.

DARK. Nothing shows until APPROVED_SHA256 names sha256(), Mick's own yes, or LF_PREVIEW_LADDER=1 is set at build
for the private preview. Off (every committed build): /elopements is main's byte for byte, /proposals is not
written, and no other file moves. In preview both pages are noindex and carry a review panel; an approved build
refuses to run while any line is still WAITING.

THE NUMBERS are never typed here. Every price, night count, day rule and season is read from the staged sheet,
scripts/site/ladder_2027.json, the site's copy of the Forge's gatehouse/ladder_2027.json (loxley-rescue branch
dark/ladder-2027, its F5; `--sync` copies it in the day it exists). WORDS below may not hold a digit after a
dollar sign, a night count or a guest count: check_ladder.py fails if one is typed.

THE WORDS, since his rulings of the morning of 2026-12-21 (chief docs/v2/2026-12-21-rulings-and-three-tanks.md,
section 2: "the ladder, final names and what each holds"). The names are the house's own again: The Question,
Firelight, The Vow, The Crossing, The Falls. EVERY CARD IS HIS LIST, phrase for phrase, one to a line, so no line is
WAITING. The seat wrote none. Each line carries where it came from:
  None        his list of Dec 21, as he wrote it (a price, a night count, the credit and its days set in from the sheet)
  'live'      a line of today's live card, kept
  'counsel'   Counsel's sentence, word for word (chief docs/briefs/2026-12-21-counsel-gift-wording-and-retainer.md):
              The Dawn Table line, and the winery line, confirmed by him the same day ("paid at the winery.")
  'confirm'   the seat's smallest change to a live line, HIS TO CONFIRM
COPY LOCKS kept by guard(): no champagne, toast or bottle on any card (canon law 2, his words of Dec 21: "No letter,
page or package promises or prices alcohol."); The Dawn Table, never "The Morning After" or "champagne brunch"; no
private dinner or chef; never "wood-fired"; no number of people on the bridge; no old price.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SHEET_PATH = os.path.join(HERE, 'ladder_2027.json')
FORGE_REPO = os.path.join(os.path.dirname(ROOT), 'loxley-rescue')
# The Forge's sheet is its F5 on dark/ladder-2027; dark/ladder-2027-days (the open-days read the site's picker asks)
# carries that branch merged in, and is sometimes pushed first. Of these, the reader takes the one whose history
# holds all the others (the newest in one line); if they have parted ways, the first that exists.
FORGE_REFS = ('origin/dark/ladder-2027', 'origin/dark/ladder-2027-days', 'dark/ladder-2027')
FORGE_FILE = 'gatehouse/ladder_2027.json'
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-21-ladder-2027-hash-page.md')
# The page's file, named here and not in pages/proposals.py: pages/pseo.py holds a landing page of the same address
# (pages.json, set C, held, never written) and refuses it if another page module names the file outright. Off, that
# held page stands exactly as on main; the staged page takes the address only with the switch.
PROPOSALS_FILE = 'proposals' + '.html'

PREVIEW = os.environ.get('LF_PREVIEW_LADDER') == '1'
APPROVED_SHA256 = '2585a14197faba1d4131cea307af2a2721ff7fbf40ad2f7c3f543cf20dcdc6af'   # Mick's own yes names the hash the build prints

# /your-day, when the engine answers a 2027 day and the checkout's approved words (branch dark/checkout-hold) are not
# on the site yet. Two forms, his pick by the Chief; neither writes a word, so neither is in the hash.
#   'day' (STAGED, the Chief's word of 2026-12-22): the day, the engine's price rows and "Ask for this date" as today,
#          with ONE line left out: the payment-terms line, whose only words here say "Half". The Ask button there
#          fills the inquiry form and nothing else: no hold, no pay step, no call to the engine.
#   'questions' (the fallback): only the "Questions?" line. True and safe; a dead end for the couple.
# Either way a private Invitation or a made offer priced on the 2027 ladder shows only the "Questions?" line here.
GUARD_27 = os.environ.get('LF_PREVIEW_GUARD', 'day') if os.environ.get('LF_PREVIEW_LADDER') == '1' else 'day'
assert GUARD_27 in ('questions', 'day')

# The sheet, in the Forge's own shape (its message of 2026-12-21): packages keyed by slug with name, price_cents
# (before tax), nights, check_in_days, all_in_cents, retainer_cents, balance_cents, and on The Falls season,
# weekends_per_month, weekends (null until named: offer no Falls date); proposal_stay {nights, sites {canopy,
# waterfall}, holds, waiting, credit_cents, credit_days}; checkout {hold_cents, hold_hours, retainer_pct,
# balance_days_before, ...}. Its not_staged and mick_ratifies sentences are never printed to a guest.
SHEET = json.load(open(SHEET_PATH, encoding='utf-8'))
P = SHEET['packages']
PS = SHEET['proposal_stay']
CO = SHEET['checkout']
# The house limit is his ruling 1, not a price: the two of you and up to six ceremony guests. It is the live line's
# own number and is kept here once.
CEREMONY_GUESTS = 6
_teasers = [int(m.group(1)) for h in PS['holds'] for m in [re.match(r'(\d+) same-night teasers\b', h)] if m]
assert len(_teasers) == 1, 'the sheet\'s proposal stay names its same-night teasers once'
TEASERS = _teasers[0]

_NUM = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']
_DAY = {'mon': 'Monday', 'tue': 'Tuesday', 'wed': 'Wednesday', 'thu': 'Thursday', 'fri': 'Friday', 'sat': 'Saturday', 'sun': 'Sunday'}
_MONTH = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def money(cents):
    assert cents % 100 == 0, 'a staged price with cents: print it as the sheet has it'
    return '${:,}'.format(cents // 100)


def num(n, cap=False):
    return _NUM[n].capitalize() if cap else _NUM[n]


def days(d):
    return f'{_DAY[d[0]]} to {_DAY[d[-1]]}'


def season(s):
    (y1, m1), (y2, m2) = (x.split('-') for x in s)
    assert y1 == y2
    return f'{_MONTH[int(m1) - 1]} to {_MONTH[int(m2) - 1]} {y2}', f'{_MONTH[int(m1) - 1]} {y1}'


GUESTS = num(CEREMONY_GUESTS)
FALLS_SEASON, FALLS_OPENS = season(P['the-falls']['season'])
STAGED_MONEY = (f'{CO["retainer_pct"]}% reserves the date; a {money(CO["hold_cents"])} hold keeps it {CO["hold_hours"]} hours; '
                f'the balance {CO["balance_days_before"]} days before arrival')

DAWN_TABLE = 'The Dawn Table, a gift from us: the morning after, a brunch made from scratch and carried by hand across the bridge to your door.'   # Counsel, section 2(a)
WINERY = 'An afternoon tasting reserved for you at a licensed local winery, paid at the winery.'   # Counsel, section 3, shape 1
NIGHTS = ['{N} nights in the treehouse.', 'live']       # the live cards' own first line ("One night", "Two nights")


def _card(slug, items, **more):
    c = {'slug': slug, 'name': P[slug]['name'], 'items': items, 'tag': None, 'note': None}
    c.update(more)
    return c


# The cards, high to low, The Falls after (the live page's order, PACKAGE_ORDER_V2). Each line: [words, mark].
CARDS = [
    _card('the-crossing', [
        NIGHTS,
        ['Golden-hour rope-bridge vows', None],
        ['Officiant', None],
        ['3 hours of editorial photography', None],
        ['Lush seasonal florals', None],
        ['A hot multi-course Dahlonega drop-off celebration feast', None],
        [WINERY, 'counsel'],
        ['Custom cake', None],
        ['The pizza dough on the other evening', None],
        [DAWN_TABLE, 'counsel'],
    ], featured=True),
    _card('the-vow', [
        NIGHTS,
        ['Fire Circle or Sky Deck vows', None],
        ['Officiant', None],
        ['2 hours of photography', None],
        ['Seasonal florals', None],
        ['A small custom local cake', None],
        ['The pizza dough', None],
        [DAWN_TABLE, 'counsel'],
    ]),
    _card('firelight', [
        ['{N} night in the treehouse.', 'live'],
        ['Fire Circle vows', None],
        ['Officiant', None],
        ['1.5 hours of photography', None],
        ['Seasonal florals', None],
        ['The pizza dough', None],
        [DAWN_TABLE, 'counsel'],
    ],  # Today's note, its first sentence, the price from the sheet. Cut: the Friday to Sunday price ("replaces
        # $2,500 completely (do not run side-by-side)") and "Through June 30, 2027." (no end date ruled).
        note=['{days} nights, {price} plus tax.', 'confirm']),
    _card('the-falls', [
        ['{N} nights.', 'live'],
        ['Private waterfall vows and golden-hour bridge portraits', None],
        ['Officiant', None],
        ['5 hours of editorial photography and a highlight film', None],
        ['Full floral styling', None],
        ['The drop-off feast', None],
        [WINERY, 'counsel'],
        ['Custom cake', None],
        ['The pizza dough', None],
        [DAWN_TABLE, 'counsel'],
    ], falls=True,
       tag=['{stay_days}', None],                              # "Friday to Monday", his ruling, from the sheet's check-in day and nights
       note=['{W} weekends a month, {season}.', None],   # RULED Dec 21, about 1:45 PM, his words: "2nd and 4th Friday of each month (June–December 2027)"; the mark is off.    # was "One weekend a month, from October 2027."
       img='waterfall-falls', alt='The waterfall at Loxley Forest, the falls over the rock shelf'),
]

WORDS = {
    # ---- /elopements: only what differs from the live page; every other word on it is main's.
    'cards': CARDS,
    'go': 'Inquire for your date',                             # the live cards' link; The Falls takes it too
    'plus_tax': 'plus tax',
    # The live line, whole. "Pizza on the Sky Deck is ours too." stands: for an elopement the dough, sauce, cheese and
    # toppings are ours (his ruling of 2026-12-21, "so a $5K-$10.5K couple isn't grocery shopping"; his Nov 11 ruling).
    'not_included': ["Not included: your marriage license, which you bring; hair and makeup; and food and drink beyond what's listed here. Pizza on the Sky Deck is ours too.", 'live'],
    # The live line's first sentence. Its second, "For The Vow, Firelight, and The Crossing, half reserves your date; the
    # rest is due thirty days before you arrive.", is cut: the money is said at the checkout, in Counsel's words (W3).
    'under_cards': ['Each is for the two of you and up to {guests} guests.', 'live'],
    # ---- /proposals: The Question (his ruling 1; it replaces the old $2,500 and $3,750 item, branch the-question).
    'p_title': ['The Question | Loxley Forest', 'confirm'],
    'p_meta': ['Ask the question sixty feet up, in a treehouse in the North Georgia mountains. Dahlonega, Georgia.', 'confirm'],
    'p_eyebrow': ['The Question', None],
    'p_h1': ['Ask the question sixty feet up.', 'confirm'],    # the Writer's headline for the first Question page (never heard)
    'p_items': [
        ['{N} nights in the treehouse.', 'live'],
        ['A hidden-camera local pro photographer', None],
        ['{T} same-night teasers and the full gallery', None],
        ['Fire Circle or Sky Deck staging', None],
        ["The house's pizza dough", None],
        ['A {credit} credit toward The Vow, The Crossing or The Falls booked within {credit_days} days', None],
    ],
    'p_where': [['Canopy', 'confirm'], ['Waterfall', 'confirm']],   # his two prices' names; read as where the question is asked
    'p_step_h': ['The one step.', 'confirm'],                  # the Writer's, the first Question page
    'p_step': ["Tell us the night you have in mind. We'll keep the secret.", 'confirm'],
}

# ---- THE REST OF THE SITE (ticket W5): every other page that names the ladder, on the same switch. NO WORD IS
# WRITTEN: each is a live sentence taken out whole; the lists that name the packages (the /your-day picker and
# llms.txt) are rebuilt from the cards above and nothing else. The bridge-count sentences went live with the bridge
# cut (main 04e094e, 2026-12-21) and are no longer this switch's.
S_BRIDGE_LONG = 'The bridge is rated for eight people at one time, everyone counted: on the bridge that is the two of you, your officiant, and up to five more, your photographer among them.'
S_BRIDGE_SHORT = "It's rated for eight people at one time, everyone counted, and that number is the engineer's, not ours."
S_OLD_RUNGS = 'The Crossing and The Elevation include our signature rope bridge ceremony.'
Q_BRIDGE = 'How many people can be on the bridge?'
LLMS_EVERY = ' Every package includes an officiant, photographs of the ceremony, a bouquet, a boutonniere and a champagne toast, and from the house The Morning After (champagne brunch carried across the bridge).'
LLMS_HALF = ' For The Vow, Firelight, and The Crossing, half reserves your date; the rest is due thirty days before you arrive.'
WORDS['cuts'] = [
    # (where, the sentence cut whole)
    ['/elopements, every card: the gift line (The Dawn Table line stands in each list in its place)', 'And from us: The Morning After, champagne brunch carried across the bridge, and a small cake.'],
    ['/elopements, under the cards', 'For The Vow, Firelight, and The Crossing, half reserves your date; the rest is due thirty days before you arrive.'],
    ['/elope-in-dahlonega, the answer to its first question, on the page and in its hidden data; /eloping-from-atlanta, the block under its top', S_OLD_RUNGS],
    ['/your-day, the note under its package picker', 'The Falls opens in October 2027 and takes no date yet; ask for it on the elopements page.'],
    ['llms.txt, the elopements paragraph: the names come out, the sentence stays as "A couple inquires for their date with the form there."', 'For Firelight, The Vow and The Crossing,'],
    ['llms.txt, the elopements paragraph (each card\'s own list says what it holds)', LLMS_EVERY.strip()],
    ['llms.txt, the elopements paragraph', LLMS_HALF.strip()],
]
# The /your-day picker: the rungs a couple can pick an arrival day for. Firelight stays off that page (the Writer,
# 2026-12-04) and The Falls has no weekend named yet.
YOUR_DAY_RUNGS = ('the-crossing', 'the-vow')
STAGED_DATES_READ = '/v1/ladder/dates'
# The offer page's photographs, by package key. Four of the five keys are the live ones and keep their sets; The
# Question borrows The Crossing's (the bridge at dusk) until he picks pictures.
PHOTOS_LIKE = {'the-question': 'the-crossing'}


def pseo_apply(data):
    """The landing pages' data with the cuts made (pages/pseo.py load(), only with the switch). A sentence already
    gone is simply not found; nothing else moves."""
    pages = data['pages'] if isinstance(data['pages'], list) else data['pages'].get('pages', [])
    for p in pages:
        if isinstance(p.get('faq'), list):
            p['faq'] = [f for f in p['faq'] if f.get('q') != Q_BRIDGE]
            for f in p['faq']:
                if isinstance(f.get('a'), str):
                    f['a'] = f['a'].replace(' ' + S_OLD_RUNGS, '')
    for b in data['blocks'].values():
        if isinstance(b, dict) and isinstance(b.get('text'), str):
            b['text'] = b['text'].replace(' ' + S_BRIDGE_SHORT, '').replace(S_BRIDGE_LONG + '\n\n', '').replace(' ' + S_OLD_RUNGS, '')
    return data


def your_day_rows():
    # 'dates' names the engine's read for the staged rungs' open days (the Forge, 2026-12-21: GET /v1/ladder/dates,
    # loxley-rescue dark/ladder-2027-days; 404 while the engine's ladder switch is off). js/offer.js asks there.
    return [{'key': s, 'name': P[s]['name'], 'price': f'{price(s)} {WORDS["plus_tax"]}', 'dates': STAGED_DATES_READ} for s in YOUR_DAY_RUNGS]


def card_lines(c):
    """A card's own lines as built, in order: (words, mark)."""
    sl = c['slug']
    out = [(fill(t, sl), m) for t, m in c['items']]
    if c.get('note'):
        out.append((fill(c['note'][0], sl), c['note'][1]))
    return out


def llms_section(text):
    """llms.txt with its elopements section rebuilt from the cards: each rung's own lines, joined, and nothing else."""
    start = text.index('## Elopements\n')
    end = text.index('\n## ', start + 5)
    para = text[start:end].split('\n\n')[1]
    # SAFE TO RUN TWICE (2026-12-22): once the switch is approved on main the built llms.txt is committed, and the next
    # build meets its own work. A sentence already taken out is simply not there; the rows below are rebuilt from the
    # cards either way. A paragraph that is neither the live one nor this function's own still stops the build.
    pairs = (('For Firelight, The Vow and The Crossing, a couple inquires', 'A couple inquires'), (LLMS_EVERY, ''), (LLMS_HALF, ''))
    done = para.count('A couple inquires') == 1 and all(old not in para for old, _ in pairs)
    for old, new in pairs:
        if done:
            break
        assert para.count(old) == 1, 'llms.txt changed shape: ' + old
        para = para.replace(old, new)
    rows = []
    for c in CARDS:
        tag = (fill(c['tag'][0], c['slug']) + '. ') if c.get('tag') else ''
        rows.append(f'- {c["name"]}, {price(c["slug"])} {WORDS["plus_tax"]}: ' + tag + '; '.join(t.rstrip('.') for t, _ in card_lines(c)) + '.')
    return text[:start] + '## Elopements\n\n' + para + '\n\n' + '\n'.join(rows) + '\n' + text[end:]


# What the review page must put to him in one pass.
QUESTIONS = [
    'RULED Dec 21, built in: the winery line on The Crossing and The Falls is Counsel\'s, "An afternoon tasting reserved for you at a licensed local winery, paid at the winery." (his word: "paid at the winery."). Canon law 2, his words: "No letter, page or package promises or prices alcohol."; the build stops on champagne, a toast or a bottle.',
    'RULED Dec 21: for an elopement the pizza\'s dough, sauce, cheese and toppings are ours. The cards still say only "The pizza dough", as he wrote them; a fuller line waits for the Writer\'s words by hash. "Pizza on the Sky Deck is ours too." stays in the "Not included" line, as live.',
    'THE DAWN TABLE LINE on every card is Counsel\'s, word for word. No champagne, toast or bottle is on any card. The live cards\' "a champagne toast" and "A bouquet, a boutonniere" lines are gone with the old lists.',
    'Each card opens with the live cards\' own line for its nights ("Two nights in the treehouse.", "Three nights."); his list gave the nights in its table, not as a line.',
    'The photography hours on each card ("3 hours", "2 hours", "1.5 hours", "5 hours") are typed from his list; the Forge\'s sheet does not carry them. Every price, night count, the credit and its days come from the sheet.',
    'Firelight\'s note keeps the first sentence of today\'s ("Monday to Thursday nights, $2,950 plus tax."). The Friday to Sunday price and "Through June 30, 2027." are cut.',
    'The Falls: "Friday to Monday" stands on its picture; its note reads "Two weekends a month, June to December 2027." The sheet names the fourteen weekends (his ruling of Dec 21: the 2nd and 4th Friday of each month, with Nov 19 and Dec 17 in place of Thanksgiving weekend and Christmas Eve); the card prints none of them, and the dates a couple can pick come from the engine. Listing them on the card would be new words. The card takes an inquiry. Its dimmed photograph is unchanged; whether it brightens is his, with the pictures.',
    'The cards no longer say how the money goes. The live line "half reserves your date; the rest is due thirty days before you arrive" is cut, and nothing stands in its place: the hold and the 30% are said at the checkout in Counsel\'s words (W3). If he wants a money line under the cards, it needs Counsel\'s sentence.',
    'The Question: "Canopy" and "Waterfall" are read as where the question is asked; each price prints "plus tax" as the elopement cards do. The waterfall is not finished; a proposal there before it is ready is his to rule.',
    'The page heading over the cards is the live one, "Four tiers. One unforgettable beginning." It is on the cut list for the Amangiri pass.',
    '/proposals is linked from nowhere and is in no menu or sitemap. Where The Question is linked from is his. A held landing page already claims /proposals (pages/pseo.py, never written); the staged page takes the address and the held one retires with his yes.',
    'THE REST OF THE SITE moves on this same switch (W5): /elope-in-dahlonega and /eloping-from-atlanta lose "The Crossing and The Elevation include our signature rope bridge ceremony."; /your-day\'s picker reads the staged prices; llms.txt\'s elopements section is rebuilt from these cards. The forms keep their four package values (the-crossing, the-vow, firelight, the-falls), the same as live.',
    '/your-day and the Invitation: the picker reads the engine\'s staged read for open days (GET /v1/ladder/dates) and shows "No open arrival days..." while the engine\'s ladder switch is off. The day itself (POST /v1/your-day), the Invitation and the hold for the new prices are the Forge\'s F16; the site and the engine must go together.',
    'STILL SAYING THE OLD WORDS, under their own approved hashes and not touched here: /your-day\'s headline "Your day, from the bridge to The Morning After" and the offer page\'s "Half today" (the checkout\'s, W3); the Golden Arrow card\'s "champagne brunch" (/gift, /gift/card); the giveaway\'s rules.',
    'The home page and /experiences call the first chapter of a stay "The Crossing" (the walk across the bridge). Now that the package keeps the name too, the two share it; left as it is.',
    'Three held landing pages, never written, still describe the old ladder in their drafts (what an elopement costs, vow renewal, elopement or courthouse). They stay held.',
    '/our-story, /gallery and the Atlanta page\'s story speak of how the treehouse was engineered; the build story, not a bridge claim; left, listed once.',
]


def fill(text, slug=None):
    """A line's words with the sheet's numbers set in."""
    if text is None:
        return None
    r = P.get(slug, {})
    f = {'guests': GUESTS, 'season': FALLS_SEASON, 'T': TEASERS, 'credit': money(PS['credit_cents']), 'credit_days': PS['credit_days']}
    if slug == 'proposal':
        f['N'] = num(PS['nights'], True)
    elif r:
        f.update(N=num(r['nights'], True), price=money(r['price_cents']))
        if 'check_in_days' in r:
            f['days'] = days(r['check_in_days'])
            if len(r['check_in_days']) == 1:        # one arrival day: the stay's own span, "Friday to Monday"
                order = list(_DAY)
                f['stay_days'] = f'{_DAY[r["check_in_days"][0]]} to {_DAY[order[(order.index(r["check_in_days"][0]) + r["nights"]) % 7]]}'
        if 'weekends_per_month' in r:
            f['W'] = num(r['weekends_per_month'], True)
    return text.format(**f)


def price(slug):
    return money(P[slug]['price_cents'])


def lines():
    """Every marked line on both pages: (where, words as built, mark)."""
    out = []
    for c in CARDS:
        if c.get('tag'):
            out.append((c['name'], fill(c['tag'][0], c['slug']), c['tag'][1]))
        out += [(c['name'], t, m) for t, m in card_lines(c)]
    w = WORDS
    out.append(('/elopements, every card', w['not_included'][0], w['not_included'][1]))
    out.append(('/elopements, under the cards', fill(w['under_cards'][0]), w['under_cards'][1]))
    for k in ('p_title', 'p_meta', 'p_eyebrow', 'p_h1', 'p_step_h', 'p_step'):
        out.append(('/proposals', w[k][0], w[k][1]))
    for t, m in w['p_items']:
        out.append(('/proposals, The Question', fill(t, 'proposal'), m))
    for (t, m), cents in zip(w['p_where'], (PS['sites']['canopy']['price_cents'], PS['sites']['waterfall']['price_cents'])):
        out.append(('/proposals, The Question', f'{t} {money(cents)} {w["plus_tax"]}', m))
    return out


def open_lines():
    """Lines still WAITING on words. His rulings of Dec 21 left none; the guard stays for the day one returns."""
    return [l for l in lines() if l[2] in ('waiting',)]


def sha256():
    return hashlib.sha256(json.dumps({'words': WORDS, 'sheet': SHEET}, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return approved() or PREVIEW or globals().get('NEXT_PREVIEW', False) or globals().get('ONE_PREVIEW', False)


def _own_words():
    return {k: v for k, v in WORDS.items() if k != 'cuts'}   # the cuts quote what comes OFF the site


def typed_numbers():
    """A price, a night count, a guest count, the credit or its days typed into the words instead of read from the sheet."""
    flat = json.dumps(_own_words(), ensure_ascii=False)
    return re.findall(r'\$\s?\d[\d,]*|\b\d+\s+(?:nights?|guests?|days?|weekends?|teasers?)\b|\b(?:one|two|three|four|five|six|seven|eight|nine|ten)\s+(?:nights?|guests|weekends?)\b', flat, re.I)


# Canon law 2, typed by him on 2026-12-21: "No letter, page or package promises or prices alcohol." So champagne, a toast
# and a bottle are locked out for good. Sauce and toppings are NOT locked here: on an elopement they are ours (his ruling
# of the same day), and the cards say only "the pizza dough" until the Writer's line comes by hash. On a STAY page the
# pizza names the dough only; check_ladder.py holds the stay pages to that.
LOCKS = ('champagne', 'toast', 'bottle', 'wine included', 'the morning after,', 'morning after brunch', 'wood-fired', 'wood fired',
         'private dinner', 'private chef', 'chef', 'rated for', 'eight', 'the elevation', 'the bridge and cellar', 'the canopy vow', 'firelight midweek',
         'wedding venue', 'event venue', 'banquet', 'day-use', 'engineer', '—', ' – ')


def broken_rules():
    """Words neither page may carry: his copy locks and rulings of Dec 21, and the Forge's F1 lists."""
    flat = json.dumps({'w': _own_words(), 'l': [l[1] for l in lines()]}, ensure_ascii=False)
    low = flat.lower().replace('the dawn table, a gift from us: the morning after, a brunch', 'the dawn table, a gift from us: a brunch')   # Counsel's own "the morning after," names the time, not the old gift
    bad = [w for w in LOCKS if w in low]
    bad += [m for m in (money(650000), money(250000), money(450000), money(375000)) if m in flat]
    if 'The Morning After' in flat:
        bad.append('The Morning After')
    return bad


def forge_ref():
    """The Forge's branch as this machine can read it: (ref, short commit), or (None, None) while it does not exist."""
    subprocess.run(['git', '-C', FORGE_REPO, 'fetch', '-q', 'origin'], capture_output=True, timeout=60)
    have = []
    for ref in FORGE_REFS:
        r = subprocess.run(['git', '-C', FORGE_REPO, 'rev-parse', '--short', '--verify', '-q', ref + '^{commit}'], capture_output=True, text=True)
        if r.returncode == 0 and subprocess.run(['git', '-C', FORGE_REPO, 'cat-file', '-e', f'{ref}:{FORGE_FILE}'], capture_output=True).returncode == 0:
            have.append((ref, r.stdout.strip()))
    if not have:
        return None, None
    inside = lambda a, b: subprocess.run(['git', '-C', FORGE_REPO, 'merge-base', '--is-ancestor', a, b], capture_output=True).returncode == 0
    for ref, at in have:
        if all(inside(other, ref) for other, _ in have):
            return ref, at
    return have[0]


def forge_bytes():
    ref, _ = forge_ref()
    if ref is None:
        return None
    return subprocess.run(['git', '-C', FORGE_REPO, 'show', f'{ref}:{FORGE_FILE}'], capture_output=True).stdout


def forge_sheet():
    """The Forge's sheet as its branch has it, or None while the branch does not exist."""
    try:
        b = forge_bytes()
        return json.loads(b) if b else None
    except Exception:
        return None


def hash_page():
    mark = {None: '', 'live': '   (today\'s live line)', 'confirm': '   ← HIS TO CONFIRM', 'counsel': '   (Counsel\'s sentence)',
            'counsel-confirm': '   ← COUNSEL\'S SENTENCE, HIS TO CONFIRM'}
    w = WORDS
    L = ['# The 2027 ladder · /elopements, The Question and the rest of the site · the one hash page · for Mick\'s own yes', '',
         f'Branch dark/ladder-2027-pages. Nothing here is live. **The hash: `{sha256()}`.** One word strikes any line.', '',
         'Built from your rulings of the morning of Dec 21: the names are The Question, Firelight, The Vow, The Crossing, The Falls. '
         'Each card is your list, phrase for phrase, one to a line. Every price, night count, the credit and its days are read from the STAGED sheet '
         '(scripts/site/ladder_2027.json; ' + ('the Forge\'s own file' if 'tax_rule' in SHEET else 'THE SITE\'S STAND-IN in the Forge\'s shape until the Forge restages its sheet under the new keys') + '). '
         'Prices are before tax, as the live cards print them. No line is WAITING.', '',
         '## /elopements: the cards, in the page\'s order', '']
    for c in CARDS:
        L += [f'### {c["name"]} · {price(c["slug"])} {w["plus_tax"]}', '']
        if c.get('tag'):
            L += [f'(on its picture) {fill(c["tag"][0], c["slug"])}', '']
        L += [f'- {t}{mark[m]}' for t, m in card_lines(c) if not (c.get('note') and t == fill(c['note'][0], c['slug']))]
        L += ['', w['not_included'][0] + mark[w['not_included'][1]]]
        if c.get('note'):
            L.append(f'{fill(c["note"][0], c["slug"])}{mark[c["note"][1]]}')
        L += [f'[{w["go"]}]', '']
    L += ['## /elopements: under the cards', '', fill(w['under_cards'][0]) + mark['live'], '',
          '## /proposals: The Question, top to bottom', '',
          w['p_eyebrow'][0], f'**{w["p_h1"][0]}**' + mark['confirm'], '']
    L += [f'- {fill(t, "proposal")}{mark[m]}' for t, m in w['p_items']]
    L += [''] + [f'**{t}** {money(c)} {w["plus_tax"]}{mark[m]}' for (t, m), c in zip(w['p_where'], (PS['sites']['canopy']['price_cents'], PS['sites']['waterfall']['price_cents']))]
    L += ['', f'**{w["p_step_h"][0]}** {w["p_step"][0]}{mark["confirm"]}',
          '[the form: /book\'s own request form, as it stands, with "What brings you to Loxley?" set to Proposal]', '',
          f'Browser title: "{w["p_title"][0]}". Search snippet: "{w["p_meta"][0]}". Noindex until he says otherwise.', '',
          '## Sentences cut whole, on this switch (no word written)', ''] + [f'- {where}: "{cut}"' for where, cut in w['cuts']] + ['',
          'The /your-day picker lists: ' + ', '.join(f'{r["name"]}, {r["price"]}' for r in your_day_rows()) + '. llms.txt\'s elopements section lists the four cards above in their own lines.', '',
          '## For his ruling, in one pass', '']
    L += [f'{i}. {q}' for i, q in enumerate(QUESTIONS, 1)]
    L += ['', f'The hash, again: {sha256()}']
    return '\n'.join(L) + '\n'


def state():
    return f'ladder 2027: words sha256 {sha256()} ({"ON" if on() else "off: /elopements is main\'s, no /proposals"}{", preview" if PREVIEW else ""}; {len(open_lines())} lines open; sheet STAGED, {"the Forge\'s own" if "tax_rule" in SHEET else "the site\'s stand-in"})'


def guard():
    """Called by the page modules at build."""
    if typed_numbers():
        raise SystemExit('LADDER 2027: a number is typed in the words, not read from the sheet: ' + ', '.join(typed_numbers()))
    if broken_rules():
        raise SystemExit('LADDER 2027: words break a lock or a ruling: ' + ', '.join(broken_rules()))
    if approved() and not PREVIEW and open_lines():
        raise SystemExit(f'LADDER 2027: approved by hash with {len(open_lines())} lines still WAITING; nothing WAITING goes live')


# ============================================================ THE DEC 26 CARD LINES, STAGED (branch dark/dec26)
# Mick's order of 2026-12-23 and his answers of 10:41 AM (chief docs/log.md: "MICK'S ORDER OF 10:2x AM, Dec 23: the
# Dec 26 batch", "MICK'S RULINGS OF 10:41 AM, Dec 23"). Each new line is his, letter for letter, agreed with the Forge
# string for string (its staged package lines print the same words; no full stop at a new line's end).
#
# THESE ARE WORDS UNDER THE LADDER'S LIVE HASH, so they are staged as the NEXT cards, beside the live ones:
#   - while APPROVED_SHA256 is the live hash, the live cards are built and every page is main's, byte for byte;
#   - the day he names NEXT_SHA256, that one value replaces APPROVED_SHA256 and the next cards are built.
# The ladder is never off in between. LF_PREVIEW_CARDS26=1 builds the next cards in a private copy.
# Each row: the card, the line as it stands (as written above, before the sheet's numbers), the line or lines after.
import copy as _copy

NEXT_PREVIEW = os.environ.get('LF_PREVIEW_CARDS26') == '1'
PIZZA_OTHER = 'On your other evening, pizza on the Sky Deck: our house-proofed dough and toppings, baked by the two of you in the stone-fired oven'
PIZZA_EVENING = 'An evening of pizza on the Sky Deck: our house-proofed dough and toppings, baked by the two of you in the stone-fired oven'
SUPPER = 'Your wedding supper for two: several hot courses from Dahlonega, brought to your door'      # "for two": his answer of 12:10 PM Dec 23, on Counsel's read (beside "up to six guests" the first form could read as a meal for eight)
NEXT_LINES = [
    ('the-crossing', 'Golden-hour rope-bridge vows', ['Your vows on the rope bridge at golden hour']),
    ('the-crossing', '3 hours of editorial photography', ['Three hours of editorial photography']),
    ('the-crossing', 'A hot multi-course Dahlonega drop-off celebration feast', [SUPPER]),
    ('the-crossing', 'Custom cake', ['A cake made for your wedding']),
    ('the-crossing', 'The pizza dough on the other evening', [PIZZA_OTHER]),
    ('the-vow', '2 hours of photography', ['Two hours of photography']),
    ('the-vow', 'A small custom local cake', ['A small local cake']),
    ('the-vow', 'The pizza dough', [PIZZA_EVENING]),
    ('firelight', '1.5 hours of photography', ['An hour and a half of photography']),
    ('firelight', 'The pizza dough', [PIZZA_EVENING]),
    ('the-falls', '{N} nights.', ['{N} nights in the treehouse, {stay_days}']),      # "Three nights in the treehouse, Friday to Monday": the count and the days from the sheet
    ('the-falls', '5 hours of editorial photography and a highlight film', ['Five hours of editorial photography', 'A highlight film of your day']),
    ('the-falls', 'Full floral styling', ['Full floral styling for your wedding']),
    ('the-falls', 'The drop-off feast', [SUPPER]),
    ('the-falls', 'Custom cake', ['A cake made for your wedding']),
    ('the-falls', 'The pizza dough', [PIZZA_EVENING]),
]
NEXT_NOTES = [('firelight', '{days} nights, {price} plus tax.', '{days} nights.')]      # "Monday to Thursday nights."
NEXT_TAG_OFF = ['the-falls']      # "Friday to Monday" comes off its picture: the first line now says it


def _next_cards():
    cards = _copy.deepcopy(CARDS)
    by = {c['slug']: c for c in cards}
    for slug, old, new in NEXT_LINES:
        items = by[slug]['items']
        at = [i for i, (t, _m) in enumerate(items) if t == old]
        if len(at) != 1:
            raise SystemExit('LADDER 2027, the Dec 26 cards: %s no longer has the line %r exactly once; the staged lines are stale' % (slug, old))
        items[at[0]:at[0] + 1] = [[n, None] for n in new]
    for slug, old, new in NEXT_NOTES:
        if by[slug]['note'][0] != old:
            raise SystemExit("LADDER 2027, the Dec 26 cards: %s's note is no longer %r" % (slug, old))
        by[slug]['note'] = [new, by[slug]['note'][1]]
    for slug in NEXT_TAG_OFF:
        if not by[slug].get('tag'):
            raise SystemExit('LADDER 2027, the Dec 26 cards: %s has no picture label to take off' % slug)
        by[slug]['tag'] = None
    return cards


def next_changes():
    """Card by card: (where, the line as built today, the line or lines as staged), for the hash page and the check."""
    out = []
    for slug, old, new in NEXT_LINES:
        out.append((P[slug]['name'], fill(old, slug), [fill(n, slug) for n in new]))
    for slug, old, new in NEXT_NOTES:
        out.append((P[slug]['name'] + ", the line at the card's foot", fill(old, slug), [fill(new, slug)]))
    for slug in NEXT_TAG_OFF:
        c = [c for c in CARDS_LIVE if c['slug'] == slug][0]
        out.append((P[slug]['name'] + ', the label on its picture', fill(c['tag'][0], slug), []))
    return out


CARDS_LIVE = _copy.deepcopy(CARDS)
LIVE_SHA256 = sha256()
_NEXT = _next_cards()
NEXT_SHA256 = hashlib.sha256(json.dumps({'words': dict(WORDS, cards=_NEXT), 'sheet': SHEET}, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()
NEXT_ON = NEXT_PREVIEW or APPROVED_SHA256 == NEXT_SHA256
if NEXT_ON:
    CARDS[:] = _NEXT          # WORDS['cards'] is this same list: sha256() is now NEXT_SHA256
NEXT_HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-23-dec26-cards-hash-page.md')


def next_hash_page():
    rows = []
    for where, old, new in next_changes():
        rows.append('### %s\n\nNow: %s\n\nStaged: %s\n' % (where, old, ' / '.join(new) if new else "(taken off; the card's first line now says it)"))
    head = ['# The Dec 26 batch · the package cards · hash page', '',
            'Branch `dark/dec26`. Staged dark: nothing here is live. Your order of Dec 23 and your answers of 10:41 AM, each line',
            "as you typed it, and the same string the booking server's package lines will print (agreed with the Forge).", '',
            '**The hash: `%s`**' % NEXT_SHA256, '',
            "This is the 2027 ladder's own hash, moving once: the live one is `%s`. Naming the new one replaces the old in" % LIVE_SHA256,
            'one step; the ladder is never off in between. Every price, every other card line and /proposals are unchanged.', '']
    foot = ['## Unchanged on every card', '',
            'The nights lines but The Falls\', "Officiant", the florals lines but The Falls\', the vows lines but The Crossing\'s,',
            'the winery line ("paid at the winery" stays in its two cards), the Dawn Table line, every price. The Question\'s',
            'lines on /proposals: nothing changes. One text for card and agreement everywhere comes later, before the second go,',
            'under its own hash.', '']
    return '\n'.join(head + rows + foot)



# ---- ONE TEXT: THE CARDS IN THE BOOKING SERVER'S OWN WORDS (point 12 of the Dec 23 twelve; branch dark/cards-one).
# STAGED. Each card's list becomes the engine's Included list for that package, line for line and in the engine's
# order, so the card a couple reads and the agreement they sign carry ONE text. The engine's four lines blocks are his,
# approved by hash on 2026-12-28 without the glasses line (9d09e7e8 Firelight, daad4ea2 The Vow, da796209 The Crossing,
# 991fc302 The Falls); none of them moves. The cards move to them. The seat wrote no word: every line below is the
# engine's, and check_cards_one.py holds each card to its block at that hash, letter for letter.
# Under the same mechanism as the Dec 26 cards: while APPROVED_SHA256 is today's live hash the live cards build;
# naming ONE_SHA256 in its place switches in one step. LF_PREVIEW_CARDS_ONE=1 builds them in a private copy.
ONE_PREVIEW = os.environ.get('LF_PREVIEW_CARDS_ONE') == '1'
# THE GLASSES LINE IS GONE (Mick, 2026-12-28: "drop cider completely from packages and copy"). The engine's four Included
# blocks were restaged without it and approved by his typed hashes that evening (chief docs/log.md at 49b7477: 9d09e7e8
# Firelight, daad4ea2 The Vow, da796209 The Crossing, 991fc302 The Falls). The cards follow those blocks, so the line that
# was staged here under c9fbed44 is cut and that hash is RETIRED; it sets nothing.
ONE_RETIRED = 'c9fbed44747b14a191659c12b9aec9e372e9615abf32a534c5acdf991caf18bd'
# FIRELIGHT IS ONE HOUR OF PHOTOGRAPHY (Mick, 2026-12-28 evening, by the Chief: "That's one hour of photography"; "told them
# 1hr"). The engine's Firelight block was restaged with that line and approved by his typed hash (chief docs/log.md at
# b06f93a: 04cf8561). The card follows it. The cards hash he typed minutes before, 1f417362, said an hour and a half on
# Firelight: it is RETIRED too and sets nothing.
ONE_RETIRED_2 = '1f417362ecbe79f4914273232192d84c7b549426ff27aa6b4a58c24233845a6a'
FIRELIGHT_PHOTOGRAPHS = 'One hour of photography'
FIRELIGHT_PHOTOGRAPHS_WAS = 'An hour and a half of photography'
GLASSES_LINE_CUT = 'Two chilled glasses, set out with local sparkling cider'
ONE_DAWN = DAWN_TABLE.rstrip('.')
ONE_WINERY = WINERY.rstrip('.')
# The nights line is built on both sides from the sheet's count: here "{N} nights", in the engine "{Nights}".
ONE_ITEMS = {
    'the-crossing': ['{N} nights in the treehouse', 'Your vows on the rope bridge at golden hour', 'An officiant', 'Three hours of editorial photography',
                     'Lush seasonal flowers', SUPPER, ONE_WINERY, 'A cake made for your wedding', PIZZA_OTHER, ONE_DAWN],
    'the-vow': ['{N} nights in the treehouse', 'Your vows at the Fire Circle, or on the Sky Deck with the rope bridge as your aisle', 'An officiant',
                'Two hours of photography', 'Seasonal flowers', 'A small local cake', PIZZA_EVENING, ONE_DAWN],
    'firelight': ['{N} night in the treehouse', 'Your vows at the Fire Circle', 'An officiant', FIRELIGHT_PHOTOGRAPHS, 'Seasonal flowers',
                  PIZZA_EVENING, ONE_DAWN],
    'the-falls': ['{N} nights in the treehouse, {stay_days}', 'Your vows at our waterfall', 'An officiant',
                  'Portraits on the rope bridge at golden hour, after', 'Five hours of editorial photography', 'A highlight film of your day',
                  'Full floral styling for your wedding', SUPPER, ONE_WINERY, 'A cake made for your wedding', PIZZA_EVENING, ONE_DAWN],
}


# For the hash page only: which staged line or lines take the place of a line that leaves (a full stop aside).
ONE_PAIRS = {'An hour and a half of photography': ['One hour of photography'], 'Officiant': ['An officiant'], 'Lush seasonal florals': ['Lush seasonal flowers'], 'Seasonal florals': ['Seasonal flowers'],
             'Fire Circle or Sky Deck vows': ['Your vows at the Fire Circle, or on the Sky Deck with the rope bridge as your aisle'],
             'Fire Circle vows': ['Your vows at the Fire Circle'],
             'Private waterfall vows and golden-hour bridge portraits': ['Your vows at our waterfall', 'Portraits on the rope bridge at golden hour, after']}


def _one_cards():
    cards = _copy.deepcopy(_NEXT)
    for c in cards:
        marks = {t.rstrip('.'): m for t, m in c['items']}          # a line that stays keeps its mark
        c['items'] = [[t, marks.get(t)] for t in ONE_ITEMS[c['slug']]]
    return cards


def one_changes():
    """Card by card: (name, the lines as live today, the lines as staged), each as built."""
    return [(c['name'], [fill(t, c['slug']) for t, _m in c['items']], [fill(t, c['slug']) for t in ONE_ITEMS[c['slug']]]) for c in _NEXT]


_ONE = _one_cards()
ONE_FROM_SHA256 = NEXT_SHA256          # the hash that is live today; ONE_SHA256 replaces it in one step
ONE_SHA256 = hashlib.sha256(json.dumps({'words': dict(WORDS, cards=_ONE), 'sheet': SHEET}, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()
ONE_ON = ONE_PREVIEW or APPROVED_SHA256 == ONE_SHA256
if ONE_ON:
    CARDS[:] = _ONE           # WORDS['cards'] is this same list: sha256() is now ONE_SHA256
ONE_HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-28-cards-one-hour-hash-page.md')


def one_hash_page():
    out = ['# One text, no toast, Firelight at one hour · the package cards in the agreement\'s own words · hash page', '',
           'Branch `dark/cards-no-toast`. Staged dark: nothing here is live. Each card\'s list becomes the booking server\'s Included',
           'list for that package, line for line, as you approved those four blocks by hash on Dec 28: 04cf8561 Firelight (one hour),',
           'daad4ea2 The Vow, da796209 The Crossing, 991fc302 The Falls. None of those moves. The seat wrote no word.', '',
           '**The hash: `%s`**' % ONE_SHA256, '',
           '**The only change from the cards hash you typed at about 8 PM (`%s`, now RETIRED, it sets nothing):**' % ONE_RETIRED_2,
           '**on the Firelight card, "%s" becomes "%s".** Every other line of all four cards is the same, in the same order.' % (FIRELIGHT_PHOTOGRAPHS_WAS, FIRELIGHT_PHOTOGRAPHS), '',
           'Also retired, from this morning: `%s` (the cards with the line "%s").' % (ONE_RETIRED, GLASSES_LINE_CUT), '',
           'This is the 2027 ladder\'s own hash, moving once more: the live one is `%s`. Naming the new one replaces the old in' % ONE_FROM_SHA256,
           'one step; the ladder is never off in between. The live Firelight card says "%s" today; this is the change that corrects it,' % FIRELIGHT_PHOTOGRAPHS_WAS,
           'on the card, in the page\'s data for search engines and in llms.txt together.', '']
    for name, old, new in one_changes():
        out += ['## %s' % name, '']
        gone = [o for o in old if o not in new]
        came = [n for n in new if n not in old]
        out += ['Lines that change:', '']
        for o in gone:
            to = ONE_PAIRS.get(o, [o.rstrip('.')])
            assert all(t in came for t in to), (name, o, to)
            came = [n for n in came if n not in to]
            out += ['- Now: %s' % o, '  Staged: %s%s' % (' / '.join(to), '   (only the full stop leaves)' if to == [o.rstrip('.')] else ''), '']
        for n in came:
            out += ['- Now: (not on the card)', '  Staged, ADDED: %s' % n, '']
        if [n for n in new if n in old] != [o for o in old if o in new]:
            out += ['The order of the lines also changes, to the agreement\'s order.', '']
        out += ['The card as staged, whole, in the agreement\'s order (%d lines; today %d):' % (len(new), len(old)), ''] + ['%d. %s' % (i + 1, n) for i, n in enumerate(new)] + ['']
    out += ['## What does not change', '',
            '- Every price, and "plus tax".',
            '- The picture on each card and its label.',
            '- The line at each card\'s foot (Firelight\'s "Monday to Thursday nights."; The Falls\' weekends line).',
            '- The button on each card, the order of the four cards, the line under them.',
            '- The Question on /proposals: nothing.',
            '- The booking server\'s lines: nothing. The cards move to them.', '']
    return '\n'.join(out)


if __name__ == '__main__':
    if '--sync' in sys.argv:
        b = forge_bytes()
        if b is None:
            print(f'no {FORGE_FILE} on loxley-rescue dark/ladder-2027 yet; the sheet here stands')
        else:
            open(SHEET_PATH, 'wb').write(b)
            print('copied the Forge\'s sheet (%s at %s) over %s; rebuild, re-hash (--page), run check_ladder.py' % (forge_ref() + (os.path.relpath(SHEET_PATH, ROOT),)))
        sys.exit(0)
    if '--one-page' in sys.argv:
        open(ONE_HASH_PAGE, 'w', encoding='utf-8').write(one_hash_page())
        print('wrote', os.path.relpath(ONE_HASH_PAGE, ROOT), '| live', ONE_FROM_SHA256[:8], '| one text', ONE_SHA256, '| on:', ONE_ON)
        sys.exit(0)
    if '--next-page' in sys.argv:
        os.makedirs(os.path.dirname(NEXT_HASH_PAGE), exist_ok=True)
        open(NEXT_HASH_PAGE, 'w', encoding='utf-8').write(next_hash_page())
        print('wrote', os.path.relpath(NEXT_HASH_PAGE, ROOT), '| live', LIVE_SHA256[:8], '| next', NEXT_SHA256, '| next on:', NEXT_ON)
        sys.exit(0)
    if '--page' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
        print('wrote', os.path.relpath(HASH_PAGE, ROOT))
    print(state())
    guard()

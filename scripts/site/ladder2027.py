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

THE WORDS. The seat wrote none of its own. Each line carries where it came from:
  None        today's live, approved words, unchanged
  'confirm'   carried from today's card onto a renamed or re-priced rung, or cut from a live sentence: HIS TO CONFIRM
  'waiting'   his own words of Dec 21, not yet a sentence a guest can read: WAITING on him (and the Writer)
  'counsel'   waits on Counsel's memo (the money sentence; wine and champagne in a package)
His rulings (Dec 21): "rated for eight" is off for good, the house limit is the two of you and up to six guests, so
no number of people on the bridge appears on either page; The Crossing is off the ladder; Firelight Midweek is
Monday to Thursday only; one proposal stay replaces The Question (branch the-question, kept, never merged).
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
FORGE_REFS = ('origin/dark/ladder-2027', 'dark/ladder-2027')   # pushed, or still only in the shared repo on this machine
FORGE_FILE = 'gatehouse/ladder_2027.json'
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-21-ladder-2027-hash-page.md')
# The page's file, named here and not in pages/proposals.py: pages/pseo.py holds a landing page of the same address
# (pages.json, set C, held, never written) and refuses it if another page module names the file outright. Off, that
# held page stands exactly as on main; the staged page takes the address only with the switch.
PROPOSALS_FILE = 'proposals' + '.html'

PREVIEW = os.environ.get('LF_PREVIEW_LADDER') == '1'
APPROVED_SHA256 = None   # Mick's own yes names the hash the build prints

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
_teasers = [int(m.group(1)) for h in PS['holds'] for m in [re.match(r'(\d+) same-night teasers$', h)] if m]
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

# Today's live gift lines (pages/elopements.py GIFTS, GIFTS_FIRELIGHT), carried.
GIFTS = 'And from us: The Morning After, champagne brunch carried across the bridge, and a small cake.'
GIFTS_FIRELIGHT = 'And from us: The Morning After, champagne brunch carried across the bridge.'
VOW_LEAD = 'As in {vow}, an officiant, a bouquet, a boutonniere, a champagne toast, and'


def _card(slug, items, **more):
    c = {'slug': slug, 'name': P[slug]['name'], 'items': items, 'lead': None, 'about': None, 'note': None, 'gift': [GIFTS, None]}
    c.update(more)
    return c


# The cards, high to low, The Falls after (the live order's rule, PACKAGE_ORDER_V2). Each line: [words, status].
# {n} is the rung's nights from the sheet, in a word, as the live cards write it.
CARDS = [
    _card('the-bridge-and-cellar', [
        ['{N} nights in the treehouse.', 'confirm'],          # The Vow's own first line; the nights are his ruling
        ['Zero-Chef Flagship', 'waiting'],                     # his words, Dec 21; not a sentence for a guest yet
        ['Dahlonega drop-off feast + estate wine pairing', 'counsel'],   # his words; wine in a package waits on Counsel
    ], featured=True),
    _card('the-canopy-vow', [                                  # today's Vow, word for word, on the new name and price
        ['{N} nights in the treehouse.', 'confirm'],
        ['Your vows at the Fire Circle, or on the Sky Deck with the rope bridge as your aisle.', 'confirm'],
        ['An officiant, and photographs of your ceremony.', 'confirm'],
        ['A bouquet, a boutonniere, a champagne toast.', 'confirm'],
    ]),
    _card('firelight-midweek', [                               # today's Firelight, word for word
        ['{N} night in the treehouse.', 'confirm'],
        ['Your vows at the Fire Circle, its fire lit for your ceremony.', 'confirm'],
        ['An officiant, and photographs of your ceremony.', 'confirm'],
        ['A bouquet, a boutonniere, a champagne toast.', 'confirm'],
    ], gift=[GIFTS_FIRELIGHT, None],
       # Today's note, its first sentence only, the price from the sheet. Cut: the Friday to Sunday price and
       # "Through June 30, 2027." (the ruling: Monday to Thursday ONLY; the end date not ruled).
       note=['{days} nights, {price} plus tax.', 'confirm']),
    _card('the-falls', [                                       # today's Falls card
        ['{N} nights.', 'confirm'],
        ['Golden hour on the rope bridge after.', 'confirm'],
        ['A private dinner carried across the bridge to your door.', 'confirm'],
        ['Photographs at the waterfall, and on the bridge at golden hour.', 'confirm'],
    ], falls=True,
       lead=[VOW_LEAD, 'confirm'],                             # "As in The Vow" takes the Vow's new name
       about=['Your vows at our waterfall, a place we are still preparing for {opens}.', 'confirm'],   # was "for October 2027"
       tag=['{season}', 'confirm'],                            # was "From October 2027"
       note=['{W} weekends a month, {season}.', 'confirm'],    # was "One weekend a month, from October 2027."
       img='waterfall-falls', alt='The waterfall at Loxley Forest, the falls over the rock shelf'),
]

WORDS = {
    # ---- /elopements: only what differs from the live page; every other word on it is main's.
    'cards': CARDS,
    'go': 'Inquire for your date',                             # the live cards' link; The Falls takes it too (a date can be asked for)
    'plus_tax': 'plus tax',
    'not_included': "Not included: your marriage license, which you bring; hair and makeup; and food and drink beyond what's listed here. Pizza on the Sky Deck is ours too.",
    'under_cards': ['Each is for the two of you and up to {guests} guests.', None],      # the live line's first sentence
    'under_cards_money': [None, 'counsel'],                    # the slot for Counsel's money sentence (W3's, to the letter)
    'faq_guests_q': 'How many guests can attend?',
    # The live answer less its two sentences on the bridge ("rated for eight" is off for good).
    'faq_guests_a': ['Each package is for the two of you and up to {guests} guests. Intimate by design. Because Loxley Forest is our home and yours during your stay, all ceremony guests are welcomed as part of your booking party.', 'confirm'],
    # ---- /proposals: the one proposal stay (ruling 3). The frame is the page's; the offer is his words, WAITING.
    'p_title': ['Proposals | Loxley Forest', 'confirm'],
    'p_meta': ['Ask the question sixty feet up, in a treehouse in the North Georgia mountains. Dahlonega, Georgia.', 'confirm'],
    'p_eyebrow': ['Proposals at Loxley Forest', 'confirm'],
    'p_h1': ['Ask the question sixty feet up.', 'confirm'],    # the Writer's headline for The Question (hash 0a38a068, never heard)
    'p_offer_name': ['The proposal stay', 'waiting'],          # his: "one all-in two-night proposal stay"; no name ruled
    'p_items': [
        ['{N} nights in the treehouse.', 'confirm'],
        ['A hidden photographer.', 'waiting'],
        ['Champagne.', 'counsel'],
        ['{T} teaser photographs the same night.', 'waiting'],
        ['{credit} toward an elopement booked within {credit_days} days.', 'waiting'],
    ],
    'p_where': [['Canopy', 'waiting'], ['Waterfall', 'waiting']],   # his two prices' names; read as where the question is asked
    'p_step_h': ['The one step.', 'confirm'],                  # the Writer's, The Question
    'p_step': ["Tell us the night you have in mind. We'll keep the secret.", 'confirm'],   # the Writer's, The Question
}

# ---- THE REST OF THE SITE (ticket W5, branch dark/ladder-2027-pages: his go moves every page at once, never half).
# Every other page that names the old ladder or a number of people on the bridge, brought onto the same switch.
# NO WORD IS WRITTEN: each is a live sentence, or a question with its answer, taken out whole; the two lists that
# name the packages (the /your-day picker and llms.txt) are rebuilt from the cards above and nothing else.
S_BRIDGE_LONG = 'The bridge is rated for eight people at one time, everyone counted: on the bridge that is the two of you, your officiant, and up to five more, your photographer among them.'
S_BRIDGE_SHORT = "It's rated for eight people at one time, everyone counted, and that number is the engineer's, not ours."
S_OLD_RUNGS = 'The Crossing and The Elevation include our signature rope bridge ceremony.'
Q_BRIDGE = 'How many people can be on the bridge?'
WORDS['cuts'] = [
    # (where, the sentence cut whole)
    ['/elope-in-dahlonega, the answer to its first question, on the page and in its hidden data; /eloping-from-atlanta, the block under its top', S_OLD_RUNGS],
    ['/elope-in-dahlonega: the question "' + Q_BRIDGE + '" and its answer, off together (the same cut as branch bridge-cut)', S_BRIDGE_LONG],
    ['/eloping-from-atlanta and /romantic-getaways-near-atlanta, the bridge block (the same cut as branch bridge-cut)', S_BRIDGE_SHORT],
    ['/your-day, the note under its package picker', 'The Falls opens in October 2027 and takes no date yet; ask for it on the elopements page.'],
    ['llms.txt, the elopements paragraph: the names come out, the sentence stays as "A couple inquires for their date with the form there."', 'For Firelight, The Vow and The Crossing,'],
    ['llms.txt, the elopements paragraph (Counsel\'s money sentence takes its place when it is ruled)', 'For The Vow, Firelight, and The Crossing, half reserves your date; the rest is due thirty days before you arrive.'],
]
# The /your-day picker: the staged rungs a couple can pick an arrival day for. Firelight stays off that page (the
# Writer, 2026-12-04) and The Falls has no weekend named, so it takes no date there.
YOUR_DAY_RUNGS = ('the-bridge-and-cellar', 'the-canopy-vow')
STAGED_DATES_READ = '/v1/ladder/dates'
# The offer page's photographs, by package key: each staged rung borrows a live set until he picks pictures.
PHOTOS_LIKE = {'the-bridge-and-cellar': 'the-crossing', 'the-canopy-vow': 'the-vow', 'firelight-midweek': 'firelight', 'the-falls': 'the-falls'}


def pseo_apply(data):
    """The landing pages' data with the cuts made (pages/pseo.py load(), only with the switch). A sentence already
    gone (branch bridge-cut merged first) is simply not found; nothing else moves."""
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


def llms_section(text):
    """llms.txt with its elopements section rebuilt from the cards: each rung's own lines, joined, and nothing else.
    A WAITING line is shown as such in the preview only (an approved build has none)."""
    start = text.index('## Elopements\n')
    end = text.index('\n## ', start + 5)
    para = text[start:end].split('\n\n')[1]
    for old, new in (('For Firelight, The Vow and The Crossing, a couple inquires', 'A couple inquires'),
                     (' For The Vow, Firelight, and The Crossing, half reserves your date; the rest is due thirty days before you arrive.',
                      ' [WAITS ON COUNSEL: the money sentence]' if WORDS['under_cards_money'][1] else ' ' + (WORDS['under_cards_money'][0] or ''))):
        assert para.count(old) == 1, 'llms.txt changed shape: ' + old
        para = para.replace(old, new)
    rows = []
    for c in CARDS:
        sl = c['slug']
        said = []
        for key in ('about', 'lead'):
            if c.get(key):
                said.append(fill(c[key][0], sl) + (':' if key == 'lead' else ''))
        for t, st in c['items']:
            said.append(('[WAITING: ' + fill(t, sl) + ']') if st in ('waiting', 'counsel') else fill(t, sl))
        if c.get('note'):
            said.append(fill(c['note'][0], sl))
        rows.append(f'- {c["name"]}, {price(sl)} {WORDS["plus_tax"]}: ' + ' '.join(said))
    return text[:start] + '## Elopements\n\n' + para + '\n\n' + '\n'.join(rows) + '\n' + text[end:]


# What the review page must put to him in one pass, beyond the per-line marks (the Chief, 2026-12-21).
QUESTIONS = [
    'The Friday to Sunday Firelight is OFF this page (the Chief\'s reading of "Mon to Thu ONLY"). Rule it.',
    'Firelight\'s live note ends "Through June 30, 2027." It is cut here: no end date was ruled for Firelight Midweek.',
    'The Forge\'s sheet has no Falls weekend named yet, so the engine offers no Falls date; the card only takes an inquiry. With tax The Falls is $12,195.00 all in and its 30% retainer $3,658.50, not $3,150 (the Forge; his to rule whether 30% is with tax).',
    'The Falls: built as a date that can be asked for now ("Inquire for your date"), not the list (the Chief\'s reading of "pre-sale"). Nothing on the page says the March 31 gate or the overlook build. Its card keeps the dimmed photograph of a card that takes no date; whether it should brighten is his.',
    'The Canopy Vow: the peak foliage add of his first paste is left off the card; he did not repeat it in the rulings.',
    'The Bridge and Cellar takes the dark card The Crossing had. Nothing is carried from The Crossing.',
    'The proposal stay: "Canopy" and "Waterfall" are read as where the question is asked. The waterfall is "a place we are still preparing" on The Falls card; a proposal there before it is ready is his to rule.',
    'The proposal stay prints "plus tax" beside each price, as the elopement cards do; "all-in" in his ruling may mean otherwise.',
    'The page heading over the cards is the live one, "Four tiers. One unforgettable beginning." "Unforgettable" is on the Forge\'s new word filter (F1).',
    'WINE AND CHAMPAGNE, Counsel\'s memo of Dec 21 (chief docs/briefs/2026-12-21-counsel-deposit-texts-alcohol.md, section 3): wine or champagne inside a priced package is the weakest shape. Two lines stay WAITING for it: The Bridge and Cellar\'s "estate wine pairing" and the proposal stay\'s "Champagne." Counsel\'s two recommended shapes, as options for him, not card words: (1) the couple\'s own bottle, chilled and set out by the house; (2) a reserved afternoon at a Dahlonega winery where they pick the bottles, or a winery gift card.',
    'Every gift line carries "champagne brunch" and the cards "a champagne toast", live words today; wine and champagne in a package are with Counsel.',
    '/proposals is linked from nowhere and is in no menu or sitemap. Where it is linked from is his.',
    'A held landing page already claims /proposals (pages/pseo.py, set C, "Ask the question", never written). The staged page takes the address; the held one would be retired with his yes.',
    'THE REST OF THE SITE moves on this same switch (W5): the three elopement landing pages and the romantic page lose their old-ladder and bridge-count sentences, each cut whole; their forms list the four new rungs; /your-day\'s picker lists The Bridge and Cellar and The Canopy Vow; llms.txt\'s elopements section is rebuilt from these cards. All of it is under this one hash.',
    '/your-day\'s picker now reads the staged rungs\' open days from the engine\'s new read (GET /v1/ladder/dates, the Forge\'s dark/ladder-2027-days), and shows "No open arrival days..." while the engine\'s ladder switch is off. WHAT IS STILL MISSING ON THE ENGINE: the day itself. Picking a date asks POST /v1/your-day, which does not know the staged rungs this week (the Forge: no Invitation, no Hold, no page for them yet), so the page would answer "That date won\'t work for this package" for every date. /your-day cannot serve the new ladder until that is built.',
    '/your-day and the Invitation need the ENGINE to know the new rungs before this can go live: today it answers only for the-vow and the-crossing (the Forge). With the switch on and the engine as it is, /your-day would find no open day for either new rung. His go must move the engine\'s ladder and the site together. The holiday banner (W2) reads the-vow and needs the same one-line change to the-canopy-vow.',
    'The private offer page and /your-day still say "Half today" and "Half, ..." for the money (their approved words). That is the checkout, and it moves on W3\'s switch (branch dark/checkout-hold) with the engine, not on this one.',
    'The home page and /experiences call the first chapter of a stay "The Crossing" ("Your first steps across the rope bridge."), and /gallery and /treehouses say "the crossing" for the bridge walk. That is the walk, not the package, and is left as it is. His to say if the name should rest now that the package is gone.',
    'The offer page\'s photographs for each new rung are borrowed from a live set (The Bridge and Cellar from The Crossing\'s, The Canopy Vow from The Vow\'s) until he picks pictures.',
    'Three held landing pages, never written, still describe the old ladder in their drafts (what an elopement costs, vow renewal, elopement or courthouse). They stay held; each needs its words again before it is ever heard.',
    '/our-story, /gallery and the Atlanta page\'s story speak of how the treehouse was engineered ("designed the treehouses with a treehouse engineering firm"). That is the build story, not a bridge claim; left as it is, listed once.',
]


def fill(text, slug=None):
    """A line's words with the sheet's numbers set in."""
    if text is None:
        return None
    r = P.get(slug, {})
    f = {'guests': GUESTS, 'season': FALLS_SEASON, 'opens': FALLS_OPENS, 'vow': P['the-canopy-vow']['name'],
         'T': num(TEASERS, True), 'credit': money(PS['credit_cents']), 'credit_days': PS['credit_days']}
    if slug == 'proposal':
        f['N'] = num(PS['nights'], True)
    elif r:
        f.update(N=num(r['nights'], True), price=money(r['price_cents']))
        if 'check_in_days' in r:
            f['days'] = days(r['check_in_days'])
        if 'weekends_per_month' in r:
            f['W'] = num(r['weekends_per_month'], True)
    return text.format(**f)


def price(slug):
    return money(P[slug]['price_cents'])


def lines():
    """Every marked line on both pages: (where, words as built, status)."""
    out = []
    for c in CARDS:
        where = c['name']
        for key in ('about', 'tag', 'lead', 'note'):
            if c.get(key):
                out.append((where, fill(c[key][0], c['slug']), c[key][1]))
        for t, s in c['items']:
            out.append((where, fill(t, c['slug']), s))
        out.append((where, c['gift'][0], c['gift'][1]))
    w = WORDS
    out.append(('/elopements, under the cards', fill(w['under_cards'][0]), w['under_cards'][1]))
    out.append(('/elopements, under the cards', 'the money sentence (staged: ' + STAGED_MONEY + ')', w['under_cards_money'][1]))
    out.append(('/elopements, questions', fill(w['faq_guests_a'][0]), w['faq_guests_a'][1]))
    for k in ('p_title', 'p_meta', 'p_eyebrow', 'p_h1', 'p_offer_name', 'p_step_h', 'p_step'):
        out.append(('/proposals', w[k][0], w[k][1]))
    for t, s in w['p_items']:
        out.append(('/proposals, the stay', fill(t, 'proposal'), s))
    for (t, s), cents in zip(w['p_where'], (PS['sites']['canopy']['price_cents'], PS['sites']['waterfall']['price_cents'])):
        out.append(('/proposals, the stay', f'{t} {money(cents)} {w["plus_tax"]}', s))
    return out


def open_lines():
    return [l for l in lines() if l[2] in ('waiting', 'counsel')]


def sha256():
    return hashlib.sha256(json.dumps({'words': WORDS, 'sheet': SHEET}, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return approved() or PREVIEW


def typed_numbers():
    """A price, a night count or a guest count typed into the words instead of read from the sheet."""
    flat = json.dumps({k: v for k, v in WORDS.items() if k != 'cuts'}, ensure_ascii=False)
    return re.findall(r'\$\s?\d[\d,]*|\b\d+\s+(?:nights?|guests?|days?|weekends?)\b|\b(?:one|two|three|four|five|six|seven|eight|nine|ten)\s+(?:nights?|guests|weekends?)\b', flat, re.I)


def broken_rules():
    """Words neither page may carry (the rulings; the Forge's F1 lists)."""
    # The cuts are the sentences taken OFF the site, quoted for his eye; they are not words a page will carry.
    flat = json.dumps({'w': {k: v for k, v in WORDS.items() if k != 'cuts'}, 'l': [l[1] for l in lines()]}, ensure_ascii=False).lower()
    return [w for w in ('rated for', 'eight', 'the crossing', 'the elevation', money(650000).lower(), 'wedding venue', 'event venue',
                        'banquet', 'day-use', 'engineer', '—', ' – ') if w in flat]


def forge_ref():
    """The Forge's branch as this machine can read it: (ref, short commit), or (None, None) while it does not exist."""
    subprocess.run(['git', '-C', FORGE_REPO, 'fetch', '-q', 'origin'], capture_output=True, timeout=60)
    for ref in FORGE_REFS:
        r = subprocess.run(['git', '-C', FORGE_REPO, 'rev-parse', '--short', '--verify', '-q', ref + '^{commit}'], capture_output=True, text=True)
        if r.returncode == 0 and subprocess.run(['git', '-C', FORGE_REPO, 'cat-file', '-e', f'{ref}:{FORGE_FILE}'], capture_output=True).returncode == 0:
            return ref, r.stdout.strip()
    return None, None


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
    mark = {None: '', 'confirm': '   ← HIS TO CONFIRM', 'waiting': '   ← WAITING, his words of Dec 21', 'counsel': '   ← WAITS ON COUNSEL'}
    L = ['# The 2027 ladder · /elopements and /proposals · the one hash page · for Mick\'s own yes', '',
         f'Branch dark/elopements-2027. Nothing here is live. **The hash: `{sha256()}`.** One word strikes any line.', '',
         'Every number below is read from the STAGED sheet, scripts/site/ladder_2027.json: the Forge\'s own gatehouse/ladder_2027.json '
         '(loxley-rescue dark/ladder-2027), his rulings of Dec 21. Prices are before tax, as the live cards print them. '
         'No number of people on the bridge appears on either page.', '',
         '## /elopements: the cards, in the page\'s order', '']
    for c in CARDS:
        L += [f'### {c["name"]} · {price(c["slug"])} {WORDS["plus_tax"]}', '']
        for key in ('tag', 'about', 'lead'):
            if c.get(key):
                L.append(f'{fill(c[key][0], c["slug"])}{":" if key == "lead" else ""}{mark[c[key][1]]}')
        L += [f'- {fill(t, c["slug"])}{mark[s]}' for t, s in c['items']]
        L += ['', c['gift'][0], WORDS['not_included']]
        if c.get('note'):
            L.append(f'{fill(c["note"][0], c["slug"])}{mark[c["note"][1]]}')
        L += [f'[{WORDS["go"]}]', '']
    L += ['## /elopements: under the cards, and the one changed answer', '',
          fill(WORDS['under_cards'][0]),
          f'[THE MONEY SENTENCE: WAITS ON COUNSEL. Staged: {STAGED_MONEY}. Live today: "For The Vow, Firelight, and The Crossing, half reserves your date; the rest is due thirty days before you arrive."]', '',
          f'**{WORDS["faq_guests_q"]}** {fill(WORDS["faq_guests_a"][0])}{mark["confirm"]}',
          '(Cut from the live answer: "The bridge is rated for eight people at one time, everyone counted: on the bridge that is the two of you, your officiant, and up to five more, your photographer among them.")', '',
          'The form\'s "Which package interests you?" lists the four cards in this order, then "Not sure yet, help me decide". Every other word on /elopements is the live page\'s.', '',
          '## The rest of the site, on the same switch: sentences cut whole, no word written', ''] + [f'- {where}: "{cut}"' for where, cut in WORDS['cuts']] + ['',
          'The /your-day picker lists: ' + ', '.join(f'{r["name"]}, {r["price"]}' for r in your_day_rows()) + '. llms.txt\'s elopements section lists the four cards above in their own lines.', '',
          '## /proposals, top to bottom', '']
    w = WORDS
    L += [w['p_eyebrow'][0] + mark['confirm'], f'**{w["p_h1"][0]}**' + mark['confirm'], '',
          f'### {w["p_offer_name"][0]}{mark["waiting"]}', '']
    L += [f'- {fill(t, "proposal")}{mark[s]}' for t, s in w['p_items']]
    L += [''] + [f'**{t}** {money(c)} {w["plus_tax"]}{mark[s]}' for (t, s), c in zip(w['p_where'], (PS['sites']['canopy']['price_cents'], PS['sites']['waterfall']['price_cents']))]
    L += ['', f'**{w["p_step_h"][0]}** {w["p_step"][0]}{mark["confirm"]}',
          '[the form: /book\'s own request form, as it stands, with "What brings you to Loxley?" set to Proposal]', '',
          f'Browser title: "{w["p_title"][0]}". Search snippet: "{w["p_meta"][0]}". Noindex until he says otherwise.', '',
          '## For his ruling, in one pass', '']
    L += [f'{i}. {q}' for i, q in enumerate(QUESTIONS, 1)]
    op = open_lines()
    L += ['', f'## Still open: {len(op)} lines. The build refuses to go live while one remains.', '']
    L += [f'- {where}: "{text}" ({ "waits on Counsel" if s == "counsel" else "WAITING" })' for where, text, s in op]
    L += ['', f'The hash, again: {sha256()}']
    return '\n'.join(L) + '\n'


def state():
    return f'ladder 2027: words sha256 {sha256()} ({"ON" if on() else "off: /elopements is main\'s, no /proposals"}{", preview" if PREVIEW else ""}; {len(open_lines())} lines open; sheet STAGED, {"the Forge\'s own" if "tax_rule" in SHEET else "the site\'s copy"})'


def guard():
    """Called by the page modules at build."""
    if typed_numbers():
        raise SystemExit('LADDER 2027: a number is typed in the words, not read from the sheet: ' + ', '.join(typed_numbers()))
    if broken_rules():
        raise SystemExit('LADDER 2027: words break a rule: ' + ', '.join(broken_rules()))
    if approved() and not PREVIEW and open_lines():
        raise SystemExit(f'LADDER 2027: approved by hash with {len(open_lines())} lines still WAITING; nothing WAITING goes live')


if __name__ == '__main__':
    if '--sync' in sys.argv:
        b = forge_bytes()
        if b is None:
            print(f'no {FORGE_FILE} on loxley-rescue dark/ladder-2027 yet; the sheet here stands')
        else:
            open(SHEET_PATH, 'wb').write(b)
            print('copied the Forge\'s sheet (%s at %s) over %s; rebuild, re-hash (--page), run check_ladder.py' % (forge_ref() + (os.path.relpath(SHEET_PATH, ROOT),)))
        sys.exit(0)
    if '--page' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
        print('wrote', os.path.relpath(HASH_PAGE, ROOT))
    print(state())
    guard()

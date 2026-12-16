"""W1, the open door on the site: every public word it changes or adds, under ONE hash.

The Chief's overnight route of 2026-12-10 (chief docs/builds/2026-12-10-overnight: the-plan.md row W1 and
rulings 2 and 3; open-door.md Part 1, the spec for both seats; claims-ledger.md, S2, and its one combined
/elopements hash page; four-offers-sheet.md, the nights labels and sheet ruling 5; and the front-door route,
chief docs/routes/loxleyforest/2026-12-10-the-front-door-says-it.md). Built dark on branch w1-open-door.

THE ONE HASH. sha256() is the hash Mick says yes to on the Thu Dec 17 evening page: WORDS below as canonical
JSON, every changed public line on /elopements, /success-elopement, /your-day and llms.txt, the nights labels,
the shared line, the door, the front-door block, in one number. Nothing here shows until APPROVED_SHA256 names
it, or LF_PREVIEW_W1=1 is set at build time for the preview link; every committed build has the preview off, so
the built pages are byte-identical to main's and the old rules hold (no page links /your-day, Firelight off
the picker). The Invitation's own hash in pages/offer.py (731cdb6e...) never moves: offer.py WORDS is not
touched, and the /your-day lines W1 adds ride in a second block, lf-w1-words, read only in public mode.

THE S2 BLOCK is carried unchanged: docs/briefs/2026-12-10-s2-hash-block.txt is the fenced block of
claims-ledger.md, sha256 663595c03e67ce88e460a4903beb468bacdbdffa87edbed835fd618558c0f849, and
check_w1.py proves it. The combined hash page is that block plus W1's appendix (hash_page()), written to
docs/briefs/2026-12-10-w1-hash-page.md by `python3 scripts/site/w1.py --page`. One page, never two.

WHAT WAITS ON WORDS THE WRITER HAS NOT WRITTEN. The front-door route names six slots whose words were to come
from the Writer's file (words-for-the-gaps.md); that file carries none of them. FRONT_DOOR holds the door's
label, which the plan, the spec and the route all write as "See your day", and empty strings for the strip's
four items, yd_how and yd_back. With any slot empty the strip and the cold-arrival lines stay off even in the
preview, and the build prints which are missing. The seat writes no words of its own. Likewise ruling 3 option A
(The Crossing off the picker) needs CROSSING_NOTE from the Writer; the build refuses A without it.

NOT HERE, by the plan's "Not doing": any "inside the hour" line on /elopements. The Writer's Version A of it is
kept in ALTERNATES for Mick's choice on the hash page and is never rendered. The by-hand line's canon-law-5 form
is there too (the ledger's "If you answer otherwise").
"""
import hashlib
import json
import os
import sys

PREVIEW = os.environ.get('LF_PREVIEW_W1') == '1'
APPROVED_SHA256 = None   # Mick's yes names the hash the build prints

# Ruling 3 (the-plan.md:107). True: The Crossing stays on the /your-day picker, as today. False: option A, off the
# picker until a permitted caterer is under contract; then CROSSING_NOTE must carry the Writer's note (as
# yd_falls_note does for The Falls), or the build refuses. Not a word: Mick's ruling, set here when he gives it.
CROSSING_ON_PICKER = True
# The Writer's note for option A (front-door-slots.md, 2026-12-10, the chosen line): "elopements page" is a link to
# /elopements#packages (js/offer.js wraps that phrase).
CROSSING_NOTE = 'To ask for The Crossing on your date, use its card on the elopements page.'

# The three landing pages that get the plan's "See your day" door (open-door.md 1.5), each to The Vow.
DOOR_PAGES = ('elope-in-dahlonega', 'eloping-from-atlanta', 'christmas-new-years-elopement')

WORDS = {
    # /elopements (pages/elopements.py). The item numbers are the ledger's hash page (claims-ledger.md).
    'elopements': {
        'statement': 'Not a pretty backdrop. A transformation.',                                       # item 1 [L]
        'bridge_words': ('One hundred feet of suspended pathway between two ancient white oaks. The bridge becomes '
                         'the aisle. The canopy becomes the cathedral.'),                                # item 2 [R3]
        'fire_note': 'With The Vow and Firelight.',                                                     # item 3 [L]
        'deck_note': 'With The Vow.',                                                                   # item 4 [L]
        # item 5 [T]: a small line under each card's name. The Crossing reads "Two nights" until tiers ruling 1.
        'nights': {'The Crossing': 'Two nights', 'The Vow': 'Two nights', 'Firelight': 'One night', 'The Falls': 'Three nights'},
        'vow_bridge_line': 'Meet in the middle of the bridge, or join it at the end.',                  # item 6 [T2]
        'faq_weather': ('Rain in the mountains is its own kind of magic, and your photographer will love it. If weather '
                        'turns, your vows move to another spot, hour or day of your stay. It never changes what you paid. '
                        'If it stops your stay, we find you a new date within twelve months.'),         # item 7 [R3]
        'faq_weekday': ("Absolutely, and we'll love you for it. The Vow is the same price any night of the week. Firelight "
                        'is $2,500 plus tax Monday to Thursday, through June 30, 2027.'),                # item 8 [L]
        'after_send': "The forest knows you're coming. Watch your inbox for our answer.",               # item 9 [L]
        'legal_footer_down': True,                                                                     # item 10 [R3]: taken down
        # item 12 [L]: quotes 1, 3 and 7 of the carousel swapped for three guests' words that name no food made by the
        # house and no add-ons; each (review id, the quote verbatim, the credit as the carousel credits). check_reviews.py
        # proves them against loxley-rescue docs/reviews/all.md.
        'quotes': [
            ('A33', 'The treehouse was so peaceful. The only sounds you hear are the birds chirping and the gentle rushing of water below. It feels very private and secluded. ... The hosts are super kind and add little touches that make the stay feel magical.',
             'Kellie · Marietta, GA'),
            ('A94', "Mike and Livy's treehouse is a remarkable engineering space. The N. Georgia mountains provide the beauty, but they have made it even more special with their vision of how to experience it. ... This vacation felt like a fantasy the entire stay and leaving was hard.",
             'Benjamin'),
            ('A28', 'The location itself is spectacular, with paths winding through the forest, birdsong in the mornings and the sound of the water below is so relaxing! ... They truly go above and beyond to make you feel welcome and comfortable',
             'Megan · Mobile, AL'),
        ],
        # Sheet ruling 5 (four-offers-sheet.md): one shared line above the cards, in the call's own words.
        'shared_line': 'Included with every stay: a call with Mick to walk through your day, start to finish.',
        # The door's label, as the plan (the-plan.md:91), the spec (open-door.md 1.5) and the route write it. On the cards
        # of the packages the picker carries, each to its own package; on the landing pages, to The Vow.
        'door': 'See your day',
    },
    # /success-elopement (pages/confirmations.py), items 13 and 14. The page and letter lines are ruling 2's words in a
    # second place; they show only when the ask came from /your-day with the door's own read (sessionStorage yd_next).
    'success': {
        'meta': 'Your message has reached us.',
        'default': 'Watch your inbox for our answer.',
        'page': 'Your page, with your day, your price and a Hold, reaches your inbox inside the hour.',
        'letter': 'Your letter, with your day and your price, reaches your inbox inside the hour.',
        'by_hand': "We'll write back with where your date stands.",
    },
    # llms.txt, hand-authored, items 15 to 18 (the branch is their gate; check_w1.py holds the file to these lines).
    'llms': {
        'line9': 'One treehouse, with a canvas peak, sixty feet up in living oaks.',
        # Item 29 (the Chief, 2026-12-10, the pastries seam): TreeMail has been a surprise since Dec 3, in the FAQ's approved
        # words (pages/faq.py); the Dawn Table clause goes with the promise it qualified.
        'line24': ("TreeMail: there's a mailbox where you step onto the bridges. Peek inside between 8:30 and 9:00 in the morning. "
                   'You may just find a little surprise from us.'),
        'line33': ('The Vow, $4,500 plus tax: two nights; vows at the Fire Circle, or on the Sky Deck with the rope bridge as the '
                   'aisle; meet in the middle of the bridge, or join it at the end.'),
        'line34': ('The Crossing, $6,500 plus tax: two nights; vows out on the rope bridge at golden hour; a private dinner carried '
                   "across the bridge; two hours of photographs; the day planned with Mick, hour by hour; the Builder's Tour."),
    },
    # /your-day (pages/offer.py, js/offer.js in public mode), open-door.md 1.1 and 1.5. offer.py WORDS is not touched.
    'your_day': {
        'yd_package_h': 'See your day and your price',                                                 # MICK, ruling 2: the ad's Headline 1
        'yd_description': ('Pick a package and an arrival day, and see your elopement day hour by hour: what is provided, '
                           'the price to the dollar, and the open days near it.'),                      # drops "the sunset, "
        # Firelight's own lead, the approved letter's words (first_reply_firelight.md:12, hash 556a101e in approved.json).
        'yd_lead_firelight': ("Firelight is built around one fire. You say your vows at the Fire Circle, a ring of boulders out in "
                              "the forest, with its fire lit for your ceremony. Then it's back across the bridge, a hundred feet "
                              'strung with small warm lights, to the treehouse door.'),
        # F1's three states, ruling 2's lines word for word (the-plan.md:106). A missing `next` shows no line, never a fallback.
        'next': {
            'page': 'Your page, with your day, your price and a Hold, reaches your inbox inside the hour.',
            'letter': 'Your letter, with your day and your price, reaches your inbox inside the hour.',
            'by_hand': 'Ask for this date. Mick answers this one himself.',
        },
        'crossing_note': CROSSING_NOTE,
    },
    # The front door (the route): the door label (the plan's words) and the six slots, the Writer's chosen lines of
    # 2026-12-10 (chief docs/builds/2026-12-10-overnight/front-door-slots.md, two reads, every line run through
    # check_words below with 0 hits). Their alternates are on the hash page.
    'front_door': {'door': 'See your day',
                   'answer': 'See your day and your price before you write to us.',
                   'price': 'Your price to the dollar, taxes and fees counted in.',
                   'hold': 'If we send your page, it can hold your date 48 hours, nothing charged.',
                   'yours': 'The treehouse is yours alone.',
                   'yd_how': 'Pick a package and a date. The day comes up as it runs, with its price. Looking holds nothing and charges nothing.',
                   'yd_back': 'What each package includes'},
}

# Held for Mick's choice on the hash page, never rendered.
# THE LIGHTER W1 (the Chief, 2026-12-16, on the Forge's read that day): the live engine returns neither `next` nor
# Firelight's dates on /your-day, on main or any branch; the engine half (F1, the routing read; F2, Firelight on the
# page) was never built. So the two things that need it are switched off, and their words are taken out of WORDS, so
# the one hash covers nothing that cannot show: Firelight on the picker with its lead, and the three next lines on
# /your-day with their copies on /success-elopement. A day inside two weeks keeps today's line. The door from
# /elopements to /your-day, the picker's heading, the front door and every /elopements and llms.txt line stay.
# When the engine half exists: put the words back (git history, 76f0844), flip the switch, re-hash, a new page.
FIRELIGHT_ON_PICKER = False
NEXT_LINES = False
if not FIRELIGHT_ON_PICKER:
    WORDS['your_day'].pop('yd_lead_firelight')
if not NEXT_LINES:
    WORDS['your_day'].pop('next')
    for _k in ('page', 'letter', 'by_hand'):
        WORDS['success'].pop(_k)

ALTERNATES = {
    # The ledger's law-5 form of ruling 2's by-hand line (claims-ledger.md, "If you answer otherwise"; voice.md:36-38).
    'by_hand_law5': "Ask for this date. We'll write back with where it stands.",
    # The Writer's Version A of an hour line for /elopements (words-for-the-gaps.md section 1). The plan's "Not doing"
    # (the-plan.md:123) refuses any such line on /elopements; the routed line under the price on /your-day is the default.
    'hour_line_elopements': 'For a date more than a month out, we usually answer inside the hour, with your day and your price.',
}

# The lighter block (the Chief's re-cut of 2026-12-16: item 14's three states and the by-hand bullet removed, no other
# byte changed; the block as it was is docs/briefs/2026-12-10-s2-hash-block.txt, 663595c0...).
S2_BLOCK_SHA256 = '00b7d710986375f9073de4e3e586c3232696ef2943c2bd033616b1697c539d8f'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
S2_BLOCK = os.path.join(ROOT, 'docs', 'briefs', '2026-12-16-s2-hash-block-lighter.txt')
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-16-w1-lighter-hash-page.md')


def sha256():
    return hashlib.sha256(json.dumps(WORDS, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def on():
    """W1 shows: Mick's yes by hash, or the preview build."""
    return (APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()) or PREVIEW


def missing_door_words():
    return [k for k, v in WORDS['front_door'].items() if not v]


def front_door_on():
    """The hero door, the strip and /your-day's cold-arrival lines: on only with every slot worded."""
    return on() and not missing_door_words()


def picker_keys(el):
    """The packages the /your-day picker carries, in the cards' order: with W1 on, Firelight joins; under ruling 3A The
    Crossing leaves (and its note must exist)."""
    keys = [el.slug(p[0]) for p in el.ordered_packages()]
    if not on() or not FIRELIGHT_ON_PICKER:
        keys = [k for k in keys if k != el.slug(el.FIRELIGHT_NAME)]
    if not on():
        return keys
    if not CROSSING_ON_PICKER:
        if not CROSSING_NOTE:
            raise SystemExit("W1: ruling 3 option A takes The Crossing off the picker, but CROSSING_NOTE has no words; the Writer's line first")
        keys = [k for k in keys if k != 'the-crossing']
    return keys


def block_data(force_on=False):
    """The lf-w1-words block js/offer.js reads on /your-day (pages/offer.py writes it only when W1 is on); force_on is for
    the checks, which inject it into a build that has W1 off."""
    yd = WORDS['your_day']
    return {'ready': on() or force_on, 'door_ready': front_door_on() or (force_on and not missing_door_words()),
            'crossing_on_picker': CROSSING_ON_PICKER, 'yd_package_h': yd['yd_package_h'], 'yd_lead_firelight': yd.get('yd_lead_firelight', ''),
            'next': yd.get('next'), 'crossing_note': yd['crossing_note'], 'door': WORDS['front_door'], 'success': WORDS['success']}


def check_words():
    """Rules the words must keep, at build (the route's tests 4 to 9, where they bind words that exist)."""
    fd = WORDS['front_door']
    bad = []
    flat = json.dumps(WORDS, ensure_ascii=False)
    if '—' in flat or ' – ' in flat:
        bad.append('an em dash or a dash-like en dash in WORDS')
    if 'venue' in flat.lower():
        bad.append('"venue" in WORDS')
    label = fd['door'].split()
    if not 2 <= len(label) <= 4:
        bad.append('the door label is not two to four words')
    banned = ['venue', 'only', 'no other', 'unlike', 'best', 'world', 'first', 'finest', 'southeast', 'fast', 'quick', 'instant',
              'within', 'same day', 'minutes', 'property', 'grounds', 'acres', 'estate', 'aman', 'amangiri', 'post ranch',
              'wickaninnish', 'blackberry', 'twin farms', 'fogo', 'singita', 'treehotel', 'hoshinoya', 'ritz']
    for k, v in fd.items():
        if not v:
            continue
        low = v.lower().replace('48 hours', '') if k == 'hold' else v.lower()
        for b in banned + ['hour']:
            if b in low:
                bad.append(f'front_door.{k} carries the banned word "{b}"')
        if k in ('answer', 'price', 'hold', 'yours') and len(v.split()) > 14:
            bad.append(f'front_door.{k} runs past 14 words')
    if fd['yd_how'] and len(fd['yd_how'].split()) > 25:
        bad.append('front_door.yd_how runs past 25 words')
    if fd['hold'] and ('your page' not in fd['hold'] or '48' not in fd['hold']):
        bad.append('front_door.hold must say "your page" and 48')
    for pkg in ('The Vow', 'The Crossing', 'Firelight', 'The Falls', 'The Elevation'):
        if fd['hold'] and pkg in fd['hold']:
            bad.append(f'front_door.hold names {pkg}')
    if fd['yours'] and ('treehouse' not in fd['yours'] or any(x in fd['yours'].lower() for x in ('whole', 'forest', 'property'))):
        bad.append('front_door.yours must say "treehouse" and never whole, forest or property')
    return bad


def _engine_items(yd):
    """Items 23 to 25 of the appendix, as they read with the engine half (kept for the day it exists)."""
    return [
        '23. [ruling 2] Firelight joins the picker, at its published price only (the card\'s own sentence beside its name:',
        '"Monday to Thursday nights, $2,500 plus tax. A Friday, Saturday or Sunday, $3,750 plus tax."), never the drop.',
        'When Firelight is picked the line over the photograph reads, in place of the bridge lead:',
        f'"{yd["yd_lead_firelight"]}" (the approved Firelight letter\'s words, hash 556a101e).',
        '',
        '24. [ruling 2] Under the price, one line from the engine\'s own routing read, in three states; no line when the engine sends none:',
        f'  a page: "{yd["next"]["page"]}"',
        f'  a letter: "{yd["next"]["letter"]}"',
        f'  by hand: "{yd["next"]["by_hand"]}"',
        f'  If you answer otherwise (canon law 5): the by-hand line reads "{ALTERNATES["by_hand_law5"]}"',
        '',
        '25. [ruling 2] A day inside two weeks. Was: "That day is inside two weeks. Call or text Mick for it: 706-502-4823."',
        'Now: the by-hand line above, and the Ask button, which asks for that very date. No phone number pushed.',
        '',
    ]


def hash_page():
    """The one combined /elopements hash page: the S2 block, carried unchanged, and W1's appendix."""
    s2 = open(S2_BLOCK, encoding='utf-8').read()
    got = hashlib.sha256(s2.encode('utf-8')).hexdigest()
    assert got == S2_BLOCK_SHA256, f'the S2 block has moved: {got}'
    w = WORDS
    yd, fd, su = w['your_day'], w['front_door'], w['success']
    missing = missing_door_words()
    lines = [
        '# The one combined /elopements hash page · W1, the open door, the lighter cut of Dec 16 · for Mick on the Thu Dec 17 evening page',
        '',
        f'Branch w1-open-door. Nothing here is live. **The one hash for your yes: `{sha256()}`.** A yes to this page approves',
        'every line below as one; one word strikes any item and the old line stays. Items 1 to 18 are the claims ledger\'s block,',
        f'carried character for character (its own checksum {S2_BLOCK_SHA256[:8]}...). Items 19 on are W1\'s additions, the open door.',
        '',
        '```',
        s2.rstrip('\n'),
        '```',
        '',
        '## W1\'s additions, on the same read',
        '',
        '/elopements',
        '',
        '19. [sheet ruling 5] Above the four cards, under "Every Loxley elopement is personally coordinated...", one new line:',
        f'"{w["elopements"]["shared_line"]}"',
        '(The Crossing keeps "Your day planned with Mick, hour by hour." on its card.)',
        '',
        *(['20. [ruling 2] On The Vow\'s card and on Firelight\'s card, one small link under "Inquire for your date":',
           f'"{w["elopements"]["door"]}" · each to /your-day set to its own package. The Crossing and The Falls carry none (The Falls takes',
           'no date; The Crossing follows ruling 3).'] if FIRELIGHT_ON_PICKER else
          ['20. [ruling 2] On The Vow\'s card, one small link under "Inquire for your date":',
           f'"{w["elopements"]["door"]}" · to /your-day set to The Vow. Firelight, The Crossing and The Falls carry none (the engine does not',
           'yet show Firelight on /your-day; The Falls takes no date; The Crossing follows ruling 3).']),
        '',
        '21. [ruling 2] On /elope-in-dahlonega, /eloping-from-atlanta and the Christmas page, one button before the form:',
        f'"{w["elopements"]["door"]}" · to /your-day set to The Vow.',
        '',
        '/your-day',
        '',
        f'22. [ruling 2] The picker\'s heading. Was: "Pick a package and a date". Now: "{yd["yd_package_h"]}"',
        '',
        *(_engine_items(yd) if FIRELIGHT_ON_PICKER and NEXT_LINES else
          ['23 to 25. NOT IN THIS BUILD (the Chief, Dec 16): Firelight on the picker, and the line under the price that says a page or a',
           'letter is coming inside the hour, wait for the engine to carry them. The picker stays The Vow and The Crossing; a day inside',
           'two weeks keeps the line it has today. Their words are not in this hash.', '']),
        f'26. [ruling 2] The page\'s hidden search snippet. Was: "{"Pick a package and an arrival day, and see your elopement day hour by hour: the sunset, what is provided, the price to the dollar, and the open days near it."}"',
        f'Now: "{yd["yd_description"]}"',
        '',
        f'27. [ruling 2] A link to /your-day may carry ?package= ({"the-vow or firelight" if FIRELIGHT_ON_PICKER else "the-vow"}) and ?date= (a day), so the ad lands set to a',
        'package and a day. Nothing else rides the address; our own links carry no src and no utm.',
        '',
        *(['/success-elopement, item 14 above: the state line comes from the door\'s read kept at the Ask; otherwise',
           f'"{su["default"]}". The by-hand state reads "{su["by_hand"]}".'] if NEXT_LINES else
          [f'/success-elopement, item 14 above: one line for every ask, "{su["default"]}"']),
        '',
        'The front door (the route of Dec 10):',
        '',
        f'28. The hero gains a third link, "{fd["door"]}", to /your-day bare; under the cards, a strip of four true things and the same',
        'button; on /your-day, one line under the lead saying what the page does, a small link back to the packages, and the same strip.',
    ]
    if missing:
        lines += [f'NOT BUILT: the Writer\'s file carries no words for {", ".join(missing)}. The hero link, the strip and the two',
                  '/your-day lines stay off, even in the preview, until the Writer\'s words land and this page is re-hashed. The per-card',
                  'and landing-page doors (items 20 and 21) stand on their own.']
    else:
        lines += [
            'The strip, four items in this order (the Writer\'s chosen lines; each alternate in brackets):',
            f'  answer: "{fd["answer"]}"  [Your day and your price, before you write to us.]',
            f'  price: "{fd["price"]}"  [The price to the dollar, taxes and fees counted in.]',
            f'  hold: "{fd["hold"]}"  [A date can be held 48 hours on your page from us, nothing charged.]',
            f'  yours: "{fd["yours"]}"  [One celebration at a time. The treehouse is yours alone.]',
            'On /your-day, under the lead, what the page does:',
            f'  "{fd["yd_how"]}"  [Pick a package and a date to see the day as it runs, with its price. Looking holds nothing and charges nothing.]',
            f'The small link beside the picker, to the packages: "{fd["yd_back"]}"  [See the packages]',
            'Two notes from the Writer, yours to accept or strike: the answer line is not true for The Falls, which takes no date until',
            'October 2027 and is never on the picker (its own card says "From October 2027", and /your-day\'s Falls note catches a tap through);',
            'the price line rests on the tax rule the accountant has not yet confirmed (pricing.md:106-107), as the live /your-day\'s',
            '"All in" line already does.',
        ]
    if CROSSING_NOTE:
        lines += ['', f'Ruling 3 option A\'s note on /your-day, while The Crossing is off the picker: "{CROSSING_NOTE}"',
                  '("elopements page" is a link to the cards.)  [For The Crossing, ask for your date with its card on the elopements page.]']
    lines += [
        '',
        '/llms.txt, one more ledger correction (the Chief, Dec 10)',
        '',
        '29. [L] Line 24. TreeMail has been a surprise since Dec 3, in the words you approved for the FAQ; "every morning" and the pastries are no longer true.',
        'Was: "TreeMail: fresh morning pastries in the TreeMail box where you enter the bridges, around 8:30, every morning of the stay, unless the Dawn Table or Morning Moments is booked instead."',
        f'Now: "{w["llms"]["line24"]}"',
        '(Item 16 above, which only took "or Morning Moments" off this line, is folded into it.)',
        '',
        'Held as an alternate, not built (the plan\'s "Not doing", the-plan.md:123):',
        f'  The Writer\'s hour line for /elopements, Version A: "{ALTERNATES["hour_line_elopements"]}"',
        '  The plan\'s routed line under the price on /your-day (item 24) is the default. Your word puts Version A on /elopements instead or as well.',
        '',
        f'Ruling 3: The Crossing is {"on" if CROSSING_ON_PICKER else "off"} the /your-day picker in this build. Option A (off) needs one line from the Writer',
        'for a Crossing note on /your-day, as The Falls has; the build refuses A without it.',
        '',
        'What does not change: everything the ledger\'s page says does not change; offer.py\'s approved Invitation words (hash 731cdb6e...);',
        'every price; the Firelight card (hash 76512c0e...); the not-included line; the form\'s fields (check_in rides hidden, live since Dec 10).',
        '',
        f'Words hash, again: {sha256()}',
    ]
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    if '--json' in sys.argv:
        print(json.dumps(block_data(force_on=True), ensure_ascii=False, sort_keys=True))
        sys.exit(0)
    if '--page' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
        print('wrote', os.path.relpath(HASH_PAGE, ROOT))
    print(f'W1 words sha256 {sha256()} ({"on" if on() else "off"}{", preview" if PREVIEW else ""}; '
          f'front door {"on" if front_door_on() else "off, words missing: " + ", ".join(missing_door_words())})')
    for b in check_words():
        print('  W1 WORDS BREAK A RULE:', b)
    sys.exit(1 if check_words() else 0)

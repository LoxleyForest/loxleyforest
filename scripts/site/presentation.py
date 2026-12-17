"""The site's pictures and order (the Chief's route of 2026-12-16, on Mick's word that morning: "look at the website as
well and see how it presents ... better images particularly for elopements"; chief docs/routes/loxleyforest/
2026-12-16-presentation-pictures-and-structure.md, sections A to H). Seven looks and two picture reads found the words
strong and the pictures weak: two phone snapshots carried the ceremony spaces, and the pictures picked on Dec 10 were
on no page.

ONE SWITCH. PRESENTATION is False: every built page and every CSS and JS file is byte for byte main's
(scripts/site/check_presentation.py proves it). The cut pictures (images/v2/pk-*, made by presentation_cuts.py from
originals that are not in git) are on the branch and linked from nowhere while it is off.
LF_PREVIEW_PRESENTATION=1 at build turns it on for a preview copy; never a committed build.

WORDS. None of the seat's. A picture's alt is a sentence a visitor can hear, so every new alt here is in ALTS for the
Chief's read (W1 lets the Chief pass an alt that only describes its picture), and the hash below covers them. An alt
names no person and no town, and never calls a fire the guest's. Decoration (a background behind words) stays empty.
No picture here shows a person; the first-ask band's eight slots are not this branch's and stay empty.

Each picture is (file name in images/v2 without its size, alt, focus). The focus is a CSS position, across then down:
where the frame holds when it cuts the picture.
"""
import hashlib
import json
import os

PRESENTATION = False
PREVIEW = os.environ.get('LF_PREVIEW_PRESENTATION') == '1'


def on():
    return PRESENTATION or PREVIEW


# THE FIRE CIRCLE AS IT IS NOW (the Chief, 2026-12-17, on Mick's word): the two chairs before a fire are no longer what is
# there (a log bench and stumps now), so that picture leaves every page, and his own frames of the circle dressed at dusk
# on Dec 12 (stumps, lanterns lit, a wreath) take every Fire Circle slot. No person is in any of them. The alts are the
# seat's plain sentences of what is in each frame, for his yes; none says the circle is dressed so for every couple.
FIRE = {
    1: ('pk-fire-dressed-1', 'The stone Fire Circle at dusk: lanterns lit on cut stumps, greenery around the ring, a wreath strung with small lights'),
    2: ('pk-fire-dressed-2', 'The Fire Circle at dusk from a step back, lanterns glowing on stumps along its edge and a lit wreath behind'),
    3: ('pk-fire-dressed-3', 'The Fire Circle at blue hour, a row of lit lanterns and a lit wreath beyond the stone ring'),
    5: ('pk-fire-dressed-5', 'Lit lanterns on cut stumps with greenery along the edge of the Fire Circle, bare winter woods behind'),
    7: ('pk-fire-dressed-7', 'A wreath strung with small lights between two lit lanterns at the edge of the Fire Circle'),
    8: ('pk-fire-dressed-8', 'Three lit lanterns on cut stumps among pine and magnolia leaves'),
    9: ('pk-fire-dressed-9', 'The Fire Circle from the path at dusk: stump seats, lanterns lit, a tree platform above'),
}

# ---- A. /elopements: the pictures
A_HERO = ('pk-dusk-bridge', 'On the rope bridge at dusk, the lit rails leading to the glowing treehouse', '55% 50%')        # A1
A_SHARE = 'images/v2/pk-dusk-bridge-share.jpg'                                                                             # A2, 1200 x 630
A_SPACES = {                                                                                                               # A3 to A5, by the card's title
    'The Rope Bridge': ('pk-bridge-summer', 'Straight down the rope bridge through summer green, the canvas peak waiting at the far end', '50% 45%'),
    'The Fire Circle': FIRE[1] + ('50% 55%',),   # A4: his own dressed frame, straight on
    'The Sky Deck': ('pk-sky-deck-blue-hour', 'Two chairs on the Sky Deck at blue hour, the canvas window glowing, the lit bridge beyond', '50% 58%'),
}
A_ROOM = ('pk-room-day', 'The room by day: the queen bed, the ring chandelier, triangle windows full of oaks', '55% 60%')   # A6
A_WIDE = ('pk-dusk-peaks', 'The treehouse at dusk, the canvas glowing and the deck lit, the rope bridge coming in through the oaks', 'pk-dusk-peaks-phone')   # A7: desk 16:9, the phone's 4:3 cut
A_ASK = ('pk-lit-bridge', 'The rope bridge at dusk, lit on both rails, the aisle waiting', '50% 40%')                       # A8

# ---- C. /your-day: the picker's pictures, by package (pages/offer.py PHOTOS; four each, the first and fourth wide).
# Each is (file, alt, focus). The two phone snapshots (img_1717, img_2546), the old aerial and the tall room leave.
C_BRIDGE_DUSK = ('ra-bridge-dusk', 'The rope bridge at dusk, the treehouse lit at its far end', '')   # as the page has it
C_DECK_DUSK = ('ra-deck-dusk', 'The deck at dusk, sixty feet up', '')                                  # as the page has it
C_PLANKS = ('pk-last-planks', 'The last planks of the rope bridge onto the deck in late golden sun', '50% 35%')   # C1, C4
C_FIRE_AFTERNOON = FIRE[2] + ('50% 55%',)   # C2, The Vow's first picture: the circle from a step back
C_FIRE = FIRE[3] + ('50% 55%',)         # C5, Firelight's first picture: the circle at blue hour
C_DECK = A_SPACES['The Sky Deck']       # C3, C6: the A5 cut
C_PHOTOS = {
    'the-crossing': [C_BRIDGE_DUSK, C_PLANKS, C_DECK_DUSK, A_ROOM],
    'the-vow': [C_FIRE_AFTERNOON, C_DECK, C_BRIDGE_DUSK, A_ROOM],
    'the-falls': [('waterfall-falls', 'The waterfall at Loxley Forest, the falls over the rock shelf', ''), C_PLANKS, C_DECK_DUSK, A_ROOM],
    'firelight': [C_FIRE, C_DECK, C_BRIDGE_DUSK, A_ROOM],
}

# ---- D. The landing pages (scripts/site/pseo/pages.json and blocks.json; this overlay is laid over the data as it is
# read, so the two files stay main's while the switch is off). Each landing page's share picture follows its hero.
D_HEROES = {   # slug: (file, alt, a phone's focus)
    'elope-in-dahlonega': ('pk-holler-bridge', 'The rope bridge crossing the holler to the treehouse, fall color all around', '52% 48%'),          # D1
    'eloping-from-atlanta': ('pk-dusk-treehouse', 'The treehouse glowing at dusk at the end of the lit rope bridge, fall leaves around it', '52% 45%'),   # D3 (also live by itself on branch atlanta-hero)
    'christmas-new-years-elopement': ('hero-bridge', 'The treehouse canvas glowing at night beside the lit rope bridge', ''),                      # D6: the hero and the December block change places
    'where-to-propose-north-georgia': ('ra-aerial-dusk', 'The canvas glowing at dusk, level with the treetops', ''),                               # D8
}
D_BLOCKS = {   # block: (file or None for no picture, alt, focus)
    'treehouse': ('pk-room-day-wide', 'The bed under the canvas peak, triangle windows full of sunlit oaks', '78% 60%'),                           # D2
    'bridge': ('pk-holler-reveal', 'From the air: the rope bridge spanning the holler to the treehouse, yellow leaves framing it', '40% 50%'),     # D4
    'who-we-are': ('ra-bridge-end', 'Where the rope bridge meets the deck: the oak through the floor, the beam, the canvas peak', ''),             # D5
    'december': ('eq3a8862', 'The treehouse canvas in thick fog among bare trees', ''),                                                            # D6
    'christmas-fire': FIRE[5] + ('50% 60%',),                                                                                                 # D7: the A4 cut
    'propose-sunrise': (None, '', ''),                                                                                                             # D9: Loxley's own trail under another place's name
    'propose-water': (None, '', ''),                                                                                                               # D9: Loxley's own creek under another place's name
    'romantic-stay': ('ra-room-wide', 'The queen bed under the ring chandelier, triangle windows onto the forest', ''),                             # F11: the bed where the page talks about sleep (pic() serves the cleaned copy)
    'romantic-evening': FIRE[9] + ('45% 55%',),   # F12: the romantic page's evening block, the circle with its stump seats (a stay page: the frame that shows the seats, not the wreath)
    'propose-here': ('ra-bridge-dusk', 'The rope bridge at dusk, strung with lights, the treehouse canvas glowing at its end', ''),                # D10
}
D_ORDER = {'elope-in-dahlonega': ['dahlonega-aisle', 'treehouse', 'dahlonega-found', 'dahlonega-town', 'how-it-works']}   # D11: the aisle is screen 2
D_LINKS = {'where-to-propose-north-georgia': '/elopements'}                                                              # D14: "Read on" offers the elopements page
D_FAB = ('/elope-in-dahlonega', '/eloping-from-atlanta', '/christmas-new-years-elopement')                               # D13: js/global.js names the same three
# D15, A STALE FACT, and a visitor's word: The Elevation is off sale since Oct 30 (loxley-rescue docs/pricing.md), yet
# two written pages still name it. This is a change to words a visitor reads, so it has its own yes: it shows in a
# preview, and in a real build only once ELEVATION_APPROVED is set on Mick's hash (the same line is built on branch
# roadbuilder-fixes, 9951267; whichever merges first, the other becomes a no-change).
D_ELEVATION = ('The Crossing and The Elevation include our signature rope bridge ceremony.', 'The Crossing includes our signature rope bridge ceremony.')
ELEVATION_APPROVED = False


def apply_pseo(data):
    """Section D over the landing pages' data, on only. The files on disk are not touched."""
    if not on():
        return data
    for page in data['pages']:
        slug = page['slug']
        if slug in D_HEROES:
            name, alt, focus = D_HEROES[slug]
            page['hero'] = {'photo': name, 'alt': alt}
        if slug in D_ORDER:
            assert sorted(D_ORDER[slug]) == sorted(page['blocks']), slug + ': D11 must keep the same blocks'
            page['blocks'] = list(D_ORDER[slug])
        if slug in D_QUOTES:
            import build_v2 as B
            page['quote'] = quote_for(slug, B.REVIEW_LIST)
        if slug in D_LINKS and D_LINKS[slug] not in page['links_to']:
            page['links_to'] = [D_LINKS[slug]] + list(page['links_to'])
    for name, (photo, alt, focus) in D_BLOCKS.items():
        block = data['blocks'][name]
        if photo is None:
            block.pop('photo', None)
            block.pop('alt', None)
            continue
        block['photo'], block['alt'] = photo, alt
        if focus:
            block['focus'] = focus
    if PREVIEW or ELEVATION_APPROVED:
        old, new = D_ELEVATION
        hits = 0

        def walk(x):
            nonlocal hits
            if isinstance(x, dict):
                return {k: walk(v) for k, v in x.items()}
            if isinstance(x, list):
                return [walk(v) for v in x]
            if isinstance(x, str) and old in x:
                hits += 1
                return x.replace(old, new)
            return x
        data['pages'], data['blocks'] = walk(data['pages']), walk(data['blocks'])
        assert hits, 'D15: the Elevation line is no longer in the data'
    return data


# ---- E. Home, and the slots other pages share with it (build_v2.pr_pic reads SLOTS: slot -> (file, alt, focus)).
SLOTS = {
    # E1 "Everything you need": the wide room in place of a phone shot of a rumpled bed. The frame is cut 4:5 and held
    # at 62% across, which keeps the bed and leaves the cord at its right foot outside the frame (no clone needed here).
    'E1': ('ra-room-wide', 'The queen bed under the ring chandelier, triangle windows onto the forest', '62% 50%'),
    'E2': A_ROOM,                                                                                                   # Chapter Two, First Light: the A6 cut
    'E3': ('pk-bridge-eye-level', 'Eye level down the rope bridge in fall, leaves on the planks', '50% 55%'),       # Chapter One: no third showing of the lit bridge at night
    'E5': ('ra-bridge-end', 'Where the rope bridge meets the deck: the oak through the floor, the beam, the canvas peak', '50% 50%'),   # the Elopements picture, until the band's lead clears its gates
    'E6': ('eq3a1665', 'A hollow of tall hardwoods in yellow and orange fall color', '50% 45%'),                     # "Treehouse two": not Treehouse one's Sky Deck (also F9, /treehouses)
}
# E7: the home page's reviews, by the cards' numbers in build_v2.REVIEW_LIST: this order; 1 and 3 leave the home page
# (they name a family member cooking) and stay on /reviews. Order and set only.
E_REVIEWS = (2, 9, 4, 6, 14, 11, 5, 12, 8, 13, 7, 10)


def home(body, review_list, render_reviews, shipped_reviews):
    """Section E on the home page's body, on only: E7 its reviews' order and set; E4 the Elopements section moved to
    straight after the reviews, before Give a Stay."""
    if not on():
        return body
    assert body.count(shipped_reviews) == 1, 'home: the reviews block is not where it was'
    body = body.replace(shipped_reviews, render_reviews([review_list[i - 1] for i in E_REVIEWS]))
    start = body.index('    <!-- ========== ELOPEMENTS ========== -->')
    end = body.index('</section>\n', start) + len('</section>\n')
    block, body = body[start:end], body[:start] + body[end:].lstrip('\n')
    at = body.index('</section>\n', body.index('class="lf-sec lf-parch lf-reviews"')) + len('</section>\n')
    return body[:at] + block + body[at:]


# A cleaned copy in place of a file, wherever build_v2.pic() serves it, on only. The wide room with its cord and power
# strip cloned out by the Chief's editor (2026-12-16): the home page's "Everything you need" (E1), the treehouse page's
# room row (F8), the romantic page (F11) and the gallery. The file main serves, ra-room-wide, is not touched.
FILE_SWAPS = {'ra-room-wide': 'pk-room-wide'}


def file_for(name):
    return FILE_SWAPS.get(name, name) if on() else name


# ---- F. The stay pages and /experiences (first part).
SLOTS['F7'] = A_ROOM   # /treehouses, the tall room: the room by day, where the queen reads as a queen (not the tall ra-room cut)
# /experiences' chapters and rituals, by the file each shows today -> (file, alt). F19 (the pizza) and F22 (the Dawn
# Table, which needs its tea-light cloned out) are not here yet.
F_EXPERIENCES = {
    'eq3a0943': ('pk-lit-bridge', 'The rope bridge at dusk, straight down the planks, small warm lights on both rails'),        # F18 Chapter one, The Crossing
    'eq3a0946': ('eq3a0943', 'The rope bridge at night, its lights against bare branches and a night sky'),                      # F20 Chapter four, After Dark
    'img_1717': FIRE[9],   # F21 Chapter five, Fireside Cooking: the circle with its stump seats
    # F23 (the TreeMail card) is NOT here, by the Chief's ruling of 2026-12-16: branch atlanta-hero puts the TreeMail box on
    # "The Letter", so this card keeps main's picture and the box shows once on the page.
    'img_2546': ('pk-dawn-table-deck', 'The Dawn Table on the deck, carried across the bridge, fall color beyond'),               # F22 "Beyond the stay" (the tea-light cloned out by the Chief's editor)
    'eq3a0222': ('pk-pizza-holler', 'A pizza just out of the oven, held on the peel over the holler in spring green'),            # F19 Chapter three, Fire & Flour (Mick's own picture; the -800 only until his phone original comes)
}

# /our-story, by the file shown today. F15: the plain ra-bridge-dusk (the Chief, 2026-12-16), its alt as build_v2 has it.
F_STORY = {
    'img_2726': ('ra-bridge-dusk', 'The rope bridge at dusk, strung with lights, the treehouse canvas glowing at its end'),
    'eq3a2062': ('pk-holler-tall', "The rope bridge across the holler to the treehouse's two canvas peaks, fall leaves all round"),   # F16, the pair under "Then the real work began"
    'aerial-sunset': ('pk-dusk-treehouse-wide', ''),   # F17, the last call's background: behind words, so its alt stays empty
}
# F3: the room, on /book under the calendar (the D2 cut: 4:3, the power strip out of frame, the cord painted out).
F_BOOK_ROOM = ('pk-room-day-wide', 'The room by day: the queen bed, the ring chandelier, triangle windows full of oaks', '55% 55%')

# F10: the calendar on a landing page, by slug -> the block it follows. The romantic page had no date and no price in
# 12 screens. js/gatehouse.js already names the page for G1 (the opening month).
# NOT ON YET (2026-12-17): with the calendar on it, the landing-page builder REFUSES the page and takes it down, by its
# own rule that a landing page names no price or rate (the calendar section's approved heading says "See the whole price
# at once" and its lead says each night "shows its rate"). The rule is not this seat's to loosen: the Chief rules whether
# the calendar section's own words are exempt on a page that carries it. Until then this stays empty, the code below is
# dormant, and the romantic page is as it is. To turn it on: {'romantic-getaways-near-atlanta': 'romantic-seasons'}.
F_CALENDAR = {}


def calendar_on(slug):
    return on() and slug in F_CALENDAR


# F24: /reviews opens on the carousel's reviews, WHOLE (the Chief's ruling of 2026-12-17: whole reviews only, never the
# excerpt), in /elopements' order (B9's four first, then the rest by card number), then the page's own reviews newest
# first as today. scripts/site/reviews_carousel_data.py holds them, written by make_reviews_data.py from the reviews
# source through the page's own screens; its OFF names any card whose whole text may not go on /reviews (card 13: its
# own words name a platform).
def reviews_page(rows):
    """(id, text, credit, month) rows for /reviews: the carousel's whole reviews first, on only."""
    if not on():
        return rows
    import importlib.util
    spec = importlib.util.spec_from_file_location('lf_reviews_carousel', os.path.join(os.path.dirname(__file__), 'reviews_carousel_data.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    by_card = {c: (rid, text, credit, month) for c, rid, text, credit, month in mod.CAROUSEL}
    order = [c for c in B_REVIEWS_FIRST if c in by_card] + [c for c in sorted(by_card) if c not in B_REVIEWS_FIRST]
    have = {r[0] for r in rows}
    return [by_card[c] for c in order if by_card[c][0] not in have] + list(rows)


# F13: the romantic page's one quote, by the carousel card it is (its review id is read from the carousel data, so the
# landing-page check proves the words against the whole review as it does for every quote).
D_QUOTES = {'romantic-getaways-near-atlanta': 9}


def quote_for(slug, review_list):
    import importlib.util
    spec = importlib.util.spec_from_file_location('lf_reviews_carousel', os.path.join(os.path.dirname(__file__), 'reviews_carousel_data.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    card = D_QUOTES[slug]
    rid = {c: r for c, r, *_ in mod.CAROUSEL}[card]
    text, credit = review_list[card - 1]
    return {'id': rid, 'text': text, 'credit': credit}


# F1: /gift's hero picture, under its words (no caption, no price); the tea-light cloned out by the Chief's editor.
F_GIFT = ('pk-dawn-table-tall', 'The Dawn Table on the treehouse deck, the rope bridge running off into fall gold', '45% 65%')


def gift(body, pic):
    """F1 on /gift's body, on only: the picture inside the hero, under its words."""
    if not on():
        return body
    end = body.index('\n      </div>\n    </section>')
    name, alt, _ = F_GIFT
    return body[:end] + f'\n        <figure class="lf-pr-gift">{pic(name, alt, "(min-width: 600px) 520px, 100vw", eager=True)}</figure>' + body[end:]


def story_swap(img, alt):
    """/our-story: the routed photograph for the one shown today; itself while off."""
    return F_STORY.get(img, (img, alt)) if on() else (img, alt)


def f_swap(img, alt):
    """/experiences: the routed photograph for the one a chapter or card shows today; itself while off."""
    return F_EXPERIENCES.get(img, (img, alt)) if on() else (img, alt)


# ---- H. The gallery (pages/gallery.py), against today's room names. The route splits "Fire and food" into "The Sky
# Deck" and "The Fire Circle" and re-cuts three captions; those are words on Mick's page, so until his hash the room
# keeps its name and holds the Sky Deck's pictures, then the Fire Circle's. Each picture is (file, alt, caption, focus).
# A picture the gallery shows today keeps its own caption; a picture new to the gallery has none (a caption is a word).
# Leaving: the phone snapshots of the room, the oven and the deck with the propane tank, the trunk, and six more the
# route names; held off until he says: aerial-canopy (people on the deck) and aerial-creek.
def _g(rooms, key, name):
    """A picture's own (alt, caption) as the gallery has it today."""
    for k, _, shots in rooms:
        for n, alt, cap in shots:
            if n == name:
                return alt, cap
    raise KeyError(name)


def gallery_rooms(rooms):
    """The gallery's rooms in the route's order, from today's rooms (key, title, [(file, alt, caption)])."""
    title = {k: t for k, t, _ in rooms}
    keep = lambda name, focus='': (name,) + _g(rooms, None, name) + (focus,)
    new = lambda name, alt, focus='': (name, alt, '', focus)
    return [
        ('treehouse', title['treehouse'], [
            new('ra-aerial-dusk', 'The canvas glowing at dusk, level with the treetops'),
            new('pk-holler-tall', F_STORY['eq3a2062'][1], '45% 28%'),
            keep('eq3a0907'), keep('eq3a0161'), keep('eq3a8862'), keep('eq3a9079')]),
        ('bridges', title['bridges'], [
            new('ra-bridge-dusk', 'The rope bridge at dusk, strung with lights, the treehouse canvas glowing at its end'),
            keep('eq3a0943'), keep('aerial-bridge'),
            new('ra-bridge-green', 'The rope bridge by day, straight on through the green'),
            keep('eq3a0160'), keep('eq3a0337'), keep('img_0650')]),
        ('inside', title['inside'], [
            new('ra-room-wide', 'The queen bed under the ring chandelier, triangle windows onto the forest'),
            new(A_ROOM[0], A_ROOM[1], '55% 60%')]),
        ('fire', title['fire'], [
            new('ra-deck', 'Two chairs on the sky deck, the canvas sweeping up beside them'),
            new('ra-deck-dusk', 'The canvas glowing at dusk, a chair on the sky deck'),
            new(A_SPACES['The Sky Deck'][0], A_SPACES['The Sky Deck'][1], '50% 58%'),
            new('pk-sky-deck-day', H_NEW_ALTS['pk-sky-deck-day'], '50% 62%'),
            new('pk-pizza-holler', F_EXPERIENCES['eq3a0222'][1]),
            new(*FIRE[2]), new(*FIRE[7]), new(*FIRE[8]), new(*FIRE[5], '50% 62%')]),
        ('built', title['built'], [keep('eq3a2149'), new('ra-bridge-end', 'Where the rope bridge meets the deck: the oak through the floor, the beam, the canvas peak'), keep('eq3a2186')]),
        ('forest', title['forest'], [keep('eq3a0107'), keep('eq3a1665'), keep('eq3a1890'), keep('eq3a0272')]),
        ('above', title['above'], [
            ('pk-peaks-from-above', 'From above in fall: the two canvas peaks among orange and yellow leaves', _g(rooms, None, 'aerial-canopy')[1], '60% 50%'),
            keep('aerial-fall'),
            new('pk-high-over-holler', H_NEW_ALTS['pk-high-over-holler'], '55% 55%')]),
    ]


# Two alts the route does not give, written by the seat from the pictures, for the Chief's read and Mick's yes.
H_NEW_ALTS = {
    'pk-sky-deck-day': 'Two wooden chairs on the Sky Deck by day, the canvas beside them and summer green all around',
    'pk-high-over-holler': 'From high above in fall: the rope bridge running to the treehouse over the holler',
}

CSS_GALLERY = '''
/* ---- presentation, section H: the gallery's tiles square, in a plain grid, each held at its focus point ---- */
.gl-room--pr .gl-grid { columns: auto; display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; margin-top: 10px; }
.gl-room--pr .gl-tile { margin: 0; }
.gl-room--pr .gl-tile img { aspect-ratio: 1 / 1; object-fit: cover; object-position: var(--lf-focus, 50% 50%); }
.gl-room--pr .gl-tile figcaption { padding-bottom: 10px; }
/* an odd one at the end takes the row, so there is no hole */
.gl-room--pr .gl-tile:last-child:nth-child(odd) { grid-column: 1 / -1; }
.gl-room--pr .gl-tile:last-child:nth-child(odd) img { aspect-ratio: 2 / 1; }
@media (min-width: 900px) {
  .gl-room--pr .gl-grid { grid-template-columns: repeat(3, 1fr); gap: 16px; margin-top: 16px; }
  .gl-room--pr .gl-tile:last-child:nth-child(odd) { grid-column: auto; }
  .gl-room--pr .gl-tile:last-child:nth-child(odd) img { aspect-ratio: 1 / 1; }
  .gl-room--pr .gl-tile:last-child:nth-child(3n + 1) { grid-column: 1 / -1; }
  .gl-room--pr .gl-tile:last-child:nth-child(3n + 1) img { aspect-ratio: 3 / 1; }
  .gl-room--pr .gl-tile:last-child:nth-child(3n + 2) { grid-column: span 2; }
  .gl-room--pr .gl-tile:last-child:nth-child(3n + 2) img { aspect-ratio: 2 / 1; }
}
''' if on() else ''

ALTS = {
    'the Fire Circle dressed, frame 1 (the seat\'s sentence)': FIRE[1][1],
    'the Fire Circle dressed, frame 2 (the seat\'s sentence)': FIRE[2][1],
    'the Fire Circle dressed, frame 3 (the seat\'s sentence)': FIRE[3][1],
    'the Fire Circle dressed, frame 5 (the seat\'s sentence)': FIRE[5][1],
    'the Fire Circle dressed, frame 7 (the seat\'s sentence)': FIRE[7][1],
    'the Fire Circle dressed, frame 8 (the seat\'s sentence)': FIRE[8][1],
    'the Fire Circle dressed, frame 9 (the seat\'s sentence)': FIRE[9][1],
    'A1 /elopements hero': A_HERO[1],
    'A3 the Rope Bridge card': A_SPACES['The Rope Bridge'][1],
    'A5 the Sky Deck card': A_SPACES['The Sky Deck'][1],
    'A6 the room, under the coda': A_ROOM[1],
    'A7 the treehouse at dusk, full width': A_WIDE[1],
    'A8 the lit bridge, at the bottom form': A_ASK[1],
    'C1 and C4 /your-day, the last planks': C_PLANKS[1],
    'E3 home, Chapter One': SLOTS['E3'][1],
    'E6 home and /treehouses, Treehouse two': SLOTS['E6'][1],
    'F18 /experiences, Chapter one': F_EXPERIENCES['eq3a0943'][1],
    'F20 /experiences, Chapter four': F_EXPERIENCES['eq3a0946'][1],
    'F19 /experiences, Chapter three': F_EXPERIENCES['eq3a0222'][1],
    'F3 /book, the room under the calendar': F_BOOK_ROOM[1],
    'F1 /gift, under the hero': F_GIFT[1],
    'H the gallery, the Sky Deck by day (the seat\'s sentence)': H_NEW_ALTS['pk-sky-deck-day'],
    'H the gallery, high over the holler (the seat\'s sentence)': H_NEW_ALTS['pk-high-over-holler'],
    'H the gallery, From above lead': 'From above in fall: the two canvas peaks among orange and yellow leaves',
    'F22 /experiences, Beyond the stay': F_EXPERIENCES['img_2546'][1],
    'F16 /our-story, the pair under "Then the real work began"': F_STORY['eq3a2062'][1],
    'D1 Elope in Dahlonega, hero': D_HEROES['elope-in-dahlonega'][1],
    'D2 Dahlonega, the treehouse block': D_BLOCKS['treehouse'][1],
    'D3 Eloping from Atlanta, hero': D_HEROES['eloping-from-atlanta'][1],
    'D4 the bridge block (Atlanta, the romantic page)': D_BLOCKS['bridge'][1],
}


# ---- B. /elopements: order and the buttons (no new words)
B_ORDER = ('The Vow', 'The Crossing', 'Firelight')   # B1: The Vow first and featured; The Falls after, as today
B_FEATURED = 'The Vow'
# B9: the carousel on /elopements, by the cards' numbers in build_v2.REVIEW_LIST (1 to 14): it opens on the honeymoon
# stay (6), then 2, 9 and 5, then the rest in their order; 13 and 12 leave this page (they stay on the others and on
# /reviews). Order and set only; every quote as it stands. Written against main's list: W1 swaps three cards, so on
# the rebase after W1 read these numbers against its list before the merge.
B_REVIEWS_FIRST = (6, 2, 9, 5)
B_REVIEWS_OUT = (13, 12)
# B3: a desk header's gold button on /elopements reads the page's own ask words and lands on the ask, as the phone's
# fixed button already does (js/global.js INQUIRE_FAB). The words are the page's own (its hero button, its form's
# button); they follow Mick's one-phrase ruling (Ask or Inquire) in the same build as js/global.js. The target becomes
# ask.target() once first-ask is on this branch.
B_HEADER_PAGES = {'elopements.html': ('#inquiry', 'Inquire about your date')}


def reviews_for_elopements(review_list):
    first = [review_list[i - 1] for i in B_REVIEWS_FIRST]
    rest = [r for i, r in enumerate(review_list, 1) if i not in B_REVIEWS_FIRST and i not in B_REVIEWS_OUT]
    return first + rest


def after_render(name, html):
    """A page's last touches, on only. B3: the header's button on the pages named above."""
    if not on():
        return html
    # THE MARK: every page of a switched-on build carries data-lf-pr on its body. The shared scripts (js/talk.js B5,
    # js/global.js B6) take their new paths only where they find it; without it they do exactly what main's do.
    html = html.replace('<body class="v2" data-lf-path=', '<body class="v2" data-lf-pr="1" data-lf-path=', 1)
    # E9: the footer's link to /gift reads as the menu's does while Give a Stay is on (build_v2.GIVE_LINK): one name.
    import build_v2 as B
    if B.GIVE_A_STAY and html.count(B.GIFT_LINK + '</nav>') == 1:
        html = html.replace(B.GIFT_LINK + '</nav>', B.GIVE_LINK + '</nav>')
    if name not in B_HEADER_PAGES:
        return html
    href, words = B_HEADER_PAGES[name]
    old = '<a href="/book" class="lf-btn lf-hdr__book">Book your dates</a>'
    assert html.count(old) == 1, name + ': the header button is not as expected'
    return html.replace(old, f'<a href="{href}" class="lf-btn lf-hdr__book">{words}</a>')


# The alts the Chief has read and passed under W1, as descriptions of their pictures, by the hash it named: section A's
# seven on 2026-12-16 (40e1430e...). A later section's alts move the hash; each new hash goes to the Chief again.
ALTS_PASSED = {'40e1430e3270e9332beb9464d5ed04869cd44ee0007cb7e4adac6c3961d09068': 'A1, A3 to A8 (the Chief, 2026-12-16)'}

def sha256():
    return hashlib.sha256(json.dumps(ALTS, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def hold(focus):
    """The style that carries a picture's focus point to its frame."""
    return f' style="--lf-focus: {focus}"' if focus else ''


CSS_PSEO = '''
/* ---- presentation, the landing pages: a block's picture and a phone's hero held at their focus points ---- */
.ps-block .lf-photo img { object-position: var(--lf-focus, 50% 50%); }
@media (max-width: 767px) {
''' + ''.join(f'  .v2[data-lf-path="/{slug}"] .lf-hero .hero__media picture img {{ object-position: {focus}; }}\n' for slug, (_, _, focus) in D_HEROES.items() if focus) + '''}
''' if on() else ''

CSS_HOME = '''
/* ---- presentation, section E: each swapped picture held at its focus point ---- */
''' + ''.join(f'.lf-pr-{slot.lower()} {{ object-position: {focus}; }}\n' for slot, (_, _, focus) in SLOTS.items() if focus) + '''
''' if on() else ''

CSS_BOOK = '''
/* ---- presentation, F1 and F22: the Dawn Table on /gift and /experiences ---- */
.lf-pr-gift { max-width: 520px; margin: 34px auto 0; }
.lf-pr-gift img { display: block; width: 100%; aspect-ratio: 4 / 5; object-fit: cover; object-position: 45% 65%; }
img[src*="pk-dawn-table-deck"] { object-position: 50% 70%; }
/* ---- presentation, F16 and F17: /our-story's two pictures held on the treehouse ---- */
.st-pair img[src*="pk-holler-tall"] { object-position: 45% 25%; }
.lf-bg img[src*="pk-dusk-treehouse-wide"] { object-position: 52% 50%; }
/* ---- presentation, F3: the room on /book, under the calendar ---- */
.lf-pr-bookroom { margin: 0 auto; max-width: 880px; padding: 0 var(--pad-x) 56px; background: transparent; }
.lf-pr-bookroom img { display: block; width: 100%; aspect-ratio: 4 / 3; object-fit: cover; object-position: 55% 55%; }
''' if on() else ''

CSS_CALENDAR = '''
/* ---- presentation, G1: a day already past is drawn plain, where a taken night is struck through ---- */
.gh-day--past { background: transparent; color: var(--driftwood); }
''' if on() else ''

CSS_OFFER = '''
/* ---- presentation, /your-day's picker: each picture held at its focus point ---- */
.eo-photo img { object-position: var(--lf-focus, 50% 50%); }
''' if on() else ''

CSS_ELOPEMENTS = '''
/* ---- presentation (scripts/site/presentation.py), /elopements ---- */
@media (max-width: 767px) { .v2[data-lf-path="/elopements"] .lf-hero .hero__media picture img { object-position: 55% 50%; } }
/* A desk's hero frame is nearly square: held left of centre so the canvas is whole and the rails still lead in. */
@media (min-width: 768px) { .v2[data-lf-path="/elopements"] .lf-hero .hero__media img { object-position: 40% 50%; } }
.lf-space img { object-position: var(--lf-focus, 50% 50%); }
.lf-pr-room { max-width: 520px; margin: 40px auto 0; }
.lf-pr-room img { display: block; width: 100%; aspect-ratio: 4 / 5; object-fit: cover; object-position: var(--lf-focus, 50% 50%); }
.lf-pr-wide { margin: 0; background: var(--ink); }
.lf-pr-wide img { display: block; width: 100%; aspect-ratio: 4 / 3; object-fit: cover; }
.lf-pr-ask { margin: 0 0 36px; }
.lf-pr-ask img { display: block; width: 100%; aspect-ratio: 4 / 5; object-fit: cover; object-position: var(--lf-focus, 50% 50%); }
@media (min-width: 768px) { .lf-pr-wide img { aspect-ratio: 16 / 9; max-height: 82vh; } }
@media (min-width: 900px) {
  .lf-inq.lf-inq--pic { display: grid; grid-template-columns: 5fr 6fr; column-gap: 64px; align-items: start; max-width: 1120px; }
  .lf-inq--pic .lf-pr-ask { grid-column: 1; grid-row: 1 / span 2; margin: 0; position: sticky; top: 96px; }
  .lf-inq--pic > .lf-center, .lf-inq--pic > .lf-inq__wrap { grid-column: 2; }
  .lf-inq--pic > .lf-inq__wrap { margin-top: 36px; }
}
/* B2: on a desk the three cards a couple can book sit in one row, and The Falls runs full width under them, its
   photograph beside its words, so no card stands half empty. */
@media (min-width: 900px) {
  .lf-pkgs.lf-pkgs--pr { grid-template-columns: repeat(3, 1fr); max-width: 72rem; }
  .lf-pkgs--pr .lf-pkg { padding: 36px 26px 28px; }
  .lf-pkgs--pr .lf-pkg--soon { grid-column: 1 / -1; display: grid; grid-template-columns: 5fr 6fr; padding: 0; }
  .lf-pkgs--pr .lf-pkg--soon .lf-pkg__photo { margin: 0; height: 100%; min-height: 420px; }
  .lf-pkgs--pr .lf-pkg--soon .lf-pkg__img { position: absolute; inset: 0; width: 100%; height: 100%; aspect-ratio: auto; }
  .lf-pkgs--pr .lf-pkg--soon .lf-pkg__shade { padding: 36px 40px 30px; }
  .lf-pkgs--pr .lf-pkg--soon .lf-pkg__list-go { grid-column: 1 / -1; margin: 0; }
}
/* B7: the aisle's long paragraphs read from the left on a phone; the statement and the coda stay centred. */
@media (max-width: 599px) { .v2[data-lf-path="/elopements"] .lf-center .lf-statement + .lf-body { text-align: left; } }
/* B8: the not-included line, once, under the cards. */
.lf-pkgs__not { max-width: 40rem; margin: 14px auto 0; text-align: center; font-size: 0.95rem; line-height: 1.5; color: var(--stone, #6b6357); }
''' if on() else ''

print(f'presentation: {"ON" if on() else "off"}{", preview" if PREVIEW and not PRESENTATION else ""}; alts sha256 {sha256()}')


def page():
    """The alts for the Chief's read, one line each, with the hash that covers them."""
    lines = ['# The presentation route: the alt sentences, for the Chief\'s read', '',
             'Branch `presentation`. An alt describes its picture and nothing else: no person, no town, no fire called the',
             'guest\'s. Decoration (a background behind words) is left empty and is not listed. Written by',
             '`python3 scripts/site/presentation.py --page`; the hash covers every sentence below.', '',
             f'**sha256 `{sha256()}`**', '', '| Slot | Alt |', '|---|---|']
    lines += [f'| {k} | {v} |' for k, v in ALTS.items()]
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    import sys
    if '--page' in sys.argv:
        out = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'briefs', '2026-12-16-presentation-hash-page.md')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w').write(page())
        print('wrote', os.path.normpath(out))

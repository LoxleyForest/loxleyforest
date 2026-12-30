"""The elopements page: the bridge as the aisle, the four packages, the inquiry.

The three cards (Mick, 2026-10-30, by voice: "add the pricing. Just make sure the value is there";
loxley-rescue docs/lantern-log.md, its entry of 15:54 ET that day, which reverses his 2026-10-19 ruling
of no prices on the site). The Vow and The Crossing print at bare prices with the lines of the
Strategist's section 7 (loxley-rescue docs/briefs/2026-10-28-table-elopement-packages.md), word for
word. The rope bridge is the aisle in every package, so no line puts it behind a tier (the Critic,
2026-10-30-critic-close-package.md: keep "the bridge as your aisle" in The Vow). The gifts are given,
never priced (Letter Law 1); the dinner is "a private dinner" (Law 7). The Elevation is off the page:
the round froze its lines as its own for the one couple who was sent it (log 2026-10-28 ~11:05).

The third card is the waterfall package, from October 2027, shown but shadowed (Mick: "there but
strategically shadowed out, beautiful picture of the waterfall, price and a tantalizing description
with a banner"). It takes no retainer and no date: its agreement words (Counsel, 2026-10-29) are not
set. Its words come only from Counsel's W3 and the table, and never say pre-sale, reserve, deposit or
book now. Its banner scrolls to the form, picks the package there and sets the hidden "list" field to
"waterfall-2027", so the inquiry says which card it came from.

The inquiry form is the same Netlify form: name "elopement-inquiry", the honeypot, the hidden
form-name and every field name. Since 2026-11-04 it lands on its own page, /success-elopement
(pages/confirmations.py; check_forms.py holds it there), so elopement inquiries can count on their
own Google Ads action once Mick's clicks make it (the Marketer's elopements memo, item 3, routed by
the Chief; the clicks in docs/elopement-conversion.md). The same routing set the form's choices to
what the page says, no new words of Mick's: the guest count is "Just us" or "2 to 6 guests" (the
cards: the two of you and up to six; the form offered 7 to 20), the date hint reads May 2027 (it read
October 2026), and "Romantic Atlanta" is one way to have heard of us. A hidden "page" field
(2026-10-29) names the page the form was sent from, and a hidden "list" field (2026-10-30) names the list:
the banner fills it, and the package dropdown keeps it true (the waterfall's option sets it, any
other pick clears it). The search landing pages (pages/pseo.py) carry
this same form, and Netlify reads forms sharing a name as one definition, from the first it meets, so
both fields are here for theirs to be kept. The waterfall's option value is its name's slug. The
crossing walk (js/crossing.js) is not on this page by ruling; it is a later decision.
"""
import os
import re

import build_v2 as B
import checkout_hold as H   # the hold, the 30% and the text box, STAGED; off, nothing below runs (dark/checkout-hold)
import pictures22 as PX   # the quick picture swaps of Dec 22, staged and off (branch dark/pictures)

ACORN = B.ACORN

# The waterfall package's name, said once: its card, the form's option and the option's value all
# read it, so a change of name is this one edit and a rebuild. The Falls: Mick delegated the name to
# the CEO seat, 2026-10-30, and the seat's word was set to a plain one a couple would not have to look
# up (loxley-rescue docs/lantern-log.md). The list field's value does not follow the name
# (WATERFALL_LIST below).
WATERFALL_NAME = 'The Falls'

# What the waterfall banner writes into the form's hidden "list" field. It stays the same when the
# name changes, so every inquiry from the card is counted under one word.
WATERFALL_LIST = 'waterfall-2027'

# Firelight, the fourth card, after The Vow (Mick's yes by ear, 2026-11-02 ~09:15 ET, every word on
# the card and the six calls behind it; foundry docs/decisions.md, its two 2026-11-02 entries of
# ~09:00 and ~09:15 ET). One night, Monday to Thursday, the last night Wednesday June 30, 2027; a
# weekend night only when a cancellation opens one, with a list for word of it. Its two links name
# the package (data-package), and the weekend link also sets the hidden "list" field to
# FIRELIGHT_LIST, the same mechanism as the waterfall banner.
FIRELIGHT_NAME = 'Firelight'
FIRELIGHT_LIST = 'firelight-weekend'   # the form's list value; the weekend link that set it came off 2026-12-04 (below)
FIRELIGHT_PRICE = '$2,500'             # Sunday to Thursday, plus tax (spec 23.1, loxley-rescue 2a668c2)
FIRELIGHT_WEEKEND_PRICE = '$3,750'     # a Friday or Saturday, plus tax (Mick, 2026-12-04)
# The days each price covers, written once: the card's line, the schema's two offer names, the Founding Year
# page's price line and the guide's price cell all read these two, so a ruling on the days moves them together.
FIRELIGHT_WEEKDAYS = 'Monday to Thursday'   # the Sunday variant: HELD for Mick's ruling (the Chief, 2026-12-04 night)
FIRELIGHT_WEEKEND = 'Friday, Saturday or Sunday'
FIRELIGHT_WEEKEND_NAME = 'Friday to Sunday'   # the hidden schema's offer name for the weekend price (the Writer, 2026-12-05)
FIRELIGHT_ENDS = 'June 30, 2027'
FIRELIGHT_NOTE = f'{FIRELIGHT_WEEKDAYS} nights, {FIRELIGHT_PRICE} plus tax. A {FIRELIGHT_WEEKEND}, {FIRELIGHT_WEEKEND_PRICE} plus tax. Through {FIRELIGHT_ENDS}.'


def slug(name):
    """'The Falls' -> 'the-falls', the form's option value."""
    return re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')


SPACES = [
    ('eq3a0154', 'The rope bridge from the side, an oak trunk in the foreground', 'The Rope Bridge', 'The crossing',
     'One hundred feet of suspended pathway between two ancient white oaks. The bridge becomes the aisle. The canopy becomes the cathedral. There is no other wedding aisle like this in the Southeast.',
     # "The aisle in every package" was false for Firelight, whose vows are at the Fire Circle (the audit and the Critic, 2026-11-08): cut to the claim that holds. Naming a package here is new words for Mick's ear.
     'The aisle.'),
    ('img_1717', 'The stone fire pit on the forest floor, ringed with ferns', 'The Fire Circle', 'Fire as witness',
     'A boulder fire pit that looks like it emerged from the earth centuries ago, set at the four compass points. It echoes traditions that have existed for thousands of years.',
     'With every package.'),
    ('img_2546', 'The treehouse deck with chairs, above the forest', 'The Sky Deck', 'Privacy measured in altitude',
     'An intimate ceremony on the private deck of your treehouse, sixty feet in the air. Just you, your partner, your officiant, and the sky.',
     'With every package.'),
]

# The gifts, in every card: said as given, never priced, no dollar figure beside them (Letter Law 1;
# Mick, 2026-10-28 ~07:30 ET). "And from us:" comes before them.
GIFTS = 'And from us: The Morning After, champagne brunch carried across the bridge, and a small cake.'
# Firelight carries no cake, for good (Mick, 2026-12-02, by the Chief: "Yes cake is out of Firelight for
# good"; his baker runs 30 days out, 45 to 60 near Christmas, and Firelight sells at short notice by
# design; if one is ever added it is a surprise, never a promise). Its gift is The Morning After alone.
# The other three cards keep GIFTS until his next sitting rules a lead time for them. The engine's half
# is Firelight's gifts in loxley-rescue gatehouse/offers.py, built dark the same day; the two go live
# together (chief docs/routes/loxleyforest/2026-12-02-firelight-no-cake.md).
GIFTS_FIRELIGHT = 'And from us: The Morning After, champagne brunch carried across the bridge.'
# The "not included" line, the same under every card (the Writer, 2026-12-04, from the agreement's own approved words,
# loxley-rescue gatehouse/offers.py:453-459 and package_pre_arrival.md:22; DARK, an option, for Mick's yes by its hash;
# the longer list of what else is not included waits on his ratifying). Off, the cards read as before.
NOT_INCLUDED = "Not included: your marriage license, which you bring; hair and makeup; and food and drink beyond what's listed here. Pizza on the Sky Deck is ours too."
SHOW_NOT_INCLUDED = True

# (name, bare price, the line under the price, lead, items, the closing line or lines[, the links]).
# Bare prices: never "from" or "starting at", because no weekday price or seasonal premium exists
# (table section 7). The links, when given, are (words, data-list or None) and each names the
# card's package; without them the card has the one plain "Inquire for your date".
# The waterfall card is not here: it is shadowed and built by waterfall() below.
PACKAGES = [
    ('The Vow', '$4,500', None, None, [
        'Two nights in the treehouse.',
        'Your vows at the Fire Circle, or on the Sky Deck with the rope bridge as your aisle.',
        'An officiant, and photographs of your ceremony.',
        'A bouquet, a boutonniere, a champagne toast.'],
     None),
    # Firelight (Mick, 2026-11-02; FIRELIGHT_NAME above): The Vow's shape, its words exactly as he
    # approved them; the notes in the form The Falls card uses for its note.
    # 2026-12-04 night (Mick's ruling by the Chief; DARK until his yes on the words and the Forge's switch): Firelight is
    # $2,500 plus tax Sunday to Thursday and $3,750 plus tax on a Friday or Saturday, bookable at any distance, through
    # June 30, 2027 (spec 23.1, loxley-rescue 2a668c2, Sunday nights included at $2,500). The Writer's one card line
    # replaces both notes, and the weekend list link and its note come off: a cheaper close-in weekend exists but is
    # never advertised. The card's headline price stays the weekday one; whether it should read both is for his ear.
    (FIRELIGHT_NAME, FIRELIGHT_PRICE, None, None, [
        'One night in the treehouse.',
        'Your vows at the Fire Circle, its fire lit for your ceremony.',
        'An officiant, and photographs of your ceremony.',
        'A bouquet, a boutonniere, a champagne toast.'],
     FIRELIGHT_NOTE,
     None),
    # The Crossing's lead names what it carries from The Vow, as The Falls' does (Mick's yes, 2026-10-31;
    # the Critic, loxley-rescue docs/briefs/2026-10-31-critic-packages-c2.md, "Two more" item 2): the
    # engine's Crossing (C2) has its vows on the bridge, never The Vow's Fire Circle or Sky Deck choice.
    ('The Crossing', '$6,500', None, 'As in The Vow, an officiant, a bouquet, a boutonniere, a champagne toast, and', [
        'Your vows out on the rope bridge, at golden hour.',
        'A private dinner carried across the bridge to your door.',
        'Two hours of photographs, on the bridge and in the forest.',
        'Your day planned with Mick, hour by hour.',
        "The Builder's Tour."],
     None),
]

# The waterfall card (Mick, 2026-10-30). The price is log:3001 ($10,500 plus tax). "Summer 2027" and
# "a place we are still preparing for summer 2027" were Counsel's W3; the rest are the table's section 7
# lines for this card, with the Critic's two fixes (2026-10-30-critic-priced-cards.md): the lead names
# what it carries from The Vow, not "Everything in The Vow" (which would bring The Vow's two nights and
# its Fire Circle or Sky Deck vows; The Crossing's lead takes the same form since 2026-10-31); the photographs line says where, never "through the day" (Mick,
# 2026-10-23: no one should read a photographer following them all day). "The calendar is open." is
# not said: no date can be taken until the agreement carries its words. The photograph is one of the
# two Mick sent of the waterfall on 2026-10-30, the falls over the rock shelf with the moss in front,
# converted from Display P3 to sRGB and made by v2img.py, so the files hold the picture and nothing
# else (no EXIF, GPS, XMP or colour profile). The gallery keeps aerial-creek as it was.
# The season (2026-11-02): Mick ruled The Falls opens no earlier than Friday, October 1, 2027, its end
# not ruled (loxley-rescue gatehouse/offers.py WATERFALL_SEASON). Only the season's words changed, to
# the plainest true form, the Forge's pick for Mick's ear: "Summer 2027" became "From October 2027",
# "for summer 2027" became "for October 2027", and "June to September" became "from October 2027".
# loxley-rescue tests/test_gatehouse_offers.py section 21 reads this card from elopements.html and
# fails when its words and the engine's Falls lines, price, gifts or season differ.
WATERFALL = {
    'price': '$10,500',
    'when': 'From October 2027',
    'about': 'Your vows at our waterfall, a place we are still preparing for October 2027.',
    'lead': 'As in The Vow, an officiant, a bouquet, a boutonniere, a champagne toast, and',
    'items': [
        'Three nights.',
        'Golden hour on the rope bridge after.',
        'A private dinner carried across the bridge to your door.',
        'Photographs at the waterfall, and on the bridge at golden hour.'],
    'close': 'One weekend a month, from October 2027.',
    'banner': 'Get on the list for 2027',
    'img': 'waterfall-falls',
    'alt': 'The waterfall at Loxley Forest, the falls over the rock shelf',
}

# The line under the cards (agreement: the two of you plus up to six guests; half reserves the date,
# the balance thirty days before arrival). The waterfall card takes no retainer until its agreement
# words exist and Counsel has read them, so the retainer sentence names the tiers it is true for.
# Firelight on the same terms, the two of you and up to six guests, half down (Mick's yes, 2026-11-02;
# foundry docs/decisions.md, ~09:15 ET).
UNDER_CARDS = 'Each is for the two of you and up to six guests. For The Vow, Firelight, and The Crossing, half reserves your date; the rest is due thirty days before you arrive.'

FAQ = [
    ('How many guests can attend?',
     # "sharing your night in the canopy" cut (the Critic, 2026-11-08): it read as eight overnight in a treehouse that holds six.
     'Each package is for the two of you and up to six guests. Intimate by design. Because Loxley Forest is our home and yours during your stay, all ceremony guests are welcomed as part of your booking party.'),
    # No officiant is named in the record: the answer says only what the agreement does.
    ('Do you provide an officiant?',
     'We arrange your officiant.'),
    # "Our preferred photographers have shot at Loxley before" is off: no photographer is named in
    # the record, and "They know the light" leaned on it. What every card says stands in its place.
    ('What about photography?',
     'Every package includes photographs of your ceremony. The rope bridge at golden hour produces images that will stop anyone mid-scroll.'),
    ("What's the best season?",
     'We have seven seasons, and every one is dramatic. Wildflower brings soft light and mountain laurel. Canopy Green brings fireflies. Color Turn is a cathedral of gold and crimson. Frost Season strips the canopy to its bones and reveals views you can\'t see the rest of the year.'),
    # "We've hosted ceremonies in every kind of weather" is off: the first ceremony is Dec 15, 2026.
    ('What about weather?',
     # "The canopy provides natural protection" cut (the Critic, 2026-11-08): no source for it.
     'Rain in the mountains is its own kind of magic, and your photographer will love it. Every couple receives a weather contingency plan.'),
    ('Can we elope on a weekday?',
     "Absolutely, and we'll love you for it. Weekday ceremonies get the best light and the quietest forest."),
]


# The cards' order (the Critic's site-audit sheet and the Marketer, 2026-11-08: high to low, Crossing,
# Vow, Firelight, the Falls after as the card that takes no date yet; Mick placed Firelight second on
# 2026-11-02, so this waits for his ear). False: Vow, Firelight, Crossing, as he placed them. One line.
PACKAGE_ORDER_V2 = True
ORDER_V2 = ('The Crossing', 'The Vow', FIRELIGHT_NAME)


def ordered_packages():
    """PACKAGES in the order the page shows them: as placed, or high to low behind the switch."""
    if not PACKAGE_ORDER_V2:
        return list(PACKAGES)
    by_name = {p[0]: p for p in PACKAGES}
    assert set(by_name) == set(ORDER_V2), 'ORDER_V2 must name every card once'
    return [by_name[n] for n in ORDER_V2]


def package(name, price, when, lead, items, close, links=None):
    # The Crossing keeps the dark card; no badge, no claim on it.
    featured = name == 'The Crossing'
    when_html = f'<p class="lf-pkg__when">{when}</p>' if when else ''
    lead_html = f'<p class="lf-pkg__lead">{lead}:</p>' if lead else ''
    lis = ''.join(f'<li>{i}</li>' for i in items)
    notes = [close] if isinstance(close, str) else (close or [])
    close_html = ''.join(f'<p class="lf-pkg__note">{n}</p>' for n in notes)
    if links:
        go_html = '\n            '.join(
            f'<a href="#inquiry" class="lf-link lf-pkg__go"'
            + (f' data-list="{lst}"' if lst else '')
            + f' data-package="{slug(name)}">{words}</a>'
            for words, lst in links)
    else:
        # every card's link carries its package into the form (the audit, 2026-11-08: only Firelight's did)
        go_html = f'<a href="#inquiry" class="lf-link lf-pkg__go" data-package="{slug(name)}">Inquire for your date</a>'
    return f'''          <article class="lf-pkg{' lf-pkg--featured' if featured else ''} lf-rise">
            <h3 class="lf-h3 lf-pkg__name">{name}</h3>
            <p class="lf-pkg__price">{price} <span>plus tax</span></p>
            {when_html}{lead_html}<ul class="lf-acorns lf-pkg__list">{lis}</ul>
            <p class="lf-pkg__gift">{GIFTS_FIRELIGHT if name == FIRELIGHT_NAME else GIFTS}</p>
            {'<p class="lf-pkg__not">' + NOT_INCLUDED + '</p>' if SHOW_NOT_INCLUDED else ''}{close_html}{go_html}
          </article>
'''


def waterfall():
    """The third card, shadowed: the photograph and the words dimmed, the banner bright. It has no
    "Inquire for your date" link, because it takes no date; the banner is its only way to the form."""
    w = WATERFALL
    lis = ''.join(f'<li>{i}</li>' for i in w['items'])
    photo = B.pic(w['img'], w['alt'], '(min-width: 900px) 33vw, 100vw', cls='lf-pkg__img')
    return f'''          <article class="lf-pkg lf-pkg--soon lf-rise" aria-labelledby="pk-water">
            <div class="lf-pkg__photo">{photo}<span class="lf-pkg__tag">{w['when']}</span></div>
            <div class="lf-pkg__shade">
            <h3 class="lf-h3 lf-pkg__name" id="pk-water">{WATERFALL_NAME}</h3>
            <p class="lf-pkg__price">{w['price']} <span>plus tax</span></p>
            <p class="lf-pkg__when">{w['about']}</p>
            <p class="lf-pkg__lead">{w['lead']}:</p><ul class="lf-acorns lf-pkg__list">{lis}</ul>
            <p class="lf-pkg__gift">{GIFTS}</p>
            {'<p class="lf-pkg__not">' + NOT_INCLUDED + '</p>' if SHOW_NOT_INCLUDED else ''}<p class="lf-pkg__note">{w['close']}</p>
            </div>
            <a href="#inquiry" class="lf-pkg__list-go" data-list="{WATERFALL_LIST}" data-package="{slug(WATERFALL_NAME)}">{w['banner']}</a>
          </article>
'''


# ---------------------------------------------------- readable by machines
# schema.org for this page (the Chief's route of 2026-11-11, from the table on where elopement
# inquiries come from: Google's own guidance is an indexed page whose structured data matches its
# visible text). The block states only what the visible page states: the place (the home page's
# LodgingBusiness, by its @id, with the town and the number the footer prints), the four packages as
# Offers at the prices the cards print, each "plus tax" (tax not included), the line under the cards
# for who each is for, and the Falls' and Firelight's dates as their cards print them. The words are
# the cards' own, read from PACKAGES, WATERFALL, GIFTS and UNDER_CARDS, so they cannot drift from the
# page, and scripts/site/check_elopements_schema.py reads the built page and fails if any name,
# price or sentence differs from the visible text.
# The type: schema.org has no elopement type. Service, serviceType "Elopement stay", is the honest
# one. Event would claim scheduled occurrences; EventVenue a venue (the agreement: "We are not a
# commercial or licensed wedding venue", and the word is never written here); Product a good. No
# availability, stock, rating or review is claimed: the page makes none.
PACKAGES_LEAD = "Every Loxley elopement is personally coordinated. Share your vision and we'll design something extraordinary. No two ceremonies are the same."


def _offer(name, price, lines, **more):
    amount = int(price.replace('$', '').replace(',', ''))
    offer = {
        '@type': 'Offer', 'name': name, 'url': B.SITE + '/elopements#packages',
        'price': amount, 'priceCurrency': 'USD',
        'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': amount, 'priceCurrency': 'USD',
                               'valueAddedTaxIncluded': False},
        'description': ' '.join(lines),
        'itemOffered': {'@type': 'Service', 'name': name, 'serviceType': 'Elopement stay',
                        'provider': {'@id': B.SITE + '/#lodging'}},
        'seller': {'@id': B.SITE + '/#lodging'},
    }
    offer.update(more)
    return offer


def schema_elopements():
    offers = []
    for name, price, when, lead, items, close, *_ in ordered_packages():
        # Firelight's gift is The Morning After alone (Mick, 2026-12-02), so its offer says what its card says.
        lines = ([when] if when else []) + ([lead + ':'] if lead else []) + list(items) + [GIFTS_FIRELIGHT if name == FIRELIGHT_NAME else GIFTS]
        lines += [close] if isinstance(close, str) else list(close or [])
        if name == FIRELIGHT_NAME:
            # Two prices, two offers (2026-12-04): the weekday one and the Friday-or-Saturday one, each ending June 30, 2027.
            offers.append(_offer(name + ', ' + FIRELIGHT_WEEKDAYS, FIRELIGHT_PRICE, lines, availabilityEnds='2027-06-30'))
            offers.append(_offer(name + ', ' + FIRELIGHT_WEEKEND_NAME, FIRELIGHT_WEEKEND_PRICE, lines, availabilityEnds='2027-06-30'))
            continue
        offers.append(_offer(name, price, lines))
    w = WATERFALL
    # The card's tag, "From October 2027", is no sentence; availabilityStarts and the card's closing
    # line carry the date.
    offers.append(_offer(WATERFALL_NAME, w['price'],
                         [w['about'], w['lead'] + ':'] + list(w['items']) + [GIFTS, w['close']],
                         availabilityStarts='2027-10'))
    return {
        '@context': 'https://schema.org', '@type': 'Service', '@id': B.SITE + '/elopements#elopement-stay',
        'name': 'Elopements at Loxley Forest', 'serviceType': 'Elopement stay', 'url': B.SITE + '/elopements',
        'description': PACKAGES_LEAD + ' ' + UNDER_CARDS,
        'image': [B.SITE + '/images/v2/aerial-bridge-1600.webp'],
        'provider': {'@type': 'LodgingBusiness', '@id': B.SITE + '/#lodging', 'name': 'Loxley Forest', 'url': B.SITE,
                     'address': B.ADDRESS, 'telephone': '+1-706-502-4823', 'sameAs': B.SAME_AS},
        'areaServed': {'@type': 'City', 'name': 'Dahlonega', 'containedInPlace': {'@type': 'State', 'name': 'Georgia'}},
        'audience': {'@type': 'PeopleAudience', 'audienceType': 'The two of you and up to six guests'},
        'offers': offers,
    }


_SPACE_SLOT = {'The Fire Circle': 'elopements-fire-circle', 'The Rope Bridge': 'elopements-rope-bridge'}


def _space_pic(title, img, alt):
    """A space card's picture and alt: the staged swap when the pictures switch is on (pictures22), else its own."""
    return PX.pick(_SPACE_SLOT[title], img, alt) if title in _SPACE_SLOT else (img, alt)


def _space_credit(title):
    c = PX.credit(_SPACE_SLOT[title]) if title in _SPACE_SLOT else ''
    return f'<p class="lf-space__credit">{c}</p>' if c else ''


def _couple_figure():
    """Slot 4 (pictures22): one credited picture of a couple at the foot of "The aisle", only when the switch is on and a frame is picked."""
    c = PX.couple()
    if not c:
        return ''
    name, alt, credit = c
    return (f'\n        <figure class="lf-el-couple lf-rise">{B.pic(name, alt, "(min-width: 700px) 600px, 100vw")}'
            f'<figcaption class="lf-el-couple__credit">{credit}</figcaption></figure>')


_PX_CSS = '''
/* The pictures of Dec 22, staged (scripts/site/pictures22.py): a photographer's credit under a card, and slot 4 */
.lf-space .lf-space__credit, .lf-el-couple__credit { margin-top: 10px; font-family: 'Montserrat', sans-serif; font-size: 0.7rem; letter-spacing: 0.1em; text-transform: uppercase; opacity: 0.75; }
.lf-el-couple { margin: 44px auto 0; max-width: 600px; }
.lf-el-couple img { width: 100%; height: auto; display: block; }
.lf-el-couple__credit { text-align: right; color: var(--stone); }
'''


# ------------------------------------------------------------ the 2027 ladder, STAGED (scripts/site/ladder2027.py)
# Branch dark/elopements-2027. Off (every committed build) none of this runs and the page is main's byte for byte.
# On (LF_PREVIEW_LADDER=1, or Mick's hash): the four staged cards in place of today's, the line under them, the
# guest answer without the bridge count, and the form's options. Every number comes from the sheet through L.
import ladder2027 as L
import writer_words as WW      # the Writer's launch words for two places on this page: their own switch and hash
import elopements_air as A   # the Amangiri pass: cuts only, its own switch and hash; off, nothing of it runs

# In the private preview only, a line that is his to confirm carries a small mark; an approved build prints none.
_MARK = {'confirm': 'HIS TO CONFIRM', 'counsel-confirm': "COUNSEL'S LINE, HIS TO CONFIRM"}


def _l_line(tag, cls, words, mark):
    if L.PREVIEW and mark in _MARK:
        return f'<{tag} class="{(cls + " ") if cls else ""}lf-wait"><span class="lf-wait__tag">{_MARK[mark]}</span> {words}</{tag}>'
    return f'<{tag} class="{cls}">{words}</{tag}>' if cls else f'<{tag}>{words}</{tag}>'


def ladder_card(c):
    sl = c['slug']
    lis = ''.join(_l_line('li', '', L.fill(t, sl), m) for t, m in c['items'])
    note = _l_line('p', 'lf-pkg__note', L.fill(c['note'][0], sl), c['note'][1]) if c.get('note') else ''
    go = f'<a href="#inquiry" class="lf-link lf-pkg__go" data-package="{sl}">{L.WORDS["go"]}</a>'
    inner = f'''<h3 class="lf-h3 lf-pkg__name"{' id="pk-water"' if c.get('falls') else ''}>{c['name']}</h3>
            <p class="lf-pkg__price">{L.price(sl)} <span>{L.WORDS['plus_tax']}</span></p>
            <ul class="lf-acorns lf-pkg__list">{lis}</ul>
            {_l_line('p', 'lf-pkg__not', L.WORDS['not_included'][0], L.WORDS['not_included'][1])}{note}'''
    if c.get('falls'):
        # The Falls keeps its photograph and its dimmed ground (how it looks is Mick's, with the pictures); it takes an
        # inquiry now, so it ends in the cards' own link and no longer in the list banner.
        photo = B.pic(c['img'], c['alt'], '(min-width: 900px) 33vw, 100vw', cls='lf-pkg__img')
        return f'''          <article class="lf-pkg lf-pkg--soon lf-rise" aria-labelledby="pk-water">
            <div class="lf-pkg__photo">{photo}{('<span class="lf-pkg__tag">' + L.fill(c['tag'][0], sl) + '</span>') if c.get('tag') else ''}</div>
            <div class="lf-pkg__shade">
            {inner}{go}
            </div>
          </article>
'''
    return f'''          <article class="lf-pkg{' lf-pkg--featured' if c.get('featured') else ''} lf-rise">
            {inner}{go}
          </article>
'''


def ladder_schema_offers():
    """The cards as Offers, each saying only what its card prints."""
    out = []
    for c in L.CARDS:
        sl = c['slug']
        more = {'availabilityStarts': L.P[sl]['season'][0], 'availabilityEnds': L.P[sl]['season'][1]} if c.get('falls') else {}
        out.append(_offer(c['name'], L.price(sl), [t for t, _ in L.card_lines(c)], **more))
    return out


def ladder_panel():
    """The review panel at the top of the preview: every line that is his to confirm and every question, in one pass."""
    if not L.PREVIEW:
        return ''
    op = ''.join(f'<li><b>{w}:</b> {t} <i>({_MARK[m]})</i></li>' for w, t, m in L.lines() if m in _MARK)
    qs = ''.join(f'<li>{q}</li>' for q in L.QUESTIONS)
    return f'''    <aside class="lf-review" aria-label="For review, not live">
      <p><b>PREVIEW, NOT LIVE.</b> Branch dark/ladder-2027-pages. Every number is STAGED, read from the sheet of his Dec 21 rulings. Words hash <code>{L.sha256()}</code>. <a href="proposals">The Question</a> · <a href="elopements">/elopements</a></p>
      <details><summary>{sum(1 for l in L.lines() if l[2] in _MARK)} lines his to confirm, {len(L.QUESTIONS)} for his ruling</summary><ul>{op}</ul><ol>{qs}</ol></details>
    </aside>
'''


def schema_as_built():
    """The page's structured data exactly as page_elopements() writes it: today's, or with a staged switch on, the
    ladder's offers and the cuts. scripts/site/check_elopements_schema.py holds the built page to this."""
    data = schema_elopements()
    if L.on():
        data['offers'] = ladder_schema_offers()
        data['description'] = PACKAGES_LEAD + ' ' + L.fill(L.WORDS['under_cards'][0])
    if A.on():
        data['description'] = A.apply_plain(data['description'])
    return data


import cut_a as CA      # the room's Cut A (branch dark/cut-a): its own switch and hash


def page_elopements():
    # The hero's preloads and picture share one source (build_v2.hero_preload, hero_picture): one file per screen.
    head, gtm = B.head_from('elopements.html', B.hero_preload('aerial-bridge'))
    head = B.set_schema(head, schema_as_built())
    if L.PREVIEW:
        head = head.replace('</head>', '  <meta name="robots" content="noindex, nofollow, noarchive">\n</head>', 1)
    spaces = ''.join(
        f'<figure class="lf-space lf-rise">{B.pic(*_space_pic(title, img, alt), "(min-width: 900px) 33vw, 100vw")}<figcaption>'
        f'<span class="lf-chapter__n">{kicker}</span><h3 class="lf-h3">{title}</h3><p>{words}</p><p class="lf-space__note">{note}</p>{_space_credit(title)}</figcaption></figure>'
        for img, alt, title, kicker, words, note in SPACES)
    packages = ''.join(package(*p) for p in ordered_packages()) + waterfall()
    faq_rows, under, options = FAQ, UNDER_CARDS, (
        ''.join(f'<option value="{slug(p[0])}">{p[0]}</option>' for p in ordered_packages())
        + f'''
                <option value="{slug(WATERFALL_NAME)}" data-list="{WATERFALL_LIST}">{WATERFALL_NAME}</option>''')
    if L.on():
        packages = ''.join(ladder_card(c) for c in L.CARDS)
        under = L.fill(L.WORDS['under_cards'][0])
        options = ''.join(f'<option value="{c["slug"]}">{c["name"]}</option>' for c in L.CARDS)
    faq = ''.join(f'<details class="lf-faq__item"><summary>{q}</summary><p>{a}</p></details>' for q, a in faq_rows)
    body = f'''
{ladder_panel() if L.on() else ''}    <!-- ========== HERO: the aisle ========== -->
    <section class="lf-hero lf-hero--page" aria-label="Elopements">
      <div class="hero__media">{B.hero_picture('aerial-bridge', 'From above: the hundred-foot rope bridge through the canopy at golden hour')}</div>
      <div class="lf-hero__shade"></div>
      <div class="lf-hero__inner">
        <p class="lf-eyebrow">Elopements at Loxley Forest</p>
        <h1 class="lf-h1">Your aisle is a hundred feet long <em>and sixty feet in the air</em></h1>
        <p class="lf-lead">No ballrooms. No banquet chairs. No receiving line. Just two people, an ancient forest, and a ceremony as dramatic as the love that brought you here.</p>
        <div class="lf-actions"><a href="#inquiry" class="lf-btn lf-btn--ghost">Inquire about your date</a><a href="#packages" class="lf-link">See the packages</a></div>
      </div>
    </section>

    <!-- ========== THE AISLE ========== -->
    <section class="lf-sec lf-light lf-center" aria-labelledby="ai-h">
      <div class="lf-wrap">
        <p class="lf-eyebrow lf-rise" id="ai-h">The aisle</p>
        <p class="lf-statement lf-rise">Most elopement venues give you a pretty backdrop. We give you a transformation.</p>
        <div class="lf-body lf-rise">
          <p>Your ceremony begins on solid ground. You walk together toward the rope bridge: a hundred feet of suspended pathway over the forest floor, swaying gently between two ancient white oaks. Every step is a choice. Every step is toward each other. By the time you reach the other side, the ordinary world is behind you, and you're standing in the canopy, sixty feet above the earth, in a place that was built for exactly this moment.</p>
          <p>Say your vows on the deck of a treehouse a family built with their own hands. Exchange rings beside a fire pit set at the four compass points. Let the forest witness it. Let the silence hold it.</p>
        </div>
        <p class="lf-el-coda lf-rise">Then stay the night. <em>Wake up married in the sky.</em></p>{_couple_figure()}
      </div>
    </section>

    <!-- ========== THREE CEREMONY SPACES ========== -->
    <section class="lf-sec lf-dark" aria-labelledby="sp-h">
      <div class="lf-wrap">
        <p class="lf-eyebrow lf-rise">Ceremony spaces</p>
        <h2 class="lf-h2 lf-rise" id="sp-h">Three ways <em>to say forever</em></h2>
        <div class="lf-spaces">{spaces}</div>
      </div>
    </section>

    <!-- ========== PACKAGES ========== -->
    <section class="lf-sec lf-light" id="packages" aria-labelledby="pk-h">
      <div class="lf-wrap">
        <div class="lf-center">
          <p class="lf-eyebrow lf-rise">Elopement packages</p>
          <h2 class="lf-h2 lf-rise" id="pk-h">Four tiers. <em>One unforgettable beginning.</em></h2>
          <p class="lf-lead lf-rise">{PACKAGES_LEAD}</p>
        </div>
        <div class="lf-pkgs">
{packages}        </div>
        <p class="lf-pkgs__small lf-rise">{under}</p>
      </div>
    </section>

{B.REVIEWS}
    <!-- ========== QUESTIONS ========== -->
    <section class="lf-sec lf-light" aria-labelledby="fq-h">
      <div class="lf-wrap lf-faq">
        <p class="lf-eyebrow lf-rise">Questions</p>
        <h2 class="lf-h2 lf-rise" id="fq-h">Everything <em>you're wondering</em></h2>
        <div class="lf-faq__list lf-rise">{faq}</div>
      </div>
    </section>

    <!-- ========== INQUIRY: the Netlify form "elopement-inquiry", kept exactly ========== -->
    <section class="lf-sec lf-parch" id="inquiry" aria-labelledby="iq-h">
      <div class="lf-wrap lf-inq">
        <div class="lf-center">
          <p class="lf-eyebrow lf-rise">Inquire</p>
          <h2 class="lf-h2 lf-rise" id="iq-h">Your marriage deserves a beginning <em>this dramatic</em></h2>
          <p class="lf-lead lf-rise">Tell us your date, your vision, and how many people you're bringing. We'll design the rest.</p>
        </div>

        <div class="lf-inq__wrap lf-rise">
          <form class="lf-form lf-form--light" name="elopement-inquiry" method="POST" data-netlify="true" data-netlify-honeypot="bot-field" action="/success-elopement.html">
            <input type="hidden" name="form-name" value="elopement-inquiry">
            <input type="hidden" name="page" value="/elopements">
            <input type="hidden" name="list" value="">
            <input type="hidden" name="check_in" value="">
            {B.ATTR_FIELDS}
            <p style="display:none;"><label>Don't fill this out: <input name="bot-field"></label></p>

            <div class="lf-form__row">
              <label for="el-names">Your names</label>
              <input type="text" id="el-names" name="names" required>
            </div>

            <div class="lf-form__row">
              <label for="el-email">Email</label>
              <input type="email" id="el-email" name="email" required autocomplete="email">
            </div>

            <div class="lf-form__row">
              <label for="el-phone">Phone</label>
              <input type="tel" id="el-phone" name="phone" autocomplete="tel">
            </div>
{(chr(10) + '            ' + H.form_row('el') + chr(10)) if (H.on() and H.SMS_A) else ''}
            <div class="lf-form__row">
              <label for="el-date">Preferred date or month</label>
              <input type="text" id="el-date" name="preferred_date" placeholder="e.g. May 2027 or 5/12/2027">
            </div>

            <div class="lf-form__row">
              <label for="el-guests">Guest count</label>
              <select id="el-guests" name="guest_count">
                <option value="">Select...</option>
                <option value="just-us">Just us</option>
                <option value="2-6">2 to 6 guests</option>
              </select>
              <p class="lf-form__help">Because Loxley Forest is our home and yours during your stay, all ceremony guests are welcomed as part of your booking party.</p>
            </div>

            <div class="lf-form__row">
              <label for="el-package">Which package interests you?</label>
              <select id="el-package" name="package">
                <option value="">Select...</option>
                {options}
                <option value="not-sure">Not sure yet, help me decide</option>
              </select>
            </div>

            <div class="lf-form__row">
              <label for="el-referral">How did you hear about us?</label>
              <select id="el-referral" name="referral">
                <option value="">Select...</option>
                <option value="instagram">Instagram</option>
                <option value="pinterest">Pinterest</option>
                <option value="google">Google</option>
                <option value="romantic-atlanta">Romantic Atlanta</option>
                <option value="photographer">Photographer Referral</option>
                <option value="the-knot">The Knot</option>
                <option value="ai-assistant">An AI assistant (ChatGPT, Claude, Gemini)</option>
                <option value="friend">Friend / Word of Mouth</option>
                <option value="other">Other</option>
              </select>
            </div>

            <div class="lf-form__row">
              <label for="el-vision">Tell us your vision</label>
              <textarea id="el-vision" name="vision" rows="5" placeholder="Your ceremony style, your must-haves, the feeling you want. We'll design around it."></textarea>
            </div>

            <button type="submit" class="lf-btn lf-btn--forest">Inquire about your date</button>
            <script>
              // The 2027 list follows the package (the Critic, 2026-10-30): picking the waterfall's
              // option sets the hidden "list" field to its data-list; any other pick clears it. It sits
              // inside the form so every page that copies the form (pages/pseo.py) carries it.
              (function(){{
                var form = document.currentScript && document.currentScript.closest('form');
                var pkg = form && form.querySelector('select[name="package"]');
                var list = form && form.querySelector('input[name="list"]');
                if (!pkg || !list) return;
                pkg.addEventListener('change', function(){{
                  var o = pkg.options[pkg.selectedIndex];
                  list.value = (o && o.getAttribute('data-list')) || '';
                }});
              }})();
            </script>
          </form>

          <p class="lf-inq__talk">Prefer to talk? Call us at <a href="tel:+17065024823">706-502-4823</a> or email <a href="mailto:stay@loxleyforest.com">stay@loxleyforest.com</a></p>

          <div id="elopement-success" class="lf-inq__done" role="status" hidden>
            <p>The forest knows you're coming. We'll be in touch soon.</p>
            <p class="lf-inq__sig">Mick &amp; Livy</p>
          </div>
        </div>
      </div>
    </section>
    <script>
      (function(){{
        if (location.search.indexOf('submitted=1') !== -1) {{
          var form = document.querySelector('form[name="elopement-inquiry"]');
          var success = document.getElementById('elopement-success');
          if (form) form.style.display = 'none';
          if (success) success.hidden = false;
        }}
        // The cards' links that name a package (the waterfall banner, and since 2026-11-02 both of
        // Firelight's): the click scrolls to the form (js/global.js) and this picks the package and
        // sets the hidden "list" field to the link's data-list, or clears it for a link with none,
        // as the dropdown does. Without script the links still scroll.
        Array.prototype.forEach.call(document.querySelectorAll('#packages a[data-package]'), function(go){{
          go.addEventListener('click', function(){{
            var form = document.querySelector('form[name="elopement-inquiry"]');
            if (!form) return;
            var list = form.querySelector('input[name="list"]');
            var pkg = form.querySelector('select[name="package"]');
            if (list) list.value = go.getAttribute('data-list') || '';
            if (pkg) pkg.value = go.getAttribute('data-package');
          }});
        }});
      }})();
    </script>

    <!-- ========== THE SMALL PRINT ========== -->
    <section class="lf-el-legal" aria-label="About Loxley Forest elopements">
      <p>Loxley Forest is a luxury treehouse accommodation where couples celebrate life's most meaningful moments: elopements, anniversaries, proposals, and intimate family gatherings, surrounded by 42 acres of mountain forest, 60 feet in the air. Our elopement experience add-ons transform your treehouse stay into something sacred. Simple. Beautiful. Intentional.</p>
    </section>
'''
    if A.on():
        body = A.apply(body)
    if WW.on():
        body = WW.apply_elopements(body)
    body = CA.apply(body)      # Cut A, STAGED (scripts/site/cut_a.py): off, the body comes back as it went in
    return 'elopements.html', head, gtm, body, '/book', False


import hashlib as _hashlib
import json as _json
def firelight_sha256():
    """The Firelight card as built (name, price, lines, note, the weekend price), canonical JSON, for Mick's yes."""
    card = [p for p in PACKAGES if p[0] == FIRELIGHT_NAME][0]
    return _hashlib.sha256(_json.dumps({'card': card, 'weekend': FIRELIGHT_WEEKEND_PRICE}, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()
print(f'firelight card sha256 {firelight_sha256()} (the weekend price ruling of 2026-12-04; dark until his yes)')
print(f"not-included line sha256 {_hashlib.sha256(NOT_INCLUDED.encode('utf-8')).hexdigest()} ({'shown' if SHOW_NOT_INCLUDED else 'off'}; dark until his yes)")

print(L.state())
L.guard()
print(A.state())
print(WW.state())
PAGES = [page_elopements]


def ladder_llms():
    """llms.txt's elopements section, rebuilt from the staged cards, only with the switch (W5). Off, untouched."""
    if not L.on():
        return
    path = os.path.join(B.ROOT, 'llms.txt')
    text = open(path, encoding='utf-8').read()
    open(path, 'w', encoding='utf-8').write(L.llms_section(text))
    print('wrote llms.txt, its elopements section from the staged ladder')


AFTER = [ladder_llms]

CSS = '''
/* TEARDOWN FIX 1 (branch dark/teardown, 2026-12-21): on a phone the hero's one button, "Inquire about your date",
   began 882 px down an 844 px screen, so the first screen of the page the elopement ads land on offered nothing
   to tap. The picture takes less of a phone's first screen on this page (it was 62%), and the button is on it.
   No word and no picture changes. */
@media (max-width: 767px) and (orientation: portrait) {
  .v2[data-lf-path="/elopements"] .lf-hero .hero__media { height: 42svh; min-height: 300px; }
}
.lf-el-coda { margin: 34px auto 0; font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 300; font-size: clamp(1.6rem, 5vw, 2.2rem); line-height: 1.3; color: var(--forest-deep); }

.lf-spaces { display: grid; gap: 48px; margin-top: 44px; }
.lf-space { margin: 0; }
.lf-space img { width: 100%; aspect-ratio: 4 / 3; object-fit: cover; }
.lf-space figcaption { padding-top: 18px; }
.lf-space .lf-h3 { color: var(--on-dark); }
.lf-space p { margin: 8px 0 0; color: var(--on-dark-muted); font-size: 1.12rem; line-height: 1.6; }
.lf-space .lf-space__note { margin-top: 12px; font-family: 'Montserrat', sans-serif; font-size: 0.75rem; letter-spacing: 0.12em; text-transform: uppercase; }
@media (min-width: 900px) { .lf-spaces { grid-template-columns: repeat(3, 1fr); gap: 32px; margin-top: 56px; } .lf-space img { aspect-ratio: 4 / 5; } }

.lf-pkgs { display: grid; gap: 22px; margin-top: 48px; }
.lf-pkg { position: relative; background: var(--cream, #fff); border: 1px solid rgba(61, 50, 40, 0.14); padding: 34px 26px 28px; display: flex; flex-direction: column; }
.lf-pkg--featured { background: var(--forest-deep); color: var(--on-dark); border-color: var(--forest-deep); }
.lf-pkg--featured .lf-pkg__lead, .lf-pkg--featured .lf-pkg__note { color: var(--on-dark-muted); }
.lf-pkg--featured .lf-acorns b, .lf-pkg--featured .lf-pkg__name { color: var(--on-dark); }
.lf-pkg--featured .lf-pkg__gift { color: var(--on-dark); border-top-color: rgba(247, 243, 237, 0.24); }
.lf-pkg__name { font-size: 2.2rem; color: var(--forest-deep); }
.lf-pkg__price { margin: 14px 0 0; font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 300; font-size: 2.4rem; line-height: 1; font-variant-numeric: lining-nums; }
.lf-pkg__price span { display: block; margin-top: 8px; font-family: 'Montserrat', sans-serif; font-weight: 500; font-size: 0.6875rem; letter-spacing: 0.2em; text-transform: uppercase; opacity: 0.75; }
.lf-pkg__when { margin: 18px 0 0; font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-size: 1.35rem; line-height: 1.3; }
.lf-pkg__gift { margin: 20px 0 0; padding-top: 16px; border-top: 1px solid rgba(61, 50, 40, 0.16); font-size: 1.05rem; line-height: 1.55; }
.lf-pkg__not { margin: 12px 0 0; font-size: 0.95rem; line-height: 1.5; color: var(--stone, #6b6357); }
.lf-pkg--featured .lf-pkg__not { color: rgba(247, 243, 237, 0.78); }
.lf-pkg__lead { margin: 24px 0 0; font-family: 'Montserrat', sans-serif; font-size: 0.75rem; letter-spacing: 0.1em; text-transform: uppercase; color: var(--stone); }
.lf-pkg__list { margin-top: 18px; gap: 10px; }
.lf-pkg__list li { font-size: 1.08rem; }
.lf-pkg__lead + .lf-pkg__list { margin-top: 14px; }
.lf-pkg__note { margin: 18px 0 0; font-size: 1rem; font-style: italic; color: var(--stone); }
.lf-pkg__go { margin-top: auto; padding-top: 22px; align-self: flex-start; }
/* A card with two links (Firelight, 2026-11-02): the second sits under the first. */
.lf-pkg__go + .lf-pkg__go { margin-top: 0; padding-top: 14px; }
@media (min-width: 900px) { .lf-pkgs { grid-template-columns: repeat(2, 1fr); align-items: stretch; max-width: 60rem; margin-left: auto; margin-right: auto; margin-top: 64px; } .lf-pkg { padding: 40px 32px 32px; } }
/* The waterfall card, shadowed (Mick, 2026-10-30): a darker ground, the photograph desaturated under a
   veil, every word in stone; the banner alone at full strength. Colours, not opacity, do the dimming,
   so the words keep their contrast (stone on the card's ground is above 4.5:1). */
.lf-pkg--soon { padding-top: 0; overflow: hidden; background: linear-gradient(180deg, var(--parchment), #e7e1d6); color: var(--stone); }
.lf-pkg--soon .lf-pkg__name, .lf-pkg--soon .lf-pkg__price, .lf-pkg--soon .lf-pkg__lead, .lf-pkg--soon .lf-pkg__note, .lf-pkg--soon .lf-pkg__gift, .lf-pkg--soon .lf-acorns b { color: var(--stone); }
.lf-pkg--soon .lf-pkg__shade { display: flex; flex-direction: column; }
.lf-pkg__photo { position: relative; margin: 0 -26px 28px; }
.lf-pkg__img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 10; object-fit: cover; filter: saturate(0.5) brightness(0.78); }
.lf-pkg__photo::after { content: ''; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(20, 36, 24, 0.1), rgba(20, 36, 24, 0.55)); pointer-events: none; }
.lf-pkg__tag { position: absolute; left: 22px; bottom: 16px; z-index: 1; font-family: 'Montserrat', sans-serif; font-weight: 500; font-size: 0.6875rem; letter-spacing: 0.2em; text-transform: uppercase; color: var(--on-dark); }
.lf-pkg__list-go { display: block; margin: auto -26px -28px; padding: 20px 22px; background: var(--forest-deep); color: var(--linen); text-align: center; text-decoration: none; font-family: 'Montserrat', sans-serif; font-weight: 500; font-size: 0.8125rem; letter-spacing: 0.16em; text-transform: uppercase; }
.lf-pkg--soon .lf-pkg__shade + .lf-pkg__list-go { margin-top: 26px; }
.lf-pkg__list-go:hover { opacity: 0.92; }
.lf-pkg__list-go:focus-visible { outline: 2px solid var(--forest-deep); outline-offset: 3px; }
@media (min-width: 900px) { .lf-pkg--soon { padding-top: 0; } .lf-pkg__photo { margin: 0 -32px 30px; } .lf-pkg__list-go { margin: 26px -32px -32px; } .lf-pkg--soon .lf-pkg__shade { flex: 1; } }
.lf-pkgs__small { max-width: 40rem; margin: 36px auto 0; text-align: center; font-size: 1.05rem; color: var(--stone); }

.lf-faq { max-width: 820px; }
.lf-faq__list { margin-top: 36px; border-top: 1px solid rgba(61, 50, 40, 0.18); }
.lf-faq__item { border-bottom: 1px solid rgba(61, 50, 40, 0.18); }
.lf-faq__item summary { list-style: none; cursor: pointer; display: flex; justify-content: space-between; align-items: center; gap: 20px; min-height: 64px; padding: 14px 0; font-family: 'Cormorant Garamond', Georgia, serif; font-size: 1.5rem; line-height: 1.25; color: var(--forest-deep); }
.lf-faq__item summary::-webkit-details-marker { display: none; }
.lf-faq__item summary::after { content: '+'; flex: none; font-family: 'Montserrat', sans-serif; font-weight: 300; font-size: 1.5rem; color: var(--stone); transition: transform 0.25s var(--ease-natural); }
.lf-faq__item[open] summary::after { transform: rotate(45deg); }
.lf-faq__item summary:focus-visible { outline: 2px solid var(--forest-deep); outline-offset: 4px; }
.lf-faq__item p { margin: 0 0 22px; font-size: 1.12rem; line-height: 1.7; color: var(--stone); max-width: var(--measure); }

.lf-inq__wrap { max-width: 640px; margin: 44px auto 0; }
.lf-form { display: grid; gap: 22px; }
.lf-form__row { display: grid; gap: 8px; }
.lf-form label { font-family: 'Montserrat', sans-serif; font-weight: 500; font-size: 0.75rem; letter-spacing: 0.14em; text-transform: uppercase; color: var(--forest-deep); }
.lf-form input, .lf-form select, .lf-form textarea {
  width: 100%; min-height: 52px; padding: 12px 14px; border: 1px solid rgba(61, 50, 40, 0.3); border-radius: 0;
  background: var(--linen); color: var(--bark); font: 400 1.15rem 'Cormorant Garamond', Georgia, serif; -webkit-appearance: none; appearance: none;
}
.lf-form select { background-image: linear-gradient(45deg, transparent 50%, var(--stone) 50%), linear-gradient(135deg, var(--stone) 50%, transparent 50%); background-position: calc(100% - 20px) 50%, calc(100% - 14px) 50%; background-size: 6px 6px; background-repeat: no-repeat; padding-right: 40px; }
.lf-form textarea { min-height: 140px; resize: vertical; }
.lf-form input::placeholder, .lf-form textarea::placeholder { color: var(--stone); opacity: 0.8; }
.lf-form input:focus-visible, .lf-form select:focus-visible, .lf-form textarea:focus-visible { outline: 2px solid var(--forest-deep); outline-offset: 2px; }
/* The inquiry form sits on a light ground. faq.py's dark-ground form shares the .lf-form selectors
   and comes later in v2-pages.css, so it won there and the typed words went pale; the modifier puts
   the light form back (dark words on linen). The same rules ride on branch proposals (8feb5c7). */
.lf-form.lf-form--light label { margin-top: 0; color: var(--forest-deep); }
.lf-form.lf-form--light input[type], .lf-form.lf-form--light select[name], .lf-form.lf-form--light textarea[name] { border-color: rgba(61, 50, 40, 0.3); background: var(--linen); color: var(--bark); }
.lf-form.lf-form--light input[type]:focus-visible, .lf-form.lf-form--light select[name]:focus-visible, .lf-form.lf-form--light textarea[name]:focus-visible { outline-color: var(--forest-deep); }
.lf-form__help { margin: 4px 0 0; font-size: 1rem; font-style: italic; line-height: 1.55; color: var(--stone); }
.lf-btn--forest { background: var(--forest-deep); border-color: var(--forest-deep); color: var(--linen); width: 100%; cursor: pointer; }
.lf-btn--forest:hover { background: var(--forest-deep); opacity: 0.92; }
.lf-btn--forest:focus-visible { outline: 2px solid var(--forest-deep); outline-offset: 3px; }
.lf-inq__talk { margin: 26px 0 0; text-align: center; font-size: 1.1rem; color: var(--stone); }
.lf-inq__talk a { color: var(--forest-deep); }
.lf-inq__done { margin-top: 10px; text-align: center; font-family: 'Cormorant Garamond', Georgia, serif; font-size: 1.7rem; line-height: 1.35; color: var(--forest-deep); }
.lf-inq__done p { margin: 0; }
.lf-inq__sig { margin-top: 12px !important; font-style: italic; font-size: 1.3rem; color: var(--stone); }

.lf-el-legal { background: var(--parchment); padding: 0 var(--pad-x) 64px; }
.lf-el-legal p { max-width: 46rem; margin: 0 auto; padding-top: 28px; border-top: 1px solid rgba(61, 50, 40, 0.16); text-align: center; font-size: 0.95rem; line-height: 1.6; color: var(--stone); }
''' + (A.CSS if A.on() else '') + (_PX_CSS if PX.on() else '')

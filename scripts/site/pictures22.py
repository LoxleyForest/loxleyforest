"""The quick picture swaps of Dec 22, STAGED, under ONE hash. Branch dark/pictures.

Mick's directive of 2026-12-22, by the Chief (chief docs/routes/loxleyforest/2026-12-22-pictures-polish-gift.md,
item 1): "Pull from Google Drive now (stop waiting on my phone)"; "Never ship the flat narrow bed snapshot or the
big blank CSS gap under 'Where it happens.'"; quick wins only, no redesign before Christmas.

DARK: nothing is written into any page until APPROVED_SHA256 names sha256(), Mick's own yes, or
LF_PREVIEW_PICTURES=1 is set at build for a private preview copy. Off (every committed build), every built page is
main's byte for byte; only the new picture files sit in images/v2/, linked from nowhere.

THE FRAMES are his own or cleared, and hold no person: his lantern-lit Fire Circle of Dec 12 (chief media
loxley-picks/9-fire-circle-dressed-dec-12/, cut on the held branch `presentation` and lifted from it, not cut
again), his dressed bridge of Dec 16 (chief media mick-own/2026-12-16-bridge-dressed-02-aisle-straight-on.jpg,
cut here with v2img.py), and the plain room by day from Romantic Atlanta's summer shoot (all rights his). Dressed
ceremony frames go on ELOPEMENT pages only (his rule of Dec 17): every slot here is on /elopements or in the photo
sets of the elopement offer's page and /your-day.

Each ALT is a plain sentence saying what the picture shows: no person, no town, no fire called the guest's. Two were
written for the `presentation` branch and are carried from it; one (the bridge) is new. All are the seat's own
sentences and so are his to confirm; they are inside the hash.

THE GAP under "Where it happens" was never a gap in the layout: the four photographs loaded only as they scrolled
into view, so a picture of the whole page taken at once showed blank blocks. On this switch the set loads at once.

SLOTS 1 AND 4 (the top of /elopements; a couple) WAIT for the Dec 12 photographer's delivered set (credit Amber
Palmer; the couple's written yes is in, his word of Dec 22; no name of theirs anywhere). Nothing is swapped there.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-22-pictures-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_PICTURES') == '1'
APPROVED_SHA256 = 'b42239eeab6b8e05cc26f63e21976c4c8de5a73d48ef85e9402b0e7855451d3d'   # Mick's own yes names the hash the build prints

# slot: (where a visitor meets it, the picture today, the new picture, its alt)
SWAPS = {
    'elopements-fire-circle': ('/elopements, "Three ways to say forever", the Fire Circle card', 'img_1717', 'pk-fire-dressed-1',
                               'The stone Fire Circle at dusk: lanterns lit on cut stumps, greenery around the ring, a wreath strung with small lights'),
    'elopements-rope-bridge': ('/elopements, "Three ways to say forever", the Rope Bridge card', 'eq3a0154', 'pk-bridge-dressed-aisle',
                               'The rope bridge dressed as an aisle: white drapes and greenery at its posts, the planks running out through the trees'),
    'offer-fire-circle': ('the elopement offer\'s page and /your-day, "Where it happens", the first picture for The Vow and Firelight', 'img_1717', 'pk-fire-dressed-2',
                          'The Fire Circle at dusk from a step back, lanterns glowing on stumps along its edge and a lit wreath behind'),
    'offer-room': ('the elopement offer\'s page and /your-day, "Where it happens", the last picture of every package', 'ra-room', 'pk-room-day-wide',
                   'The bed under the canvas peak, triangle windows full of sunlit oaks'),
}
EAGER = True   # the "Where it happens" set loads at once (on the same switch)

# HIS PICK, A or B, for the two Fire Circle slots (the Chief, Dec 22: the lit wreath reads as the holidays, and he
# said to skip Christmas-specific frames for evergreen slots). A is the frame in SWAPS above; B is below. The pick
# is inside the hash: a changed pick is a new hash.
# HIS PICKS (Mick, 2026-12-22, 6:51 PM, by the Chief): "Fire Circle card: A", "\"Where it happens\" set: B",
# "Rope Bridge card: B (dusk, lights and the tent)", "Couple frame: 2 (the kiss at the circle)".
PICK = {'elopements-fire-circle': 'A', 'offer-fire-circle': 'B', 'elopements-rope-bridge': 'B'}
if PREVIEW and os.environ.get('LF_PREVIEW_PICK'):   # a private preview of another pick, e.g. LF_PREVIEW_PICK=BBA: the Fire Circle card, the set's Fire Circle, the Rope Bridge card
    _p = os.environ['LF_PREVIEW_PICK']
    assert len(_p) in (3, 4) and set(_p[:3]) <= set('ABC') and _p[1] != 'C' and _p[3:] in ('', '-', '2', '3', '4'), 'LF_PREVIEW_PICK: three letters (A, B or C; the set\'s is A or B), then the couple\'s frame (2, 3, 4) or nothing'
    PICK = {'elopements-fire-circle': _p[0], 'offer-fire-circle': _p[1], 'elopements-rope-bridge': _p[2]}
    _COUPLE_PREVIEW = _p[3:] if _p[3:] in ('2', '3', '4') else None
OPTION_B = {
    'elopements-fire-circle': ('pk-fire-dressed-5', 'Lit lanterns on cut stumps with greenery along the edge of the Fire Circle, bare winter woods behind'),
    'offer-fire-circle': ('pk-fire-dressed-8', 'Three lit lanterns on cut stumps among pine and magnolia leaves'),
    # Romantic Atlanta's fall shoot (all rights his), the drone frame at dusk, cut tall here from the original so the card holds both the bridge and the treehouse.
    'elopements-rope-bridge': ('pk-dusk-bridge-tall', 'On the rope bridge at dusk, the lit rails leading to the glowing treehouse'),
}
# OPTION C, and SLOT 4: the Dec 12 wedding, photographed by Amber Palmer (chief media amber-palmer-dec-12/, brought to
# the workshop by the Chief on Dec 22). The couple's written yes for website use is in (Mick, Dec 22; he holds the
# writing). NO NAME OF THEIRS is in a file name, an alt or a caption. Her credit shows on every use. The files are
# small copies, 1,206 pixels on the long side: enough for a card or one picture 600 wide, NOT for a hero.
CREDIT = 'Photograph: Amber Palmer'     # the label "Photograph:" is the seat's; her name is hers
OPTION_C = {
    'elopements-fire-circle': ('ap-dec12-fire-circle', 'A couple kiss, seated on the stone edge of the Fire Circle, lanterns lit on stumps beside them'),
    'elopements-rope-bridge': ('ap-dec12-rope-bridge', 'A couple stand close on the rope bridge, a bouquet between them'),
}
# SLOT 4, the couple: one picture, 600 wide, at the foot of "The aisle" on /elopements, under "Then stay the night.
# Wake up married in the sky." and above "Three ways to say forever" (the seat's proposal; where it sits is his).
# None staged until he picks a frame. A frame serves one place: the same frame may not be a card's C and slot 4.
COUPLE = globals().get('_COUPLE_PREVIEW', '2')       # his pick: frame 2, the kiss at the circle (None, '2', '3' or '4'; a preview may name another)
COUPLE_FRAMES = {
    '2': ('ap-dec12-fire-circle', OPTION_C['elopements-fire-circle'][1]),
    '3': ('ap-dec12-bridge-end', 'A couple at the end of the rope bridge, holding a bouquet, the forest behind them'),
    '4': ('ap-dec12-rope-bridge', OPTION_C['elopements-rope-bridge'][1]),
}
OPTION_NOTES = {
    'elopements-fire-circle': 'A: the whole circle at dusk, lanterns and a wreath lit with small lights; the card\'s tall shape cuts the lanterns at the sides and leaves the unlit pit and gravel two thirds of the picture. '
                              'B: a tall frame by day, so the card holds all of it: three lit lanterns on stumps down the circle\'s edge with magnolia and pine, the ring at the right; a plain green wreath with no lights sits small at the back; the woods are bare. '
                              'C: the Dec 12 couple kissing, seated on the circle\'s stone edge, lanterns lit beside them, credited; a real couple in the place, by day.',
    'offer-fire-circle': 'A: the whole circle at dusk from a step back, the lit wreath in the middle. B: a close frame of three lit lanterns on stumps among pine and magnolia; the ring itself is not in it, and a few of the wreath\'s small lights show in the top left corner. '
                         'No wide frame of the whole circle at dusk exists without the lit wreath: every one he took that evening has it.',
    'elopements-rope-bridge': 'A: his own frame of Dec 16, the bridge dressed as an aisle, by day in winter: a hard blue sky and bare trees, so the row of three cards turns grey beside the green Sky Deck. '
                              'B: Romantic Atlanta\'s fall frame at dusk: the lit rails running to the glowing treehouse, as today\'s picture shows the treehouse at the far end. The bridge is not dressed in it. '
                              'C: the Dec 12 couple standing close on the bridge with the bouquet, credited; they stand right of the middle and the card\'s tall cut keeps them. '
                              'One more frame exists if he wants it: the summer shoot\'s lit bridge at dusk on foot, straight down the planks (already cut as pk-lit-bridge on the held branch).',
}

WAITING = [
    'Slot 1, the top of /elopements: waits for the Dec 12 photographer\'s delivered set. The live picture (the bridge from above at golden hour) stays.',
    'The photographer\'s full-size files: the frames here are small copies. With the originals, slot 1 can be filled and the cards\' C options sharpen.',
]
HIS_TO_RULE = [
    'Every alt here is the seat\'s own sentence, and so is the label "Photograph:" before the photographer\'s name. Strike or change any; the hash moves.',
    'THE DEC 12 FRAMES show the couple\'s faces. Their written yes for website use is his word of Dec 22. The officiant stands behind them in the kiss at the vows (frame 01), a third person with no yes on record: that frame is NOT used. The bouquet is the florist\'s work (his rule of Dec 17: paid vendor work in a frame needs nobody\'s yes).',
    'THE ROPE BRIDGE CARD, A OR B: his dressed aisle by day, or the lit bridge at dusk. THE ROOM: nothing in either shoot beats the frame staged (the plain room by day, the summer shoot\'s strongest interior); every interior in the fall shoot is dressed for Christmas, and two show a hand. Its one near equal is the same room at golden hour, which is already the home page\'s room picture.',
    'HIS PICKS ARE STAGED (Dec 22): the Fire Circle card keeps A (the whole circle at dusk, the wreath lit), the "Where it happens" set takes B (three lanterns close), the Rope Bridge card takes B (the lit bridge at dusk and the treehouse), and the couple\'s picture is frame 2. A changed pick is a new hash; `pictures22.py --hashes` prints every one.',
    'The old fire pit picture (img_1717) also stands on /experiences (chapter five, Fireside Cooking), /gallery and two landing-page blocks. Those are stay pages, where a dressed frame may not go (his rule), so they are NOT touched here; what they carry instead is his to say.',
    'The narrow room picture (ra-room) also stands on the home page\'s stay block (build_v2.py line 928). Not touched here: it is not an elopement slot and was not named.',
    'The bridge card\'s new picture is tall (3 by 4); the card crops it as it crops every picture there.',
    'Seen while taking these pictures, for after the launch, NOT touched: on a desk screen the live "Rather talk it through?" card sits fixed at the bottom right once a visitor has scrolled, and at 1280 wide it covers the third ceremony card\'s title until it is closed. The pictures for this page are taken with that card put away.',
]


def sha256():
    held = {'swaps': {k: [v[1]] + (list(OPTION_B[k]) if PICK.get(k) == 'B' else list(OPTION_C[k]) + [CREDIT] if PICK.get(k) == 'C' else list(v[2:])) for k, v in SWAPS.items()}, 'eager': EAGER}
    if COUPLE:
        held['couple'] = list(COUPLE_FRAMES[COUPLE]) + [CREDIT]      # absent while no frame is picked, so the earlier hashes stand
    return hashlib.sha256(json.dumps(held, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return approved() or PREVIEW


def pick(slot, name, alt):
    """The picture and alt for a slot: the new ones when on and the slot still holds the picture this swap was made for."""
    where, old, new, new_alt = SWAPS[slot]
    if PICK.get(slot) == 'B':
        new, new_alt = OPTION_B[slot]
    if PICK.get(slot) == 'C':
        new, new_alt = OPTION_C[slot]
    if not on():
        return name, alt
    if name != old:
        raise SystemExit(f'PICTURES: slot {slot} no longer holds {old} (it holds {name}); the swap was approved against {old}')
    if not os.path.exists(os.path.join(ROOT, 'images', 'v2', new + '-800.webp')):
        raise SystemExit(f'PICTURES: images/v2/{new}-800.webp is missing')
    return new, new_alt


def credit(slot):
    """The credit line under a card whose picked picture is the photographer's, else ''."""
    return CREDIT if on() and PICK.get(slot) == 'C' else ''


def couple():
    """Slot 4: (file name, alt, credit) when on and a frame is picked, else None."""
    if not on() or not COUPLE:
        return None
    name, alt = COUPLE_FRAMES[COUPLE]
    used = [OPTION_C[s][0] for s in OPTION_C if PICK.get(s) == 'C']
    if name in used:
        raise SystemExit(f'PICTURES: {name} is picked for a card and for slot 4; a frame serves one place')
    return name, alt, CREDIT


def eager():
    return on() and EAGER


def hash_page():
    L = ['# The quick picture swaps of Dec 22 · the one hash page · for Mick\'s own yes', '',
         f'Branch dark/pictures. Nothing here is live. **The hash: `{sha256()}`.** One word strikes any swap.', '',
         'YOUR PICKS of Dec 22 are staged: Fire Circle card A, "Where it happens" set B, Rope Bridge card B, couple frame 2. The hash above is for exactly these.', '',
         'Four pictures change and one is added, on elopement pages only, and the four photographs under "Where it happens" load at once so no blank block shows. '
         'Every frame is yours or cleared. One holds people: the Dec 12 couple, in the added picture, with the photographer\'s credit under it; their written yes for website use is your word of Dec 22, and no name of theirs is anywhere. '
         'The one sentence a visitor reads that is new is that credit, "' + CREDIT + '"; each picture\'s alt (the sentence a screen reader says) is below.', '']
    for slot, (where, old, new, alt) in SWAPS.items():
        L += [f'## {where}', '', f'- today: `images/v2/{old}-800.webp`']
        if slot in OPTION_B:
            b, b_alt = OPTION_B[slot]
            L += [f'- **A**{" (staged now)" if PICK[slot] == "A" else ""}: `images/v2/{new}-800.webp`, its alt: "{alt}"   ← THE SEAT\'S SENTENCE, his to confirm',
                  f'- **B**{" (staged now)" if PICK[slot] == "B" else ""}: `images/v2/{b}-800.webp`, its alt: "{b_alt}"   ← THE SEAT\'S SENTENCE, his to confirm',
                  ]
            if slot in OPTION_C:
                c, c_alt = OPTION_C[slot]
                L += [f'- **C**{" (staged now)" if PICK[slot] == "C" else ""}: `images/v2/{c}-800.webp`, the Dec 12 wedding, with "{CREDIT}" under the card; its alt: "{c_alt}"   ← THE SEAT\'S SENTENCE, his to confirm']
            L += [f'- HIS PICK. {OPTION_NOTES[slot]}', f'- side by side: `tmp/pictures/{slot}-options.png` in the worktree', '']
        else:
            L += [f'- staged: `images/v2/{new}-800.webp`', f'- its alt: "{alt}"   ← THE SEAT\'S SENTENCE, his to confirm', '']
    L += ['## Slot 4, the couple: a new picture on /elopements (your pick: frame ' + str(COUPLE) + ')', '',
          'Where (the seat\'s proposal): at the foot of "The aisle", under "Then stay the night. Wake up married in the sky." and above "Three ways to say forever", one picture 600 wide, with "' + CREDIT + '" under it.', '']
    L += [f'- **frame {k}**{" (staged now)" if COUPLE == k else ""}: `images/v2/{n}-800.webp`, its alt: "{a}"   ← THE SEAT\'S SENTENCE, his to confirm' for k, (n, a) in COUPLE_FRAMES.items()]
    L += ['- The pixels: her files here are small copies, 1,206 across. That holds for one picture 600 wide and for a card; on a sharp desk screen a card\'s tall cut of a wide frame is a little soft (about 600 of her pixels across a card 380 wide). Not enough for the page\'s top.',
          '- side by side: `tmp/pictures/couple-options.png` in the worktree', '',
          '## Waiting, nothing swapped', ''] + [f'- {x}' for x in WAITING] + ['', '## For his ruling, in one pass', '']
    L += [f'{i}. {q}' for i, q in enumerate(HIS_TO_RULE, 1)]
    L += ['', f'The hash, again: {sha256()}']
    return '\n'.join(L) + '\n'


def state():
    return f'pictures of Dec 22: sha256 {sha256()} ({"ON" if on() else "off: every page is main\'s"}{", preview" if PREVIEW else ""}; {len(SWAPS)} swaps, 2 slots waiting)'


if __name__ == '__main__':
    if '--hashes' in sys.argv:      # the hash of every pick: the Fire Circle card, the set's Fire Circle, the Rope Bridge card, then the couple's frame or -
        import itertools
        for f, o, b, c in itertools.product('ABC', 'AB', 'ABC', ('-', '2', '3', '4')):
            PICK.update({'elopements-fire-circle': f, 'offer-fire-circle': o, 'elopements-rope-bridge': b})
            globals()['COUPLE'] = None if c == '-' else c
            if c != '-' and COUPLE_FRAMES[c][0] in [OPTION_C[x][0] for x in OPTION_C if PICK[x] == 'C']:
                continue                      # a frame serves one place
            print(f, o, b, c, sha256())
        sys.exit(0)
    if '--page' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
        print('wrote', os.path.relpath(HASH_PAGE, ROOT))
    print(state())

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
APPROVED_SHA256 = None   # Mick's own yes names the hash the build prints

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
PICK = {'elopements-fire-circle': 'A', 'offer-fire-circle': 'A', 'elopements-rope-bridge': 'A'}
if PREVIEW and os.environ.get('LF_PREVIEW_PICK'):   # a private preview of another pick, e.g. LF_PREVIEW_PICK=BBA: the Fire Circle card, the set's Fire Circle, the Rope Bridge card
    _p = os.environ['LF_PREVIEW_PICK']
    assert len(_p) == 3 and set(_p) <= set('AB'), 'LF_PREVIEW_PICK is three letters, each A or B'
    PICK = {'elopements-fire-circle': _p[0], 'offer-fire-circle': _p[1], 'elopements-rope-bridge': _p[2]}
OPTION_B = {
    'elopements-fire-circle': ('pk-fire-dressed-5', 'Lit lanterns on cut stumps with greenery along the edge of the Fire Circle, bare winter woods behind'),
    'offer-fire-circle': ('pk-fire-dressed-8', 'Three lit lanterns on cut stumps among pine and magnolia leaves'),
    # Romantic Atlanta's fall shoot (all rights his), the drone frame at dusk, cut tall here from the original so the card holds both the bridge and the treehouse.
    'elopements-rope-bridge': ('pk-dusk-bridge-tall', 'On the rope bridge at dusk, the lit rails leading to the glowing treehouse'),
}
OPTION_NOTES = {
    'elopements-fire-circle': 'A: the whole circle at dusk, lanterns and a wreath lit with small lights; the card\'s tall shape cuts the lanterns at the sides and leaves the unlit pit and gravel two thirds of the picture. '
                              'B: a tall frame by day, so the card holds all of it: three lit lanterns on stumps down the circle\'s edge with magnolia and pine, the ring at the right; a plain green wreath with no lights sits small at the back; the woods are bare.',
    'offer-fire-circle': 'A: the whole circle at dusk from a step back, the lit wreath in the middle. B: a close frame of three lit lanterns on stumps among pine and magnolia; the ring itself is not in it, and a few of the wreath\'s small lights show in the top left corner. '
                         'No wide frame of the whole circle at dusk exists without the lit wreath: every one he took that evening has it.',
    'elopements-rope-bridge': 'A: his own frame of Dec 16, the bridge dressed as an aisle, by day in winter: a hard blue sky and bare trees, so the row of three cards turns grey beside the green Sky Deck. '
                              'B: Romantic Atlanta\'s fall frame at dusk: the lit rails running to the glowing treehouse, as today\'s picture shows the treehouse at the far end. The bridge is not dressed in it. '
                              'A third frame exists if he wants it: the summer shoot\'s lit bridge at dusk on foot, straight down the planks (already cut as pk-lit-bridge on the held branch).',
}

WAITING = [
    'Slot 1, the top of /elopements: waits for the Dec 12 photographer\'s delivered set. The live picture (the bridge from above at golden hour) stays.',
    'Slot 4, a couple on /elopements: waits for the same set. The page has no place for a couple today; where it goes is his to say when the frames are in.',
]
HIS_TO_RULE = [
    'The four alts are the seat\'s own sentences. Strike or change any; the hash moves.',
    'THE ROPE BRIDGE CARD, A OR B: his dressed aisle by day, or the lit bridge at dusk. THE ROOM: nothing in either shoot beats the frame staged (the plain room by day, the summer shoot\'s strongest interior); every interior in the fall shoot is dressed for Christmas, and two show a hand. Its one near equal is the same room at golden hour, which is already the home page\'s room picture.',
    'THE FIRE CIRCLE, A OR B, in both places above. The Chief\'s read: the wreath lit with small lights reads as the holidays, and he said to skip Christmas-specific frames for evergreen slots. The hash printed here is for the picks staged now (A everywhere); each other pick has its own hash, which the seat sends the hour he picks.',
    'The old fire pit picture (img_1717) also stands on /experiences (chapter five, Fireside Cooking), /gallery and two landing-page blocks. Those are stay pages, where a dressed frame may not go (his rule), so they are NOT touched here; what they carry instead is his to say.',
    'The narrow room picture (ra-room) also stands on the home page\'s stay block (build_v2.py line 928). Not touched here: it is not an elopement slot and was not named.',
    'The bridge card\'s new picture is tall (3 by 4); the card crops it as it crops every picture there.',
    'Seen while taking these pictures, for after the launch, NOT touched: on a desk screen the live "Rather talk it through?" card sits fixed at the bottom right once a visitor has scrolled, and at 1280 wide it covers the third ceremony card\'s title until it is closed. The pictures for this page are taken with that card put away.',
]


def sha256():
    held = {'swaps': {k: [v[1]] + (list(OPTION_B[k]) if PICK.get(k) == 'B' else list(v[2:])) for k, v in SWAPS.items()}, 'eager': EAGER}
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
    if not on():
        return name, alt
    if name != old:
        raise SystemExit(f'PICTURES: slot {slot} no longer holds {old} (it holds {name}); the swap was approved against {old}')
    if not os.path.exists(os.path.join(ROOT, 'images', 'v2', new + '-800.webp')):
        raise SystemExit(f'PICTURES: images/v2/{new}-800.webp is missing')
    return new, new_alt


def eager():
    return on() and EAGER


def hash_page():
    L = ['# The quick picture swaps of Dec 22 · the one hash page · for Mick\'s own yes', '',
         f'Branch dark/pictures. Nothing here is live. **The hash: `{sha256()}`.** One word strikes any swap.', '',
         'Four pictures change, on elopement pages only, and the four photographs under "Where it happens" load at once so no blank block shows. '
         'Every frame is yours or cleared, and none holds a person. No sentence a visitor reads changes; each picture\'s alt (the sentence a screen reader says) is below.', '']
    for slot, (where, old, new, alt) in SWAPS.items():
        L += [f'## {where}', '', f'- today: `images/v2/{old}-800.webp`']
        if slot in OPTION_B:
            b, b_alt = OPTION_B[slot]
            L += [f'- **A**{" (staged now)" if PICK[slot] == "A" else ""}: `images/v2/{new}-800.webp`, its alt: "{alt}"   ← THE SEAT\'S SENTENCE, his to confirm',
                  f'- **B**{" (staged now)" if PICK[slot] == "B" else ""}: `images/v2/{b}-800.webp`, its alt: "{b_alt}"   ← THE SEAT\'S SENTENCE, his to confirm',
                  f'- HIS PICK, A or B. {OPTION_NOTES[slot]}', f'- side by side: `tmp/pictures/{slot}-A-and-B.png` in the worktree', '']
        else:
            L += [f'- staged: `images/v2/{new}-800.webp`', f'- its alt: "{alt}"   ← THE SEAT\'S SENTENCE, his to confirm', '']
    L += ['## Waiting, nothing swapped', ''] + [f'- {x}' for x in WAITING] + ['', '## For his ruling, in one pass', '']
    L += [f'{i}. {q}' for i, q in enumerate(HIS_TO_RULE, 1)]
    L += ['', f'The hash, again: {sha256()}']
    return '\n'.join(L) + '\n'


def state():
    return f'pictures of Dec 22: sha256 {sha256()} ({"ON" if on() else "off: every page is main\'s"}{", preview" if PREVIEW else ""}; {len(SWAPS)} swaps, 2 slots waiting)'


if __name__ == '__main__':
    if '--page' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
        print('wrote', os.path.relpath(HASH_PAGE, ROOT))
    print(state())

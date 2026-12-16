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


# ---- A. /elopements: the pictures
A_HERO = ('pk-dusk-bridge', 'On the rope bridge at dusk, the lit rails leading to the glowing treehouse', '55% 50%')        # A1
A_SHARE = 'images/v2/pk-dusk-bridge-share.jpg'                                                                             # A2, 1200 x 630
A_SPACES = {                                                                                                               # A3 to A5, by the card's title
    'The Rope Bridge': ('pk-bridge-summer', 'Straight down the rope bridge through summer green, the canvas peak waiting at the far end', '50% 45%'),
    # A4 may change to one of Mick's own Dec 12 lantern frames if he says the circle is dressed so for every couple
    # (the Chief, 2026-12-16): a one-file swap, this line.
    'The Fire Circle': ('pk-fire-circle-chairs', 'Two chairs before a fire in the stone Fire Circle, fall color all around', '50% 62%'),
    'The Sky Deck': ('pk-sky-deck-blue-hour', 'Two chairs on the Sky Deck at blue hour, the canvas window glowing, the lit bridge beyond', '50% 58%'),
}
A_ROOM = ('pk-room-day', 'The room by day: the queen bed, the ring chandelier, triangle windows full of oaks', '55% 60%')   # A6
A_WIDE = ('pk-dusk-peaks', 'The treehouse at dusk, the canvas glowing and the deck lit, the rope bridge coming in through the oaks', 'pk-dusk-peaks-phone')   # A7: desk 16:9, the phone's 4:3 cut
A_ASK = ('pk-lit-bridge', 'The rope bridge at dusk, lit on both rails, the aisle waiting', '50% 40%')                       # A8

ALTS = {
    'A1 /elopements hero': A_HERO[1],
    'A3 the Rope Bridge card': A_SPACES['The Rope Bridge'][1],
    'A4 the Fire Circle card': A_SPACES['The Fire Circle'][1],
    'A5 the Sky Deck card': A_SPACES['The Sky Deck'][1],
    'A6 the room, under the coda': A_ROOM[1],
    'A7 the treehouse at dusk, full width': A_WIDE[1],
    'A8 the lit bridge, at the bottom form': A_ASK[1],
}


def sha256():
    return hashlib.sha256(json.dumps(ALTS, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def hold(focus):
    """The style that carries a picture's focus point to its frame."""
    return f' style="--lf-focus: {focus}"' if focus else ''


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

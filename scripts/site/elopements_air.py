"""/elopements, the Amangiri pass: CUTS ONLY, under ONE hash, on its own switch (branch dark/ladder-2027-pages).
Mick, 2026-12-21, on the page as it stands: "unacceptable—outdated old fire-pit photo, repetitive AI filler, zero people
shown". The North Star: a scaled-down Amangiri, "austere natural luxury, restraint, whitespace, zero wedding-brochure
clichés." (chief docs/v2/2026-12-21-rulings-and-three-tanks.md).

THE SEAT WRITES NOTHING. Every item below is a sentence, a small line or a heading taken out whole; where a heading
goes, the small heading already over it stands alone (and keeps the section's name for a screen reader). One word
strikes any letter: delete its row, rebuild, and the hash is the hash of what is left.

DARK. Off (every committed build) the page is untouched. On only by LF_PREVIEW_AIR=1 (the private preview) or his
hash in APPROVED_SHA256. It is its own switch, apart from the ladder's, so he can say yes to either without the other.

Marks: R repeated elsewhere on the page · B a brochure line · U no longer true under the 2027 ladder.
The pictures are not here: the old fire-pit picture on the Fire Circle card leaves the hour his new file lands
(the slots list, 2026-12-21). NEEDS THE WRITER, not a cut: the Fire Circle card's sentence ("A boulder fire pit that
looks like it emerged from the earth centuries ago...") and the season answer.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-21-elopements-cuts-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_AIR') == '1'
APPROVED_SHA256 = '13b68e8369ba8cfcf4d80f7d4b591efd28382c68a826ef3cc97cd9d0af97b55d'   # Mick's own yes names the hash the build prints

EM = lambda a, b: f'{a} <em>{b}</em>'

# (letter, where, mark, the words cut as a visitor reads them, [(the markup as built, what is left)], what stays)
CUTS = [
    ('a', 'the top', 'B', 'Just two people, an ancient forest, and a ceremony as dramatic as the love that brought you here.',
     [(' Just two people, an ancient forest, and a ceremony as dramatic as the love that brought you here.</p>', '</p>')],
     'No ballrooms. No banquet chairs. No receiving line.'),
    ('b', 'The aisle', 'B', 'Most elopement venues give you a pretty backdrop. We give you a transformation.',
     [('        <p class="lf-statement lf-rise">Most elopement venues give you a pretty backdrop. We give you a transformation.</p>\n', '')], None),
    ('c', 'The aisle', 'B', 'Every step is a choice. Every step is toward each other.',
     [(' Every step is a choice. Every step is toward each other.', '')], None),
    ('d', 'The aisle', 'B', 'Let the forest witness it. Let the silence hold it.',
     [(' Let the forest witness it. Let the silence hold it.</p>', '</p>')],
     'Then stay the night. Wake up married in the sky.'),
    ('e', 'Ceremony spaces, the heading', 'B', 'Three ways to say forever',
     [('<p class="lf-eyebrow lf-rise">Ceremony spaces</p>\n        <h2 class="lf-h2 lf-rise" id="sp-h">Three ways <em>to say forever</em></h2>',
       '<h2 class="lf-eyebrow lf-rise" id="sp-h">Ceremony spaces</h2>')], 'Ceremony spaces'),
    ('f', 'Ceremony spaces, the small line over each name', 'B', 'The crossing · Fire as witness · Privacy measured in altitude',
     [('<span class="lf-chapter__n">The crossing</span>', ''), ('<span class="lf-chapter__n">Fire as witness</span>', ''),
      ('<span class="lf-chapter__n">Privacy measured in altitude</span>', '')], 'The Rope Bridge · The Fire Circle · The Sky Deck'),
    ('g', 'The Rope Bridge', 'B, R', 'The bridge becomes the aisle. The canopy becomes the cathedral.',
     [(' The bridge becomes the aisle. The canopy becomes the cathedral.', '')],
     'One hundred feet of suspended pathway between two ancient white oaks.'),
    ('h', 'The Rope Bridge', 'B', 'There is no other wedding aisle like this in the Southeast.',
     [(' There is no other wedding aisle like this in the Southeast.</p>', '</p>')], None),
    ('i', 'under each ceremony space', 'U', 'The aisle. · With every package. · With every package.',
     [('<p class="lf-space__note">The aisle.</p>', ''), ('<p class="lf-space__note">With every package.</p>', '')], None),
    ('j', 'The Fire Circle', 'B', 'It echoes traditions that have existed for thousands of years.',
     [(' It echoes traditions that have existed for thousands of years.</p>', '</p>')], None),
    ('k', 'The Sky Deck', 'R', 'Just you, your partner, your officiant, and the sky.',
     [(' Just you, your partner, your officiant, and the sky.</p>', '</p>')],
     'An intimate ceremony on the private deck of your treehouse, sixty feet in the air.'),
    ('l', 'the packages, the heading', 'B', 'Four tiers. One unforgettable beginning.',
     [('<p class="lf-eyebrow lf-rise">Elopement packages</p>\n          <h2 class="lf-h2 lf-rise" id="pk-h">Four tiers. <em>One unforgettable beginning.</em></h2>',
       '<h2 class="lf-eyebrow lf-rise" id="pk-h">Elopement packages</h2>')], 'Elopement packages'),
    ('m', 'the packages, under the heading (and in the hidden data)', 'B, R', "Share your vision and we'll design something extraordinary. No two ceremonies are the same.",
     [(" Share your vision and we'll design something extraordinary. No two ceremonies are the same.", '')],
     'Every Loxley elopement is personally coordinated.'),
    ('n', 'Questions: how many guests', 'B', 'Intimate by design.', [(' Intimate by design.', '')], None),
    ('o', 'Questions: photography', 'B', 'The rope bridge at golden hour produces images that will stop anyone mid-scroll.',
     [(' The rope bridge at golden hour produces images that will stop anyone mid-scroll.</p>', '</p>')],
     'Every package includes photographs of your ceremony.'),
    ('p', 'Questions: weather', 'B', 'Rain in the mountains is its own kind of magic, and your photographer will love it.',
     [('<p>Rain in the mountains is its own kind of magic, and your photographer will love it. ', '<p>')],
     'Every couple receives a weather contingency plan.'),
    ('q', 'Questions: a weekday', 'B', "Absolutely, and we'll love you for it.",
     [("<p>Absolutely, and we'll love you for it. ", '<p>')], 'Weekday ceremonies get the best light and the quietest forest.'),
    ('r', 'the form, the heading', 'B', 'Your marriage deserves a beginning this dramatic',
     [('<p class="lf-eyebrow lf-rise">Inquire</p>\n          <h2 class="lf-h2 lf-rise" id="iq-h">Your marriage deserves a beginning <em>this dramatic</em></h2>',
       '<h2 class="lf-eyebrow lf-rise" id="iq-h">Inquire</h2>')], 'Inquire'),
    ('s', 'the small print', 'B', 'Our elopement experience add-ons transform your treehouse stay into something sacred. Simple. Beautiful. Intentional.',
     [(' Our elopement experience add-ons transform your treehouse stay into something sacred. Simple. Beautiful. Intentional.</p>', '</p>')], None),
]


def sha256():
    return hashlib.sha256(json.dumps([[c[0], c[3]] for c in CUTS], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return approved() or PREVIEW


def apply(text):
    """The page with every cut made. Each piece of markup must be found, or the build stops: a cut never fails quietly."""
    for letter, where, mark, words, pairs, stays in CUTS:
        for old, new in pairs:
            if old not in text:
                raise SystemExit(f'ELOPEMENTS CUTS: cut {letter} ({where}) was not found on the page: {old[:70]}')
            text = text.replace(old, new)
    return text


def apply_plain(text):
    """The same cuts in a plain sentence held in the page's hidden data (cut m)."""
    for letter, where, mark, words, pairs, stays in CUTS:
        for old, new in pairs:
            if '<' not in old and old in text:
                text = text.replace(old, new)
    return text


# More air, layout only, this page only, with the cuts: wider margins round each section and a narrower measure.
CSS = '''
/* /elopements, the Amangiri pass (scripts/site/elopements_air.py): more air, no word. With its switch only. */
.v2[data-lf-path="/elopements"] .lf-sec { padding-top: clamp(88px, 13vw, 168px); padding-bottom: clamp(88px, 13vw, 168px); }
.v2[data-lf-path="/elopements"] .lf-body { max-width: 34rem; margin-left: auto; margin-right: auto; }
.v2[data-lf-path="/elopements"] .lf-body p { margin-bottom: 1.5em; }
.v2[data-lf-path="/elopements"] h2.lf-eyebrow { margin: 0; font-weight: 500; }
.v2[data-lf-path="/elopements"] .lf-spaces { gap: 56px; }
.v2[data-lf-path="/elopements"] .lf-space figcaption { padding-top: 22px; }
@media (min-width: 900px) { .v2[data-lf-path="/elopements"] .lf-spaces { gap: 48px; margin-top: 72px; } .v2[data-lf-path="/elopements"] .lf-pkgs { gap: 40px; margin-top: 64px; } }
'''


def hash_page():
    L = ['# /elopements, the Amangiri pass · 19 cuts, no word written · the one hash page · for Mick\'s own yes', '',
         f'Branch dark/ladder-2027-pages, its own switch. Nothing here is live. **The hash: `{sha256()}`.**', '',
         'Each line below comes out whole. Strike any letter and the rest stands (the hash is then the hash of what is left). '
         'R repeated elsewhere on the page · B a brochure line · U no longer true under the new packages.', '']
    for letter, where, mark, words, pairs, stays in CUTS:
        L += [f'**{letter}.** ({mark}) {where}: CUT "{words}"' + (f'   · stays: "{stays}"' if stays else '')]
    n = sum(len(c[3].replace(' · ', ' ').split()) for c in CUTS)
    L += ['', f'About {n} words come off the page. With them: wider margins round each section and a narrower column of text, on this page only.', '',
          'Needs the Writer, not a cut: the Fire Circle card\'s sentence, "A boulder fire pit that looks like it emerged from the earth centuries ago, set at the four compass points." (as dated as its picture), and the season answer.',
          'The old fire-pit picture on the Fire Circle card leaves the hour the new file lands (slot 2, fire-circle-lanterns).', '',
          f'The hash, again: {sha256()}']
    return '\n'.join(L) + '\n'


def state():
    return f'elopements cuts: words sha256 {sha256()} ({"ON" if on() else "off: the page is untouched"}{", preview" if PREVIEW else ""}; {len(CUTS)} cuts)'


if __name__ == '__main__':
    if '--page' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
        print('wrote', os.path.relpath(HASH_PAGE, ROOT))
    print(state())

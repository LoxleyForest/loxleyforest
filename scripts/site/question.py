"""The Question, the proposal offer's page (/the-question): its words, its two prices and the guide line it fixes,
under ONE hash. Built dark on branch the-question (the Chief's route of 2026-12-15 on Mick's word "keep building
what you can without me over night"; chief docs/routes/loxleyforest/2026-12-15-the-question.md; the words, chief
docs/builds/2026-12-14-february/the-question-page.md, the Writer's pick: headline A, B's line as the first sentence).

DARK. Nothing shows until APPROVED_SHA256 names sha256(), Mick's own yes, or LF_PREVIEW_QUESTION=1 is set at build
for the preview. Off (every committed build): the page is not written at all, the live guide line stands as it is,
and every built page is byte-identical to main's. `python3 scripts/site/question.py --page` writes the hash page,
docs/briefs/2026-12-15-the-question-hash-page.md.

THE PRICES are the draft's, HIS TO RULE: one value each below. A change moves the hash, as it should.

LEFT OUT, each behind a switch, because the house cannot keep it today (the draft's own table says so):
  CUE_PROVEN      "When the answer comes, the forest lights up below you. Lanterns come on ... lanterns all around it."
                  True only after the January rehearsal proves the cue.
  TEXT_AT_TWO     "We make that call at two that afternoon and text you, and only you." Open until the Forge answers
                  that the engine never writes to anyone but the asker.
  LAUREL_GROVE    "or in the laurel grove up the trail": out until he has walked the grove and says it is ready.
The seat wrote no word of its own: a switch only keeps or drops the draft's sentence whole.

THE GUIDE LINE (live, where-to-propose-north-georgia, block propose-here): "Ask on the bridge at golden hour, by the
fire after dark, or on the deck with nothing around you but trees." says nothing of weather, in frost season; the
Engineer's limit is nobody stopping on the bridge in frost, rain or gusts over 15 mph. GUIDE_NEW is the route's
proposed line. It rides this hash and goes live only with it.
"""
import hashlib
import json
import os
import sys

PREVIEW = os.environ.get('LF_PREVIEW_QUESTION') == '1'
APPROVED_SHA256 = None   # Mick's own yes names the hash the build prints

WEEKNIGHT_PRICE = '$2,500'   # HIS TO RULE (the draft; Sunday's range $2,150 to $2,500)
WEEKEND_PRICE = '$3,750'     # HIS TO RULE (the draft; range $2,950 to $3,950)

CUE_PROVEN = False
TEXT_AT_TWO = False
LAUREL_GROVE = False

_weather = "When the boards are dry and the wind is calm, that's where you ask. If they aren't, you ask by the fire" + (
    ' or in the laurel grove up the trail' if LAUREL_GROVE else '') + ': same night, same price.' + (
    ' We make that call at two that afternoon and text you, and only you.' if TEXT_AT_TWO else '')

WORDS = {
    'title': 'The Question | Loxley Forest',
    'meta': 'Ask the question sixty feet up: a hundred feet of rope bridge, a fire laid and waiting, and a treehouse for the night. Dahlonega, Georgia.',
    'eyebrow': 'The Question',
    'h1': 'Ask the question sixty feet up.',
    'lead': "You bring the ring. We'll have the rest ready.",
    'story': [p for p in [
        'Right as the light leaves the holler, the two of you walk out onto a hundred feet of rope bridge. You stop in the middle. You ask.',
        _weather,
        ('When the answer comes, the forest lights up below you. Lanterns come on through the trees, one after another, down to '
         'a fire laid and waiting, greenery on the benches, lanterns all around it.') if CUE_PROVEN else None,
        ('A photographer is there for a portrait at dusk. Your partner knows about the portrait. Only you know what it is really '
         'of. Afterward we ask you both if we may keep the pictures and send them to you. If either of you says no, they are gone.'),
        'Light that fire together. If the wind or a burn ban says no to the fire, the lanterns still glow all around you.',
        'Then walk back across the bridge to a treehouse glowing like a lantern somebody lit for you.',
        'Somebody did.',
    ] if p],
    'ways_h': 'Two ways to do it',
    'ways': [
        ['The Question, a weeknight', WEEKNIGHT_PRICE,
         'One night in the treehouse, Monday to Thursday. The whole evening above, the photographs, a small oak box for the ring, '
         'something cold to toast with, and breakfast carried across the bridge to your door the next morning.'],
        ['The Question, a weekend', WEEKEND_PRICE,
         'Two nights, Friday to Sunday. Everything above, with a photographer of ours for an hour, and a second evening in hand if '
         'the weather turns on the first.'],
    ],
    'plus_tax': 'plus tax',
    'weather_h': 'If the weather says no altogether.',
    'weather': ('Steady rain or thunder, and nobody should be out there. We move your evening, at no charge, to an open date within '
                'twelve months. If no date works, we refund what you paid for the evening.'),
    'after_h': 'And after the yes.',
    'after': ("If you'd like to be married here too, tell us the date you have in mind. We hold it for you for fourteen days with "
              'nothing to pay. The night you got engaged is yours first next year.'),
    'step_h': 'The one step.',
    'step': "Tell us the night you have in mind. We'll keep the secret.",
    'talk': "If you'd rather talk, call or text me at 706-502-4823.",
    'sign': 'Mick',
    'sign_2': 'Loxley Forest · Dahlonega, Georgia',
    # The live guide's line, fixed, and the words of the guide's link to this page (the offer's own name).
    'guide_new': 'Ask by the fire after dark, or on the deck with nothing around you but trees. In dry, calm weather, halfway across the bridge.',
    # New since the first hash (the Chief, 2026-12-15): the sentence before it carries the weather word too. The seat's
    # proposal, the smallest change: five words in front, the sentence otherwise whole.
    'guide_new_before': 'On a dry, calm day, that is a good place to ask.',
    'guide_link': 'The Question',
}
GUIDE_SLUG = 'where-to-propose-north-georgia'
GUIDE_BLOCK = 'propose-here'
GUIDE_OLD_BEFORE = 'That is a good place to ask.'
GUIDE_OLD = 'Ask on the bridge at golden hour, by the fire after dark, or on the deck with nothing around you but trees.'

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-15-the-question-hash-page.md')


def sha256():
    return hashlib.sha256(json.dumps(WORDS, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def on():
    return (APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()) or PREVIEW


def check_words():
    """Rules the page keeps (the route): no sunset, no number of people on the bridge, never "venue", no discount, no dash."""
    flat = json.dumps(WORDS, ensure_ascii=False).lower()
    bad = [w for w in ('venue', 'sunset', 'golden hour', 'discount', '% off', 'rated for', '—', ' – ', 'champagne', 'laurel' if not LAUREL_GROVE else '\0') if w in flat]
    return bad


def hash_page():
    w = WORDS
    L = [
        '# The Question · the one hash page · for Mick\'s own yes',
        '',
        f'Branch the-question. Nothing here is live. **The hash: `{sha256()}`.** One word strikes any line.',
        '',
        '## The page, /the-question, top to bottom, as a visitor reads it',
        '',
        w['eyebrow'], f'**{w["h1"]}**', w['lead'], '',
    ] + [p + '\n' for p in w['story']] + [
        f'**{w["ways_h"]}**', '',
        f'**{w["ways"][0][0]}.** {w["ways"][0][2]} **{w["ways"][0][1]} {w["plus_tax"]}**   ← HIS TO RULE (the draft\'s price; Sunday\'s range $2,150 to $2,500)', '',
        f'**{w["ways"][1][0]}.** {w["ways"][1][2]} **{w["ways"][1][1]} {w["plus_tax"]}**   ← HIS TO RULE (the draft\'s price; range $2,950 to $3,950)', '',
        f'**{w["weather_h"]}** {w["weather"]}   ← a rule a guest meets: HIS TO RULE', '',
        f'**{w["after_h"]}** {w["after"]}   ← a new promise (fourteen days held; their night first next year), kept by hand: HIS TO RULE', '',
        f'**{w["step_h"]}** {w["step"]}',
        '[the form: /book\'s own request form, as it stands, with "What brings you to Loxley?" set to Proposal]', '',
        w['talk'], '', w['sign'], w['sign_2'], '',
        '## The live guide line this fixes (/where-to-propose-north-georgia)',
        '',
        f'Was: "{GUIDE_OLD}"',
        f'Now: "{w["guide_new"]}"',
        '',
        'NEW SINCE THE FIRST HASH (ae7a060f...), the sentence just before it, which told a reader the middle of the bridge is a good place to ask with no weather word:',
        f'Was: "Halfway across the bridge, you stop noticing the height and start noticing the silence. {GUIDE_OLD_BEFORE}"',
        f'Now: "Halfway across the bridge, you stop noticing the height and start noticing the silence. {w["guide_new_before"]}"',
        '(The seat\'s proposal, the smallest change. It sits one line above "In dry, calm weather, halfway across the bridge.", so the two say it twice; your ear.)',
        '',
        f'And under that block, one link to this page: "{w["guide_link"]}"',
        'Why: the live line tells a reader to ask on the bridge with no word on weather, in frost season; nobody stops on the bridge in frost, rain or gusts over 15 mph.',
        '',
        '## Where the page differs from the draft, and why',
        '',
        '1. LEFT OUT, the house cannot do it today: "When the answer comes, the forest lights up below you. Lanterns come on through the trees, one after another, down to a fire laid and waiting, greenery on the benches, lanterns all around it." The draft\'s own table: true only after the January rehearsal proves the cue. One switch (CUE_PROVEN) puts the paragraph back whole.',
        '2. LEFT OUT, open: "We make that call at two that afternoon and text you, and only you." It waits on the Forge\'s answer that the engine never writes to anyone but the asker. One switch (TEXT_AT_TWO).',
        '3. LEFT OUT, as the route says: "or in the laurel grove up the trail", until you have walked the grove. One switch (LAUREL_GROVE).',
        '4. FOR YOUR EAR: with 1 out, "Light that fire together." follows the portrait paragraph; its fire is the one named in "you ask by the fire", and the fire laid and waiting is no longer described. Left as it reads.',
        '5. THE FORM is /book\'s own request form, unchanged, with Proposal picked. THE PAGE DOES NOT ASK ABOUT THE PORTRAIT. Your first reply does, by hand, before any date is held (the drafted reply, chief docs/builds/2026-12-14-february/first-reply-question.md). The draft\'s form also asked the night or the week, weeknight or weekend, and bridge or fire; the existing form asks check-in and check-out dates and "Anything else?" instead. If you want the portrait box on the page, it needs its own form, "proposal-inquiry", a new name for the Forge.',
        '6. The draft\'s line "[the form ...]" fields aside, the form also shows /book\'s own "Which treehouse?" with "Treehouse 2 (Coming Soon)", live on /book today; left as it is, /book\'s seam, noted for the W1 ledger.',
        '7. The headline is the Writer\'s pick: A as the headline, B\'s line as the first sentence; "The Question" is the eyebrow over it and the name on each card.',
        '8. The page\'s browser title and hidden search snippet are the seat\'s, from the page\'s own words: "' + w['title'] + '" and "' + w['meta'] + '" The page stays noindex until you say otherwise.',
        '9. "plus tax" stands beside each price as on the elopement cards.',
        '10. The first screen\'s one button reads "The one step" (the draft\'s own heading, without its period) and goes to the form; the draft names no button.',
        '11. NOT CHANGED, not live: the held /proposals page\'s block still says "Golden hour on the bridge or a fire after dark" and "champagne on ice"; it needs the same care before that page is ever heard.',
        '',
        'Still resting on things not yet settled (kept, as the draft has them): the portrait and both partners\' yes is Counsel\'s reading, no attorney yet; the small oak box needs making, one a sale; "something cold to toast with" promises no alcohol; "the light leaves the holler" has no measured minute for February.',
        '',
        f'The hash, again: {sha256()}',
    ]
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    if '--page' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
        print('wrote', os.path.relpath(HASH_PAGE, ROOT))
    print(f'the question: words sha256 {sha256()} ({"ON" if on() else "off"}{", preview" if PREVIEW else ""})')
    if check_words():
        print('  WORDS BREAK A RULE:', ', '.join(check_words()))
        sys.exit(1)

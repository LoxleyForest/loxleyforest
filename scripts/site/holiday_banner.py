"""The holiday banner, STAGED: "Engaged over the holidays?" with the open February and March dates read LIVE from the
engine, never a typed count. Branch dark/holiday-banner (the Chief's route of 2026-12-21, ticket W2, on Mick's "Green
light" and "Run it"). NOTHING MERGES before his Dec 26 to 28 review.

DARK. Off (every committed build) nothing is written into any page and no page loads js/holiday-banner.js; every
built page is main's byte for byte. On only by LF_PREVIEW_BANNER=1 (a private preview copy) or by his hash.

WHAT IT DOES, on. Directly under the hero of each page in PLACES, an empty, hidden box. js/holiday-banner.js asks the
engine for the open arrival days (read(): GET /v1/your-day/dates?package=the-vow, the read /your-day already uses), keeps the
ones inside FROM..TO, and only if there is at least one writes the banner: the headline, the dates themselves, and
one button to the elopement form. The engine down, slow, answering an error, or with no open date in the window: the
box stays empty and hidden, and NOT ONE WORD of the banner is in the page a reader sees. No failure sentence exists,
in the page or in the script (the lesson of 2026-12-20: a reader that does not run the page reads hidden words as
live). No count is typed anywhere: what shows is the engine's own dates, the first SHOW of them, and after them
only a plain "+ N" when there are more, N counted from the engine's answer at that moment.

THE WORDS. Three, under one hash. The headline is the ticket's own. The button is the live /elopements button's
words. The short label before the dates is THE SEAT'S, marked for his ear, because dates need a word before them.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-21-holiday-banner-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_BANNER') == '1'
APPROVED_SHA256 = 'e9d7306d0ae6c63c10b859b2a260f0a65500358083bdd16d765ccb98a7215711'   # Mick's own yes names the hash the build prints

# Where it stands (under the hero) and what it reads. The window is the ticket's: February and March.
PLACES = ('index.html', 'elopements.html')
# What it reads. Today: the open arrival days of the two-night Vow, the read /your-day uses. With the 2027 ladder ON
# (scripts/site/ladder2027.py, branches dark/ladder-2027-pages; not on this branch, so here it is always today's):
# the Forge's read for the staged rungs, GET /v1/ladder/dates?package=the-vow (loxley-rescue
# dark/ladder-2027-days, 2026-12-21), which answers 404 while the engine's own switch is off. The banner follows the
# ladder's switch by itself the day the two branches meet; a 404 or an empty list shows nothing, either way.
LIVE_READ = ('/v1/your-day/dates', 'the-vow')
STAGED_READ = ('/v1/ladder/dates', 'the-vow')


def read():
    try:
        import ladder2027
        return STAGED_READ if ladder2027.on() else LIVE_READ
    except ImportError:
        return LIVE_READ


FROM, TO = '2027-02-01', '2027-03-31'
SHOW = 6                       # how many dates are written out; a layout number, never shown
# WHICH OPEN DAYS ARE LISTED, HIS LOOK. Mick, 2026-12-22, 6:51 PM by the Chief: "Holiday banner display: Weekends only
# (keep Feb 19–20 and Feb 26–27 in)." So 'weekends' (Fridays and Saturdays only; the count after them counts only
# those); 'all' lists every open arrival day. A display rule, no word: not in the hash and not on the hash page. No day
# is left out by name: the two weekends he kept for couples stay in. LF_PREVIEW_BANNER_DAYS=all previews the other.
DAYS = os.environ.get('LF_PREVIEW_BANNER_DAYS', 'weekends') if os.environ.get('LF_PREVIEW_BANNER') == '1' else 'weekends'
assert DAYS in ('all', 'weekends')

WORDS = {
    'headline': 'Engaged over the holidays?',            # the ticket's own words (the Chief's route, W2)
    'dates_label': 'Open in February and March:',        # THE SEAT'S, for his ear
    'button': 'Inquire about your date',                 # the live /elopements button, word for word
}

HIS_TO_RULE = [
    'The label before the dates, "Open in February and March:", is the seat\'s. His to confirm or replace.',
    'Where it stands: under the hero on the home page and on /elopements. His to say where else, or less.',
    'It reads the open arrival days of The Vow (two nights), the read /your-day uses today. A Firelight night or The Falls is not in it. With the 2027 ladder on it reads The Vow\'s open days from the engine\'s staged read instead, by itself; while the engine\'s own ladder switch is still off (that read answers nothing), it reads today\'s open days for The Vow, the dates only, so it shows in the week between the two.',
    'It shows the first six open dates and then "+ N" for the rest, N counted live. If he would rather see every date, or weekends only, say.',
    'It takes itself down: with no open February or March date left, or after March 31, nothing shows. The engine not answering: nothing shows, and no page ever says why.',
    'The button goes to the elopement form (/elopements#inquiry). It does not fill in a date.',
]


def sha256():
    # The words, where they stand and the window. Not the read: it follows the ladder's switch and is no word.
    return hashlib.sha256(json.dumps({'words': WORDS, 'places': PLACES, 'from': FROM, 'to': TO},
                                     ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return approved() or PREVIEW or globals().get('NEXT_PREVIEW', False)


STYLE = ('<style>.lf-hb{background:var(--forest-deep,#1c2a1c);color:var(--linen,#f5f1e8);padding:22px var(--pad-x,20px);text-align:center}'
         '.lf-hb[hidden]{display:none}.lf-hb__h{margin:0;font-family:\'Cormorant Garamond\',Georgia,serif;font-weight:300;font-size:clamp(1.6rem,5vw,2.1rem);line-height:1.2}'
         '.lf-hb__label{margin:10px 0 0;font-family:\'Montserrat\',sans-serif;font-weight:500;font-size:.6875rem;letter-spacing:.2em;text-transform:uppercase;opacity:.8}'
         '.lf-hb__dates{list-style:none;margin:10px auto 0;padding:0;display:flex;flex-wrap:wrap;justify-content:center;gap:8px 10px;max-width:46rem}'
         '.lf-hb__dates li{padding:6px 12px;border:1px solid rgba(245,241,232,.35);font-size:1.05rem;line-height:1.2;white-space:nowrap}'
         '.lf-hb__more{border-style:dashed!important;opacity:.85}.lf-hb__go{display:inline-flex;align-items:center;justify-content:center;margin-top:16px}</style>')


# ---- THE DEC 26 BATCH (branch dark/dec26): his order of 2026-12-23 and his answer 11 of 10:41 AM: drop "Engaged over
# the holidays?"; one title, "Open in February and March 2027", in place of both the headline and the label; then the
# dates and the button. And the fold: on /elopements on a phone the hero ended 29 px above the foot of the first screen,
# so the screen's edge cut through the banner's first line. Staged as the NEXT words beside the live ones: while
# APPROVED_SHA256 is the live hash the live banner is built; the day he names NEXT_SHA256 that value replaces it. The
# banner is never off in between. LF_PREVIEW_BANNER26=1 previews it.
NEXT_PREVIEW = os.environ.get('LF_PREVIEW_BANNER26') == '1'
WORDS_LIVE = dict(WORDS)
WORDS_NEXT = {'headline': 'Open in February and March 2027', 'button': WORDS['button']}
LIVE_SHA256 = sha256()
WORDS.clear(); WORDS.update(WORDS_NEXT)
NEXT_SHA256 = sha256()
WORDS.clear(); WORDS.update(WORDS_LIVE)
NEXT_ON = NEXT_PREVIEW or APPROVED_SHA256 == NEXT_SHA256
# The fold (layout, no word): on a phone held upright, /elopements' hero fills the first screen exactly, so the banner
# begins where the second screen begins and nothing of it is cut. The home page's hero already runs past the first screen.
FOLD_STYLE = ('<style>@media (max-width:767px) and (orientation:portrait){.v2[data-lf-path="/elopements"] .lf-hero{min-height:100vh;min-height:100svh}}</style>')
if NEXT_ON:
    WORDS.clear(); WORDS.update(WORDS_NEXT)
    STYLE = STYLE + FOLD_STYLE
NEXT_HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-23-dec26-banner-hash-page.md')


def next_hash_page():
    return '\n'.join([
        '# The Dec 26 batch · the banner · hash page', '',
        'Branch `dark/dec26`. Staged dark: nothing here is live. Your order of Dec 23 and your answer 11 of 10:41 AM.', '',
        '**The hash: `%s`**' % NEXT_SHA256, '',
        "This is the banner's own hash, moving once: the live one is `%s`. Naming the new one replaces the old in one step; the banner is never off in between." % LIVE_SHA256, '',
        '## The words', '',
        'Now: **%s** / %s / the dates / [%s]' % (WORDS_LIVE['headline'], WORDS_LIVE['dates_label'], WORDS_LIVE['button']), '',
        'Staged: **%s** / the dates / [%s]' % (WORDS_NEXT['headline'], WORDS_NEXT['button']), '',
        'One title in place of the headline and the label. The dates, which days it lists (Fridays and Saturdays), where it stands (the home page and /elopements) and the button are unchanged.', '',
        '## The fold on a phone (layout, no word)', '',
        "On /elopements on a phone the hero ended just above the foot of the first screen, so the screen's edge cut through the banner's first line. Staged: the hero fills the first screen exactly and the banner begins with the second. The Inquire button stays on the first screen, where the morning's fix put it. The home page is unchanged; its banner was already wholly below the first screen.", ''])


def insert(name, body):
    """The box, the words and the script, set directly under the page's hero. Off, the body comes back untouched."""
    if not on() or name not in PLACES:
        return body, ''
    end = body.find('</section>')
    assert end > 0 and 'lf-hero' in body[:end], f'{name}: the hero is no longer the first section; the banner goes under it'
    end += len('</section>')
    href = '#inquiry' if name == 'elopements.html' else '/elopements#inquiry'
    path, package = read()
    # With the ladder on the site but the engine's own ladder switch still off (a website-first go, the Chief's word of
    # 2026-12-22), the staged read answers 404: the banner then reads today's open days, dates only, by the live read.
    extra = {'fallback_path': LIVE_READ[0], 'fallback_package': LIVE_READ[1]} if (path, package) == STAGED_READ else {}
    data = json.dumps(dict(WORDS, path=path, package=package, start=FROM, end=TO, show=SHOW, href=href, **dict(extra, **({'only': 'fri-sat'} if DAYS == 'weekends' else {}))), ensure_ascii=False, sort_keys=True).replace('</', '<\\/')
    box = ('\n\n    <!-- ========== The holiday banner, STAGED (scripts/site/holiday_banner.py). Empty and hidden until the engine\n'
           '         answers with an open date; js/holiday-banner.js writes every word of it then, and nothing otherwise. ========== -->\n'
           f'    {STYLE}\n    <aside class="lf-hb" id="lf-hb" hidden></aside>\n'
           f'    <script type="application/json" id="lf-hb-words">{data}</script>')
    return body[:end] + box + body[end:], '  <script src="js/holiday-banner.js" defer></script>\n'


def hash_page():
    w = WORDS
    L = ['# The holiday banner · the one hash page · for Mick\'s own yes', '',
         f'Branch dark/holiday-banner. Nothing here is live. **The hash: `{sha256()}`.**', '',
         '## The banner, as a visitor reads it (under the hero on the home page and on /elopements)', '',
         f'**{w["headline"]}**', '',
         f'{w["dates_label"]}   ← THE SEAT\'S LABEL, his to confirm',
         '[Sat, Feb 6] [Fri, Feb 12] [Sat, Feb 13] ...   ← the engine\'s own open dates at that moment, never typed; then "+ N" if there are more',
         f'[{w["button"]}]   (the live /elopements button; it goes to the elopement form)', '',
         'With the engine not answering, or no open February or March date: nothing at all shows, and no page says why.', '',
         '## For his ruling, in one pass', '']
    L += [f'{i}. {q}' for i, q in enumerate(HIS_TO_RULE, 1)]
    L += ['', f'The hash, again: {sha256()}']
    return '\n'.join(L) + '\n'


def state():
    return f'holiday banner: words sha256 {sha256()} ({"ON" if on() else "off: no page carries it"}{", preview" if PREVIEW else ""})'


if __name__ == '__main__':
    if '--page' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
        print('wrote', os.path.relpath(HASH_PAGE, ROOT))
    print(state())

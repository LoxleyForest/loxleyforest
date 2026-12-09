"""/founding-year: the Founding Year page, one page, built dark on branch founding-year (the Chief's route of
2026-12-04, chief docs/routes/loxleyforest/2026-12-04-founding-year-site.md, on Mick's yes to the Founding Year;
his layout direction the same day, chief docs/voice.md "The two stages and the thread": the first screen is the
bridge as the aisle, the two nights early, fire through the imagery from lantern to torch to fire; never "venue").

THE WORDS are the Writer's working copy of 2026-12-04 with the Critic's fixes (chief docs/drafts/
2026-12-04-founding-year-page-words.md), verbatim; headline A is built and B kept selectable (HEADLINE); the
[OWNER RATIFIES] and [FILM] items stand as visible gaps, never invented; the sky sentence waits on Counsel and is
not on the page; the price line is the Critic's marked slot, filled from the live elopements cards
(pages/elopements.py), never from the draft. Nothing goes live without Mick's yes by the hash words_sha256()
prints at build; until APPROVED_SHA256 names it the page is noindex, in no nav, no sitemap, linked from nowhere.

THE DATE WALL reads the Forge's GET /v1/wall?year=2027 (loxley-rescue, dark behind its switch: a 404 while off)
for each date's state, "open" or "spoken_for", and shows the Writer's two labels; while the engine answers 404
the fourteen dates show with no state label at all, never a guess. The fourteen dates and their sky facts are
the page's own data (DATES), from the Wonderwright's table of 2026-12-04 (chief docs/briefs/
2026-12-04-wonderwright-couples-journey.md, scene 2): the U.S. Naval Observatory's phases, in UT, converted to
Eastern; the first frost from the Old Farmer's Almanac (Dahlonega, 30 percent probability, read 2026-12-04);
peak leaf an estimate until Mick sets it. "Ask for this date." goes to the elopement inquiry form with the date
filled (js/global.js reads ?date=) until the Invitation's /your-day is on main; the wall never holds anything.
"""
import hashlib
import html
import json
import os
import re
import sys

import build_v2 as B

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'founding-year'
URL = B.SITE + '/' + SLUG
APPROVED_SHA256 = None   # Mick's yes names the hash the build prints
HEADLINE = 'A'           # 'A' or 'B', his pick at the sitting

WORDS = {
    'title': 'The Founding Year · Loxley Forest',
    'meta': 'Your aisle is a hundred feet of rope bridge, sixty feet over the holler, and you can stay two nights. The founding year at Loxley Forest, 2027: the nights by the sky, the copper nail, your night every year.',
    'eyebrow': 'The Founding Year · Through 2027',   # Mick's answer, 2026-12-04 night (the Writer's re-cut), by the Chief
    'eyebrow_gap': '',
    'headline_a': 'Your aisle is a hundred feet of rope bridge',
    'headline_b': 'Cross the bridge. Then light the fire.',
    'lead': 'Meet in the middle, or join it at the end. A hundred feet long, sixty feet up over the holler, small warm lights along it, the treehouse waiting on the far side. And you can stay two nights.',
    'small': 'The bridge as your aisle, and the two nights, come with The Vow and The Crossing. Firelight is one night, with your vows at the fire.',
    # the Critic's slot, in the shape the Chief took as working copy on 2026-12-04 night (spec 23.1: Firelight's two
    # prices); every figure is read from the cards, never typed here
    # The days come from the card (pages/elopements.py FIRELIGHT_WEEKDAYS and FIRELIGHT_WEEKEND), so a ruling on
    # them moves this line with the card; today "Sunday to Thursday" and "a Friday or Saturday".
    'price_shape': '{firelight}, {firelight_nights}, {firelight_price} {firelight_weekdays} or {firelight_weekend_price} on a {firelight_weekend}. {vow}, {vow_nights}, {vow_price}. Plus tax.',
    'fire_h': 'Fire is the thread',
    # The torches at the Fire Circle (Mick's ruling, chief log 2026-12-04; no gate is on record): the Chief's re-cut of
    # 2026-12-09 under his standing term W1 (build first, approve after). The fire photo's caption is the third line.
    'fire': ['Lanterns at the bridge.', 'Iron torches at the Fire Circle.', 'And there, a fire the two of you light together.',
             'Fire is life. Here it lights your way, from the bridge to the two of you.'],
    'sky_h': '2027, by the sky',
    # The sky lead ("A few nights in 2027 bring something of their own ... Each one goes to one couple.") is cut whole
    # (the Chief, 2026-12-09: it said "Each one goes to one couple" twice in a row with the line below); the wall's two
    # lines now open the section in the lead's type.
    'wall_lead_1': 'Nights in 2027 when the sky or the forest does something on its own.',
    'wall_lead_2': 'Each one goes to one couple, and any other night is yours to ask about.',
    'kinds': {
        'full-moon': ['Full moon', "the night of the full moon, by the U.S. Naval Observatory's tables."],
        'first-frost': ["First frost, by the almanac's average", 'about when the first frost tends to come. Some years it comes early, some years late.'],
        'peak-leaf': ['Peak leaf, in most years', 'when the color here is usually at its best. The trees keep their own time.'],
    },
    'label_open': 'Open',
    'label_spoken_for': 'Spoken for',
    'ask_date': 'Ask for this date.',
    'nail_h': 'The copper nail',
    'nail_1': "We're making an oak bench for the Fire Circle. Every couple married here in our founding year drives a copper nail into the end of it, each beside the last, in a spiral out from the heart. After that year the nails are iron, so the copper stays at the center for good.",
    'nail_2': "You can't buy one. It comes with the year.",
    'night_h': 'Your night, every year',
    # Version W, the couple's window: Mick's ruling, typed to the Forge himself the night of 2026-12-04 (loxley-rescue
    # c84f7df, spec 40 ratified), in the Writer's words; the page waits only on his read of the final words by hash.
    'night_1': ("Each year for five years, about five months before your anniversary, we write to you. If your night is "
                "still open, it's held for you for thirty days, to book as one night at what the treehouse cost on your "
                "wedding night. If it's already taken, we offer the nearest open night that week. Christmas, December 23 "
                "to 26, is the one exception."),
    'night_gap': '',
    'night_2': 'We keep the ledger. You just come home.',
    'film_gap': '',   # the slot shows only its caption until the film exists (Mick, 2026-12-04 night, by the Chief)
    'film_cap': 'One evening here, from the bridge to the fire.',
    'ask_h': 'Ask for your date',
    'ask_1': 'Tell us the night you have in mind. We answer fast.',
    'ask_btn': 'Ask for your date',
}
# Held for his sitting, not built (the Critic's two suggestions): "You'll hear back within the hour" on the ask, once the
# Forge confirms first replies are live for every package; and a line of the review counts with a link.

# The fourteen dates (the Wonderwright, scene 2, 2026-12-04). kind as the Forge's contract names it; 'fact' is the sky's
# own figure in Eastern time; 'src' its source and the day read. Peak leaf is an estimate until Mick sets it.
USNO = 'USNO phases page, UT, converted to Eastern by the Wonderwright, read 2026-12-04'
# A full moon whose exact moment falls in the daytime (the Chief, 2026-12-09: a morning or midday clock time reads oddly
# for a night) says "The moon is full tonight." and keeps the moment in its source; an evening or night time stands.
TONIGHT = 'The moon is full tonight.'
DATES = [
    {'date': '2027-01-22', 'kind': 'full-moon', 'fact': TONIGHT, 'src': USNO + ' (12:17 UT, 7:17 AM Eastern)'},
    {'date': '2027-02-20', 'kind': 'full-moon', 'fact': 'Full moon, 6:23 PM', 'src': USNO + ' (23:23 UT)'},
    {'date': '2027-03-22', 'kind': 'full-moon', 'fact': TONIGHT, 'src': USNO + ' (10:44 UT, 6:44 AM Eastern)'},
    {'date': '2027-04-20', 'kind': 'full-moon', 'fact': 'Full moon, 6:27 PM', 'src': USNO + ' (22:27 UT)'},
    {'date': '2027-05-20', 'kind': 'full-moon', 'fact': TONIGHT, 'src': USNO + ' (10:59 UT, 6:59 AM Eastern)'},
    {'date': '2027-06-18', 'kind': 'full-moon', 'fact': 'Full moon, 8:44 PM', 'src': USNO + ' (00:44 UT Jun 19)'},
    {'date': '2027-07-18', 'kind': 'full-moon', 'fact': TONIGHT, 'src': USNO + ' (15:45 UT, 11:45 AM Eastern)'},
    {'date': '2027-08-16', 'kind': 'full-moon', 'fact': 'Full moon, 3:29 AM the next morning', 'src': USNO + ' (07:29 UT Aug 17)'},
    {'date': '2027-09-15', 'kind': 'full-moon', 'fact': 'Full moon, 7:03 PM', 'src': USNO + ' (23:03 UT)'},
    {'date': '2027-10-15', 'kind': 'full-moon', 'fact': TONIGHT + ' It rises at 6:50 PM, twelve minutes before sunset.', 'src': USNO + ' (13:47 UT, 9:47 AM Eastern); the one-day page for 34.5326 N, 83.9849 W (moonrise 6:50 PM, sunset 7:02 PM)'},
    {'date': '2027-10-19', 'kind': 'first-frost', 'fact': 'The average first frost', 'src': 'almanac.com/gardening/frostdates/GA/Dahlonega, read 2026-12-04: Oct 19, 30 percent probability, NOAA 1991 to 2020 normals, Cleveland GA station'},
    {'date': '2027-10-30', 'kind': 'peak-leaf', 'fact': 'Most years, the last week of October is when the color here is at its best.', 'src': "Mick, from his years on the land (2026-12-04 night, by the Chief; the Writer's line); gastateparks.org agrees the mountain parks usually peak in late October"},
    {'date': '2027-11-13', 'kind': 'full-moon', 'fact': 'Full moon, 10:26 PM', 'src': USNO + ' (03:26 UT Nov 14)'},
    {'date': '2027-12-13', 'kind': 'full-moon', 'fact': TONIGHT, 'src': USNO + ' (16:09 UT, 11:09 AM Eastern)'},
]


def _elopements():
    import importlib.util
    spec = importlib.util.spec_from_file_location('lfpage_elopements_for_founding', os.path.join(HERE, 'elopements.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def price_line():
    """The Critic's slot, filled from the live cards: the name, the nights from the card's first line, the bare price."""
    e = _elopements()
    cards = {name: (price, items) for name, price, when, lead, items, close, *_ in e.PACKAGES}
    def nights(name):
        first = cards[name][1][0]           # "One night in the treehouse." / "Two nights in the treehouse."
        m = re.match(r'(One night|Two nights|Three nights)', first)
        return m.group(1).lower() if m else ''
    return WORDS['price_shape'].format(firelight=e.FIRELIGHT_NAME, firelight_nights=nights(e.FIRELIGHT_NAME), firelight_price=cards[e.FIRELIGHT_NAME][0],
                                       firelight_weekend_price=e.FIRELIGHT_WEEKEND_PRICE,
                                       firelight_weekdays=e.FIRELIGHT_WEEKDAYS, firelight_weekend=e.FIRELIGHT_WEEKEND,
                                       vow='The Vow', vow_nights=nights('The Vow'), vow_price=cards['The Vow'][0])


def words_sha256():
    """WORDS, the headline built, the price line as filled and the fourteen dates, as canonical JSON."""
    return hashlib.sha256(json.dumps({'words': WORDS, 'headline': HEADLINE, 'price': price_line(), 'dates': DATES},
                                     ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def gaps():
    return len(re.findall(r'\[(?:OWNER RATIFIES|FILM)[^\]]*\]', json.dumps(WORDS, ensure_ascii=False) + json.dumps(DATES, ensure_ascii=False)))


def ready():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == words_sha256() and gaps() == 0


def esc(s):
    return html.escape(s, quote=False)


def attr(s):
    return html.escape(s, quote=True)


def gap(s):
    """A marked gap for Mick's sitting; an answered gap ('') writes nothing."""
    return f'<span class="fy-gap">{esc(s)}</span>' if s else ''


def day_words(iso):
    import datetime
    d = datetime.date.fromisoformat(iso)
    return d.strftime('%A, %B ') + str(d.day)


def tile(d):
    w = WORDS
    kind = w['kinds'].get(d['kind'], w['kinds']['full-moon'])
    fact = gap(d['fact']) if d['fact'].startswith('[') else esc(d['fact'])
    ask = f'/elopements?src=founding-year&amp;date={d["date"]}#inquiry'
    return (f'<li class="fy-date" data-date="{d["date"]}" data-kind="{attr(d["kind"])}">'
            f'<p class="fy-date__day">{esc(day_words(d["date"]))}</p>'
            f'<p class="fy-date__kind"><b>{esc(kind[0])}</b></p>'
            f'<p class="fy-date__fact">{fact}</p>'
            f'<p class="fy-date__state" data-state aria-live="polite"></p>'
            f'<a class="lf-link fy-date__ask" href="{ask}">{esc(w["ask_date"])}</a></li>')


def page_founding():
    w = WORDS
    head, gtm = sys.modules['lfpage_gift'].head_for(w['title'], w['meta'], URL, noindex=not ready())
    headline = w['headline_a'] if HEADLINE == 'A' else w['headline_b']
    kinds = ''.join(f'<li><b>{esc(k[0])}:</b> {esc(k[1])}</li>' for k in w['kinds'].values())
    tiles = ''.join(tile(d) for d in DATES)
    hero = B.pic('aerial-bridge', 'From above: the hundred-foot rope bridge through the canopy at golden hour', '100vw', eager=True)
    lantern = B.pic('eq3a0943', 'The rope bridge at night under string lights', '(min-width: 900px) 50vw, 100vw')
    fire = B.pic('img_1717', 'The stone fire pit on the forest floor, ringed with ferns', '(min-width: 900px) 50vw, 100vw')
    labels = json.dumps({'open': w['label_open'], 'spoken_for': w['label_spoken_for']}, ensure_ascii=False).replace('</', '<\\/')
    body = f'''
    <!-- ========== The Founding Year, scripts/site/pages/founding_year.py; the words by hash; the wall reads /v1/wall ========== -->
    <section class="lf-hero lf-hero--page fy-hero" aria-label="The Founding Year">
      <div class="hero__media">{hero}</div>
      <div class="lf-hero__shade"></div>
      <div class="lf-hero__inner">
        <p class="lf-eyebrow">{esc(w["eyebrow"])} {gap(w["eyebrow_gap"])}</p>
        <h1 class="lf-h1">{esc(headline)}</h1>
        <p class="lf-lead">{esc(w["lead"])}</p>
        <p class="fy-small">{esc(w["small"])}</p>
        <p class="fy-price">{esc(price_line())}</p>
        <div class="lf-actions"><a href="#ask" class="lf-btn">{B.ACORN}{esc(w["ask_btn"])}</a></div>
      </div>
    </section>

    <section class="lf-sec lf-dark fy-fire" aria-labelledby="fy-fire-h">
      <div class="lf-wrap lf-split">
        <div>
          <p class="lf-eyebrow lf-rise">{esc(w["fire_h"])}</p>
          <h2 class="lf-h2 lf-rise" id="fy-fire-h">{esc(w["fire_h"])}</h2>
          <div class="fy-thread lf-rise">{''.join(f'<p class="lf-lead">{esc(x)}</p>' for x in w["fire"])}</div>
        </div>
        <div class="fy-fire__pics lf-rise">
          <figure class="lf-photo">{lantern}<figcaption class="fy-cap">{esc(w["fire"][0])}</figcaption></figure>
          <figure class="lf-photo">{fire}<figcaption class="fy-cap">{esc(w["fire"][2])}</figcaption></figure>
        </div>
      </div>
    </section>

    <section class="lf-sec lf-light fy-sky" id="wall" aria-labelledby="fy-sky-h" data-api="{B.API}" data-year="2027">
      <div class="lf-wrap">
        <p class="lf-eyebrow lf-rise">{esc(w["sky_h"])}</p>
        <h2 class="lf-h2 lf-rise" id="fy-sky-h">{esc(w["sky_h"])}</h2>
        <p class="lf-lead lf-rise">{esc(w["wall_lead_1"])} {esc(w["wall_lead_2"])}</p>
        <ul class="lf-acorns fy-kinds lf-rise">{kinds}</ul>
        <ol class="fy-wall lf-rise" aria-label="The dates">{tiles}</ol>
      </div>
      <script type="application/json" id="fy-labels">{labels}</script>
    </section>

    <section class="lf-sec lf-parch" aria-labelledby="fy-nail-h">
      <div class="lf-wrap lf-split">
        <div>
          <p class="lf-eyebrow lf-rise">{esc(w["nail_h"])}</p>
          <h2 class="lf-h2 lf-rise" id="fy-nail-h">{esc(w["nail_h"])}</h2>
          <p class="lf-lead lf-rise">{esc(w["nail_1"])}</p>
          <p class="lf-lead lf-rise"><b>{esc(w["nail_2"])}</b></p>
        </div>
        <div>
          <p class="lf-eyebrow lf-rise">{esc(w["night_h"])}</p>
          <h2 class="lf-h2 lf-rise">{esc(w["night_h"])}</h2>
          <p class="lf-lead lf-rise">{esc(w["night_1"])} {gap(w["night_gap"])}</p>
          <p class="lf-lead lf-rise">{esc(w["night_2"])}</p>
        </div>
      </div>
    </section>

    <section class="lf-sec lf-dark fy-film" aria-label="The film">
      <div class="lf-wrap">
        <figure class="fy-film__slot">{gap(w["film_gap"])}<figcaption class="lf-lead">{esc(w["film_cap"])}</figcaption></figure>
      </div>
    </section>

    <section class="lf-sec lf-light" id="ask" aria-labelledby="fy-ask-h">
      <div class="lf-wrap fy-ask">
        <p class="lf-eyebrow lf-rise">{esc(w["ask_h"])}</p>
        <h2 class="lf-h2 lf-rise" id="fy-ask-h">{esc(w["ask_h"])}</h2>
        <p class="lf-lead lf-rise">{esc(w["ask_1"])}</p>
        <div class="lf-actions lf-rise"><a href="/elopements?src=founding-year#inquiry" class="lf-btn">{B.ACORN}{esc(w["ask_btn"])}</a></div>
      </div>
    </section>

    <script>
    (function () {{
      // The wall's state, from the engine every time the page loads, so "Spoken for" is always true (the Forge's
      // GET /v1/wall?year=2027: dates [{{date, kind, state open|spoken_for, fits}}]). A 404 (the switch off) or any
      // trouble: no label at all, never a guess. The two labels are the Writer's words, in the block above.
      var sec = document.getElementById('wall');
      if (!sec || !window.fetch) return;
      var api = (sec.getAttribute('data-api') || '').replace(/\\/$/, '');
      var labels = {{}};
      try {{ labels = JSON.parse(document.getElementById('fy-labels').textContent) || {{}}; }} catch (e) {{}}
      fetch(api + '/v1/wall?year=' + encodeURIComponent(sec.getAttribute('data-year') || '2027'), {{ cache: 'no-store' }}).then(function (r) {{
        if (!r.ok) throw new Error(String(r.status));
        return r.json();
      }}).then(function (v) {{
        (v && v.dates || []).forEach(function (d) {{
          var li = sec.querySelector('.fy-date[data-date="' + d.date + '"]');
          if (!li || !labels[d.state]) return;
          li.setAttribute('data-state', d.state);
          var p = li.querySelector('[data-state]');
          if (p) p.textContent = labels[d.state];
          if (d.state === 'spoken_for') {{ var a = li.querySelector('.fy-date__ask'); if (a) a.hidden = true; }}
        }});
      }}).catch(function () {{}});
    }})();
    </script>
'''
    return SLUG + '.html', head, gtm, body, '/book', False


print(f"founding year: words sha256 {words_sha256()} (headline {HEADLINE}; {'approved' if ready() else 'not yet Mick\'s'}; {gaps()} gap(s) marked)")
PAGES = [page_founding]

CSS = '''
.fy-hero .lf-hero__inner { max-width: 820px; }
.fy-small { margin-top: 14px; font-size: 1rem; opacity: .85; max-width: 44em; }
.fy-price { margin-top: 10px; font-family: 'Inter', sans-serif; font-size: .9rem; letter-spacing: .06em; opacity: .9; }
.fy-gap { display: inline-block; font-family: 'Inter', sans-serif; font-size: .78rem; letter-spacing: .02em; color: #7A3A2A; background: rgba(243, 220, 213, .9); border-radius: 6px; padding: 2px 8px; margin: 2px 0; }
.fy-fire .fy-thread .lf-lead { margin: 0 0 10px; }
.fy-fire__pics { display: grid; gap: 14px; }
.fy-cap { margin-top: 8px; font-size: .95rem; opacity: .8; }
.fy-kinds { margin: 16px 0 26px; }
.fy-wall { list-style: none; margin: 0; padding: 0; display: grid; gap: 12px; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); }
.fy-date { background: #FFFDF8; border: 1px solid rgba(61, 50, 40, 0.16); border-radius: 14px; padding: 16px 18px; display: flex; flex-direction: column; gap: 4px; }
.fy-date__day { font-family: 'Cormorant Garamond', Georgia, serif; font-size: 1.35rem; line-height: 1.15; color: var(--forest-deep, #1a2e1a); margin: 0; }
.fy-date__kind { margin: 0; font-size: 1rem; }
.fy-date__fact { margin: 0; font-size: .92rem; opacity: .78; }
.fy-date__state { margin: 6px 0 0; font-family: 'Inter', sans-serif; font-size: .76rem; letter-spacing: .14em; text-transform: uppercase; min-height: 1em; }
.fy-date[data-state="open"] .fy-date__state { color: #2d4a2d; }
.fy-date[data-state="spoken_for"] { opacity: .62; }
.fy-date[data-state="spoken_for"] .fy-date__state { color: #6b6357; }
.fy-date__ask { margin-top: auto; padding-top: 8px; }
.fy-date__ask[hidden] { display: none; }   /* the site's link style would otherwise beat the hidden attribute */
.fy-film__slot { border: 1px dashed rgba(247, 243, 237, .4); border-radius: 16px; padding: 36px 20px; text-align: center; aspect-ratio: 16 / 9; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; }
.fy-ask { max-width: 680px; }
'''

"""/proposals: The Question, the one proposal stay (Mick's rulings of 2026-12-21), STAGED. Every word, number and the switch are
in scripts/site/ladder2027.py; this module only lays them out. Off (no approved hash, no preview flag) it writes no
page and no style. It replaces the branch the-question (ca4b05d: The Question, two prices, hash 0a38a068), which is
kept and never merged; the layout is that page's, less its story, whose portrait the ruling's hidden photographer
contradicts.

The one step is /book's own request form (the Netlify form "booking-inquiry", lifted as the landing pages lift it,
pages/pseo.py), its hidden page field naming this page and "What brings you to Loxley?" set to Proposal. NOINDEX, in
preview AND once approved ("Noindex until he says otherwise." is what the hash page he reads says; until 2026-12-22 the
approved build dropped the tag, found by check_go.py on the first rehearsal of a go). In no nav, no sitemap, linked from
nowhere until he says where. INDEX_IT below is the one value for the day he says otherwise.
"""
import sys
from html import escape

import build_v2 as B
import ladder2027 as L

URL = B.SITE + '/proposals'
_MARK = {'confirm': 'HIS TO CONFIRM', 'counsel-confirm': "COUNSEL'S LINE, HIS TO CONFIRM"}


def e(s):
    return escape(s, quote=False)


def marked(tag, cls, pair, body=None):
    """A line; in the private preview only, one that is his to confirm carries a small mark."""
    text, mark = pair
    words = body if body is not None else e(text)
    show = L.PREVIEW and mark in _MARK
    cls_attr = f' class="{cls}{" lf-wait" if show else ""}"' if (cls or show) else ''
    flag = f'<span class="lf-wait__tag">{_MARK[mark]}</span> ' if show else ''
    return f'<{tag}{cls_attr}>{flag}{words}</{tag}>'


def form_html():
    ps = sys.modules.get('lfpage_pseo')
    assert ps is not None, 'pages/pseo.py is loaded before any page is built'
    form = ps.form_html({'form': 'booking', 'slug': 'proposals'})
    pick = '<option value="proposal">Proposal</option>'
    assert form.count(pick) == 1, "/book's form lost its Proposal option; /proposals sets it"
    # /book's form is written to land on the quiet page and is moved to /success by js/global.js unless Proposal is picked
    # (2027-01-01). Here every inquiry lands on the quiet page: quiet_pages.py sets that from the plain action.
    lands = 'action="/success-proposal.html" data-lf-landing="/success.html"'
    assert form.count(lands) == 1, "/book's form moved its landing; /proposals takes it back to the plain one"
    form = form.replace(lands, 'action="/success.html"')
    return form.replace(pick, '<option value="proposal" selected>Proposal</option>')


INDEX_IT = False     # /proposals stays noindex until Mick says otherwise; not a word, not in the hash


def page_proposals():
    w = L.WORDS
    head, gtm = sys.modules['lfpage_gift'].head_for(w['p_title'][0], w['p_meta'][0], URL, noindex=not INDEX_IT)
    head = head.replace('</head>', '  ' + B.hero_preload('ra-bridge-dusk') + '\n</head>', 1)
    items = ''.join(marked('li', '', [L.fill(t, 'proposal'), s]) for t, s in w['p_items'])
    prices = ''.join(
        marked('p', 'lf-pkg__price pr-price', pair, f'<b>{e(pair[0])}</b> {L.money(cents)} <span>{e(w["plus_tax"])}</span>')
        for pair, cents in zip(w['p_where'], (L.PS['sites']['canopy']['price_cents'], L.PS['sites']['waterfall']['price_cents'])))
    panel = sys.modules['lfpage_elopements'].ladder_panel()
    body = f'''
{panel}    <!-- ========== /proposals, scripts/site/ladder2027.py; the words by hash; STAGED ========== -->
    <section class="lf-hero lf-hero--page" aria-label="The Question">
      <div class="hero__media">{B.hero_picture('ra-bridge-dusk', 'The rope bridge at dusk, the treehouse lit at its far end')}</div>
      <div class="lf-hero__shade"></div>
      <div class="lf-hero__inner">
        <p class="lf-eyebrow">{e(w["p_eyebrow"][0])}</p>
        <h1 class="lf-h1">{e(w["p_h1"][0])}</h1>
        <div class="lf-actions"><a href="#inquiry" class="lf-btn lf-btn--ghost">{e(w["p_step_h"][0].rstrip("."))}</a></div>
      </div>
    </section>

    <section class="lf-sec lf-parch" id="stay" aria-labelledby="pr-stay-h">
      <div class="lf-wrap">
        <div class="lf-pkgs pr-one">
          <article class="lf-pkg lf-rise">
            <h2 class="lf-h3 lf-pkg__name" id="pr-stay-h">{e(L.PS.get('name') or w['p_eyebrow'][0])}</h2>
            {prices}
            <ul class="lf-acorns lf-pkg__list">{items}</ul>
          </article>
        </div>
      </div>
    </section>

    <section id="inquiry" class="lf-sec lf-light lf-bk-ask" aria-labelledby="bk-q">
      <div class="lf-bk-ask__in">
        <h2 class="lf-h2" id="bk-q">{e(w["p_step_h"][0])}</h2>
        <div class="lf-lead ps-intro"><p>{e(w["p_step"][0])}</p></div>
        {form_html()}
      </div>
    </section>
'''
    return L.PROPOSALS_FILE, head, gtm, body, '/book', False


PAGES = [page_proposals] if L.on() else []

# The preview's marks and panel, and the one card's width. None of it is in a committed stylesheet.
CSS = '''
/* The 2027 ladder, staged (scripts/site/ladder2027.py): /proposals, and the preview's marks */
.pr-one { grid-template-columns: 1fr; max-width: 560px; margin-left: auto; margin-right: auto; }
.pr-price { font-size: 1.9rem; }
.pr-price b { font-family: 'Montserrat', sans-serif; font-weight: 500; font-size: 0.8125rem; letter-spacing: 0.2em; text-transform: uppercase; margin-right: 10px; }
.pr-price span { display: inline; margin-left: 8px; }
.lf-wait { outline: 2px dashed #b4541a; outline-offset: 3px; }
.lf-wait__tag { display: inline-block; margin-right: 6px; padding: 2px 6px; background: #b4541a; color: #fff; font-family: 'Montserrat', sans-serif; font-weight: 600; font-size: 0.625rem; letter-spacing: 0.08em; text-transform: uppercase; vertical-align: middle; }
.lf-review { position: relative; z-index: 60; background: #fff4e5; color: #3d3228; border-bottom: 3px solid #b4541a; padding: 84px 20px 14px; font-family: 'Montserrat', sans-serif; font-size: 0.85rem; line-height: 1.5; }
.lf-review code { word-break: break-all; }
.lf-review summary { cursor: pointer; font-weight: 600; margin-top: 6px; }
.lf-review li { margin: 4px 0; }
''' if L.on() else ''

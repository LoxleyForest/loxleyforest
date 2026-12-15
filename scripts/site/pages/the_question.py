"""/the-question: The Question, the proposal offer's page. Every word, both prices and the switch are in
scripts/site/question.py; this module only lays them out. Off (no approved hash, no preview flag) it writes no page.

The one step is /book's own request form (the Netlify form "booking-inquiry", lifted as the landing pages lift it,
pages/pseo.py), its hidden page field naming this page and "What brings you to Loxley?" set to Proposal, so the post
carries occasion=proposal; the hidden src field and the ad-click fields ride in the form and js/global.js fills them,
so the visitor's road is carried through. It lands on /success like every booking request. Noindex, in no nav, no
sitemap, linked only from the guide's one link, which is behind the same switch.
"""
import sys
from html import escape

import build_v2 as B
import question as Q

URL = B.SITE + '/the-question'


def e(s):
    return escape(s, quote=False)


def form_html():
    ps = sys.modules.get('lfpage_pseo')
    assert ps is not None, 'pages/pseo.py loads before pages/the_question.py'
    form = ps.form_html({'form': 'booking', 'slug': 'the-question'})
    pick = '<option value="proposal">Proposal</option>'
    assert form.count(pick) == 1, "/book's form lost its Proposal option; The Question sets it"
    return form.replace(pick, '<option value="proposal" selected>Proposal</option>')


def page_the_question():
    w = Q.WORDS
    head, gtm = sys.modules['lfpage_gift'].head_for(w['title'], w['meta'], URL, noindex=True)
    head = head.replace('</head>', '  ' + B.hero_preload('ra-bridge-dusk') + '\n</head>', 1)
    story = ''.join(f'<p>{e(p)}</p>' for p in w['story'])
    ways = ''.join(
        f'<article class="lf-pkg lf-rise"><h3 class="lf-h3 lf-pkg__name">{e(name)}</h3>'
        f'<p class="lf-pkg__price">{e(price)} <span>{e(w["plus_tax"])}</span></p><p class="tq-way">{e(text)}</p></article>'
        for name, price, text in w['ways'])
    fire = B.pic('img_1717', 'The stone fire pit on the forest floor, ringed with ferns', '(min-width: 900px) 50vw, 100vw')
    body = f'''
    <!-- ========== The Question, scripts/site/question.py; the words by hash ========== -->
    <section class="lf-hero lf-hero--page" aria-label="The Question">
      <div class="hero__media">{B.hero_picture('ra-bridge-dusk', 'The rope bridge at dusk, the treehouse lit at its far end')}</div>
      <div class="lf-hero__shade"></div>
      <div class="lf-hero__inner">
        <p class="lf-eyebrow">{e(w["eyebrow"])}</p>
        <h1 class="lf-h1">{e(w["h1"])}</h1>
        <p class="lf-lead">{e(w["lead"])}</p>
        <div class="lf-actions"><a href="#inquiry" class="lf-btn lf-btn--ghost">{e(w["step_h"].rstrip("."))}</a></div>
      </div>
    </section>

    <section class="lf-sec lf-light" aria-label="The evening">
      <div class="lf-wrap lf-split">
        <div class="lf-body tq-story lf-rise">{story}</div>
        <figure class="lf-photo lf-photo--tall lf-rise">{fire}</figure>
      </div>
    </section>

    <section class="lf-sec lf-parch" aria-labelledby="tq-ways-h">
      <div class="lf-wrap">
        <div class="lf-center"><h2 class="lf-h2 lf-rise" id="tq-ways-h">{e(w["ways_h"])}</h2></div>
        <div class="lf-pkgs tq-ways">{ways}</div>
        <div class="lf-body tq-notes lf-rise">
          <p><b>{e(w["weather_h"])}</b> {e(w["weather"])}</p>
          <p><b>{e(w["after_h"])}</b> {e(w["after"])}</p>
        </div>
      </div>
    </section>

    <section id="inquiry" class="lf-sec lf-light lf-bk-ask" aria-labelledby="bk-q">
      <div class="lf-bk-ask__in">
        <h2 class="lf-h2" id="bk-q">{e(w["step_h"])}</h2>
        <div class="lf-lead ps-intro"><p>{e(w["step"])}</p></div>
        {form_html()}
        <div class="lf-body tq-sign">
          <p>{e(w["talk"])}</p>
          <p>{e(w["sign"])}<br>{e(w["sign_2"])}</p>
        </div>
      </div>
    </section>
'''
    return 'the-question.html', head, gtm, body, '/book', False


print(f'the question: words sha256 {Q.sha256()} ({"ON" if Q.on() else "off: no page written"}{", preview" if Q.PREVIEW else ""})')
if Q.check_words():
    raise SystemExit('THE QUESTION: words break a rule: ' + ', '.join(Q.check_words()))
PAGES = [page_the_question] if Q.on() else []

CSS = '''
/* The Question (scripts/site/question.py) */
.tq-story p { margin: 0 0 1.1em; font-size: 1.2rem; line-height: 1.6; }
.tq-ways { grid-template-columns: 1fr; max-width: 900px; margin-left: auto; margin-right: auto; }
@media (min-width: 900px) { .tq-ways { grid-template-columns: 1fr 1fr; } }
.tq-way { margin: 12px 0 0; font-size: 1.1rem; line-height: 1.55; }
.tq-notes { max-width: 44rem; margin: 36px auto 0; }
.tq-notes p { margin: 0 0 1em; }
.tq-sign { margin-top: 28px; }
.ps-question { padding-top: 0; }
.ps-question .lf-actions { justify-content: center; }
'''

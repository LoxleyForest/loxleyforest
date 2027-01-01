"""/eloping-in-north-georgia: the North Georgia elopement guide, laid out. Every word, row, link and the switch are in
scripts/site/elope_guide_words.py; nothing is written here. noindex and linked from nowhere until Mick's yes by hash."""
import html
import json
import sys

import build_v2 as B
import elope_guide_words as W

SLUG, WORDS = W.SLUG, W.WORDS
URL = B.SITE + '/' + SLUG


def esc(s):
    return html.escape(s, quote=False)


def attr(s):
    return html.escape(s, quote=True)


def faq_schema():
    data = {'@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in WORDS['faq']]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + '</script>'


def row_html(r, ours=False):
    option, price, includes, url, label, read, *second = r
    link = (f'<a href="{attr(url)}">{esc(label)}</a>' if ours
            else f'<a href="{attr(url)}" rel="nofollow noopener" target="_blank">{esc(label)}</a>')
    if second:
        link += f' and <a href="{attr(second[0])}" rel="nofollow noopener" target="_blank">{esc(second[1])}</a>'
    cols = WORDS['cost_cols']
    return (f'<tr{" class=\"is-ours\"" if ours else ""}><td data-label="{attr(cols[0])}"><b>{esc(option)}</b></td><td data-label="{attr(cols[1])}">{esc(price)}</td>'
            f'<td data-label="{attr(cols[2])}">{esc(includes)}</td><td data-label="{attr(cols[3])}">{link}</td><td data-label="{attr(cols[4])}">{esc(read)}</td></tr>')


def page_guide():
    w = WORDS
    head, gtm = sys.modules['lfpage_gift'].head_for(w['title'], w['meta'], URL, noindex=not W.on())
    head = head.replace('</head>', '  ' + faq_schema() + '\n</head>', 1)
    rows = ''.join(row_html(r) for r in w['rivals']) + ''.join(row_html(r, ours=True) for r in W.our_rows())
    law = ''.join(f'<li><b>{esc(h)}</b> {esc(t)}</li>' for h, t in w['law'])
    ways = ''
    for i, (title, text, good, harder) in enumerate(w['ways'], 1):
        extra = ''
        if i == 5:
            extra = (f'<p>{esc(w["way5_walk"])}</p>'
                     f'<p class="eg-wrong-h"><b>{esc(w["way5_wrong_h"])}</b></p><ul class="lf-acorns">' + ''.join(f'<li>{esc(x)}</li>' for x in w['way5_wrong']) + '</ul>'
                     f'<p>{esc(w["way5_link"])} <a href="/elopements">{esc(w["way5_link_text"])}</a>.</p>')
        ways += (f'<article class="eg-way"><h3 class="lf-h3">{i}. {esc(title)}</h3>'
                 + (f'<p>{esc(text)}</p>' if text else '')
                 + (f'<p><b>Good:</b> {esc(good)}</p>' if good else '')
                 + (f'<p><b>Harder:</b> {esc(harder)}</p>' if harder else '')
                 + extra + '</article>')
    faq = ''.join(f'<details class="lf-faq__item"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in w['faq'])
    photo = B.pic('aerial-bridge', 'From above: the hundred-foot rope bridge through the canopy at golden hour', '(min-width: 900px) 50vw, 100vw')
    body = f'''
    <!-- ========== The North Georgia elopement guide, scripts/site/pages/elope_guide.py; the words by hash ========== -->
    <section class="lf-sec lf-dark eg-top" aria-labelledby="eg-h1">
      <div class="lf-wrap">
        <p class="lf-eyebrow">{esc(w["eyebrow"])}</p>
        <h1 class="lf-h1" id="eg-h1">{esc(w["h1"])}</h1>
        <p class="lf-lead">{esc(w["intro_1"])}</p>
        <p class="lf-lead">{esc(w["intro_2"])}</p>
      </div>
    </section>

    <section class="lf-sec lf-light" aria-labelledby="eg-cost-h">
      <div class="lf-wrap">
        <p class="lf-eyebrow lf-rise">{esc(w["cost_h"])}</p>
        <h2 class="lf-h2 lf-rise" id="eg-cost-h">{esc(w["cost_h"])}</h2>
        <p class="lf-lead lf-rise">{esc(w["cost_lead"])}</p>
        <div class="eg-tablewrap lf-rise"><table class="eg-table"><thead><tr>{''.join(f'<th scope="col">{esc(c)}</th>' for c in w["cost_cols"])}</tr></thead><tbody>{rows}</tbody></table></div>
        <p class="lf-body lf-rise">{esc(w["after_table"])}</p>
      </div>
    </section>

    <section class="lf-sec lf-parch" aria-labelledby="eg-law-h">
      <div class="lf-wrap">
        <p class="lf-eyebrow lf-rise">Georgia law</p>
        <h2 class="lf-h2 lf-rise" id="eg-law-h">{esc(w["law_h"])}</h2>
        <p class="lf-lead lf-rise">{esc(w["law_lead"])}</p>
        <ul class="lf-acorns eg-law lf-rise">{law}</ul>
        <p class="lf-body eg-note lf-rise">{esc(w["law_note"])}</p>
      </div>
    </section>

    <section class="lf-sec lf-light" aria-labelledby="eg-ways-h">
      <div class="lf-wrap lf-split">
        <div>
          <p class="lf-eyebrow lf-rise">{esc(w["ways_h"])}</p>
          <h2 class="lf-h2 lf-rise" id="eg-ways-h">{esc(w["ways_h"])}</h2>
          <div class="eg-ways lf-rise">{ways}</div>
        </div>
        <figure class="lf-photo lf-photo--tall lf-rise">{photo}</figure>
      </div>
    </section>

    <section class="lf-sec lf-parch" aria-labelledby="eg-faq-h">
      <div class="lf-wrap lf-faq">
        <p class="lf-eyebrow lf-rise">Questions</p>
        <h2 class="lf-h2 lf-rise" id="eg-faq-h">{esc(w["faq_h"])}</h2>
        <div class="lf-faq__list lf-rise">{faq}</div>
      </div>
    </section>

    <section class="lf-sec lf-dark eg-close" aria-label="About this guide">
      <div class="lf-wrap">{''.join(f'<p class="lf-body">{esc(x)}</p>' for x in w["close"])}</div>
    </section>
'''
    return SLUG + '.html', head, gtm, body, '/book', False


print(f"elopement guide: words sha256 {W.words_sha256()} ({'ON' if W.on() else 'not yet his'})")
PAGES = [page_guide]

CSS = '''
.eg-top { padding-top: calc(var(--hdr-h) + clamp(40px, 7vw, 80px)); }
.eg-top .lf-h1 { font-size: clamp(2.2rem, 6vw, 3.6rem); }
.eg-top .lf-lead + .lf-lead { margin-top: 18px; }
.eg-tablewrap { margin: 24px 0 20px; overflow-x: auto; }
.eg-table { width: 100%; border-collapse: collapse; font-size: 1rem; line-height: 1.45; }
.eg-table th, .eg-table td { text-align: left; vertical-align: top; padding: 12px 14px 12px 0; border-bottom: 1px solid rgba(61, 50, 40, 0.16); }
.eg-table th { font-family: 'Inter', sans-serif; font-size: .78rem; letter-spacing: .14em; text-transform: uppercase; color: var(--forest-deep, #1a2e1a); }
.eg-table tr.is-ours td { background: rgba(196, 162, 101, 0.08); }
.eg-table a { color: inherit; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
@media (max-width: 767px) {
  .eg-table thead { display: none; }
  .eg-table tr { display: block; padding: 14px 0; border-bottom: 1px solid rgba(61, 50, 40, 0.16); }
  .eg-table td { display: block; border: 0; padding: 4px 0; }
  .eg-table td::before { content: attr(data-label); display: block; font-family: 'Inter', sans-serif; font-size: .72rem; letter-spacing: .12em; text-transform: uppercase; opacity: .7; margin-top: 6px; }
  .eg-table tr.is-ours td { background: none; }
  .eg-table tr.is-ours { background: rgba(196, 162, 101, 0.1); padding-left: 10px; padding-right: 10px; }
}
.eg-law li { margin-bottom: 12px; }
.eg-note { margin-top: 18px; font-size: .98rem; opacity: .85; }
.eg-ways { display: grid; gap: 26px; }
.eg-way p { margin: 8px 0 0; }
.eg-way .lf-acorns { margin: 10px 0 12px; }
.eg-wrong-h { margin-top: 14px; }
.eg-way a { color: inherit; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 3px; }
.eg-close .lf-body { opacity: .8; font-size: .98rem; margin: 6px 0; }
'''

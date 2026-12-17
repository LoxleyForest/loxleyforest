"""The thank-you pages: /booking-confirmed (Hostfully's redirect after a booking), /success
(where every Netlify form lands) and, since 2026-11-04, /success-elopement (where the elopement
form lands, so its inquiries can count on their own Google Ads action). All keep noindex.
Warm and short: the message, Mick and Livy, a way home and a way to the treehouse."""
import re

import build_v2 as B


def tidy(head):
    """head_from adds a blank line before </head> on every build when there is no preload;
    keep it at one so a rebuild writes the same file (reported to the Forge)."""
    return re.sub(r'\s*</head>\n$', '\n</head>\n', head)


def note(eyebrow, h1, lead, words, photo):
    words = ''.join(f'\n          <p>{p}</p>' for p in words)
    body = f'''
          <div class="lf-body">{words}
          </div>''' if words else ''
    return f'''
    <section class="lf-sec lf-dark lf-note" aria-labelledby="nt-h">
      <div class="lf-wrap lf-split">
        <div>
          <p class="lf-eyebrow">{eyebrow}</p>
          <h1 class="lf-h1" id="nt-h">{h1}</h1>
          <p class="lf-lead">{lead}</p>{body}
          <p class="lf-note__sign">Mick &amp; Livy</p>
          <div class="lf-actions"><a href="/" class="lf-link">Return home</a><a href="/treehouses" class="lf-link">See the treehouse</a></div>
        </div>
        <figure class="lf-photo">{photo}</figure>
      </div>
    </section>
'''


def page_booking_confirmed():
    head, gtm = B.head_from('booking-confirmed.html')
    head = tidy(head)
    body = note('Booking confirmed', 'Your crossing is confirmed.', 'The forest is expecting you.', [
        'Your dates are held, and your confirmation is on its way to your inbox. Before you arrive, everything you need will reach you: the way in, the threshold, what to carry and what to leave behind.',
        "We created and crafted this treehouse, and the experience around it, with our own hands, over many years, for exactly the stillness you're about to step into. It's our family's craft; for your stay, it's your homecoming. See you at the threshold."],
        B.pic('booking-confirmed', 'The treehouse canvas glowing at dusk, the rope bridge lit beside it', '(min-width: 900px) 50vw, 100vw', eager=True))
    return 'booking-confirmed.html', head, gtm, body, '/book', False


def page_success():
    head, gtm = B.head_from('success.html')
    head = tidy(head)
    body = note('Received', "The forest knows you're coming.", "We'll be in touch soon.", [],
                B.pic('eq3a0907', 'The treehouse at dusk, its canvas glowing, the rope bridge strung with lights', '(min-width: 900px) 50vw, 100vw', eager=True))
    return 'success.html', head, gtm, body, '/book', False


# The elopement form's own door (the Marketer's elopements memo, item 3, routed by the Chief,
# 2026-11-04): the words are /success's, unchanged, nothing new of Mick's; the photograph is the
# bridge from above, the elopements page's own. The path holds "/success" on purpose: the Form
# Inquiry trigger in Tag Manager matches by "contains" (loxley-rescue docs/site-tags.md, 2026-08-25),
# so the old action keeps counting elopement inquiries until Mick's "Elopement Inquiry" action and
# his trigger edit are published (docs/elopement-conversion.md); scripts/site/check_conversions.js
# proves which fires. The head is /success's with its own canonical: noindex, not in the sitemap.
SUCCESS_CANONICAL = '<link rel="canonical" href="https://loxleyforest.com/success">'


def page_success_elopement():
    import json
    import w1
    head, gtm = B.head_from('success.html')
    assert SUCCESS_CANONICAL in head, 'success.html lost its canonical; /success-elopement takes its head from it'
    head = tidy(head.replace(SUCCESS_CANONICAL, SUCCESS_CANONICAL.replace('/success', '/success-elopement'), 1))
    photo = B.pic('aerial-bridge', 'From above: the hundred-foot rope bridge through the canopy at golden hour', '(min-width: 900px) 50vw, 100vw', eager=True)
    if not w1.on():
        body = note('Received', "The forest knows you're coming.", "We'll be in touch soon.", [], photo)
        return 'success-elopement.html', head, gtm, body, '/book', False
    # W1 (the ledger, items 13 and 14; scripts/site/w1.py): "soon" is a time promise the by-hand route never makes. The
    # snippet loses it; the line under "The forest knows you're coming." reads the default, and when the ask came from
    # /your-day with the door's own read (js/offer.js keeps `next` in sessionStorage at the Ask, nothing in the address)
    # it reads that state's line: ruling 2's page or letter words in a second place, or the by-hand line.
    su = w1.WORDS['success']
    old = "Your message has reached us. We'll be in touch soon."
    assert old in head, 'success.html\'s snippet moved; items 13 and 14 read it'
    head = head.replace(old, su['meta'])
    body = note('Received', "The forest knows you're coming.", su['default'], [], photo)
    body = body.replace('<p class="lf-lead">', '<p class="lf-lead" data-w1-answer>', 1)
    # The lighter W1 (2026-12-16): the three states wait for the engine's routing read (w1.NEXT_LINES); without them
    # the page says the one default line to every ask and carries no script.
    if w1.NEXT_LINES:
        lines = json.dumps({k: su[k] for k in ('page', 'letter', 'by_hand')}, ensure_ascii=False).replace('</', '<\\/')
        body += f'''
    <script type="application/json" id="lf-w1-success">{lines}</script>
    <script>
      (function(){{
        // The door's read, kept by /your-day at the Ask (sessionStorage yd_next: page, letter or by_hand); shown once,
        // then forgotten. Any other arrival keeps the default line.
        try {{
          var next = sessionStorage.getItem('yd_next') || '';
          sessionStorage.removeItem('yd_next');
          var lines = JSON.parse(document.getElementById('lf-w1-success').textContent);
          var p = document.querySelector('[data-w1-answer]');
          if (p && lines[next]) p.textContent = lines[next];
        }} catch (e) {{}}
      }})();
    </script>
'''
    return 'success-elopement.html', head, gtm, body, '/book', False


PAGES = [page_booking_confirmed, page_success, page_success_elopement]

CSS = '''
.lf-note { min-height: 100svh; display: flex; align-items: center; padding-top: calc(var(--hdr-h) + clamp(40px, 7vw, 80px)); }
.lf-note > .lf-wrap { width: 100%; }
.lf-note .lf-h1 { font-size: clamp(2.6rem, 8vw, 4.6rem); }
.lf-note .lf-body { margin-top: 26px; }
.lf-note__sign { margin: 22px 0 0; font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-size: 1.35rem; color: var(--on-dark); }
.lf-note .lf-photo img { aspect-ratio: 3 / 2; object-fit: cover; }
'''

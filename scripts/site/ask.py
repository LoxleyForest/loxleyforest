"""A real wedding here, and the short ask (the Chief's build-day route of 2026-12-16, rulings 1 to 6, W1): on
/elopements, directly under the hero, a band of six to eight pictures of the Dec 12 wedding and, right under its lead picture, a three-field
ask (a first name, an email, a date or month), so a couple arriving from an Instagram ad sees it happened and meets a
door near the top. With it on, the phone's one fixed button (js/global.js INQUIRE_FAB, live since 2026-11-08, its
approved words kept) points at the short ask instead of the bottom form, and the page counts four steps through
js/funnel.js: ask_bar_shown, ask_bar_tap, ask_seen, ask_sent (the engine's half is the Forge's; until it takes the
names they 400 harmlessly).

THE SLOTS. Every word a visitor reads here is the Writer's, by Mick's hash; the seat writes none. The pictures are
Mick's picks, with the couple's yes covering the website; none is on this branch or in any preview until he rules
(the Chief, ruling 4). While a required slot is empty, a picture is missing, or the hash is not approved, band() and
script() return '' and CSS is '': every built page and css/v2-pages.css are byte for byte main's.

LF_PREVIEW_ASK=1 at build draws marked placeholders in the empty slots and boxes for the missing pictures, for the
seat's checks and a preview; never a committed build, and plainly not words.

THE POST (the Forge's answer by the Chief, 2026-12-16, read from the first reply's code): the same Netlify form,
"elopement-inquiry", landing on /success-elopement as the full form does, so the conversion fires as today. Keys:
  names           a first name, or both; letters (accented too), spaces, a hyphen, an apostrophe and "&" only, checked on
                  the page before it sends, because a digit or an odd mark lands the ask on Mick by hand (a field called
                  first_name is not read at all). The Forge's greeted cases: "Anne-Marie", "O'Neil", "D’Arcy",
                  "Anne-Marie & Seán".
  email
  preferred_date  a day, a month, or EMPTY; the "not sure yet" box empties it, since those words in the field go to
                  him by hand; an empty date gets the reply with no dates paragraph
  phone, guest_count, package, referral, vision   present and EMPTY (an empty package sends the not-sure first reply).
                  They are here because Netlify takes a form's field list from the first copy it meets, and this copy
                  sits above the full form.
  page, list, check_in, the ad fields, src, bot-field   as the full form sends them.
No second "tell us more" post is built: the full form stays at the bottom, untouched.

THE FULL FORM IS LIFTED BY OTHER PAGES. /your-day (pages/offer.py) and the landing pages (pages/pseo.py) take
/elopements' form by matching its opening tag, class="lf-form lf-form--light" and the name, and take the FIRST match.
The short ask sits above the full form, so its tag carries a third class (lf-ask__form) and does not match: without
it, every one of those pages would carry the three-field form in place of the full one the moment this is switched on
(found in the trial merge with W1, 2026-12-16; check_ask.js holds it).

THE PARTIAL. band(page) takes the page's path for the hidden "page" field, so an ad landing page (pages/pseo.py) can
take the same block later; today only /elopements places it (ruling 1).
"""
import hashlib
import json
import os
import re

PREVIEW = os.environ.get('LF_PREVIEW_ASK') == '1'
APPROVED_SHA256 = None   # Mick's yes names the hash the build prints

# (key, required, what the slot is for). The words themselves are in WORDS, all empty.
SLOTS = [
    ('band_headline', True, 'the band headline: a wedding happened here'),
    ('band_caption', False, 'one caption line under the pictures'),
    ('ask_heading', False, 'a short line over the three fields'),
    ('names_label', True, 'the label of the first field: a first name, or both first names'),
    ('names_help', True, 'the kind line shown when the name holds a digit or a mark: letters only, please'),
    ('not_sure_label', True, 'the label of the box that leaves the date empty: not sure yet'),
    ('ask_button', True, "the short ask's button"),
    ('ask_note', False, 'one small line under the button; no promise of a reply within minutes (the Forge: one first reply per address, ever)'),
]
WORDS = {key: '' for key, _, _ in SLOTS}

# Words the page already says, reused as they stand (the full form's labels, pages/elopements.py): not new words.
EMAIL_LABEL = 'Email'
DATE_LABEL = 'Preferred date or month'
DATE_HINT = 'e.g. May 2027 or 5/12/2027'

# The picture slots, in the order the band shows them. (slot, the file's name in images/v2 without -800.webp or None,
# its alt sentence, what the slot wants: the seat's note for Mick's picking, never shown outside a preview). The lead
# is slot 1; six filled slots turn the band on, seven and eight are optional. The alt is a word a visitor can read, so
# files and alts are inside the hash. No name, first name or town in an alt.
# The last value is the picture's FOCUS POINT (the Chief, 2026-12-16), None or a CSS position such as '50% 30%'
# (across, then down): where the frame holds when it cuts the picture, so a pick need not be centred. The lead is cut
# square on a phone and the others square everywhere; a face a third of the way down wants about '50% 30%'. It is
# how a picture sits, not a word, so it is outside the hash.
PICTURES = [
    ('1-lead', None, '', 'THE LEAD, upright: the two of them, the bridge or the fire plainly Loxley', None),
    ('2', None, '', 'the vows: the ceremony itself', None),
    ('3', None, '', 'the walk: the two of them crossing or arriving', None),
    ('4', None, '', 'a detail: the rings, the bouquet or the fire lit', None),
    ('5', None, '', 'the toast or the first minutes married', None),
    ('6', None, '', 'the place: the treehouse or the bridge with them small in it', None),
    ('7', None, '', 'optional: his pick', None),
    ('8', None, '', 'optional: his pick', None),
]
MIN_PICTURES = 6

# The four steps this page sends with the band on (the Chief carries the names to the Forge, 2026-12-16).
STEPS = ('ask_bar_shown', 'ask_bar_tap', 'ask_seen', 'ask_sent')


def sha256():
    body = {'words': WORDS, 'pictures': [[slot, name, alt] for slot, name, alt, _, _ in PICTURES]}
    return hashlib.sha256(json.dumps(body, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def missing():
    """What still keeps the band off, in plain words."""
    out = [key for key, required, _ in SLOTS if required and not WORDS[key]]
    placed = [p for p in PICTURES if p[1]]
    if len(placed) < MIN_PICTURES:
        out.append(f'pictures ({len(placed)} of {MIN_PICTURES})')
    if not PICTURES[0][1]:
        out.append('the lead picture')
    if any(name and not alt for _, name, alt, _, _ in PICTURES):
        out.append('an alt sentence for a placed picture')
    return out


def on():
    return PREVIEW or (not missing() and APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256())


def target():
    """Where the hero's button and the phone's fixed button point: the short ask when on, the bottom form when off."""
    return '#ask' if on() else '#inquiry'


def _word(key):
    if WORDS[key]:
        return WORDS[key]
    if not PREVIEW:
        return ''
    what = next(w for k, _, w in SLOTS if k == key)
    return f'[SLOT {key}: {what}]'


def _picture(slot, name, alt, wants, focus=None):
    lead = slot.endswith('lead')
    cls = 'lf-wed__pic lf-wed__pic--lead' if lead else 'lf-wed__pic'
    if name:
        import build_v2 as B
        sizes = '(min-width: 900px) 50vw, 100vw' if lead else '(min-width: 900px) 25vw, 50vw'
        assert focus is None or re.fullmatch(r'\d{1,3}% \d{1,3}%', focus), 'a focus point reads like 50% 30%'
        hold = f' style="--lf-focus: {focus}"' if focus else ''
        return f'<figure class="{cls} lf-rise"{hold}>{B.pic(name, alt, sizes)}</figure>'
    if not PREVIEW:
        return ''
    hold = f' style="--lf-focus: {focus}"' if focus else ''
    return f'<figure class="{cls} lf-wed__pic--slot" data-slot="{slot}"{hold}><p>[PICTURE SLOT {slot}: {wants}]</p></figure>'


def band(page='/elopements'):
    """The band and the short ask, for the place directly under a page's hero; '' while off."""
    if not on():
        return ''
    import build_v2 as B
    # The order (the Chief, 2026-12-16: proof, then the door, inside about a screen and a half): the headline, the lead
    # picture, the short ask, then the other pictures two across, then the caption.
    lead = _picture(*PICTURES[0])
    pictures = ''.join(_picture(*p) for p in PICTURES[1:])
    caption = f'\n        <p class="lf-wed__cap lf-rise">{_word("band_caption")}</p>' if _word('band_caption') else ''
    heading = f'\n          <p class="lf-ask__head">{_word("ask_heading")}</p>' if _word('ask_heading') else ''
    note = f'\n            <p class="lf-ask__note">{_word("ask_note")}</p>' if _word('ask_note') else ''
    return f'''
    <!-- ========== A WEDDING HERE, AND THE SHORT ASK (scripts/site/ask.py) ========== -->
    <section class="lf-sec lf-parch lf-wed" id="wedding" aria-labelledby="wd-h">
      <div class="lf-wrap">
        <h2 class="lf-h2 lf-center lf-rise" id="wd-h">{_word('band_headline')}</h2>
        <div class="lf-wed__top">
        {lead}
        <div class="lf-ask lf-rise" id="ask">{heading}
          <form class="lf-form lf-form--light lf-ask__form" name="elopement-inquiry" method="POST" data-netlify="true" data-netlify-honeypot="bot-field" action="/success-elopement.html" data-lf-ask>
            <input type="hidden" name="form-name" value="elopement-inquiry">
            <input type="hidden" name="page" value="{page}">
            <input type="hidden" name="list" value="">
            <input type="hidden" name="check_in" value="">
            {B.ATTR_FIELDS}
            <input type="hidden" name="phone" value="">
            <input type="hidden" name="guest_count" value="">
            <input type="hidden" name="package" value="">
            <input type="hidden" name="referral" value="">
            <input type="hidden" name="vision" value="">
            <p style="display:none;"><label>Don't fill this out: <input name="bot-field"></label></p>

            <div class="lf-form__row">
              <label for="ask-names">{_word('names_label')}</label>
              <input type="text" id="ask-names" name="names" required autocomplete="given-name" aria-describedby="ask-names-help">
              <p class="lf-form__help lf-ask__help" id="ask-names-help" role="alert" hidden>{_word('names_help')}</p>
            </div>

            <div class="lf-form__row">
              <label for="ask-email">{EMAIL_LABEL}</label>
              <input type="email" id="ask-email" name="email" required autocomplete="email">
            </div>

            <div class="lf-form__row">
              <label for="ask-date">{DATE_LABEL}</label>
              <input type="text" id="ask-date" name="preferred_date" placeholder="{DATE_HINT}">
              <label class="lf-ask__unsure" for="ask-unsure"><input type="checkbox" id="ask-unsure"> <span>{_word('not_sure_label')}</span></label>
            </div>

            <button type="submit" class="lf-btn lf-btn--forest">{_word('ask_button')}</button>{note}
          </form>
        </div>
        </div>
        <div class="lf-wed__grid">{pictures}</div>{caption}
      </div>
    </section>
'''


def script():
    """The short ask's behaviour, the fixed button's new target and the four counts; '' while off. It sits at the end of
    the page's own body, before js/global.js, and waits for DOMContentLoaded so global.js has set the button first."""
    if not on():
        return ''
    return '''    <script>
      // The short ask (scripts/site/ask.py). Without script the form still posts; the engine then reads what it is sent.
      (function(){
        var form = document.querySelector('form[data-lf-ask]');
        var box = document.getElementById('ask');
        if (!form || !box) return;
        var body = document.body;
        var API = ((body && body.getAttribute('data-lf-api')) || '').replace(/\\/$/, '');
        var PATH = body && body.getAttribute('data-lf-path');
        var told = {};
        function tell(step) {
          if (told[step]) return;
          told[step] = true;
          try {
            var f = window.lfFunnel, entry = {};
            try { entry = JSON.parse(sessionStorage.getItem('gh_entry') || '{}') || {}; } catch (e) {}
            if (f && f.send && API && PATH) f.send(API, { visit: f.visit, step: step, path: PATH, src: entry.src, referrer: entry.referrer });
          } catch (e) {}
        }

        // The name: what the engine greets (the Forge ran them through the first reply, 2026-12-16): letters, accented
        // ones too, spaces, a hyphen, an apostrophe straight or curly, and "&" or "and" between two names. A digit, an
        // emoji or any other mark lands the ask on Mick by hand, so it shows the kind line instead.
        var names = form.querySelector('input[name="names"]');
        var help = document.getElementById('ask-names-help');
        var NAME = /^[\\p{L}][\\p{L}\\p{M} &'\u2019-]*$/u;
        function nameOk() { return NAME.test(names.value.trim()); }
        function showHelp(bad) { if (help) help.hidden = !bad; names.setAttribute('aria-invalid', bad ? 'true' : 'false'); }
        names.addEventListener('input', function(){ if (help && !help.hidden && nameOk()) showHelp(false); });

        // "Not sure yet" posts an EMPTY date: the words themselves would land the ask on Mick by hand.
        var date = form.querySelector('input[name="preferred_date"]');
        var unsure = document.getElementById('ask-unsure');
        if (unsure && date) {
          unsure.addEventListener('change', function(){
            if (unsure.checked) date.value = '';
            date.disabled = unsure.checked;   // a disabled field is not posted; the hidden twin below keeps the key
            twin.disabled = !unsure.checked;
          });
          var twin = document.createElement('input');
          twin.type = 'hidden'; twin.name = 'preferred_date'; twin.value = ''; twin.disabled = true;
          form.appendChild(twin);
          date.addEventListener('input', function(){ if (date.value) unsure.checked = false; });
        }

        form.addEventListener('submit', function(e){
          names.value = names.value.trim().replace(/\\s+/g, ' ');
          if (!nameOk()) { e.preventDefault(); showHelp(true); names.focus(); return; }
          tell('ask_sent');
        });

        if ('IntersectionObserver' in window) {
          new IntersectionObserver(function(entries){
            entries.forEach(function(en){ if (en.isIntersecting) tell('ask_seen'); });
          }, { threshold: 0.5 }).observe(form);
        }

        // The phone's one fixed button: the same button and words (js/global.js INQUIRE_FAB), pointed at the short ask.
        document.addEventListener('DOMContentLoaded', function(){
          var fab = document.querySelector('.book-fab.book-fab--inquire');
          if (!fab) return;
          fab.setAttribute('href', '#ask');
          fab.addEventListener('click', function(){ tell('ask_bar_tap'); });
          function drawn() {
            var s = getComputedStyle(fab);
            return s.display !== 'none' && !fab.classList.contains('is-hidden') && !fab.classList.contains('is-away');
          }
          function seen() { if (drawn()) tell('ask_bar_shown'); }
          seen();
          if ('MutationObserver' in window) new MutationObserver(seen).observe(fab, { attributes: true, attributeFilter: ['class'] });
          if ('IntersectionObserver' in window) {
            var here = false;
            new IntersectionObserver(function(entries){
              entries.forEach(function(en){ here = en.isIntersecting; });
              fab.classList.toggle('is-away', here);
            }, { threshold: 0.15 }).observe(box);
            // global.js lifts is-away when the bottom form leaves the screen; keep it down while the short ask is on it.
            if ('MutationObserver' in window) new MutationObserver(function(){
              if (here && !fab.classList.contains('is-away')) fab.classList.add('is-away');
            }).observe(fab, { attributes: true, attributeFilter: ['class'] });
          }
        });
      })();
    </script>
'''


_CSS = '''
.lf-wed__top { margin-top: 24px; }
/* A phone: the door inside the second screen (the Chief, 2026-12-16). The hero is 1.24 screens by itself, so the band
   opens tighter than a section does and the lead is cut square here (upright on a desk); if a pick loses a face to the
   square, give that picture an object-position or put 4 / 5 back, and the ask moves down about 86 px. The rule is
   the phone block further down, after the slot's own. */
.lf-wed__grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; margin-top: 44px; }
.lf-wed__pic { margin: 0; overflow: hidden; }
.lf-wed__pic img { display: block; width: 100%; height: 100%; aspect-ratio: 1 / 1; object-fit: cover; object-position: var(--lf-focus, 50% 50%); }
.lf-wed__pic--lead img { aspect-ratio: 4 / 5; }
.lf-wed__pic--slot { display: flex; align-items: center; justify-content: center; aspect-ratio: 1 / 1; padding: 14px; border: 2px dashed var(--stone, #6b6357); background: repeating-linear-gradient(45deg, rgba(61, 50, 40, 0.05) 0 12px, transparent 12px 24px); }
.lf-wed__pic--slot.lf-wed__pic--lead { aspect-ratio: 4 / 5; }
.lf-wed__pic--slot p { margin: 0; text-align: center; font: 500 0.75rem/1.5 'Montserrat', sans-serif; letter-spacing: 0.06em; color: var(--stone, #6b6357); }
/* An odd small one at the end (six or eight pictures in all) takes the row, so a phone shows no hole. */
@media (max-width: 899px) { .lf-wed__pic:last-child:nth-child(odd) { grid-column: 1 / -1; } .lf-wed__pic:last-child:nth-child(odd) img, .lf-wed__pic--slot:last-child:nth-child(odd) { aspect-ratio: 2 / 1; } }
.lf-wed__cap { max-width: 40rem; margin: 22px auto 0; text-align: center; font-family: 'Cormorant Garamond', Georgia, serif; font-style: italic; font-size: 1.3rem; line-height: 1.45; color: var(--stone); }
.lf-ask { max-width: 640px; margin: 22px auto 0; padding: 28px 22px; background: var(--cream, #fff); border: 1px solid rgba(61, 50, 40, 0.14); scroll-margin-top: 96px; }
.lf-ask__head { margin: 0 0 20px; text-align: center; font-family: 'Cormorant Garamond', Georgia, serif; font-size: 1.7rem; line-height: 1.3; color: var(--forest-deep); }
.lf-form .lf-ask__unsure { display: flex; align-items: center; gap: 12px; min-height: 44px; margin-top: 2px; font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 400; font-size: 1.12rem; letter-spacing: 0; text-transform: none; color: var(--bark); cursor: pointer; }
.lf-form.lf-form--light .lf-ask__unsure input[type] { flex: none; width: 22px; min-height: 0; height: 22px; padding: 0; -webkit-appearance: auto; appearance: auto; accent-color: var(--forest-deep); }
.lf-form.lf-form--light input[name="preferred_date"]:disabled { opacity: 0.45; }
.lf-ask__help { font-style: normal; color: #8a3324; }
.lf-ask__note { margin: 0; text-align: center; font-size: 1rem; font-style: italic; line-height: 1.55; color: var(--stone); }
@media (max-width: 899px) { .lf-sec.lf-wed { padding-top: 52px; } .lf-wed__top .lf-wed__pic--lead img, .lf-wed__top .lf-wed__pic--slot.lf-wed__pic--lead { aspect-ratio: 1 / 1; } }
/* The hero on a phone, only where the short ask is placed and only while it is on (the Chief, 2026-12-16): the picture
   is 38 percent of the screen instead of 62 (324 px on an 844 screen, the hero one screen in all), so the short ask
   begins about 1.68 screens down. The words block is untouched. A landing page that takes band() later needs its
   path added here. */
@media (max-width: 767px) { .v2[data-lf-path="/elopements"] .lf-hero--page .hero__media { height: 38.4svh; min-height: 300px; } }
@media (min-width: 900px) {
  .lf-wed__top { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: center; margin-top: 52px; }
  .lf-wed__grid { grid-template-columns: repeat(4, 1fr); gap: 12px; margin-top: 56px; }
  .lf-ask { margin: 0; padding: 36px 40px; }
}
'''
CSS = _CSS if on() else ''

print(f'first ask: sha256 {sha256()}; {"ON" if on() else "off"}{", preview placeholders" if PREVIEW else ""}; waits on: {", ".join(missing()) or "his hash"}')

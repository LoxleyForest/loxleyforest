"""QUIET PAGES: the pages that carry NO advertising or analytics tag at all, STAGED DARK (branch dark/privacy-pixel).
Mick's overnight order of 2026-12-26, relayed by the Chief: "Confirm in the staging diff that the pixel architecture
strictly excludes `/proposals` (zero retargeting on proposal visitors)."

WHAT THE AUDIT FOUND (2026-12-26, the public Tag Manager container, version 8): the site loads ONE Tag Manager
container on every page, and that container fires the Meta Pixel, Microsoft Clarity and Google's tags on every page
view. So today the pixel DOES load on /proposals, and on /success, where a proposal inquiry lands. Which tag fires
where is decided inside the Tag Manager account, which is Mick's hands and is not in this repo. What this repo CAN
enforce, and prove, is stronger: a quiet page does not load Tag Manager at all, so no tag in it, today's or any added
later, can run there.

WITH THE SWITCH ON:
  1. proposals.html is written with no Tag Manager snippet (head and noscript both gone).
  2. Its inquiry form lands on a confirmation page of its own, success-proposal.html, which is /success's page as
     built, word for word, also with no Tag Manager. The form itself is unchanged: the same Netlify form name, the same
     fields; only the address the browser goes to afterwards differs.
  3. Neither page is named to the next one: a tagged page the visitor goes to next (the menu leads to /, /elopements
     and the rest) is not told they came from /proposals. Since 2027-01-01 /proposals does this by naming only the
     site, see below; the landing page still sends nothing.
  4. scripts/ensure_gtm.py, which Netlify runs on every deploy and which puts Tag Manager back on any page missing it,
     leaves these pages alone and FAILS the deploy if one of them carries it.

THE PROPOSAL GUIDE, /where-to-propose-north-georgia (2027-01-01, the Chief's ruling, no served word changes, so no hash of
Mick's: it is not in sha256()): quiet too, built the same way. Every inquiry from it lands on /success-proposal. One thing
differs from the landing page: it tells the next page the site's name and not the page (strict-origin). Under "no
referrer" a browser also posts the form with its origin written as "null", which a form service may refuse.
Undo: take GUIDE out of PAGES and rebuild.

/PROPOSALS, THE SAME RULE (2027-01-01, the Chief's ruling, later than Mick's yes): it sent "no-referrer" from 2026-12-28 to
2027-01-01, so its inquiry was posted with the origin "null". It now uses strict-origin, as the guide does. This departs
from one line of the page Mick approved ("send no referrer"): the next page is now told the site's name. It is still never
told /proposals, which is what that line was for. sha256() is left as he approved it, so the record of his yes stands.

No word a visitor reads is written here. DARK. Off (every committed build) nothing of this runs and every page is
main's. On only by LF_PREVIEW_QUIET=1 or his hash.
"""
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-26-quiet-pages-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_QUIET') == '1'
APPROVED_SHA256 = 'dae2e8599b912a5121e9fbb1a7d9b0f522d91d2b17762778bc27c947e90242a7'   # Mick's own yes by hash, 2026-12-28 (chief docs/log.md at 433cfb0: "Yes by hash dae2e859, the quiet pages.")

PAGE = 'proposals.html'                 # the quiet page
LANDING = 'success-proposal.html'       # where its form lands; made from FROM as built
FROM = 'success.html'
GUIDE = 'where-to-propose-north-georgia.html'      # the proposal guide, quiet since 2027-01-01
PAGES = (PAGE, LANDING, GUIDE)
FORM_PAGES = (PAGE, GUIDE)              # every inquiry from these lands on LANDING
OLD_ACTION, NEW_ACTION = 'action="/success.html"', 'action="/success-proposal.html"'
REFERRER = '<meta name="referrer" content="no-referrer">'
FORM_REFERRER = '<meta name="referrer" content="strict-origin">'      # the pages with a form: the site's name, never the page
GUIDE_ACTION = 'action="/success-proposal.html" data-lf-landing="/success.html"'   # as pages/book.py writes the form
TAG_MARKS = ('googletagmanager.com', 'gtm.js', 'GTM-', 'connect.facebook.net', 'clarity.ms', 'googleadservices', 'doubleclick.net')
_HEAD_SNIPPET = re.compile(r'[ \t]*<!-- Google Tag Manager -->.*?<!-- End Google Tag Manager -->\n', re.S)
_BODY_SNIPPET = re.compile(r'[ \t]*<!-- Google Tag Manager \(noscript\) -->.*?<!-- End Google Tag Manager \(noscript\) -->\n', re.S)


def sha256():
    return hashlib.sha256(json.dumps({'no_tags_on': ['/proposals', '/success-proposal'], 'the_proposal_form_lands_on': '/success-proposal',
                                      'made_from': '/success, word for word', 'referrer': 'none sent from either page'},
                                     ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def quiet(html, referrer=REFERRER):
    """A page as built, with Tag Manager taken out whole and its referrer line put in."""
    out, a = _HEAD_SNIPPET.subn('', html, count=1)
    out, b = _BODY_SNIPPET.subn('', out, count=1)
    if a != 1 or b != 1:
        raise SystemExit('quiet_pages: the Tag Manager snippet is not where it was (head %d, body %d); nothing was written' % (a, b))
    left = [m for m in TAG_MARKS if m in out]
    if left:
        raise SystemExit('quiet_pages: a tag is still on the page after the snippet came out: ' + ', '.join(left))
    if '<meta name="viewport"' not in out:
        raise SystemExit('quiet_pages: no viewport line to set the referrer line under')
    return re.sub(r'(<meta name="viewport"[^>]*>\n)', lambda m: m.group(1) + '  ' + referrer + '\n', out, count=1)


def apply(name, html):
    """The whole page file. /proposals, and only the ladder's own page (known by its card); and the proposal guide."""
    if on() and name == GUIDE and GUIDE in PAGES:
        if html.count(GUIDE_ACTION) != 1:
            raise SystemExit("quiet_pages: the proposal guide's form moved its landing; nothing was written")
        return quiet(html.replace(GUIDE_ACTION, NEW_ACTION, 1), FORM_REFERRER)
    if not on() or name != PAGE or 'id="pr-stay-h"' not in html:
        return html
    if html.count(OLD_ACTION) != 1:
        raise SystemExit('quiet_pages: the proposal form no longer lands on /success.html; this switch is stale')
    return quiet(html.replace(OLD_ACTION, NEW_ACTION, 1), FORM_REFERRER)


def landing(name, html):
    """(file name, page) for the proposal form's own confirmation page, made from /success as built; None when off."""
    if not on() or name != FROM:
        return None
    canon = '<link rel="canonical" href="https://loxleyforest.com/success">'
    if html.count(canon) != 1:
        raise SystemExit('quiet_pages: /success lost its canonical line; the landing page takes its head from it')
    return LANDING, quiet(html.replace(canon, canon.replace('/success', '/success-proposal'), 1))


def hash_page():
    return '\n'.join([
        '# No tags on /proposals · hash page · staged dark', '',
        'Branch `dark/privacy-pixel`. Nothing here is live. Your order of Dec 26: "Confirm in the staging diff that the pixel architecture strictly excludes /proposals (zero retargeting on proposal visitors)."', '',
        '**The hash: `%s`**' % sha256(), '',
        '## What is true today', '',
        'The site loads one Tag Manager container on every page, and that container fires the Meta Pixel, Microsoft Clarity and Google\'s tags on every page view. So the pixel loads on /proposals today, and on /success, where a proposal inquiry lands. Which tag fires on which page is set inside the Tag Manager account, in your hands; this repo cannot see or change it.', '',
        '## What this does, and why it is stronger than a rule in Tag Manager', '',
        '1. /proposals stops loading Tag Manager at all. No tag in the container, today\'s or any added later, can run there.',
        '2. The proposal inquiry form lands on a confirmation page of its own, /success-proposal: the same page a general inquiry sees, word for word, with no Tag Manager on it either. The form is unchanged (the same form name and fields reach Netlify and the booking server); only where the browser goes afterwards differs.',
        '3. Both pages tell the browser to send no referrer, so the next page a visitor opens from the menu is not told they came from /proposals.',
        '4. The deploy step that puts Tag Manager back on any page missing it now leaves these two alone, and stops the deploy if either carries it.', '',
        '## What it costs', '',
        '- A proposal inquiry is no longer counted as a conversion in Google Ads, and no visit to /proposals is seen by Google Ads, Meta or Clarity. If you ever advertise The Question, those ads would have no conversion count from this page. That is the price of "zero retargeting", and it is yours to weigh.',
        '- Your own booking server\'s first-party count of visits still runs on these pages; it sends nothing to an advertiser.', '',
        '## What it does not do', '',
        '- It does not change what the pixel does on any other page. On /elopements and everywhere else the pixel fires as it does today.',
        '- A visitor who goes from /proposals to another page of the site is seen there as any visitor is. Only the two pages above are quiet.',
        '- Google Fonts are still fetched on these pages (the typefaces); that request goes to Google but carries no advertising tag and, with the referrer line, no page address.', '',
        'To turn it on, Mick names this hash. No word a visitor reads changes.', ''])


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('quiet_pages: %s at %s' % ('ON' if on() else 'off', sha256()))

"""THE PHOTOGRAPHER'S LINE ON /proposals, STAGED under its own hash (branch dark/proposals-photographer, 2026-12-30).
Counsel: never hide the photographer. ONE list line changes; the words came with the Chief's order and the seat wrote none.
It works on the built page, so the ladder's words and approved hash (ladder2027.py) are not touched.
apply() refuses to run if the line it replaces is not on the page exactly once.

DARK. Off (every committed build) nothing of this shows. On only by LF_PREVIEW_PROPOSALS_PHOTOGRAPHER=1 or his hash.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-30-proposals-photographer-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_PROPOSALS_PHOTOGRAPHER') == '1'
APPROVED_SHA256 = None   # Mick's own yes names the hash the build prints

PAGE = 'proposals.html'
OLD = 'A hidden-camera local pro photographer'
NEW = 'A local professional photographer, for your portraits at dusk and the moment you ask'


def sha256():
    return hashlib.sha256(json.dumps({'page': '/proposals', 'now': OLD, 'staged': NEW},
                                     ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def apply(name, html):
    if not on() or name != PAGE or 'id="pr-stay-h"' not in html:      # the ladder's own page, known by its card (as quiet_pages.py); a held landing page is built under the same name first
        return html
    old = '<li>%s</li>' % OLD
    if html.count(old) != 1 or html.count(OLD) != 1:
        raise SystemExit('proposals_photographer: the line is not on /proposals exactly once; this switch is stale')
    return html.replace(old, '<li>%s</li>' % NEW, 1)


def hash_page():
    return '''# The photographer's line on /proposals · hash page · staged dark

Branch `dark/proposals-photographer`. Nothing here is live. One line changes and nothing else on the page.

**The hash: `%s`**

| Today | With your yes |
|---|---|
| %s | %s |

Why: Counsel says never hide the photographer.

No other word on the page says hidden or secret camera. The page also says "We'll keep the secret." That is about the
question, not a camera, and it stays.

To turn it on, Mick names this hash.
''' % (sha256(), OLD, NEW)


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('proposals_photographer: %s at %s' % ('ON' if on() else 'off', sha256()))

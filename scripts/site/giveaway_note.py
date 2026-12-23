"""The giveaway page's one dated line above its rules, STAGED, under its own hash (branch dark/gift-lines).
Source, word for word: chief docs/briefs/2026-12-22-counsel-hold-pair-and-gift.md, Part B (4): "Do not reword
them... Add one line above the rules". The seat wrote none. The rules themselves are not touched: the line sits
OUTSIDE scripts/site/pages/giveaway.py's WORDS, whose approved hash (the rules as entered under) must not move.

DARK. Off (every committed build) nothing of this runs and the page is main's. On only by LF_PREVIEW_GIVEAWAY_NOTE=1
or his hash.
"""
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-22-giveaway-note-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_GIVEAWAY_NOTE') == '1'
APPROVED_SHA256 = 'f0a7cc78279dc075275e9770c54e3b33f9579786f21c0560446672bec991ae10'   # Mick's own yes names the hash the build prints

LINE = 'This giveaway closed on December 13, 2026, and was drawn on December 14. The rules below are kept as they were published.'


def sha256():
    return hashlib.sha256(LINE.encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def html():
    """The line as the page prints it, first thing above the rules; nothing when off."""
    return '\n      <p class="gw-kept"><em>%s</em></p>' % LINE if on() else ''


def hash_page():
    return '''# The giveaway page's dated line · hash page

Branch `dark/gift-lines`. Staged dark: nothing here is live. The line is Counsel's, word for word
(chief `docs/briefs/2026-12-22-counsel-hold-pair-and-gift.md`, Part B, point 4). It sits first above the rules,
in italics. Not one word of the rules changes, and their approved hash does not move.

**The hash: `%s`**

The line:

%s

To turn it on, Mick names this hash. It waits on nothing else.
''' % (sha256(), LINE)


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('giveaway_note: %s at %s' % ('ON' if on() else 'off', sha256()))

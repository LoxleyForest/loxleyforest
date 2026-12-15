"""Weekends kept for couples, on the plain-stay picker (the Chief's route of 2026-12-15 on Mick's ruling that day:
Fri Feb 19 + Sat Feb 20 and Fri Feb 26 + Sat Feb 27, 2027 are kept for couples and released to plain stays 14 days
out; the engine's half is the Forge's forge/kept-for-couples, behind its own switch).

THE SLOT. One line a guest reads when they tap a kept night: the Writer's words, by Mick's hash. It is EMPTY: the seat
writes no words of its own. With it empty, or its hash not approved, no page carries the block and js/gatehouse.js
treats a kept night as it treats any night that is not open, so every built page is byte for byte today's. The line
may use {{until}}, the day the night opens to a plain stay, written as a date ("Friday, February 5, 2027").

LF_PREVIEW_KEPT=1 at build shows a marked placeholder in the slot's place, for the seat's own checks and a preview;
never a committed build, and plainly not words.
"""
import hashlib
import json
import os

PREVIEW = os.environ.get('LF_PREVIEW_KEPT') == '1'
APPROVED_SHA256 = None   # Mick's yes names the hash the build prints

WORDS = {
    'kept_line': '',   # THE WRITER'S LINE, e.g. told it is kept for weddings and when it opens; may use {{until}}
}
PLACEHOLDER = '[THE WRITER\'S LINE GOES HERE: kept for weddings, opens {{until}}]'


def sha256():
    return hashlib.sha256(json.dumps(WORDS, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def on():
    return bool(WORDS['kept_line']) and APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256() or PREVIEW


def block():
    """The words block js/gatehouse.js reads, on the pages that mount the booking calendar; '' while off."""
    if not on():
        return ''
    line = WORDS['kept_line'] or PLACEHOLDER
    body = json.dumps({'line': line}, ensure_ascii=False).replace('</', '<\\/')
    return f'  <script type="application/json" id="lf-kept-words">{body}</script>\n'


print(f'kept weekends: the slot is {"filled" if WORDS["kept_line"] else "EMPTY (the Writer\'s line)"}; sha256 {sha256()}; {"ON" if on() else "off"}{", preview placeholder" if PREVIEW else ""}')

"""THE FOOTER'S YEAR, 2026 to 2027, STAGED DARK beside the privacy page (branch dark/privacy-page, the Chief's order, 2027-01-01):
"Build it dark and ready to go live in the same push as the privacy page. I'll name it to Mick in one line when he gives that yes."
It is its own switch: the privacy page's hash does not carry it, and either can go without the other.
TO TURN IT ON, once Mick has said yes to the line: APPROVED_SHA256 = the hash this module prints, rebuild, checks, push.
Every built page takes the line from build_v2.footer(). The invitation demo's two pages are made by hand: files() sets theirs.
"""
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PREVIEW = os.environ.get('LF_PREVIEW_FOOTER_YEAR') == '1'
APPROVED_SHA256 = None   # set after Mick's yes to the one line

OLD, NEW = '<span>&copy; 2026 Loxley Forest</span>', '<span>&copy; 2027 Loxley Forest</span>'
BY_HAND = ('private/invitation-demo-9b4e27/index.html', 'private/invitation-demo-9b4e27/your-day.html')


def sha256():
    return hashlib.sha256(('every footer: ' + NEW).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def line():
    return NEW if on() else OLD


def files():
    """The hand-made pages, set to the same line; the same answer however often it is asked."""
    for f in BY_HAND:
        path = os.path.join(ROOT, f)
        was = open(path, encoding='utf-8').read()
        if was.count(OLD) + was.count(NEW) != 1:
            raise SystemExit('footer_year: the footer line moved in ' + f)
        now = was.replace(OLD, line()).replace(NEW, line())
        if now != was:
            open(path, 'w', encoding='utf-8').write(now)
            print('wrote', f, len(now))


if __name__ == '__main__':
    print('footer_year: %s at %s' % ('ON' if on() else 'off', sha256()))

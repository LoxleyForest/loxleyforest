"""CUT A of the editorial room's first pass (2026-12-23), STAGED, under its own hash (branch dark/cut-a).
Source: chief docs/v2/2026-12-23-tank3-pass1-cut-sheet.md (chief 100b470), relayed by the Chief: on /elopements, the
paragraph above the footer goes. A clean cut: no word is written, none is moved. The seat wrote nothing.

The paragraph stands on /elopements only (one section of its own, "THE SMALL PRINT", in scripts/site/pages/elopements.py;
it has been on the page since the first site build of 2026-03-16). With the switch on the whole section is left out,
its rule line with it, so nothing empty is left behind. apply() refuses to run if the paragraph on the page is no
longer letter for letter the one here: then the page moved and this is stale.

DARK. Off (every committed build) nothing of this runs and the page is main's. On only by LF_PREVIEW_CUT_A=1 or his hash.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-23-cut-a-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_CUT_A') == '1'
APPROVED_SHA256 = '34ab332fd89486b635bfe991a887763d44b0864357f24f5701f47390c1ce2a2e'   # Mick's own yes names the hash the build prints

PAGE = '/elopements'
PARAGRAPH = ("Loxley Forest is a luxury treehouse accommodation where couples celebrate life's most meaningful moments: "
             "elopements, anniversaries, proposals, and intimate family gatherings, surrounded by 42 acres of mountain forest, 60 feet in the air.")
# The section as scripts/site/pages/elopements.py writes it, whole: this is what leaves the page.
BLOCK = ('    <!-- ========== THE SMALL PRINT ========== -->\n'
         '    <section class="lf-el-legal" aria-label="About Loxley Forest elopements">\n'
         '      <p>' + PARAGRAPH + '</p>\n'
         '    </section>\n')


def sha256():
    """The hash his approval names: the page, the paragraph cut, and that nothing is put in its place."""
    return hashlib.sha256(json.dumps({'page': PAGE, 'cut': PARAGRAPH, 'in_its_place': ''}, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def apply(body):
    """/elopements' body without the section. Only when on."""
    if not on():
        return body
    if body.count(BLOCK) != 1:
        raise SystemExit('cut_a: the paragraph above the footer on /elopements is no longer the one the room cut; this switch is stale')
    return body.replace(BLOCK, '', 1)


def hash_page():
    return '''# Cut A · the paragraph above the footer on /elopements · hash page

Branch `dark/cut-a`. Staged dark: nothing here is live. From the editorial room's first pass (chief
`docs/v2/2026-12-23-tank3-pass1-cut-sheet.md`), a kill by all three seats. A clean cut: no word is written.

**The hash: `%s`**

## What leaves /elopements

The paragraph directly above the footer, and the thin rule line over it:

> %s

## What takes its place

Nothing. The inquiry form is then the last thing on the page before the footer.

## What does not change

- Every other word, picture and price on /elopements.
- Every other page. This paragraph stands on /elopements only; no other page prints it.

To turn it on, Mick names this hash. It waits on nothing else.
''' % (sha256(), PARAGRAPH)


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('cut_a: %s at %s' % ('ON' if on() else 'off', sha256()))

"""ONE KIND QUESTION ON THE ELOPEMENT FORM, STAGED DARK (branch dark/form-question, the Chief's order, 2027-01-02).
One optional select on /elopements, right above "Tell us your vision": what the couple had in mind before they found us. No
right answer, nothing about money. Two wordings, each with its own hash; Mick picks one, or neither.

ONLY /elopements. The same form is copied onto /elope-in-dahlonega, /eloping-from-atlanta, /christmas-new-years-elopement and
/your-day; those copies are made before this runs, so they keep the form as it is. check_offer.js compares /your-day's form
with /elopements' and sets this one row aside.

THE FIELD is "picturing", with the same five values under both wordings, so a count reads the same whichever he picks. It is
never required. The engine ignores it (the Forge, 2027-01-02: run through the live code with each value, no answer moved); "just-two", not
"just-us", because guest_count already says just-us. The form host keeps it with the rest of the form.

TO TURN ONE ON: PICK = 'A' or 'B', APPROVED_SHA256 = the hash Mick named, rebuild, checks, push.
A preview: LF_PREVIEW_QUESTION=A or =B (=1 is the picked wording).
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2027-01-02-form-question-hash-page.md')

PICK = None
APPROVED_SHA256 = None
PREVIEW = os.environ.get('LF_PREVIEW_QUESTION') or None

PAGE = 'elopements.html'
FIELD = 'picturing'
VALUES = ('big-wedding', 'small-wedding', 'just-two', 'courthouse', 'still-dreaming')
WORDS = {
    'A': ('What were you picturing before you found us?',
          ('A big wedding', 'A small wedding', 'Just the two of us', 'The courthouse', 'Still dreaming')),
    'B': ('What was the plan before you found us?',
          ('A big wedding', 'A small wedding', 'Always just the two of us', 'The courthouse', 'No plan yet, still dreaming')),
}
FIRST = 'Select...'      # the form's own first line, as on its other three selects
_BEFORE = '            <div class="lf-form__row">\n              <label for="el-vision">Tell us your vision</label>\n'


def sha256(which=None):
    which = which or PICK or 'A'
    label, options = WORDS[which]
    return hashlib.sha256(json.dumps({'page': '/elopements', 'above': 'Tell us your vision', 'label': label, 'first_line': FIRST, 'options': list(options),
                                      'field': FIELD, 'values': list(VALUES), 'required': False},
                                     ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return PICK in WORDS and APPROVED_SHA256 == sha256(PICK)


def showing():
    """The wording this build writes: 'A', 'B' or None."""
    if PREVIEW:
        which = PICK if PREVIEW == '1' else PREVIEW
        if which not in WORDS:
            raise SystemExit('form_question: LF_PREVIEW_QUESTION names no wording: %r' % PREVIEW)
        return which
    return PICK if approved() else None


def on():
    return showing() is not None


def row(which):
    label, options = WORDS[which]
    return ('            <div class="lf-form__row">\n'
            '              <label for="el-%s">%s</label>\n'
            '              <select id="el-%s" name="%s">\n'
            '                <option value="">%s</option>\n' % (FIELD, label, FIELD, FIELD, FIRST)
            + ''.join('                <option value="%s">%s</option>\n' % vo for vo in zip(VALUES, options))
            + '              </select>\n            </div>\n\n')


def apply(name, html):
    which = showing()
    if name != PAGE or not which:
        return html
    if html.count(_BEFORE) != 1 or 'name="%s"' % FIELD in html:
        raise SystemExit('form_question: "Tell us your vision" moved on /elopements, or the question is already there; this switch is stale')
    return html.replace(_BEFORE, row(which) + _BEFORE, 1)


def hash_page():
    def words(w):
        label, options = WORDS[w]
        return '**The hash for %s: `%s`**\n\n> **%s**\n>\n%s' % (w, sha256(w), label, '\n'.join('> - %s' % o for o in (FIRST,) + options))
    return '''# One question on the elopement form: two wordings, pick one or neither

Branch `dark/form-question`. Nothing here is live. One optional drop-down on /elopements, right above "Tell us your vision".
A couple can skip it. It says nothing about money, and nothing else on the page changes.

## A

%s

## B

%s

## What it does

- The answer goes into the form's own record with the rest of what they send. It shows nothing to the couple and changes no price, page or letter.
- The copies of this form on the other pages do not get the question.

To turn one on, Mick names its hash.
''' % (words('A'), words('B'))


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('form_question: %s; A %s; B %s' % ('ON, ' + showing() if on() else 'off', sha256('A'), sha256('B')))

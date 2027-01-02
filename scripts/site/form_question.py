"""ONE KIND QUESTION ON THE ELOPEMENT FORM, STAGED DARK under its own hash (branch dark/form-question, the Chief's orders of
2027-01-02: "the question stays, wording B, optional ... hash 2 is the question, which goes with or after that page", the new
privacy page). One select right above "Tell us your vision" on the four pages that carry the form: what the couple had planned
before they found us. No right answer, nothing about money. Its neighbour, the open weekends and the price line, is
weekend_strip.py, under its own hash: either can go without the other.

/your-day also copies the form and does not get it; check_offer.js sets this row aside when it compares the two.

THE FIELD is "picturing", never required. The engine ignores it (the Forge, 2027-01-02: run through the live code with each
value, no answer moved); "just-two", not "just-us", because guest_count already says just-us. The form host keeps it with the
rest of the form.

TO TURN IT ON, with the new privacy page or after it: APPROVED_SHA256 = the hash Mick named, rebuild, checks, push.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2027-01-02-form-question-hash-page.md')

APPROVED_SHA256 = None
PREVIEW = os.environ.get('LF_PREVIEW_QUESTION') == '1'

PAGES = ('elopements.html', 'elope-in-dahlonega.html', 'eloping-from-atlanta.html', 'christmas-new-years-elopement.html')

LABEL = 'What was the plan before you found us?'
FIRST = 'Select...'      # the form's own first line, as on its other three selects
OPTIONS = (('big-wedding', 'A big wedding'), ('small-wedding', 'A small wedding'), ('just-two', 'Always just the two of us'),
           ('courthouse', 'The courthouse'), ('still-dreaming', 'No plan yet, still dreaming'))
FIELD = 'picturing'

_BEFORE = '            <div class="lf-form__row">\n              <label for="el-vision">Tell us your vision</label>\n'


def sha256():
    return hashlib.sha256(json.dumps({
        'question': LABEL, 'first_line': FIRST, 'choices': [list(o) for o in OPTIONS], 'field': FIELD, 'required': False,
        'right_above_tell_us_your_vision_on': ['/' + p[:-5] for p in PAGES]}, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def row():
    return ('            <div class="lf-form__row">\n'
            '              <label for="el-%s">%s</label>\n'
            '              <select id="el-%s" name="%s">\n'
            '                <option value="">%s</option>\n' % (FIELD, LABEL, FIELD, FIELD, FIRST)
            + ''.join('                <option value="%s">%s</option>\n' % vo for vo in OPTIONS)
            + '              </select>\n            </div>\n\n')


def apply(name, html):
    if name not in PAGES or not on():
        return html
    if html.count(_BEFORE) != 1 or 'name="%s"' % FIELD in html:
        raise SystemExit('form_question: "Tell us your vision" moved on %s, or the question is already on it; this switch is stale' % name)
    return html.replace(_BEFORE, row() + _BEFORE, 1)


def hash_page():
    return '''# One question on the elopement form

Branch `dark/form-question`. Nothing here is live. It goes live with the new privacy page or after it.

**The hash: `%s`**

Right above "Tell us your vision", one drop-down on /elopements, /elope-in-dahlonega, /eloping-from-atlanta and
/christmas-new-years-elopement. A couple can skip it.

> **%s**
>
%s

The answer goes into the form's own record with the rest of what they send.

To turn it on, Mick names this hash.
''' % (sha256(), LABEL, '\n'.join('> - %s' % o for o in (FIRST,) + tuple(t for _, t in OPTIONS)))


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('form_question: %s at %s' % ('ON' if on() else 'off', sha256()))

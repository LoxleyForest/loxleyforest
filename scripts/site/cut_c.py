"""CUT C of the editorial room's first pass (2026-12-23), STAGED, under its own hash (branch dark/cut-a).
The guest sentence, "Because Loxley Forest is our home and yours during your stay, all ceremony guests are welcomed as
part of your booking party.":
  1. leaves the note under the guest-count field of the inquiry form on every page that carries it (five pages);
  2. in /elopements' answer to "How many guests can attend?" it is REPLACED by Counsel's sentence.
Counsel: chief docs/briefs/2026-12-23-counsel-two-kills.md ("Line 1", points (b) and (c)), relayed by the Chief. The
replacement is his, letter for letter. The seat wrote none.

It works on each page AFTER it is built, so no approved words table is touched. apply() refuses to run if a page that
should carry the note or the answer does not carry it exactly once: then the page moved and this is stale.

DARK. Off (every committed build) nothing of this runs and every page is main's. On only by LF_PREVIEW_CUT_C=1 or his hash.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-23-cut-c-hash-page.md')

PREVIEW = os.environ.get('LF_PREVIEW_CUT_C') == '1'
APPROVED_SHA256 = '9472734ac42bf7b67c56418920b9543fddacc05a398f405086bc9f4fff2c5e12'   # Mick's own yes names the hash the build prints

SENTENCE = 'Because Loxley Forest is our home and yours during your stay, all ceremony guests are welcomed as part of your booking party.'
NOTE_PAGES = ['elopements.html', 'your-day.html', 'christmas-new-years-elopement.html', 'elope-in-dahlonega.html', 'eloping-from-atlanta.html']
NOTE_HTML = '\n              <p class="lf-form__help">' + SENTENCE + '</p>'
FAQ_PAGE = 'elopements.html'
FAQ_QUESTION = 'How many guests can attend?'
FAQ_FIRST = 'Each package is for the two of you and up to six guests.'
FAQ_NEW = 'Everyone who joins you is welcome in our home as part of your stay.'
FAQ_OLD_HTML = '<summary>' + FAQ_QUESTION + '</summary><p>' + FAQ_FIRST + ' ' + SENTENCE + '</p>'
FAQ_NEW_HTML = '<summary>' + FAQ_QUESTION + '</summary><p>' + FAQ_FIRST + ' ' + FAQ_NEW + '</p>'


def sha256():
    return hashlib.sha256(json.dumps({'cut_from_the_form_note_on': NOTE_PAGES, 'sentence': SENTENCE, 'faq_page': '/elopements', 'faq_question': FAQ_QUESTION,
                                      'faq_answer_now': FAQ_FIRST + ' ' + SENTENCE, 'faq_answer_staged': FAQ_FIRST + ' ' + FAQ_NEW,
                                      'pages_built_later_with_the_same_form': 'the note is left off there too'},
                                     ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def apply(name, body):
    if not on():
        return body
    # The five pages live today must carry the note exactly once. A page built later with the same form (the elopement
    # landing pages still held, e.g. /how-to-elope-in-georgia) loses the note the same way, so it never comes back.
    if name in NOTE_PAGES and body.count(NOTE_HTML) != 1:
        raise SystemExit('cut_c: %s no longer carries the form note exactly once; this switch is stale' % name)
    if body.count(NOTE_HTML) > 1:
        raise SystemExit('cut_c: %s carries the form note more than once' % name)
    body = body.replace(NOTE_HTML, '', 1)
    if name == FAQ_PAGE:
        if body.count(FAQ_OLD_HTML) != 1:
            raise SystemExit('cut_c: /elopements\' answer to "%s" is no longer the one Counsel read; this switch is stale' % FAQ_QUESTION)
        body = body.replace(FAQ_OLD_HTML, FAQ_NEW_HTML, 1)
    if SENTENCE in body:
        raise SystemExit('cut_c: %s still carries the sentence somewhere this cut does not know' % name)
    return body


def hash_page():
    return '''# Cut C · the guest sentence · hash page

Branch `dark/cut-a`. Staged dark: nothing here is live. From the editorial room's first pass, with Counsel's ruling and
wording (chief `docs/briefs/2026-12-23-counsel-two-kills.md`, "Line 1"). The one new sentence is Counsel's, letter for letter.

**The hash: `%s`**

## The sentence

> %s

## 1. It leaves the note under the guest-count field of the inquiry form, on five pages

%s

Nothing takes its place there. The field ("Just us", "2 to 6 guests") is unchanged.

The elopement landing pages not yet published (for one, /how-to-elope-in-georgia) use the same form. When one is built
later it comes without the note too, so the sentence does not return by a side door.

## 2. On /elopements, in the answer to "%s", it is replaced

Now: %s

Staged: %s

## What does not change

- The agreement a couple signs: it carries the protection in full (Counsel).
- Every other word on those five pages; /faq never carried the sentence.

To turn it on, Mick names this hash. It waits on nothing else.
''' % (sha256(), SENTENCE, '\n'.join('- /' + ('' if p == 'index.html' else p[:-5]) for p in NOTE_PAGES), FAQ_QUESTION, FAQ_FIRST + ' ' + SENTENCE, FAQ_FIRST + ' ' + FAQ_NEW)


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        os.makedirs(os.path.dirname(HASH_PAGE), exist_ok=True)
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('cut_c: %s at %s' % ('ON' if on() else 'off', sha256()))

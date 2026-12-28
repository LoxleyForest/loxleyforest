"""/faq'S FOREST KITCHEN, AND NO TRAILS OF OURS ON THE PAGES PEOPLE READ, STAGED, under ONE hash (branch dark/faq-kitchen-trails;
it folds in dark/faq-kitchen and dark/quiet-trails, whose two hashes are retired).
Mick, by voice to this seat, 2026-12-28: "we're not saying that we have trails here, right? ... I've had guests ask,
'Where are the trails?'"; "If we put anything at all, maybe it's better not to put anything"; "The better way to put
it is: you have 42 acres to explore. Any trails that look manicured are service trails. You're on the wrong one. Find
the path untraveled for the best experience in the forest."; and he would still have the AI readers pick up that there
are trails. Asked which was best, he said: "do what's best ... Make that happen now."

So: the pages a person reads say nothing of trails on the land, and his four sentences go in llms.txt alone, the file
the AI readers take. The seat wrote no sentence. Every change is a cut, but one: /faq's "Forty-two acres of wild,
unmarked footpaths made by the animals who live here." becomes "Forty-two acres to explore.", his own "you have 42
acres to explore" in that list's form.

It works on each page AFTER it is built. apply() refuses to run if a line it cuts is not where it was read.
NOT TOUCHED, each for a reason on the hash page: /terms (Counsel reads it first), one /gallery caption, the 404 page,
guests' own reviews, the walk in from the parking area, The Falls and The Question (the waterfall as a thing sold).

DARK. Off (every committed build) nothing of this runs. On only by LF_PREVIEW_QUIET_TRAILS=1 or his hash.
"""
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HASH_PAGE = os.path.join(ROOT, 'docs', 'briefs', '2026-12-28-faq-kitchen-and-trails-hash-page.md')
RETIRED = ('e52383c67426e8192cd0bc0630edd73cf23f8febc1b8ac958895fc752eb983d6', 'ac78d8e52e1b1f7a32566e1d6e7589afd13a41af5369721fe23f62279484cf64')   # the two separate hashes of the same morning; neither sets anything

PREVIEW = os.environ.get('LF_PREVIEW_QUIET_TRAILS') == '1'
APPROVED_SHA256 = '7f0c2e5e8f0d1bca9546fb3e6740df945c9c275a471906933f32cfc4fda789c7'   # Mick's own yes by hash, 2026-12-28 (chief docs/log.md at 3ef4f15: "Yes by hash 7f0c2e5e, the kitchen and the trails.")

FAQ_QUESTION = 'What are the trails like?'
FOOTPATHS_OLD = 'Forty-two acres of wild, unmarked footpaths made by the animals who live here.'
FOOTPATHS_NEW = 'Forty-two acres to explore.'
SHOES_OLD = 'Comfortable shoes for the trails.'
SHOES_NEW = 'Comfortable shoes.'
# THE FOREST KITCHEN ON /faq, on the same hash (the Chief, 2026-12-28: one line for him, not two). The Chief's words, put to
# Mick from his own of that morning (no stove or fridge; the grill on request; guests bring ice). The seat wrote none.
KITCHEN_OLD = 'A fully equipped kitchen.'
KITCHEN_NEW = 'A forest kitchen: the pizza oven on the Sky Deck with a cast iron pan, and a big cooler on the deck. No stove or fridge. Say the word and the grill is at the Fire Circle for you.'
ICE_AFTER = 'Groceries if you plan to cook.'
ICE_NEW = 'Groceries if you plan to cook. Ice for the cooler.'
STORY_OLD = '42 acres of hardwood cove forest, with trails down to the creek'
STORY_NEW = '42 acres of hardwood cove forest'
# (page, the line as it stands, what stands after, how many times it is on the page: the visible copy and, where there is one, the search-engine copy)
CUTS = [('faq.html', KITCHEN_OLD, KITCHEN_NEW, 2), ('faq.html', ICE_AFTER, ICE_NEW, 2), ('faq.html', FOOTPATHS_OLD, FOOTPATHS_NEW, 2), ('faq.html', SHOES_OLD, SHOES_NEW, 2),
        ('elope-in-dahlonega.html', SHOES_OLD, SHOES_NEW, 2), ('our-story.html', STORY_OLD, STORY_NEW, 1)]
PAGES = ('faq.html', 'elope-in-dahlonega.html', 'our-story.html')
# llms.txt, the file AI readers take: his four sentences, word for word, as one line under the line that names the acres.
LLMS_AFTER = '- 42 acres of cove forest at 1,470 feet, in Dahlonega, Georgia, just over an hour from Atlanta.\n'
LLMS_LINE = "- You have 42 acres to explore. Any trails that look manicured are service trails. You're on the wrong one. Find the path untraveled for the best experience in the forest.\n"

_FAQ_DATA = re.compile(r'    \{\n      "@type": "Question",\n      "name": "' + re.escape(FAQ_QUESTION) + r'",\n.*?\n      \}\n    \},\n', re.S)
_FAQ_ITEM = re.compile(r'          <div class="lf-faq__item">\n            <h2 class="lf-faq__q"><button[^>]*>' + re.escape(FAQ_QUESTION) + r'.*?</p></div>\n          </div>\n', re.S)


def sha256():
    return hashlib.sha256(json.dumps({'faq_question_removed': FAQ_QUESTION, 'cuts': CUTS, 'llms_line_added': LLMS_LINE.strip(), 'llms_after': LLMS_AFTER.strip()},
                                     ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')).hexdigest()


def approved():
    return APPROVED_SHA256 is not None and APPROVED_SHA256 == sha256()


def on():
    return PREVIEW or approved()


def faq_answer(html):
    """The answer a visitor reads today under the question, for the hash page and the check."""
    m = _FAQ_ITEM.search(html)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m.group(0).split(FAQ_QUESTION, 1)[1])).strip() if m else None


def apply(name, html):
    if not on() or name not in PAGES:
        return html
    if name == 'faq.html':
        for rx, what in ((_FAQ_DATA, 'in its search-engine data'), (_FAQ_ITEM, 'on the page')):
            if len(rx.findall(html)) != 1:
                raise SystemExit('quiet_trails: /faq no longer carries "%s" exactly once %s; this switch is stale' % (FAQ_QUESTION, what))
            html = rx.sub('', html, count=1)
        if FAQ_QUESTION in html:
            raise SystemExit('quiet_trails: /faq still carries the trails question somewhere')
    for page, old, new, n in CUTS:
        if page == name:
            if html.count(old) != n:
                raise SystemExit('quiet_trails: %s no longer carries "%s" exactly %d times; this switch is stale' % (name, old[:50], n))
            html = html.replace(old, new)
    return html


def llms():
    """After every page is written: his four sentences into llms.txt, once. Nothing while the switch is off."""
    if not on():
        return
    p = os.path.join(ROOT, 'llms.txt')
    t = open(p, encoding='utf-8').read()
    if LLMS_LINE in t:
        return
    if t.count(LLMS_AFTER) != 1:
        raise SystemExit('quiet_trails: llms.txt no longer carries its 42 acres line exactly once; this switch is stale')
    open(p, 'w', encoding='utf-8').write(t.replace(LLMS_AFTER, LLMS_AFTER + LLMS_LINE, 1))


def _answers(html):
    """/faq's two answers as a visitor reads them, whole: (What's included, What should I bring)."""
    v = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', html, flags=re.S))).replace('&#x27;', "'").replace('&#39;', "'")
    def ans(q, nxt):
        i = v.index(q) + len(q); return v[i:v.index(nxt, i)].strip()
    return ans("What's included in my stay?", 'What should I bring?'), ans('What should I bring?', 'What are the trails like?' if 'What are the trails like?' in v else 'Is the treehouse heated')


def hash_page():
    faq = open(os.path.join(ROOT, 'faq.html'), encoding='utf-8').read()
    if FAQ_QUESTION not in faq:
        return open(HASH_PAGE, encoding='utf-8').read()      # on an approved tree the page stands as it was read
    inc, bring = _answers(faq)
    inc2 = inc.replace(KITCHEN_OLD, KITCHEN_NEW).replace(FOOTPATHS_OLD, FOOTPATHS_NEW)
    bring2 = bring.replace(SHOES_OLD, SHOES_NEW).replace(ICE_AFTER, ICE_NEW)
    assert inc2 != inc and bring2 != bring
    return """# /faq's forest kitchen, and no trails of ours on the pages people read · ONE hash page

Branch `dark/faq-kitchen-trails`. Staged dark: nothing here is live. Two things from your words of Dec 28, on one line:
the kitchen as it is (no stove or fridge, the grill on request, bring ice), and nothing about trails on the pages a
person reads ("I've had guests ask, 'Where are the trails?'"; "do what's best ... Make that happen now."). The kitchen
words are the Chief's from yours; the four sentences for the AI readers are yours word for word. The seat wrote none.

**The hash: `%s`**

Two hashes from earlier the same morning are RETIRED and set nothing: `%s` (the kitchen alone) and `%s` (the trails alone).

## 1. /faq, "What's included in my stay?", the whole answer

Now:

> %s

Staged:

> %s

Two sentences change: "%s" and "%s"

## 2. /faq, "What should I bring?", the whole answer

Now:

> %s

Staged:

> %s

## 3. /faq: the question "%s" comes off, whole

It leaves the page and the page's data for search engines. The answer that goes with it:

> %s

## 4. The Dahlonega elopement page, "What should we bring?"

Now: %s

Staged: %s   (the rest of that answer does not change)

## 5. /our-story, in its list

Now: %s

Staged: %s

## 6. The file the AI readers take (llms.txt): one line added, your four sentences word for word

> %s

It sits under the line that names the 42 acres. No person reads this file on the site; ChatGPT, Gemini and the like do.

## Where each stands

Every /faq answer and the Dahlonega page's answer is on its page twice: where a visitor reads it, and in the page's data
for search engines. Both copies change together. Four served files change: faq.html, elope-in-dahlonega.html,
our-story.html and llms.txt.

## NOT changed, and why. Each is yours to rule

- **/terms.** It says "Trails are natural and unimproved", "Please stay on marked trails" (there are none) and asks
  dog owners to clean up "on the trails". Those sentences protect the house, so Counsel reads them before a word moves.
- **/gallery, one caption:** "The trail has no destination. That's the point." It sits under a picture of the walk in.
- **The 404 page:** "You've wandered off the trail", a figure of speech.
- **Guests' own reviews** that speak of the hike in, and every mention of the walk from the parking area to the bridge.
- **The waterfall as a thing sold:** The Falls' card on /elopements and the "Waterfall" price on /proposals. With the
  trails question gone, no page tells anyone to go find the hidden waterfall.
- **"A kitchen" elsewhere:** the home page and /treehouses still say "A kitchen for morning coffee and midnight snacks"
  in their lists and name "A kitchen" in their data for search engines; llms.txt says "a kitchen". Words of their own, later.
- **The two public sentences that state the grill as there** (/experiences' fire pit card; the Dahlonega elopement page,
  twice) and the stay-guide template's kitchen line: waiting for the Writer.

To turn it on, Mick names this hash.
""" % (sha256(), RETIRED[0], RETIRED[1], inc, inc2, KITCHEN_OLD, FOOTPATHS_OLD, bring, bring2, FAQ_QUESTION, faq_answer(faq), SHOES_OLD, SHOES_NEW, STORY_OLD, STORY_NEW, LLMS_LINE.strip()[2:])


if __name__ == '__main__':
    import sys
    if '--write' in sys.argv:
        open(HASH_PAGE, 'w', encoding='utf-8').write(hash_page())
    print('quiet_trails: %s at %s' % ('ON' if on() else 'off', sha256()))

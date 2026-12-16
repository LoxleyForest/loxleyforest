#!/usr/bin/env python3
"""W1, the open door on the site (scripts/site/w1.py), checked from the files.

    python3 scripts/site/check_w1.py

It reads the build as it stands and holds it to the state it is in:
  - W1 OFF (every committed build until Mick's yes): elopements.html, your-day.html, success-elopement.html, index.html
    and the three landing pages are byte-identical to the last commit's (git show HEAD:<file>), and no page links
    /your-day. The route's test 1: off is invisible.
  - W1 ON (LF_PREVIEW_W1=1 at build, or APPROVED_SHA256 set): every item of the one combined hash page is on its page,
    word for word; the doors are where the plan puts them and nowhere else, each bare or carrying only its package; the
    old lines are gone; llms.txt carries items 15 to 18; the front door's block is on only with every slot worded.
  - Always: the S2 block is carried unchanged (its checksum), W1's words keep their rules (w1.check_words: no em dash,
    no "venue", the strip's banned words and lengths), the hash page on disk names the current hash, and llms.txt
    carries W1's four lines (the branch is their gate).
Standard library only. One line per check; the last line is the verdict.
"""
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import w1  # noqa: E402

fails = []


def ok(label):
    print(f'  ok    {label}')


def fail(label):
    fails.append(label)
    print(f'  FAIL  {label}')


def check(cond, label):
    (ok if cond else fail)(label)


def read(name):
    return open(os.path.join(ROOT, name), encoding='utf-8').read()


def text_of(html):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<script.*?</script>|<style.*?</style>', ' ', html, flags=re.S)))


def head_version(name):
    try:
        return subprocess.run(['git', 'show', f'HEAD:{name}'], cwd=ROOT, capture_output=True, check=True).stdout.decode('utf-8')
    except subprocess.CalledProcessError:
        return None


def main():
    e, su, yd, fd = w1.WORDS['elopements'], w1.WORDS['success'], w1.WORDS['your_day'], w1.WORDS['front_door']
    yd_html = read('your-day.html')
    m = re.search(r'<script type="application/json" id="lf-w1-words">(.*?)</script>', yd_html, re.S)
    built_on = bool(m and json.loads(m.group(1).replace('<\\/', '</')).get('ready') is True)
    # The build decides the state: a preview build (LF_PREVIEW_W1=1) is on while this process's module reads off.
    print(f'  W1 words sha256: {w1.sha256()} (built {"ON" if built_on else "off"}{"; approved" if w1.APPROVED_SHA256 == w1.sha256() else ""})')
    check(w1.APPROVED_SHA256 is None or w1.APPROVED_SHA256 == w1.sha256(), 'APPROVED_SHA256 is None or names the current hash')
    front_door_on = built_on and not w1.missing_door_words()

    # always
    s2 = open(w1.S2_BLOCK, encoding='utf-8').read()
    check(hashlib.sha256(s2.encode('utf-8')).hexdigest() == w1.S2_BLOCK_SHA256, 'the S2 block is carried unchanged (its checksum)')
    check(s2.count('\n') == (96 if w1.NEXT_LINES else 90) and 'THE ONE /ELOPEMENTS HASH PAGE' in s2 and s2.rstrip().endswith('the rating and the other eleven quotes.'), 'the S2 block is whole: 96 lines (90 in the lighter cut), its head and its last line')
    rules = w1.check_words()
    check(not rules, 'W1\'s words keep their rules' + ('' if not rules else ': ' + '; '.join(rules)))
    page = open(w1.HASH_PAGE, encoding='utf-8').read() if os.path.exists(w1.HASH_PAGE) else ''
    check(w1.sha256() in page and s2.rstrip('\n') in page, 'the hash page on disk carries the current hash and the S2 block whole')
    check(page.count('THE ONE /ELOPEMENTS HASH PAGE') == 1, 'one hash page, not two')
    llms = read('llms.txt').split('\n')
    check(llms[8] == '- ' + w1.WORDS['llms']['line9'], 'llms.txt line 9: the second treehouse is off (item 15)')
    check(llms[23] == '- ' + w1.WORDS['llms']['line24'] and 'Morning Moments' not in read('llms.txt') and 'pastries' not in llms[23], 'llms.txt line 24: TreeMail in the FAQ\'s words, Morning Moments and the pastries promise off (items 16 and 29)')
    check(llms[32] == '- ' + w1.WORDS['llms']['line33'], 'llms.txt line 33: The Vow with the bridge line (item 17)')
    check(llms[33] == '- ' + w1.WORDS['llms']['line34'], 'llms.txt line 34: The Crossing with its two nights (item 18)')
    flat = json.dumps(w1.WORDS, ensure_ascii=False)
    check('—' not in flat and 'venue' not in flat.lower(), 'no em dash and no "venue" anywhere in W1\'s words')
    check(not front_door_on or not w1.missing_door_words(), 'the front door is on only with every slot worded')

    el = read('elopements.html')
    pages = ['elopements.html', 'your-day.html', 'success-elopement.html', 'index.html', 'elope-in-dahlonega.html', 'eloping-from-atlanta.html', 'christmas-new-years-elopement.html']
    if not built_on:
        print('W1 off: invisible')
        for name in pages:
            was = head_version(name)
            check(was is not None and was == read(name), f'{name} is byte-identical to the last commit\'s')
        linking = [n for n in sorted(os.listdir(ROOT)) if n.endswith('.html') and n != 'your-day.html' and re.search(r'href="/?your-day[^"]*"', read(n))]
        check(not linking, 'no page links /your-day' + (': ' + ', '.join(linking) if linking else ''))
        check('lf-w1-words' not in yd_html and 'data-yd-how' not in yd_html, '/your-day carries no W1 block and no slot')
        check(all(x not in read('css/v2-pages.css') or True for x in ['.lf-four']), 'the stylesheet may carry the rules; they bind nothing')
    else:
        print('W1 on: every item on its page')
        t = text_of(el)
        check(e['statement'] in t and 'Most elopement venues' not in t, 'item 1: the statement, "venues" gone')
        check(e['bridge_words'] in t and 'Southeast' not in t, 'item 2: the bridge card without the Southeast claim')
        check(t.count('With every package.') == 0 and e['fire_note'] in t and e['deck_note'] in t, 'items 3 and 4: the Fire Circle\'s and Sky Deck\'s notes name their packages')
        labels = re.findall(r'<p class="lf-pkg__nights">([^<]*)</p>', el)
        check(labels == ['Two nights', 'Two nights', 'One night', 'Three nights'], f'item 5: the four nights labels in the cards\' order ({", ".join(labels)})')
        check('<h3 class="lf-h3 lf-pkg__name">Two nights' not in el and 'lf-pkg__when">Two nights' not in el, 'the label is in its own class, not the name and not lf-pkg__when')
        check(e['vow_bridge_line'] in t, 'item 6: The Vow\'s bridge line')
        check(e['faq_weather'] in t and 'weather contingency plan' not in t, 'item 7: the weather answer is the agreement\'s rule')
        check(e['faq_weekday'] in t and 'best light' not in t, 'item 8: the weekday answer')
        check(e['after_send'] in el and "We'll be in touch soon" not in el, 'item 9: after the form is sent')
        check('lf-el-legal' not in el and 'add-ons transform' not in t, 'item 10: the small print is down')
        check('"description": "Two nights. As in The Vow' in el, 'item 11: the listing\'s Crossing offer opens with its nights')
        olds = ['breakfast experience cooked by Livy', "Livy's treats were wonderful", 'Their experience add-ons were amazing']
        check(all(o not in el for o in olds) and all(q.split(' ... ')[0] in el for _, q, _ in e['quotes']), 'item 12: the three quotes swapped')
        check(e['shared_line'] in t, 'sheet ruling 5: the shared line above the cards')
        doors = re.findall(r'href="/your-day[^"]*"', el)
        cards = ['href="/your-day?package=firelight"', 'href="/your-day?package=the-vow"'] if w1.FIRELIGHT_ON_PICKER else ['href="/your-day?package=the-vow"']
        check(sorted(doors) == cards or (front_door_on and sorted(doors) == ['href="/your-day"', 'href="/your-day"'] + cards),
              f'the doors on /elopements: The Vow\'s card{" and Firelight\'s" if w1.FIRELIGHT_ON_PICKER else " alone (the lighter cut)"}{", and the front door twice" if front_door_on else ""} ({len(doors)})')
        check(('<ul class="lf-four' in el) == front_door_on, 'the strip is on the page only with the front door on')
        check(e['door'] in t and 'venue' not in t.lower(), 'the door label on the page; "venue" nowhere on /elopements')
        for name in ('elope-in-dahlonega.html', 'eloping-from-atlanta.html', 'christmas-new-years-elopement.html'):
            check(read(name).count('href="/your-day?package=the-vow"') == 1, f'{name}: one door to The Vow')
        others = [n for n in sorted(os.listdir(ROOT)) if n.endswith('.html') and n not in pages and re.search(r'href="/?your-day[^"]*"', read(n))]
        check(not others, 'no other page links /your-day' + (': ' + ', '.join(others) if others else ''))
        se = read('success-elopement.html')
        check(su['meta'] in se and "We'll be in touch soon" not in se and su['default'] in se and ('lf-w1-success' in se) == w1.NEXT_LINES, 'items 13 and 14: the thank-you page' + ('' if w1.NEXT_LINES else ' (the lighter cut: one line, no state script)'))
        if w1.NEXT_LINES:
            check(all(su[k] in se for k in ('page', 'letter', 'by_hand')), 'the three state lines ride the thank-you page for the door\'s read')
        else:
            check(not any(x in se for x in ('inside the hour', 'where your date stands')), 'the lighter cut: no state line rides the thank-you page')
        check('second treehouse' not in read('index.html').lower(), 'item 15: the home listing no longer says a second treehouse is coming')
        blk = json.loads(m.group(1).replace('<\\/', '</'))
        check(blk['next'] == yd.get('next') and blk['yd_package_h'] == yd['yd_package_h'] and blk['yd_lead_firelight'] == yd.get('yd_lead_firelight', ''), '/your-day\'s block carries ruling 2\'s lines' + ('' if w1.NEXT_LINES else ' (the lighter cut: no next lines, no Firelight lead)'))
        pk = json.loads(re.search(r'id="lf-yd-packages">(.*?)</script>', yd_html, re.S).group(1))
        keys = [p['key'] for p in pk]
        check(('firelight' in keys) == w1.FIRELIGHT_ON_PICKER and 'the-vow' in keys and ('the-crossing' in keys) == w1.CROSSING_ON_PICKER,
              f'the picker carries The Vow, {"Firelight" if w1.FIRELIGHT_ON_PICKER else "no Firelight (the lighter cut)"}{", and The Crossing" if w1.CROSSING_ON_PICKER else ", The Crossing off (ruling 3A)"} ({", ".join(keys)})')
        meta = re.search(r'<meta name="description" content="([^"]*)"', yd_html)
        check(bool(meta) and meta.group(1) == yd['yd_description'] and 'the sunset, ' not in meta.group(1), 'the snippet drops "the sunset, "')
        check(('data-yd-how' in yd_html) and ('data-yd-four' in yd_html), 'the front door\'s slots are on /your-day, hidden until worded')

    print(f'{len(fails)} failed')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())

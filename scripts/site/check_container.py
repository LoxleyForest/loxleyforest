#!/usr/bin/env python3
"""The standing check on Tag Manager's PUBLIC container file (the Chief's yes, Sun Dec 27 2026): which tags the site's
container carries today, read from outside with no login.   python3 scripts/site/check_container.py [file]
RED while Microsoft Clarity (clarity.ms) is in it, and red on any tag that is not one of the kinds /privacy names:
Meta's pixel and Google's own tags. So it is red until Mick takes Clarity out and publishes, and goes red again if
Clarity or any new company's tag ever comes back. A check file only; no served file. It needs the network unless a
saved copy of the file is named. Read it before the unified /privacy hash is pushed, and after any change he makes."""
import re
import sys
import urllib.request

ID = 'GTM-5N4BX66K'
# The kinds of tag the unified /privacy page names. Anything else in the container makes the page untrue.
ALLOWED = {'__cvt_5RM3Q': "Meta's pixel (the gallery template)", '__googtag': "Google's tag", '__gclidw': "Google's conversion linker", '__awct': 'a Google Ads conversion'}
OTHERS = re.compile(r'clarity\.ms|bat\.bing\.com|tiktok|snap\.licdn|linkedin|pinimg|pinterest|hotjar|fullstory|twitter\.com|ads-twitter', re.I)
fails = 0


def check(ok, what):
    global fails
    fails += 0 if ok else 1
    print(('  ok   ' if ok else '  FAIL ') + what)


src = open(sys.argv[1], encoding='utf-8').read() if len(sys.argv) > 1 else urllib.request.urlopen('https://www.googletagmanager.com/gtm.js?id=' + ID, timeout=30).read().decode('utf-8')
ver = re.search(r'"version":"(\d+)"', src)
i = src.index('"tags":')
tags = re.findall(r'\{"function":"(__[A-Za-z0-9_]+)"', src[i:src.index('"predicates":', i)])
print('The container %s, public file, version %s: %d tags' % (ID, ver.group(1) if ver else '?', len(tags)))
check(len(tags) > 0 and '__cvt_5RM3Q' in tags, 'the file was read and Meta\'s pixel is in it (so this check can see a tag)')
check(src.count('clarity.ms') == 0, 'clarity.ms appears %d times in the file (0 once Clarity is out)' % src.count('clarity.ms'))
unknown = sorted(set(t for t in tags if t not in ALLOWED))
check(unknown == [], 'every tag is one of the kinds /privacy names (%s)' % ', '.join(sorted(set(ALLOWED[t] for t in tags if t in ALLOWED))) + ('; NOT named: ' + ', '.join(unknown) if unknown else ''))
found = sorted(set(m.lower() for m in OTHERS.findall(src)))
check(found == [], 'no other company\'s address is in the file' + (': ' + ', '.join(found) if found else ''))
print('\ncheck_container: %d failed' % fails)
sys.exit(1 if fails else 0)

#!/usr/bin/env python3
"""Tell the search engines that share IndexNow (Bing, Yandex, Seznam, Naver and others) which pages
changed, so they fetch them now instead of on their own schedule. Run by hand only, after a push is live:

    python3 scripts/site/indexnow.py /elopements /faq

The key is the one file at the site's root named <key>.txt whose body is the key (the IndexNow rule:
the engines fetch https://loxleyforest.com/<key>.txt to prove the host is ours). Nothing else is sent:
the host, the key, the key's address and the page addresses. Standard library only. Prints the answer's
status: 200 or 202 is accepted; 400 a bad request; 403 the key file not found; 422 a page not on this
host; 429 too many. Never run it for a page that is not live.
"""
import glob
import json
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = 'https://loxleyforest.com'


def key():
    files = [f for f in glob.glob(os.path.join(ROOT, '*.txt')) if re.fullmatch(r'[0-9a-f]{32}\.txt', os.path.basename(f))]
    if len(files) != 1:
        sys.exit('expected one <key>.txt at the root, found %d' % len(files))
    return os.path.basename(files[0])[:-4]


def main(paths):
    if not paths:
        print(__doc__)
        return 2
    k = key()
    urls = [SITE + (p if p.startswith('/') else '/' + p) for p in paths]
    body = json.dumps({'host': 'loxleyforest.com', 'key': k, 'keyLocation': '%s/%s.txt' % (SITE, k), 'urlList': urls}).encode('utf-8')
    req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={'Content-Type': 'application/json; charset=utf-8'}, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            print('indexnow', r.status, 'for', len(urls), 'page(s)')
            return 0
    except urllib.error.HTTPError as e:
        print('indexnow refused', e.code, e.read().decode('utf-8', 'replace')[:200])
        return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Check a finished stay guide before it is pushed.

    python3 scripts/stay-guide/check.py private/stay-guide-2026-11-21-e67855

Fails (exit 1) on anything a guest must never see or the house's rules forbid:
  - a folder outside private/ or not named stay-guide-<arrival>-<six hex>
  - no noindex, or Tag Manager anywhere on the page
  - a {{...}} block, an <!-- EDIT --> comment, a [MICK RATIFIES] or [SCOUT] marker left in
  - the template's own stale description (October 9 to 12) still in the head
  - a nav pill with no section, or a section with no nav pill
  - an image or a private page the site does not have
  - a stylesheet, script, image or font from any host but Google Fonts
  - a late checkout promised, or an em dash (the house writes none)
  - the word sink, or a grill written as there (Mick, 2026-12-28: neither is advertised; the grill is an offer on request)
  - Yeti, or ice taken care of (the template's stale kitchen line: a brand name, and ice the house does not supply to a stay)
  - a working note (any HTML comment) left in the page's source; strip.py moves them out
  - the names hook missing: the #for reader, and a generic "Prepared for" line in the file
Warns (exit 0) on a dollar sign, so every price on the page is a deliberate one.
Standard library only. Prints one line per check; the last line is the verdict.
"""
import html as htmllib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
FONT_HOSTS = ("https://fonts.googleapis.com", "https://fonts.gstatic.com")


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    folder = (ROOT / argv[1]).resolve() if not pathlib.Path(argv[1]).is_absolute() else pathlib.Path(argv[1])
    fails, warns = [], []

    def ok(label):
        print(f"  ok    {label}")

    def fail(label):
        fails.append(label)
        print(f"  FAIL  {label}")

    def warn(label):
        warns.append(label)
        print(f"  warn  {label}")

    rel = folder.relative_to(ROOT) if folder.is_relative_to(ROOT) else folder
    if folder.parent != ROOT / "private" or not re.fullmatch(r"stay-guide-\d{4}-\d{2}-\d{2}-[0-9a-f]{6}", folder.name):
        fail(f"folder {rel} is not private/stay-guide-<arrival>-<six hex>")
    else:
        ok(f"folder {rel}")
    page = folder / "index.html"
    if not page.exists():
        fail("index.html missing")
        print(f"{len(fails)} failed")
        return 1
    html = page.read_text()
    others = [p.name for p in folder.iterdir() if p.name != "index.html"]
    if others:
        fail(f"the folder holds more than index.html: {', '.join(others)}")
    else:
        ok("index.html alone in the folder")

    # Unlisted, no Tag Manager.
    if '<meta name="robots" content="noindex, nofollow, noarchive">' in html:
        ok("noindex, nofollow, noarchive")
    else:
        fail("the noindex meta is missing or changed")
    if "GTM-" in html or "googletagmanager" in html:
        fail("Tag Manager on the page")
    else:
        ok("no Tag Manager")

    # Nothing of the writing left behind. The {{...}} blocks live in the markup; the style and
    # script blocks close with }} of their own.
    markup = re.sub(r"<style>.*?</style>|<script>.*?</script>", " ", html, flags=re.S)
    for pat, found, none in ((r"\{\{|\}\}", "a {{...}} block", "no {{...}} block left"),
                             (r"<!--\s*EDIT", "an EDIT comment", "no EDIT comment left"),
                             (r"\[MICK RATIFIES", "a [MICK RATIFIES] line", "no [MICK RATIFIES] line"),
                             (r"\[SCOUT", "a [SCOUT] marker", "no [SCOUT] marker"),
                             (r"October 9 to 12", "the template's stale description", "the description is this stay's"),
                             (r"late check-?out", "a late checkout", "no late checkout promised"),
                             ("—", "an em dash", "no em dash")):
        n = len(re.findall(pat, markup if pat.startswith(r"\{") else html, flags=re.I))
        if n:
            fail(f"{found} left on the page ({n})")
        else:
            ok(none)

    # MICK'S WORDS, by voice, 2026-12-28 (relayed by the Chief): "we don't advertise a sink. The sink is in the
    # bathroom, so just so that's clear, we don't say that." And the grill: "it's here. It's just not at the fire pit
    # anymore ... all they have to say is, 'Yeah, we'd like the grill at the fire,' and I'll make sure it's available."
    # So the word sink is refused anywhere a guest reads, and a grill is refused when it is written as there or
    # supplied. A warm offer of it on request passes, and so does a restaurant's name (Foothill Grill, Bourbon Street
    # Grille): only the small-letter word is read.
    words = re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<style>.*?</style>|<script>.*?</script>|<[^>]+>", " ", html, flags=re.S)))
    sinks = re.findall(r"[^.]{0,40}\b[Ss]inks?\b[^.]{0,30}", words)
    if sinks:
        fail(f"the word sink is on the page ({len(sinks)}): " + " | ".join(x.strip() for x in sinks[:3]))
    else:
        ok("the word sink is nowhere on the page")
    GRILL_AS_THERE = r"stainless steel grill|grill over|grill (?:that )?hammers|fire pit grill|there(?:'s|\u2019s| is) a (?:[\w-]+ ){0,3}grill|with a (?:[\w-]+ ){0,3}grill"
    grills = re.findall(r"[^.]{0,40}(?:" + GRILL_AS_THERE + r")[^.]{0,30}", words)
    if grills:
        fail(f"a grill is written as there ({len(grills)}): " + " | ".join(x.strip() for x in grills[:3]))
    else:
        ok("no grill written as there (an offer of it on request is fine)")

    # The template's stale forest kitchen line (the Chief, 2026-12-28): a brand name the letter law keeps out, and ice
    # promised to every stay when the house supplies it only for an elopement. Refused until new words land by his hash.
    stale = re.findall(r"[^.]{0,40}(?:\b[Yy]eti\b|ice (?:is )?taken care of)[^.]{0,30}", words)
    if stale:
        fail(f"the stale kitchen line is on the page, a brand name or ice promised ({len(stale)}): " + " | ".join(x.strip() for x in stale[:2]))
    else:
        ok("no brand-name cooler and no ice promised")

    # No working note in the page's source (the Chief, 2026-12-28): a guest who views source must not read where a
    # fact came from, whose words a block is or what was cut. scripts/stay-guide/strip.py moves them to docs/stay-guides/.
    notes = len(re.findall(r"<!--", html))
    if notes:
        fail(f"working notes left in the page's source ({notes} comments): run scripts/stay-guide/strip.py")
    else:
        ok("no working note in the page's source")

    # The names ride in the link.
    if "location.hash" in html and "for=" in html and 'id="for"' in html:
        ok("the names reader (#for=) is in place")
    else:
        fail("the names reader is missing")
    m = re.search(r'<div class="for" id="for">([^<]*)</div>', html)
    if m and re.fullmatch(r"Prepared for (the two of you|your family|you|both of you|the three of you|all of you)", m.group(1).strip()):
        ok(f'the file greets no one by name ("{m.group(1).strip()}")')
    else:
        fail(f'the "for" line is not a generic one: {m.group(1).strip() if m else "(missing)"}')

    # Nav pills and sections agree.
    pills = re.findall(r'<nav class="nav" id="nav">(.*?)</nav>', html, flags=re.S)
    hrefs = re.findall(r'href="#([\w-]+)"', pills[0]) if pills else []
    ids = set(re.findall(r'<(?:section|div) class="(?:[\w -]*)" id="([\w-]+)"', html))
    ids |= set(re.findall(r'<section id="([\w-]+)"', html))
    for h in hrefs:
        if h not in ids:
            fail(f"nav pill #{h} has no section")
    for i in ids:
        if i not in hrefs and i != "for":
            fail(f"section #{i} has no nav pill")
    if hrefs and all(h in ids for h in hrefs) and all(i in hrefs for i in ids if i != "for"):
        ok(f"{len(hrefs)} nav pills, each with its section, and no section without one")

    # Every picture and private page the site has.
    paths = set(re.findall(r'(?:src|href|content)="(?:https://loxleyforest\.com)?(/(?:images|private)/[^"#?]+)"', html))
    missing = []
    for p in sorted(paths):
        target = ROOT / htmllib.unescape(p).lstrip("/")
        if target.is_dir():
            target = target / "index.html"
        if not target.exists():
            missing.append(p)
    if missing:
        fail("not on the site: " + ", ".join(missing))
    else:
        ok(f"{len(paths)} images and private pages, all on the site")

    # Nothing fetched from another host but the fonts.
    fetched = re.findall(r'<(?:link|script|img|source|video|iframe)\b[^>]*?(?:href|src)="(https?://[^"]+)"', html)
    strangers = [u for u in fetched if not u.startswith(FONT_HOSTS)]
    if strangers:
        fail("fetched from outside: " + ", ".join(sorted(set(strangers))))
    else:
        ok("nothing fetched from outside but Google Fonts")

    # Prices are a deliberate choice, never a leftover.
    text = re.sub(r"<style>.*?</style>|<script>.*?</script>|<[^>]+>", " ", html, flags=re.S)
    dollars = re.findall(r"\$\s?\d+(?:[.,]\d+)*(?:\s+[\w'&;]+){0,3}", text)
    if dollars:
        warn("dollar signs on the page: " + "; ".join(" ".join(d.split()) for d in dollars))
    else:
        ok("no dollar sign on the page")

    print(f"{len(fails)} failed, {len(warns)} warned")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

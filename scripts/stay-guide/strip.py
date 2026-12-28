#!/usr/bin/env python3
"""Take the working notes out of a finished stay guide's source, before it is checked and pushed.

    python3 scripts/stay-guide/strip.py private/stay-guide-2026-11-14-abc123

A guide is written with notes in HTML comments: where each fact was read, whose words a block is, what was cut and
why. A guest who views the page's source would read them. This moves every comment into
docs/stay-guides/<folder>.md, which the site does not serve (scripts/publish.py leaves docs/ out), and leaves the
page with none. Nothing a visitor reads moves: it refuses to write if the page's visible text would change.
check.py refuses a guide that still carries a comment. Standard library only.
"""
import html as htmllib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]


def visible(t):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>|<!--.*?-->", " ", t, flags=re.S)))).strip()


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    folder = (ROOT / argv[1]).resolve()
    page = folder / "index.html"
    src = page.read_text()
    notes = [re.sub(r"\s+", " ", m).strip() for m in re.findall(r"<!--(.*?)-->", src, flags=re.S)]
    if not notes:
        print("no comment in the page; nothing to do")
        return 0
    out = re.sub(r"[ \t]*<!--.*?-->[ \t]*\n?", "", src, flags=re.S)
    if "<!--" in out or visible(out) != visible(src):
        print("refusing: the visible text would change, or a comment is left")
        return 1
    dest = ROOT / "docs" / "stay-guides" / (folder.name + ".md")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("# Working notes · %s\n\nTaken out of the page's source by scripts/stay-guide/strip.py, in the page's order. Not served.\n\n" % folder.name
                    + "\n\n".join("- " + n for n in notes) + "\n")
    page.write_text(out)
    print("moved %d notes to %s; the page carries none" % (len(notes), dest.relative_to(ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

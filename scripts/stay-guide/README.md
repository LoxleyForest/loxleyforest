# The stay guide

One unlisted page per stay, built from `template.html`, with the guests' days
written out stop by stop. The first one, for October 9 to 12, 2026, lives at
`private/field-guide-oct-2026-79af52/` and is the model.

## Make one

```
python3 scripts/stay-guide/new.py 2026-11-14 "November 14 to 16, 2026"
```

That makes `private/stay-guide-2026-11-14-<random>/index.html` with the dates
stamped. Then write every `{{...}}` block and follow each `<!-- EDIT -->`
comment. Delete the comments when done. Before the push:

```
python3 scripts/stay-guide/strip.py private/stay-guide-2026-11-14-<random>
python3 scripts/stay-guide/check.py private/stay-guide-2026-11-14-<random>
```

`strip.py` moves every working note (each HTML comment: where a fact was read,
whose words a block is) out of the page into `docs/stay-guides/`, which is not
served, so a guest who views the source reads none of the house's workings.
The check fails on anything left of the writing (a block, an EDIT comment, a
`[MICK RATIFIES]` or `[SCOUT]` marker), on a missing noindex or a Tag Manager
tag, a nav pill without its section, an image the site does not have, anything
fetched from a host but Google Fonts, a late checkout, an em dash, the word
sink, a grill written as there (it is offered on request, never stated), or a name in
the "Prepared for" line; it warns on every dollar sign. Push to `main`; Netlify
serves it in seconds.

## The rules

- **No guest names in the file, ever.** The page reads them from the link after
  the `#` (`#for=Jon%20and%20Amy`) and shows "Prepared for Jon and Amy". Share
  the link with that part attached. Nothing after a `#` reaches a server or a
  log.
- **Unlisted, not secret.** The folder gets a random suffix, the page carries
  `noindex`, and `robots.txt` blocks `/private/`. Anyone with the link can open
  it, so the page holds nothing a stranger could use: no booking numbers, no
  door codes, no addresses beyond the places in town.
- **Every fact checked the day it is written.** The forecast from weather.gov,
  hours and fees from each place's own site or the Forest Service, with the
  check date said on the page. The staff's Scout does this in one dispatch.
  Nothing from memory.
- **The evergreen sections stay evergreen.** Waterfalls, eat and drink, the
  treehouse: edit the badges per stay, keep the facts, and when a fact is
  corrected, correct it in `template.html` too.
- **The voice is Mick's.** Plain sentences from a man in the woods. No emoji,
  no stacked exclamation marks, "holler" not "ravine". A thing may be given,
  never discounted.

- **The Letter's entries are never read here (Counsel's condition and the Chief's order, Dec 30, 2026).** No Claude session, guide or tool ever opens, lists, exports or quotes what guests send through /private/letter-62a1b3/ (the Netlify form `anniversary-letter` and its notices in the mailbox). The page promises the letter is used to mail it back "and for nothing else". Work on the page itself, with made-up text, is fine. The letter is deleted once mailed; that is Mick's hand.

## What changes per stay

Hero note, the forecast grid, Book These Today, one section per day, the pack
list lines, the badges, the closing line. The guests' answers to the arrival
questionnaire (`/your-adventure`) say how hard to hike, whether water is in,
and whether it is tables or trails.

## The add-ons

The list of things we can have waiting (Dawn Table, firewood, tea, the s'mores
board, a cake) lives in `your-adventure.html` under the `EDIT: the add-ons`
comment, and in each guide's Book These Today block when a guest ticked one.
No prices on the questionnaire, by Mick's ruling on 2026-10-11: it is a wish
list, and the price comes in the reply, in his words. Keep the list current when
something is added or retired.

## Photos

All from `/images/`, listed with their subjects in the DAYS comment inside the
template. Reference them by absolute path; do not copy them into the folder.

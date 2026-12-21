# START HERE · THE BOOKMARK · written Mon Dec 21, 2026, 1:07 PM ET (read from the box), as Mick clears every session. A fresh seat with no memory works from this block alone; then read chief docs/handoff/2026-12-21-handoff.md, whose top block is the Chief's state at the clear. Everything under this block is the older record and is true only where this block does not say otherwise.

**The seat and its law.** The Architect of loxleyforest.com on the workshop. The Chief routes Mick's word by cross-session message (ListAgents: "chief"; the Forge is "Forge"; socket names change after a clearing). NOTHING A VISITOR SEES OR HEARS CHANGES WITHOUT MICK'S OWN YES BY HASH, relayed by the Chief; plumbing no visitor sees goes on the Chief's line. Every push to main is the live site in about twenty seconds: read the live page before saying it is up, and send the Chief the commit and the minute. Built pages are never hand-edited (scripts/site/pages/*.py, then `python3 scripts/site/build_v2.py`). The seat writes no sentence of its own; words come from Mick, the Writer or Counsel, by hash. No guest data on this box. Read `date` before writing a time. Commit only after reading a check's result.

**LIVE TODAY (main is 2150f62 plus notes), each read live after its merge:** house-mark 558f813 (10:38 AM, the Chief's line): js/offer.js tells the engine when the house's own browser looks at a couple's page. The bridge cut 04e094e (10:52 AM, his yes by hash 0eacdfa7): "rated for eight" and every number of people on the bridge are off four pages. Stone-fired 2150f62 (11:47 AM, his yes by hash eb955b12): "stone-fired" for "wood-fired" on /, /treehouses, /experiences, llms.txt. Yesterday: the hidden outage line (5924792) and /gift's two (b3a3e31).

**HIS GO IS Dec 23 to 24. FOUR DARK BRANCHES, all pushed, all carrying today's main, NOTHING MERGED. Each: a switch that ships off, a hash, a hash page in docs/briefs/, a check proving OFF equals main byte for byte.** A private preview is a copy outside the repo: `sh scripts/site/preview_copy.sh <dir> LF_PREVIEW_...=1`. Screens: `SCALE=3 node scripts/site/shoot.js <copy> <outdir> /path#anchor[:full]` (1170 wide for his phone); they sit in each worktree's tmp/ (ignored by git) for the Chief's review page. In a worktree the browser checks need `PLAYWRIGHT_CORE=$HOME/work/loxleyforest/scripts/logo/node_modules/playwright-core`.

1. **dark/ladder-2027-pages, 0cba60d (~/work/loxleyforest-dark-pages). THREE SWITCHES, THREE HASHES, each his to take alone:**
   - THE LADDER: LF_PREVIEW_LADDER=1, scripts/site/ladder2027.py + ladder_2027.json. Hash 9b8b8eb4371b70b0202da19b25a61494f3c617820aea51c76a8517b69fd12b96. His final names and lists (rulings file, section 2): The Crossing $6,950, The Vow $4,950, Firelight $2,950 Monday to Thursday, The Falls $10,500 Friday to Monday, The Question on /proposals ($2,250 canopy, $2,450 waterfall). Each card: the live nights line, his list phrase for phrase, Counsel's Dawn Table line, Counsel's winery line on The Crossing and The Falls ("paid at the winery.", confirmed). No line WAITING. On the same switch: the landing pages' old-rungs sentence cut, /your-day's picker (reads GET /v1/ladder/dates), the offer page's photo set for The Question, llms.txt's elopements section. guard() stops the build on champagne, toast, bottle, "The Morning After", "wood-fired", a private dinner, a dropped name, an old price, a bridge count or a typed price. Checks: check_ladder.py (0 failed), check_ladder_days.js (9). ITS SHEET IS THE SITE'S STAND-IN in the Forge's shape.
   - THE CUTS: LF_PREVIEW_AIR=1, scripts/site/elopements_air.py. Hash 13b68e8369ba8cfcf4d80f7d4b591efd28382c68a826ef3cc97cd9d0af97b55d. Nineteen cuts a to s on /elopements, 195 words, none written. A struck letter is a deleted row and a new hash. check_air.py (0 failed). Screens tmp/air/.
   - THE WRITER'S WORDS: LF_PREVIEW_WORDS=1, scripts/site/writer_words.py. Hash 700c1b8624ce0356e59396633bb227afc00d05337806c0fe67317396319237e2 (with PICK_FIRE_CIRCLE = 1 and PICK_HEADLINE = 1; a changed pick is a new hash). The Fire Circle card, the seasons answer, /your-day's headline. check_words.py (0 failed).
2. **dark/checkout-hold, 7e2f5ec (~/work/loxleyforest-dark-checkout).** LF_PREVIEW_HOLD=1, scripts/site/checkout_hold.py + counsel_hold.json. Hash 8a23bec25397a12cd3a457e0b47686f3a1461a1096cdd0824c0bfef6bc992685. The $750 hold step and the 30% retainer step in Counsel's SECOND pairs, the text opt-in box (Version A; B behind SMS_B, off) on the offer page and the public inquiry forms, /privacy and /terms paragraphs. Dark twice: his hash AND the engine's staged_terms with the same numbers. check_hold.js (59).
3. **dark/holiday-banner, 92cad1c (~/work/loxleyforest-dark-banner).** LF_PREVIEW_BANNER=1, scripts/site/holiday_banner.py + js/holiday-banner.js. Hash e9d7306d0ae6c63c10b859b2a260f0a65500358083bdd16d765ccb98a7215711. check_banner.js (69).
4. **dark/teardown, 88c1b9c (~/work/loxleyforest-dark-teardown).** No words hash. docs/briefs/2026-12-21-teardown.md and two phone-only layout fixes (/elopements' button on the first screen; /book's band shorter). check_teardown.js (11). Five picture fixes LISTED ONLY.
Retired hashes, never to be put to him: fd46e749, 13b16610, c0c8f3af, a0f455e6 (ladder); 318cc207 (checkout); 142cc122 (banner); a797bba0 (bridge-rows).

**WHAT I WAIT ON, and what to do when each lands:**
- THE FORGE'S RESTAGED SHEET (loxley-rescue dark/ladder-2027, gatehouse/ladder_2027.json, under the final keys firelight, the-vow, the-crossing, the-falls, the-question): in ~/work/loxleyforest-dark-pages run `python3 scripts/site/ladder2027.py --sync`, then `--page`, rebuild, check_ladder.py, check_ladder_days.js, check_air.py, check_words.py, commit, push, and SEND THE CHIEF THE LADDER'S MOVED HASH (it moves once more, for the last time). If the Forge's keys or shape differ from the stand-in, fix the reader, not the sheet.
- THE FORGE'S RESTAGED AGREEMENT (canon/agreements/PROPOSED-elopement-hosting-2027-payment.md, Counsel's second paragraph): re-run check_hold.js in ~/work/loxleyforest-dark-checkout; its open note becomes a pass or a fail; send the Chief the line.
- HIS ANSWERS: are the oak benches built (both Fire Circle versions say them); what "storm-felled oak" refers to (version 2); when The Falls opens (the live page says October 2027, his rulings sell June).
- HIS SEVEN PICTURES, into ~/work/chief/media/: elopements-top, fire-circle-lanterns, rope-bridge-aisle, elopement-couple, the-question-top, treehouse-daylight, book-top. Cut each with scripts/site/v2img.py into images/v2/, an alt each (no name, first name or town), on a branch, his hash. A person in frame needs their yes; the Dec 12 photographer's frames need HER yes for the site. The old fire-pit picture (img_1717, the Fire Circle card) leaves the hour fire-circle-lanterns lands.
- THE WRITER'S FULLER PIZZA LINE, by hash (for an elopement the dough, sauce, cheese and toppings are ours; the cards say "The pizza dough" until then).
- HIS RULING on "champagne brunch" on the Golden Arrow card (/gift, /gift/card, ratified and sold) and in the giveaway rules; and on the pre-arrival template's "Champagne comes with the day" and "The Morning After" before the next couple's page is made.

**ON HIS GO, for any dark branch:** merge main into it, rebuild, run its checks and the standing set, set APPROVED_SHA256 to the hash his yes names (it must equal what the build prints), rebuild, re-run, fast-forward main, push, read the live pages, send the Chief the commit and the minute. One branch at a time; the ladder and checkout branches both change js/offer.js (different lines). The site and the engine must move together for the ladder: /your-day and the Invitation cannot serve the new prices until the Forge's F16 is live.

**Owed:** a one-line state of every branch to the Chief (reminders are set into this session for Thu Dec 24 11:30 AM and Sat Dec 26 7:30 AM ET; with his go now Dec 23 to 24, send one Tuesday night as well).

# CHRISTMAS WEEK DARK BUILD · written Mon Dec 21, 2026, about 5:15 AM ET · read this block first; the bookmark of Dec 20 follows and stands where this does not say otherwise

**STATE AT 11:55 AM ET, Mon Dec 21, read from the box (this block wins over everything under it). A WARNING: the clock times written lower in this note for Dec 21 after 10:52 AM ("about 11:20 AM", "about 2:00 PM", "about 2:35 PM") were guessed and are wrong; only 10:38, 10:52 and 11:47 were read from the clock. Read `date` before writing a time.**
- **LIVE TODAY, each on Mick's own yes by hash relayed by the Chief (the Chief's line for the first):** house-invitation 558f813 (10:38 AM); the bridge cut 04e094e (10:52 AM, hash 0eacdfa7); STONE-FIRED 2150f62 (11:47 AM, hash eb955b12): "wood-fired" is off the live site. Main is 2150f62 plus notes.
- **HASHES IN FORCE on the dark branches (all carry today's main):** the ladder 9b8b8eb4371b70b0202da19b25a61494f3c617820aea51c76a8517b69fd12b96 (dark/ladder-2027-pages 0cba60d; a0f455e6 retired; it moves ONCE MORE when the Forge restages its sheet and I --sync); the cuts 13b68e83...; the Writer's words 700c1b86...; W3 8a23bec2... (dark/checkout-hold 7e2f5ec); the banner e9d7306d... (92cad1c); teardown 88c1b9c, no hash.
- **HIS RULINGS OF 11:44 AM, built in:** the winery line confirmed ("paid at the winery."); for an ELOPEMENT the pizza's dough, sauce, cheese and toppings are ours (the cards keep "The pizza dough" until the Writer's line comes by hash; "Pizza on the Sky Deck is ours too." is back in the cards' Not included line; STAY pages name the dough only, held by check_ladder); "seven days, and whole amount inside 30"; canon law 2, his words: "No letter, page or package promises or prices alcohol."
- **STILL OPEN WITH HIM:** are the oak benches built; what "storm-felled oak" refers to; when The Falls opens; his seven pictures; the Golden Arrow card's and the giveaway rules' "champagne brunch"; the pre-arrival template's "Champagne comes with the day".
- scripts/site/stone_fired.py's row "against main, exactly 7 lines change" is true only before the merge; on main it now reads 0 and that row fails. It is a spent tool, not a fault.

**(Earlier today, with its wrong clock label:)** STATE, all of this morning's rulings are BUILT on the branches; nothing merged. Each dark branch has today's main merged in.
- **stone-fired** (~/work/loxleyforest-stone-fired), d828e05, hash eb955b128a801dbd96ae5a0bfbc5cc1abab7e408cbb3a6ceac0a742b5cd8a594: "stone-fired" for "wood-fired", seven lines on /, /treehouses, /experiences, llms.txt. NOT dark (built in); IN FRONT OF HIM. On the Chief's relay of his own yes naming that hash: merge main into it, rebuild, `python3 scripts/site/stone_fired.py` (hash unmoved, 0 failed), standing checks, fast-forward main, push, read the pages live, send the commit and the minute.
- **the ladder + the cuts: dark/ladder-2027-pages** (~/work/loxleyforest-dark-pages), f41168d. THREE switches, THREE hashes; the third (about 2:35 PM): LF_PREVIEW_WORDS=1, scripts/site/writer_words.py, hash 700c1b8624ce0356e59396633bb227afc00d05337806c0fe67317396319237e2, the Writer's words (chief docs/briefs/2026-12-21-writer-launch-words.md, section A): the Fire Circle card (PICK_FIRE_CIRCLE = 1 of 2), the seasons answer, /your-day's headline (PICK_HEADLINE = 1 of 3); a changed pick is a new hash; check_words.py; "oak benches" and "storm-felled oak" are HIS TO CONFIRM. The first two: (1) LF_PREVIEW_LADDER=1, scripts/site/ladder2027.py, hash a0f455e6e67af593b6cc74cbb6124395d7360757b16bde9c45a1b9183aa1369a: his final names (The Crossing $6,950, The Vow $4,950, Firelight $2,950, The Falls $10,500, The Question on /proposals), each card his list, Counsel's Dawn Table line and winery line, the copy locks in guard(). ITS SHEET IS THE SITE'S STAND-IN until the Forge restages gatehouse/ladder_2027.json under the final keys; then `python3 scripts/site/ladder2027.py --sync`, `--page`, check_ladder.py, check_ladder_days.js, and send the Chief the MOVED hash. (2) LF_PREVIEW_AIR=1, scripts/site/elopements_air.py, hash 13b68e8369ba8cfcf4d80f7d4b591efd28382c68a826ef3cc97cd9d0af97b55d: nineteen cuts a to s on /elopements; a struck letter is a deleted row and a new hash; check_air.py. (The Writer's two lines have landed: the third switch above.)
- **W3 dark/checkout-hold**, 0cf57e2, hash 8a23bec25397a12cd3a457e0b47686f3a1461a1096cdd0824c0bfef6bc992685: Counsel's SECOND pairs. check_hold.js 59; OPEN: the Forge's staged agreement still holds the first draft (re-run when it restages).
- **dark/holiday-banner** 32370db, hash e9d7306d0ae6c63c10b859b2a260f0a65500358083bdd16d765ccb98a7215711 (69). **dark/teardown** f00570e (11).
- WAITING ON OTHERS: the Forge's restage (sheet and agreement); the Writer's two lines; HIS PICTURE FILES for the seven slots in ~/work/chief/media/ (cut with scripts/site/v2img.py; an alt each; a person in frame needs their yes; the Fire Circle card's old picture img_1717 leaves when slot 2 lands).

**NEWEST FIRST · Mon Dec 21, about 11:20 AM ET · HIS RULINGS OF THIS MORNING CHANGE THE DARK WORK: chief docs/v2/2026-12-21-rulings-and-three-tanks.md (read it whole). HIS GO IS NOW Dec 23 to 24, not Dec 26 to 28.**
- LIVE TODAY: house-invitation (558f813, 10:38 AM, the Chief's line) and THE BRIDGE CUT (main 04e094e, 10:52 AM, his own yes "Yes by hash 0eacdfa7, the bridge cut."). "Rated for eight" is off the live site. Every dark branch must have main merged in before it goes (js/offer.js and the bridge sentences moved on main).
- THE LADDER'S NAMES AND CONTENTS ARE FINAL (rulings file, section 2): The Question (proposal stay, $2,250 canopy, $2,450 waterfall), Firelight $2,950 Monday to Thursday (replaces $2,500 completely), The Vow $4,950, The Crossing $6,950 (the name kept; the old $6,500 private-chef copy purged), The Falls $10,500 Friday to Monday. "The Bridge and Cellar" and "The Canopy Vow" are GONE. Every card has his list, so NO LINE IS WAITING; build each card from his list exactly. The Forge sets the new keys and sheet and sends them; the sheet stays the Forge's byte for byte. TO DO on dark/ladder-2027-pages: rename, re-fill, re-hash, every check (about three hours once the keys land).
- COPY LOCKS, site-wide: "stone-fired", never "wood-fired"; The Dawn Table in every elopement, worded "a gift from us", never "champagne brunch"; no alcohol priced in a package; name the pizza DOUGH only (whose toppings is unruled). The live lines that break them were sent to the Chief (7 "wood-fired" on /, /treehouses, /experiences, llms.txt; 15 "champagne brunch" on /elopements, /gift, /gift/card, /giveaway, llms.txt). I offered a small branch off main for the "wood-fired" lines; the gift card (ratified, sold) and the giveaway rules are his to rule.
- /ELOPEMENTS, HIS WORDS: "unacceptable—outdated old fire-pit photo, repetitive AI filler, zero people shown". North Star: a scaled-down Amangiri, "austere natural luxury, restraint, whitespace, zero wedding-brochure clichés." TO DO on the dark ladder branch: send the Chief a CUT LIST first (repeated and brochure lines, cut whole, for his hash), then more air, and the picture slots. Write no sentence; the Writer's come by hash. The old fire-pit picture (img_1717, the Fire Circle card) leaves when its slot is filled.
- THE SEVEN PICTURE SLOTS were sent to the Chief (elopements-top, fire-circle-lanterns, rope-bridge-aisle, elopement-couple, the-question-top, treehouse-daylight, book-top; one uncropped file each, into ~/work/chief/media/). A person in frame needs their yes; the Dec 12 photographer's frames need HER yes for the site.
- W3: the $750 hold is APPLIED to the retainer; the retainer is 30% of the PRE-TAX package price. Counsel re-words the paragraph; the screens take its sentences and the Forge's numbers when they land. The banner and /your-day follow the Forge's new keys.
- Still owed: the one-line states to the Chief (reminders set for Thu Dec 24 11:30 AM and Sat Dec 26 7:30 AM ET; the first now falls after his go, so send a state Tuesday night too).

**The route:** chief docs/routes/loxleyforest/2026-12-21-dark-build.md (spec: chief docs/v2/2026-12-21-christmas-week-dark-build.md), on Mick's "Green light" and "Run it". He is mostly away Dec 22 to 26 and reviews Dec 26 to 28. BRANCHES ONLY, NOTHING MERGES TO MAIN before his go: main publishes on push. Every switch ships off. The seat writes no word of its own; anything it had to name is marked for his ear. Owed to the Chief: a one-line state of all tickets by Thu Dec 24 noon ET and again by Sat Dec 26 8 AM ET; blocked on anything, say so the same hour.

**Each branch has: a module with the switch (APPROVED_SHA256 = None, a preview flag), ONE hash, a hash page in docs/briefs/, and a check that proves OFF equals main byte for byte and ON does what the ticket says.** A private preview is a copy outside the repo: `sh scripts/site/preview_copy.sh <dir> LF_PREVIEW_...=1` (it links ../loxley-rescue beside the copy, which the builder needs). Screens: `node scripts/site/shoot.js <copy> <outdir> /path#anchor[:full]`; they sit in each worktree's tmp/ (ignored by git) for the Chief's review page. In a worktree the browser checks need `PLAYWRIGHT_CORE=$HOME/work/loxleyforest/scripts/logo/node_modules/playwright-core`.

- **EVERY TICKET IS BUILT AND PUSHED (Mon Dec 21, about 6:40 AM ET); nothing merged.** The Chief has each branch, commit, hash and proof.
- **W1+W5 dark/ladder-2027-pages** (~/work/loxleyforest-dark-pages), THE NEWEST COMMIT ON origin/dark/ladder-2027-pages (git log -1 there), ONE hash for the whole ladder across the site: c0c8f3af8b4d25dd1a32c226ea7538432d388014b55b405512e2a947b340eff3. THIS is the branch to merge on his go; dark/elopements-2027 (~/work/loxleyforest-dark-elopements, 3dba57e) is inside it and its hashes 13b16610 and fd46e749 are retired. LF_PREVIEW_LADDER=1. scripts/site/ladder2027.py + ladder_2027.json (THE FORGE'S OWN staged sheet, byte for byte from loxley-rescue dark/ladder-2027:gatehouse/ladder_2027.json; a new sheet is a new hash). New /elopements cards (The Bridge and Cellar, The Canopy Vow, Firelight Midweek, The Falls), a new /proposals (the one proposal stay), and on the same switch: the landing pages' forms and cut sentences, /your-day's picker, the offer page's photo sets, llms.txt's elopements section. Lines are marked live / HIS TO CONFIRM / WAITING / WAITS ON COUNSEL; an approved build refuses while one is WAITING (10 are). check_ladder.py 0 failed. It replaces branch the-question (kept, never merged).
- **W3 dark/checkout-hold** (~/work/loxleyforest-dark-checkout), c7537d6, hash 318cc20734b06ee14da159641e471532ba650a41a36f495e56ac372a1755f866. LF_PREVIEW_HOLD=1. scripts/site/checkout_hold.py + counsel_hold.json (Counsel's memo to the letter; equal to the Forge's canon/agreements/PROPOSED-elopement-hosting-2027-payment.md between its payment markers). The $750 hold step, the 30% retainer step, the text box (Version A; B behind SMS_B, off) on the offer page AND the public inquiry forms, /privacy and /terms paragraphs. Dark twice: his hash AND the engine's staged_terms with the same numbers. check_hold.js 60 passed. THE ENGINE'S HALF IS NOT BUILT THIS WEEK (the Forge): no hold, no 30% charged, no text consent kept.
- **W2 dark/holiday-banner** (~/work/loxleyforest-dark-banner), 7027c9a, hash e9d7306d0ae6c63c10b859b2a260f0a65500358083bdd16d765ccb98a7215711 (142cc122 is retired: the read left the hash). LF_PREVIEW_BANNER=1. scripts/site/holiday_banner.py + js/holiday-banner.js. check_banner.js 69 passed. It reads GET /v1/your-day/dates?package=the-vow (404 while the droplet's Invitation switch is off: then it shows nothing); with ladder2027 present and on, it reads GET /v1/ladder/dates?package=the-canopy-vow by itself.
- **W4 dark/teardown** (~/work/loxleyforest-dark-teardown), 26d59b0, no words hash. docs/briefs/2026-12-21-teardown.md (the comparison, seven ranked fixes, five picture fixes LISTED ONLY). Built: two phone-only layout fixes in css/v2-pages.css (/elopements' button on the first screen; /book's band shorter). check_teardown.js 11 ok. Screens in tmp/w4/.
- **bridge-cut: MERGED AND LIVE Mon Dec 21 10:52 AM ET (main 04e094e), on his yes by hash 0eacdfa7.** What follows is the record. (It read: "Rated for eight" is STILL LIVE on /elopements, /elope-in-dahlonega, /eloping-from-atlanta, /romantic-getaways-near-atlanta. On the Chief's relay of Mick's own yes naming that hash: fast-forward main to bridge-cut, push, read the four live pages, send the commit and the minute. It supersedes bridge-rows (ffd5a2f, a797bba0), which must NOT be put to him. After it merges, the dark branches each need main merged in (the same sentences are cut on dark/ladder-2027-pages and will simply be found gone).
- **DONE on the Chief's word (Dec 21):** /your-day's picker (W5) and the banner (W2) read the Forge's GET /v1/ladder/dates for the staged keys when the ladder is on (scripts/site/check_ladder_days.js, 9 ok). STILL MISSING ON THE ENGINE, listed for him: POST /v1/your-day does not know the staged rungs, so /your-day cannot serve the new ladder yet.
- **LIVE Mon Dec 21 10:38 AM ET, on the Chief's line: house-invitation (main at 558f813).** js/offer.js adds house=1 to its read of /v1/invitation when the browser carries the house's mark (lf_house); plumbing, nothing a visitor sees. Read live: a house browser sends house=1, a couple's sends none. So main's js/offer.js has moved: dark/ladder-2027-pages and dark/checkout-hold each change that file too and need main merged in before they go (different lines; expect a clean merge, then rebuild and run every check). Item 4 of the Dec 20 bookmark below is done.
- **NOTHING IS OWED NOW until his Dec 26 to 28 review**, apart from the bridge cut's merge on his yes and the two one-line states to the Chief (Thu Dec 24 noon ET, Sat Dec 26 8 AM ET).
- For the Dec 26 page, list once: /our-story, /gallery and the Atlanta story block speak of the treehouse being "engineered" (the build story, not a bridge claim; left as is).

# START HERE · THE BOOKMARK, written Sun Dec 20, 2026 before Mick cleared every session. A fresh seat with no memory works from this block alone. Everything under it is the older record (the Dec 15 bookmark first), true only where this block does not say otherwise; where they differ, this block wins.

**The seat.** The Architect of loxleyforest.com on the workshop. The Chief routes Mick's word by cross-session message (find it with ListAgents, name "chief"; the Forge is "Forge"; socket names change after a clearing). The Chief's own handoff: ~/work/chief/docs/handoff/2026-12-20-handoff.md. THE LAW OF THIS SEAT: nothing a visitor sees or hears changes without Mick's OWN yes, by hash where there are words, relayed by the Chief with its time. A picture swap and an alt sentence are things a visitor meets, so they need his yes too; the Chief's own read is not an approval (it agreed, Dec 16). Plumbing that no visitor sees goes live on the Chief's line. Every push to main is the live site in about twenty seconds: read the live page before telling anyone it is up, and send the Chief the commit and the minute. Built pages are never hand-edited (scripts/site/pages/*.py, then `python3 scripts/site/build_v2.py`). No guest data on this box; never a name, first name or town on a page beyond what the public reviews already print. Commit only after reading a check's result, never before (a wrong "0 failed" went into a commit message on Dec 16 and had to be corrected).

**Main is clean and pushed (d89d6df and this note); nothing is in flight.** LIVE since this bookmark: the calendar's "isn't answering" sentence is out of the HTML of /book, /, /treehouses and /experiences (5924792, Sun Dec 20 4:45 PM ET, the Chief's route of that day under W1, after Gemini read the hidden block and told a person the calendar was broken). #gh-down and #gh-fallback ship hidden and EMPTY; fallback() in js/gatehouse.js writes the same words and links in only when the engine cannot be reached. Never put a failure sentence back into a page's HTML, hidden or in a template; scripts/site/check_fallback.js (97) fails if one returns and is now part of the usual set. /gift's two "could not reach" sentences followed the same way (b3a3e31, 4:53 PM ET, the Chief's yes of 4:47 PM): WORDS 'down' and 'no_payment' are out of gift.html's word block and in js/gift.js OWN; gift.py stops the build if the script's copy differs from WORDS by a letter; check_gift is now 307. LEFT AS THEY ARE on the Chief's word (not outage claims about the house): the failure lines in the word blocks of the noindex pages (your-day, elopement-offer, gift-card, gift-manage, booked, manage) and the Golden Arrow line in book.html's block. LIVE since the Dec 15 bookmark: the two hidden ad fields, utm_medium and utm_content, on every form that keeps the ad click (de56302, Thu Dec 17 12:00 PM ET, the Chief's line; scripts/site/check_plumbing.py and check_utm.js); the giveaway page after the draw (8b67835, Fri Dec 18 8:03 AM ET, Mick's yes by hash 9c7b3e65...).

**1. THE NEW LOOK IS HELD. Do not build on it.** Mick, Thu Dec 17, by the Chief: "I think I would just hold on everything. I don't want you to waste more hours and then have to come back and change it again." Branch presentation stands at 6cf07db (~/work/loxleyforest-presentation), clean and pushed: one switch, scripts/site/presentation.py PRESENTATION = False; off, every built page, stylesheet and served picture is byte for byte main's. It holds the Chief's whole pictures-and-order route of Dec 16 (sections A to H; on, check_presentation.js 106 of 106). IT STAYS HELD UNTIL he has picked pictures on his own picker with the Chief, and he has new rope bridge pictures to bring in first. first-ask (19d23ca, the wedding band and the short ask) is part of the look and is held with it. When work resumes the Chief routes it; the record of what each section does, how to preview it (a copy beside a loxley-rescue link, LF_PREVIEW_PRESENTATION=1), and the 59 before/after pairs made for him (tmp/present-3x/, ignored by git; shoot at 390 x 844 and three device pixels to one, letting the two Google font hosts through) is in the "presentation" bullet below.

**2. HIS TWO RULES ABOUT PICTURES, to hold from now on.**
- His own pictures of his own property go into use at once and need nobody's yes; paid vendor work in the frame (a florist's dressing) needs nobody's yes; ONLY A PERSON IN THE FRAME needs permission. (So: no picture of a guest or a couple without their yes; the Dec 12 couple's pictures stay off every branch until he has picked and said their yes covers the site; nothing of the Dec 16 wedding anywhere.)
- Dressed ceremony pictures (the Fire Circle with lanterns, wreath and stumps set out) go on ELOPEMENT pages only, never on a stay page: "That's what we do for elopements, not for fireside cooking... That takes away from the elopements." On the presentation branch two stay-page slots still carry one and must be changed before that branch is ever shown again: /experiences' chapter five (presentation.F_EXPERIENCES 'img_1717') and the romantic page's evening block (D_BLOCKS 'romantic-evening'). What they carry instead is his to say: the two chairs at a fire are gone from every page, because that is no longer what is there.
A swap is still something a visitor sees: rule one says a picture may be USED without a third party's yes; it still merges only on Mick's own yes.

**3. WHAT WAITS ON HIS YES, each built, pushed, not merged; merge each only on the Chief's relay of his own yes with its time.**
- atlanta-hero 49e8d54 (~/work/loxleyforest-atlanta): the drone picture of people on the deck, whose yes is not on file, comes off three live pages (/eloping-from-atlanta's top and share picture, /gallery's "From above", /experiences' card "The Letter"). His yes on three pictures and three alts. It changes those pages the moment it merges.
- bridge-rows ffd5a2f (~/work/loxleyforest-bridge): "rated for eight" off four pages, the limit of eight kept as the house's rule, "and The Elevation" off two lines. One hash: a797bba0abbf104d77983d1420816364eceaaf4f086961a80529b1310d6029f0 (`python3 scripts/site/bridge_rows.py` prints it).
- w1-open-door 75d371f (~/work/loxleyforest-w1): THE LIGHTER OPEN DOOR. One hash: 3069e672c37b14e57fa3117dd384986d5354932c4b14e2ebbad2a5335be476d7; its page is docs/briefs/2026-12-16-w1-lighter-hash-page.md on the branch. On his yes: APPROVED_SHA256 in scripts/site/w1.py, rebuild, check_w1.py, check_w1.js on an on build, the usual set, then read the live /your-day once before the merge. Its off build still changes llms.txt (hashed words, unswitched), which is why it waits for his yes. If first-ask or roadbuilder is merged beside it, the settlements proven in the Dec 16 trial merge are in the "THURSDAY'S MERGES" bullet below.
- The romantic page's calendar: built and left OFF on the presentation branch (presentation.F_CALENDAR is empty). With the calendar on it the landing-page builder refuses the page for naming a price. The exemption for the calendar section's own approved words is his to give; the Chief is asking him.
- Also still waiting, older: roadbuilder-fixes 9951267 (his hash on search line A or B), kept-weekends-picker 7dfd922 (the engine's half live and switched on, then his approved line and hash), alt-sentences 0148025 (the dusk hero's alt), and founding-year, elopement-guide, anniversary, dawn-table-bundle, headcount-preview, the-question, each by its own hash, as the older blocks record. lines-off ddbb969 is held and is dropped if w1-open-door merges.

**4. COMING MONDAY DEC 21, on the Chief's line: house-invitation f0bc221 (~/work/loxleyforest-house).** Plumbing, nothing a visitor sees: js/offer.js adds house=1 to its read of /v1/invitation when the browser carries the house's mark (lf_house), so the house's own look at a couple's page stays out of the engine's count of the days a page is opened. It merges once the Forge says its page-opens merge is live AND the Chief gives its line. Then: merge main into the branch, rebuild, check_offer.js (187), the usual set, fast-forward main, push, read /elopement/offer live (200), send the Chief the commit and the minute. It changes js/offer.js and the two private invitation-demo pages (they carry the script inline).

**5. THE GIVEAWAY PAGE (/giveaway) IS LIVE WITH THE AFTER-THE-DRAW WORDS.** pages/giveaway.py: DRAWN and DRAWN_APPROVED_SHA256 (9c7b3e65...); WORDS and its older approved hash are untouched; never add a word to WORDS, it would close the page.
- If January fills: set DRAWN_OPEN_NIGHTS False, rebuild, check_giveaway, push; the open-nights line comes off (it is inside the approved hash either way). January read 31 of 31 open on Dec 18.
- IF THE WEEKEND PASSES TO ENTRY 44: nothing is published until the Chief relays Mick's yes on the exact line. The drafted, unapproved line is: "Entry 43 did not claim the weekend within 72 hours. Entry 44, the next number up, has been written to." (and, if it is claimed instead: "The weekend has been claimed."). Either would be ONE MORE VALUE printed under the result line, beside FROZEN, RESULT and CHECK_LINE in pages/giveaway.py, outside both hashed blocks; no such value exists in the code yet, so add it as a constant, print it in a `gw-result` paragraph after the check line only when it is set, rebuild, check_giveaway, push, read the live page, tell the Chief the minute. The headline "Drawn on December 14: entry 43." stays true either way ("drawn", not "won").
- The result and the check line stay up through Sun Jan 31, 2027; in January's last week ask the Chief whether the page is retired or cut to one closed line; those words are Mick's.

**6. SMALL THINGS OWED.** check_popup.js fails on main (the giveaway pop-up closed itself on Dec 13): retire it in its own small commit on the Chief's word. book-counters 9913063 (the refusal beacon's date) rebases after kept-weekends merges; the clash in js/gatehouse.js and its settlement are in the plumbing route (chief docs/routes/loxleyforest/2026-12-16-site-plumbing.md, section 2). Three small routes from Dec 16 were set for a Friday and not started: 2026-12-16-tap-origin-counter.md, 2026-12-16-netlify-skip-notes.md, 2026-12-16-site-preview-delete.md, in chief docs/routes/loxleyforest/; ask the Chief before starting any.

**The first thing a fresh seat does:** read CLAUDE.md and this block; `git status` and `git fetch` in ~/work/loxleyforest; read chief docs/routes/loxleyforest/ and the Chief's handoff for anything newer than Dec 20; then wait for the Chief's word. Build nothing on the look.

# THE BOOKMARK BEFORE THIS ONE, written Tue Dec 15, 2026 before Mick cleared every session. A fresh seat with no memory works from this block alone; everything under it is the older record, true where this block does not say otherwise.

**The seat.** The Architect of loxleyforest.com on the workshop. The Chief routes Mick's word by cross-session message (find it with ListAgents, name "chief"; the Forge is "Forge"; socket names change after a clearing). THE RULE: a fresh seat with open work starts on it and tells the Chief; nothing a visitor sees changes without Mick's own yes by hash, relayed by the Chief. Plumbing with no word goes live only on the Chief's line. Every push to main is the live site in about twenty seconds: read the live page before telling anyone it is up, and send the Chief the commit and the minute. Built pages are never hand-edited (scripts/site/pages/*.py, then `python3 scripts/site/build_v2.py`). No guest data on this box; never a name, first name or town on a page.

**Main is clean and pushed; nothing is in flight.** Live since the last standing block: the check_in field on the elopement form (1a41ded, Dec 10; /your-day's Ask carries the stay's ISO check-in; the Forge reads it once its F2 is served); the page-transition fix (91f690c, Dec 10; js/global.js keeps a link's ?query whole, so /book?month= and ?src= links work); the hero srcset (acce76f); the house mark (?house=1 once per browser keeps your own walks out of the counts; ?house=0 clears it).

**1. THE GIVEAWAY PAGE (/giveaway), drawn Mon Dec 14.** LIVE: the count (6cdee45, 05:45:18 AM ET), "The number of entries, fixed before the pulse: 111 entries, at 2026-12-14 10:41:33 UTC."; the result (3127cea, 12:37:22 PM ET), "The draw: pulse bf400aac...5c42 index 2063422; 111 entries; winning entry 43; alternates 44, 45, 46."; under it "Check the pulse yourself at beacon.nist.gov/beacon/2.0/pulse/time/1797267600000." (Mick's yes that morning). All three are values in pages/giveaway.py (FROZEN, RESULT, CHECK_LINE and PULSE_ADDRESS), outside the approved words' hash; never add a word to WORDS there, it would close the page. The form closed itself by the clock on Dec 13. THE WINNER'S DEADLINE is Thu Dec 17, 2:00 PM ET; the Chief keeps the clock, not this seat. DRAFTED AND UNPUBLISHED, only on the Chief's relay of his yes: claimed, "The weekend has been claimed."; unclaimed, "Entry ___ did not claim the weekend within 72 hours. Entry ___, the next number up, has been written to." Each would be one more value under the result, one push. THE PERIOD: the result and the check line stay up through Sun Jan 31, 2027; in the last week of January ask the Chief whether the page is retired or cut to one closed line; those words are Mick's to come.

**2. THE DARK BRANCHES, each pushed, each in its own worktree under ~/work/, each off in every committed build.** Checks in a worktree need PLAYWRIGHT_CORE=/home/mick/work/loxleyforest/scripts/logo/node_modules/playwright-core. Before any merge: merge main into the branch, rebuild, run the pre-push set, then merge and push on the Chief's relay of his yes.
- **w1-open-door, 76f0844 (~/work/loxleyforest-w1). THE OPEN DOOR.** ONE hash for every changed public word, scripts/site/w1.py: 0c79b2eb8b766d4161e3c3008885113f77480230e824a24571dde7a1b38c191e. HIS YES is due on the Thu Dec 17 evening page, which the Chief carries (the hash page: docs/briefs/2026-12-10-w1-hash-page.md on the branch; the preview tmp/w1-preview/index.html; the same screenshots in the Loxley Google account's Drive folder "W1 preview, the open door (Dec 10)"). On his yes: set APPROVED_SHA256 in w1.py, rebuild, check_w1.py, check_w1.js (on an on build), check_offer, check_reviews, check_elopements_schema, check_pseo, the usual set; merge only after the freeze and with the Forge's F1, F2 and F4 served (the page reads the engine's `next` and Firelight's dates). IF HE RULES THE CROSSING OFF THE PICKER (ruling 3 option A): set CROSSING_ON_PICKER False; the Writer's note is already in CROSSING_NOTE; if the note is re-cut the hash moves, so re-hash, rewrite the hash page (`python3 scripts/site/w1.py --page`) and send the Chief the new hash. If he strikes any item, change that value and re-hash the same way.
- **the-question, ca4b05d (~/work/loxleyforest-question). THE QUESTION, the proposal offer's page.** One hash, scripts/site/question.py: 0a38a068bc2d96ae78630b2320ecf547f82ad26b7b8bf0cef7c3cf3b695b6814. HIS TO RULE before any yes: the two prices ($2,500 and $3,750 plus tax, one value each), the weather rule, the after-the-yes promise. It uses /book's existing form with Proposal picked (a post carries occasion=proposal, page=/the-question and src); THE PORTRAIT IS ASKED IN HIS FIRST REPLY, BY HAND, NOT ON THE PAGE (a "proposal-inquiry" form would be a new name for the Forge, only if he wants the box on the page). Three things left out behind switches because the house cannot keep them today: CUE_PROVEN (the lantern cue paragraph, after the January rehearsal), TEXT_AT_TWO ("text you, and only you", the Forge's answer), LAUREL_GROVE (his walk). The same hash fixes two live guide sentences on /where-to-propose-north-georgia (the weather word). Off, no page is written. The hash page: docs/briefs/2026-12-15-the-question-hash-page.md; the preview tmp/question/index.html. On his yes: APPROVED_SHA256, rebuild, check_question.js on and off, the usual set, merge; add /the-question to llms.txt and the ledger only after.
- **kept-weekends-picker, 7dfd922 (~/work/loxleyforest-kept). WEEKENDS KEPT FOR COUPLES on the plain-stay picker** (the Chief's route of Dec 15, chief docs/routes/loxleyforest/2026-12-15-kept-weekends-picker.md; Mick's ruling: Feb 19 to 20 and Feb 26 to 27, 2027, released 14 days out; the engine's half is the Forge's forge/kept-for-couples). js/gatehouse.js reads the engine's "kept" list ([{night, release}]) and keeps a kept night tappable; a tap shows the slot's line with the release day and sends quote_refused, reason "kept", with the night; a 409 with code kept_for_couples shows the same line. THE SLOT IS EMPTY: scripts/site/kept.py WORDS['kept_line'] waits on the Writer's words and HIS HASH (may use {{until}}); with it empty every built page is byte for byte main's, so the branch can merge on the Chief's word after Thu Dec 17 noon without changing anything. When the words come: set kept_line, set APPROVED_SHA256 to the hash the build prints, rebuild (the calendar pages gain the lf-kept-words block), check_kept.js, the calendar's checks, merge. Do not approve the words on main before the Forge's half is merged and switched on: until then the engine stores the reason "kept" as "other" and the count is wrong. THE FORGE'S FINAL SHAPES (its forge/kept-for-couples dcc66af, read from its built code Dec 15; the branch's check already holds to them): availability gains "kept": [{night, release}], a kept night never in "nights", a kept night somebody holds in neither list, the key absent with its switch off; the 409 body {error, code "kept_for_couples", night, release}, night the first kept night the stay holds; a stay ending on a kept night's morning (Thursday to Friday) is allowed. ALSO BUILT on the Chief's yes (Dec 15): a guest's own move on /manage shows the same slot line, at the tap and on the engine's refusal, with no beacon; check_kept.js 21. The Writer's line is drafted at chief docs/drafts/2026-12-15-kept-weekend-line.md and comes through the Chief with Mick's hash. check_kept.js 16.
- **first-ask, 19d23ca (~/work/loxleyforest-ask). A WEDDING HERE AND THE SHORT ASK on /elopements** (the Chief's build-day route of Wed Dec 16, its rulings 1 to 6, W1; the Instagram ads land on /elopements?src=facebook). scripts/site/ask.py: directly under the hero, in the Chief's order: the band headline, the LEAD picture, the short ask card, the other seven picture slots two across, the caption (eight slots, six turn it on; on a phone the lead is cut square, and with the switch on the phone hero's picture is 38 percent of the screen instead of 62, /elopements only, so the hero is one screen and the ask begins 1.68 screens down; the Chief ruled the square stays; each PICTURES row ends in a focus point, None or '50% 30%', across then down, outside the hash). A three-field ask, the same Netlify form elopement-inquiry landing on /success-elopement. THE POST, to the Forge's answer: names (a first name or both; letters, spaces and "&" only, checked on the page, since a digit or a mark lands the ask on Mick by hand; never a field called first_name), email, preferred_date (the not-sure box posts it EMPTY; the words "not sure yet" in it go to him by hand), and phone, guest_count, package, referral, vision present and EMPTY (Netlify takes a form's field list from the first copy it meets, and this one sits above the full form; an empty package sends the not-sure reply), with every hidden field of the full form. With it on, the hero's button and the phone's fixed button (the live one, its words kept) point at #ask, the button steps aside while the short ask is on screen, and four steps go through js/funnel.js: ask_bar_shown, ask_bar_tap, ask_seen, ask_sent (the Chief carries the names to the Forge; they 400 harmlessly until the engine takes them). EVERY WORD IS AN EMPTY SLOT (ask.py WORDS: band_headline, band_caption, ask_heading, names_label, names_help, not_sure_label, ask_button, ask_note) for the Writer's words and HIS HASH; the hash also covers each picture's file and alt. NO PICTURE OF THE COUPLE goes on any branch or preview until Mick has picked and said the couple's yes covers the website; then the Chief places the files in ~/work/chief/media/, they are cut with v2img.py into images/v2/, and named in ask.py PICTURES with an alt (no name, first name or town). Off (every committed build), every built page and css/v2-pages.css are byte for byte main's. NOT BUILT, on the Chief's word: a second "tell us more" post (it asks the Forge what a second post from one address does); the full form stays at the bottom untouched. There is no place for an after-send line: the send lands on /success-elopement, whose words are already approved. The partial: ask.band(page) can go on an ad landing page later; today only /elopements places it. TO PREVIEW: copy the worktree beside a loxley-rescue link (the build reads ../loxley-rescue/docs/reviews/all.md), build with LF_PREVIEW_ASK=1, then ASK_ROOT=<the copy> node scripts/site/check_ask.js (off 9, on 53; the name check lets through what the engine greets: accented letters, a hyphen, an apostrophe; and the short form's tag carries its own class, lf-ask__form, because /your-day and the landing pages lift /elopements' form by its tag and take the first match); the phone screenshots are in tmp/ask-preview/. On his yes: fill WORDS and PICTURES, set APPROVED_SHA256 to the hash the build prints, rebuild, check_ask.js, check_forms (the count becomes 13), check_inquire_fab, the usual set, merge after Thu Dec 17 noon on the Chief's relay.
- **presentation, 6cf07db (~/work/loxleyforest-presentation). THE SITE'S PICTURES AND ORDER, one switch, off** (the Chief's route of Wed Dec 16, chief docs/routes/loxleyforest/2026-12-16-presentation-pictures-and-structure.md, sections A to H; its words page is chief docs/builds/2026-12-16-build-day/site-presentation/words-for-his-hash.md, nothing from it is set). scripts/site/presentation.py PRESENTATION = False; LF_PREVIEW_PRESENTATION=1 builds a preview copy (copy the worktree beside a loxley-rescue link, as for first-ask). DONE AND PUSHED: C (/your-day's picker pictures; its package order kept as today) and D (the landing pages as an overlay over their data, the facts below the form, the fixed button on the three elopement landing pages, no "Which treehouse?" on the stay form, the Elevation line under its own lock ELEVATION_APPROVED for his hash), and before them A (the /elopements pictures: hero, share picture, three ceremony spaces, the room, the treehouse at dusk, the lit bridge at the form; cut by presentation_cuts.py from originals in ~/work/chief/media, not in git, to images/v2/pk-*) and B (The Vow first, The Falls full width on a desk, the desk header's button to the ask, the talk card at 60% only, the fixed button staying on the way down, the aisle left on phones, one not-included line, the reviews' order). G IS DONE (js/gatehouse.js behind the mark: on a phone the calendar opens on next month when this month's open nights left are five or fewer AND under half of what is left; a desk never jumps; past days plain; check_calendar.js 77, off against main with MAIN_ROOT, on with PR_ROOT). E IS DONE (home: five picture slots through build_v2.pr_pic and presentation.SLOTS, the Elopements section after the reviews, twelve reviews in the routed order, the footer's "Give a Stay", the dead giveaway block off every page; the wide room's cord could not be filled cleanly in two passes, so E1 holds main's ra-room-wide at 62% across, cord outside the frame, and the full-width uses of that picture in F8, F11 and the gallery keep main's file until an editor clones the original by hand; the desk footer's gap is not built, not found from the built page). EVERY SECTION A TO H IS BUILT (Thu Dec 17 morning). THE FIRE CIRCLE (Mick's word, by the Chief, Dec 17): the two chairs before a fire are no longer what is there, so both chairs pictures left every page and the branch, and his own frames of the circle dressed at dusk on Dec 12 (presentation.FIRE, cut from chief media loxley-picks/9-fire-circle-dressed-dec-12/, no person in any) sit in every Fire Circle slot: the /elopements card (frame 1), /your-day's Vow and Firelight sets (2, 3), the Christmas block (5), /experiences' chapter five and the romantic page's evening block (9, the frame with the stump seats, chosen for stay pages), four gallery tiles (2, 7, 8, 5). Their seven alts are the seat's own sentences, for his yes. With these left: F2 CLOSED by the Chief (the fixed button is hidden on /gift on purpose since Oct 25; the hero's "Give it" does the job). F10, the calendar on the romantic page: BUILT AND LEFT OFF (presentation.F_CALENDAR is empty): with the calendar on it the landing-page builder refuses the page for naming a price; the exemption is Mick's to give and the Chief is asking him; on his yes, build the exemption for the calendar section's own words with its check, then fill F_CALENDAR. F13 DONE: the romantic page's quote is review A3 (the rain and the bridge lights), proven by check_pseo against the whole review. F24 DONE: make_reviews_data.py also writes scripts/site/reviews_carousel_data.py, the carousel's fourteen as whole reviews through the page's own screens; thirteen open /reviews (card 13, review A2, stays off: its own words name a platform). H: built against today's room names; the split of "Fire and food" into two rooms and three captions wait for his hash; two alts in presentation.H_NEW_ALTS are the seat's own sentences and need his yes. The editor's three cleaned pictures are placed (F1, F22, and the wide room as pk-room-wide, served by pic() wherever ra-room-wide shows). check_gift.js now expects the footer's "Give a Stay" only on a page built with the switch on. THE PRESENTATION SET FOR MICK: tmp/present-3x/ (ignored by git), 59 before/after pairs at 390 x 844 and three device pixels to one, with index.json; made by the scratch script present.js (pairs are added with a small Python file, since their sentences carry apostrophes), which lets the two Google font hosts through so the site's own typefaces draw. Shoot every new section the same way and add it to the index. Commit, push and tell the Chief after each section. THE RULES: off, every built page, stylesheet and served picture byte for byte main's (python3 scripts/site/check_presentation.py); script files may differ in bytes only where every new path waits for the mark a switched-on build writes (body data-lf-pr), each listed in check_presentation.py SCRIPTS with its off-build browser proof (so far js/talk.js: check_talk 170; js/global.js: check_inquire_fab, check_src, check_house). On: PR_ROOT=<the copy> node scripts/site/check_presentation.js (106 of 106; run the page checks on the copy with LF_PREVIEW_PRESENTATION=1 set, since they rebuild the page in their own process). Every new alt goes in presentation.py ALTS and to the Chief by the hash the build prints (thirty now, 722e1730...; the Chief relays them to Mick with the branch: by this seat's law an alt, like anything a visitor meets, waits for his own yes); a background behind words stays empty. No picture of a person, none of the Dec 12 couple, nothing of Dec 16's wedding, no Romantic Atlanta frame that reads the two creators as a couple. Where a file or a cut fails, do not pick another picture: tell the Chief the slot and move on. KNOWN: the room picture's cord was painted out by a small fill, clean at page size; a hand clone of the original would perfect it. B3's button points at #inquiry and B9's card numbers are main's: on the rebase after W1 and first-ask, point B3 at ask.target() and read B9's numbers against W1's list. The alt page: docs/briefs/2026-12-16-presentation-hash-page.md on the branch. Screenshots: tmp/presentation-preview/. Nothing merges before Thu Dec 17 noon; /elopements rebases after W1 and first-ask.
- **W1 IS NOW THE LIGHTER CUT, w1-open-door 4e377d9, NEW COMBINED HASH 3069e672c37b14e57fa3117dd384986d5354932c4b14e2ebbad2a5335be476d7** (now at 75d371f after a spacing-only fix under the cards' prices, the hash unchanged) (the Chief, Dec 16, on the Forge's read: the live engine returns neither `next` nor Firelight's dates on /your-day; F1 and F2 were never built). The hash 0c79b2eb... and every note below that names it, or F1, F2, F4, are SUPERSEDED. scripts/site/w1.py FIRELIGHT_ON_PICKER = False and NEXT_LINES = False take out of the build AND the hash: Firelight on the picker with its lead, the three next lines on /your-day, their copies on /success-elopement, the Firelight card's door; a day inside two weeks keeps today's line. Everything else stays. The S2 block is the Chief's re-cut, docs/briefs/2026-12-16-s2-hash-block-lighter.txt (00b7d710...); the hash page is docs/briefs/2026-12-16-w1-lighter-hash-page.md (`python3 scripts/site/w1.py --page`); the preview is tmp/w1-lighter-preview/. On: check_w1.js 31, check_w1.py 0 failed, check_offer 183. Off: public pages byte for byte main's, but llms.txt, css/v2-pages.css, js/offer.js and the two private demo pages differ by design, so it merges only on Mick's yes by the new hash (his Thursday evening page). On that yes: APPROVED_SHA256 in w1.py, rebuild, the checks, merge with the settlements below. When the engine half exists: the words are in history at 76f0844; flip the two switches, re-hash, a new page.
- **HOLD ON THE NEW LOOK, MICK'S WORD THU DEC 17 (by the Chief): "I think I would just hold on everything. I don't want you to waste more hours and then have to come back and change it again."** No building on the presentation branch (it stands at 6cf07db, clean and pushed); no swap list is coming (the audit was stopped); nothing of the new look merges. He has new rope bridge pictures to bring in before anything is rebuilt. ONE RULING TO APPLY WHEN WORK RESUMES, not before: the dressed Fire Circle pictures (lanterns, wreath, stumps set out) are for the ELOPEMENT pages only; he does not want them on stay pages ("That's what we do for elopements, not for fireside cooking... That takes away from the elopements"). So /experiences' chapter five (presentation.F_EXPERIENCES 'img_1717') and the romantic page's evening block (D_BLOCKS 'romantic-evening') must NOT carry a dressed frame, frame 9 included; what they carry instead is his to say (the two chairs are gone too); do not change those two slots until he does. STILL STANDING, apart from the new look, each only on his own yes relayed by the Chief: atlanta-hero, giveaway-drawn, bridge-rows; and on the Chief's noon word unless it says otherwise: site-plumbing and first-ask dark.
- **PICTURES, MICK'S RULING OF THU DEC 17 (by the Chief), to hold from now on:** his own pictures of his own property go into use at once; paid vendor work in the frame (the florist's dressing, say) needs nobody's yes; only a PERSON in the frame needs permission. The route's "wait on the florist's yes" line is struck. Unchanged: no picture of a guest or a couple without their yes; the Dec 12 couple's pictures stay off every branch until he has picked and said their yes covers the site; nothing of the Dec 16 wedding anywhere. A picture swap is still something a visitor sees, so it still merges only on his yes, relayed. COMING: the Chief's slot-by-slot picture audit, ending in one swap list at chief docs/builds/2026-12-17-thursday/picture-audit/swap-list.md; hold for its word.
- **house-invitation (~/work/loxleyforest-house), PLUMBING, the Chief's route of Sat Dec 19.** js/offer.js adds house=1 to its read of /v1/invitation when the browser carries the house's mark (lf_house), so the house's own look at a couple's page is kept out of the engine's count of the days a page is opened (forge/page-opens, live Mon Dec 21). Nothing a visitor sees; check_offer.js 187 (four new cases). The two private demo pages carry the script inline and change with it. It also touches js/offer.js, which w1-open-door changes too: expect a small merge there. MERGES on the Chief's line once the Forge says the engine half is live; then read /elopement/offer live (200) and send the Chief the commit and the minute.
- **THURSDAY'S MERGES, in the Chief's order, each on its word after Thu Dec 17 noon** (the trial merge of Dec 16 ran them on a scratch copy; report with the Chief): atlanta-hero 49e8d54 first (~/work/loxleyforest-atlanta; the drone frame of people on the deck, whose yes is not on file, comes off three pages: /eloping-from-atlanta's hero and share picture become the treehouse at dusk, /gallery's "From above" leads with the two canvas peaks in fall, /experiences' card "The Letter" carries the TreeMail box; it CHANGES those pages on merge, so by this seat's law it needs Mick's yes, which the Chief is asking for, not the Chief's line alone; the same for alt-sentences), then w1-open-door, first-ask, roadbuilder-fixes, kept-weekends-picker, site-plumbing. THE SETTLEMENTS the trial proved, all in scripts/site/pages/elopements.py, each followed by a rebuild (never settle a built page by hand): W1 then first-ask: keep both imports; the hero buttons on one line with href {ask.target()} and W1's {hero_door} at the end; the small print as {ask.script()}{legal} ON ONE LINE (on two lines the built page gains a blank line and check_w1.py fails). Then roadbuilder: its three hero lines (eyebrow, H1, lead from HERO[SEARCH_LINE]) over that merged buttons line. kept-weekends and site-plumbing: no conflict. NEXT-SESSION.md conflicts: keep main's. With W1 and the ask both on, the phone hero is 874 px not 844 (W1's door link and roadbuilder's lead): loosen check_ask's one-screen line to 40 px at the rebase unless the Chief says shave the picture. W1's off build differs from main on llms.txt, css/v2-pages.css, js/offer.js and the two private demo pages, by its own design.
- **THE GIVEAWAY PAGE AFTER THE DRAW IS LIVE (8b67835, Fri Dec 18, pushed 8:03:00 AM ET, served by 8:03:17), on Mick's own yes by hash, 8:01 AM ET, by the Chief ("Yes by hash 9c7b3e65, the giveaway page.").** pages/giveaway.py DRAWN_APPROVED_SHA256 holds the hash; WORDS and its hash are untouched. January read 31 of 31 open on the live engine at 8:02 AM. Friday's three links each answered 200 (/giveaway, /book?month=2027-01&src=email, /gift?src=email) and the gift's three sizes read open; the Chief was told before the letter. IF JANUARY FILLS: set DRAWN_OPEN_NIGHTS False, rebuild, push (the line is inside the approved hash either way). The result and check line stay up through Sun Jan 31, 2027; ask the Chief in January's last week whether the page is retired. DONE the same morning (c44bba9): scripts/site/check_plumbing.py is cut to its one lasting line, every form that keeps the ad click carries the two fields; its diff-walk lines were a test of the plumbing branch and went red on any approved page change.
- **bridge-rows, ffd5a2f (~/work/loxleyforest-bridge). "RATED FOR EIGHT" OFF FOUR PAGES, the limit kept as the house's rule, and The Elevation off Dahlonega and Atlanta** (the Chief's commit 1b; rows E23, L11, L16 to L18 and L3 of its words page). One commit, one hash, a797bba0abbf104d77983d1420816364eceaaf4f086961a80529b1310d6029f0 (scripts/site/bridge_rows.py prints it and checks the rows are in). It changes four built pages on merge: only on Mick's yes by that hash. It shares its two Elevation edits with roadbuilder-fixes and may clash with W1 on the /elopements guests answer; settle at the merge by whichever words he hashed last.
- **site-plumbing IS LIVE (de56302, Thu Dec 17, pushed 12:00:20 PM ET, served by 12:00:41, on the Chief's noon word; plumbing, nothing a visitor sees).** utm_medium and utm_content ride as hidden fields on every form that keeps the ad click; read live on all twelve pages, each 200, each with one of each field. check_forms now fails a form that keeps the ad click without the two; check_plumbing.py and check_utm.js are on main. The Forge's count by post is its Friday half. first-ask did NOT merge (the Chief, Dec 17: it is part of the look he has held).
- **lines-off, ddbb969 (~/work/loxleyforest-lines).** Commit 2 only: five untrue lines off /elopements and llms.txt, removals only (check_lines_off.py). It merges ONLY if W1 is not on main with his yes by Thu Dec 17 evening; if W1 merges, drop it (it clashes exactly where W1 covers the same lines). 1a (the weekday sentence off /eloping-from-atlanta) is NOT built: the cut leaves that page 349 of its own words, the builder's floor is 350, and it takes the page down; the Chief rules (L12's hashed words in its place, or the sentence stays). 1b waits for his hash on the bridge rows. The refusal beacon is book-counters' (Friday), nothing to build.
- **alt-sentences, 0148025 (~/work/loxleyforest-alts). ONE EMPTY ALT WRITTEN** (the Chief, Dec 16): /book's dusk hero, which /your-day, the offer page and the two invitation-demo pages share: "The rope bridge strung with lights at dusk, the treehouse glowing at its far end". Five lines on five built pages, the alt only. THE RULE (the Chief's): a background picture behind words stays EMPTY, the right mark for decoration; an alt is written only where the picture is the content. So the home page's Built by hand and Find us pictures and the closing backgrounds on /gallery, /local-guide, /our-story and your-adventure.html stay empty (two were written and reverted the same morning). Unlike the other branches it CHANGES built pages, so it merges only on the Chief's word after Thu Dec 17 noon, behind the engine's merges.
- **The older staged branches, unchanged, each waiting on his yes by its hash:** founding-year 104228d (hash 270031ab...); elopement-guide d410d0e (fdba0697..., plus PAID_LINE_ON on his word about the paid fact; re-read every rival quote in a browser the day it goes live); roadbuilder-fixes 9951267 (the Elevation line off two live landing pages, WeddingWire and YouTube under "How did you hear", and the search line A a2b44df4... or B ecc909f5...); anniversary 250754c (d415b587...); dawn-table-bundle 469a55e (02763143...); headcount-preview 2e6de8b (5ef19ae9...). Their full records are in the blocks below.

**3. COMING THIS WEEK.**
- **THE MERGE FREEZE: no merge to main from Tue Dec 15 noon to Thu Dec 17 noon** (the first wedding couples are reading the site). The only exception is a fix to something live that broke, on the Chief's word. A dark branch may still be built and pushed.
- **Fri Dec 18, the letter.** It links /giveaway, /book?month=2027-01&src=email and /gift?src=email. All three must answer 200 that morning: read them live first thing Friday (they answered 200 on Dec 15) and tell the Chief before the letter goes. Do not retire or move /giveaway before then.
- **The private Fire Circle picture page** waits on the florist's yes; nothing is built; it comes as the Chief's route. Private pages: private/<slug>-<random>/, noindex, no Tag Manager, no name in a file or URL.
- **The Meta pixel Lead tag** only if Mick rules the ads go through Ads Manager; nothing is built; marketing tags live in the Tag Manager container, never hardcoded.
- **The Romantic Atlanta pictures** (Mick holds all rights; originals at ~/work/chief/media/romantic-atlanta-fall-2026/, not in git): the Chief will route a short list to cut into images/ for the Google profile, the landing hero and /your-day. Nothing to do until then.
- **The Chief's engine build** (chief docs/builds/2026-12-13-engine/): one ordered route comes after Mick rules. Nothing to do until then.

**4. THE SEAMS FOUND, not fixed, each needs his word or a route.** /book's request form still offers "Treehouse 2 (Coming Soon)" under "Which treehouse?" (W1's ledger takes the second treehouse off llms.txt and the home listing, not this form). The held /proposals page (not live, not written) still says "Golden hour on the bridge" and "champagne on ice" in its block proposals-how (scripts/site/pseo/blocks.json); fix before that page is ever heard. /elopements' statement line "Most elopement venues..." is fixed only inside W1. check_conversions.js cannot run on the workshop (it wants its own Playwright browser, never installed here). pages.json's guide still lists /proposals in links_to (held, so no link is written).

**The first thing a fresh seat does:** read CLAUDE.md and this block; `git status` and `git fetch` in ~/work/loxleyforest; read chief docs/routes/loxleyforest/ for anything newer than Dec 15; then wait for the Chief's route or act on the dated items above (Friday's three links; Thursday evening's W1 yes).

# NOTE 2026-12-04 night (the Writer's public-page words, chief docs/drafts/2026-12-04-your-day-and-not-included.md, by the Chief; DARK): /your-day now reads the Writer's headline ("Your day, from the bridge to The Morning After"), opening, picker label ("Pick a package and a date"), the all-in line under the price ("All in: taxes and fees counted, nothing added later.", js/offer.js in public mode), the button ("Ask for this date"), the line beside it ("Ask about this date, and we'll write back. Nothing is held or charged yet.") and the date-not-open line; the after-ask line ("Your ask is in. Look for us in your inbox; we answer fast.") is in WORDS for the hash but has no place on the page while the form redirects to /success-elopement, where the conversion fires (check_conversions.js covers that door; check_forms counts this form, 12). Firelight is off the public picker (its opening is The Vow's and The Crossing's; and the page must never show $2,500 for a Friday or Saturday, spec 23.1): pages/offer.py packages_block() leaves it out. check_offer 175. The words hash is 012576d074a6c3be28302be73f0609b6180053e701ef83ba159ff16180d5a172.

# NOTE 2026-12-04 (the Writer's read of the invitation branch, by the Chief): the two demo lines "Mick reads it himself" and "Mick reads every ask himself" broke Letter Law 5 (no promise of his time) and are replaced in pages/offer.py WORDS by the Writer's ask_line, "Ask, and we'll send the agreement for this date to sign; nothing is held or charged until then." (the branch's hash moves; it was dark anyway). The record, straight: the commit that made the change (532f109) said check_offer was green, but the check had not run (the worktree has no Playwright of its own and the run died before any test); it was run right after, with Playwright from the main checkout, and passed, 174. FOR MICK'S NEXT HASH SITTING, not changed: the live Crossing card on /elopements never says "two nights", though the approved first reply and pricing.md do; one line on the card when he rules.

# CURRENT STATE · 2026-11-06 (at most 40 lines here, kept by the Janitor; the history by month is in docs/log/)

**BRANCH firelight-weekend, 2026-12-04 night (Mick's ruling by the Chief, spec 23.1 on record with the Forge, loxley-rescue 2a668c2; DARK until his yes on the words and the Forge's switch):** Firelight is $2,500 plus tax Sunday to Thursday and $3,750 plus tax on a Friday or Saturday, bookable at any distance, through June 30, 2027 (all-ins by pricing.md $2,905 and $4,355, the engine's). On the card (pages/elopements.py): the Writer's one line replaces both notes, "Sunday to Thursday nights, $2,500 plus tax. A Friday or Saturday, $3,750 plus tax. Through June 30, 2027."; the "Get on the list for a weekend" link and the "Now and then a weekend night comes open" note are gone (a cheaper close-in weekend exists but is never advertised; FIRELIGHT_LIST stays as the form's list value); the card's headline price stays $2,500, for his ear whether it should read both. The schema in the head gives Firelight two offers, "Firelight, Sunday to Thursday" at 2500 and "Firelight, Friday or Saturday" at 3750, both ending 2027-06-30, so an engine never quotes the weekday price for a Saturday; check_elopements_schema follows (five offers). The build prints the card's hash (firelight_sha256) for his yes. FOLLOWS ELSEWHERE, not changed here: the Founding Year page's price slot (branch founding-year, "Firelight, one night, $2,500.") needs the Writer's re-cut, proposed shape "{firelight}, one night, $2,500 Sunday to Thursday or $3,750 on a Friday or Saturday. {vow}, two nights, $4,500. Plus tax."; the guide's "A Saturday on Firelight" bullet (branch elopement-guide) is now false and is the Writer's to re-cut, while its Firelight row reads the card at build and follows; the Forge's wall "fits" rule for Firelight (Monday to Thursday only) changes with spec 23.1; gift.py's "Any weeknight for one night, Monday to Thursday" is the Golden Arrow's own rule, untouched. check_elopements_schema, check_packages, check_pseo, check_forms, ensure_gtm --check and publish --check green.


**WHERE EVERYTHING STANDS, written the night of 2026-12-05 into 12-06 for a cold pickup (Mick cleared every session that night; the Chief relays his yeses by hash; nothing new starts until he is back). The seat: the Architect of loxleyforest.com on the workshop; the Chief and the Forge reach it by cross-session message (their socket names change after a clearing: ListAgents finds them by name).**

LIVE ON MAIN, with served times (Eastern): the Dawn Table page on /manage (2473106, Dec 4 17:29; approved 01ef1f66cb51bc70a5fac68eb94d1e8cd6c4c48b46fc67a5ae1201b6dd1641b5; the engine's switch ON since Dec 4 night; the view on a real booked stay is still for Mick's own eyes, since a guest's link may not come onto this box). The Firelight card and the not-included line (9ff3596, Dec 4 21:42:59; the card's day words superseded by the Sunday card below; the not-included line 57fc094b... under every card). The Invitation's and /your-day's words (7b76319, Dec 4 23:41:46; approved 731cdb6e01fe588c91606293e9ebb593eebbe4af2e05eb20b737760f3f07a59e, Mick's delegation to the Chief "Answers for 1 & 2. 1 you call it."; the engine's switch ON since Dec 5 morning; the dates-shape fix 0e076ca served Dec 5 07:27:52, after the first live read found the page dropping the engine's open days; a visitor now sees the calendar, 155 arrival days for The Vow). llms.txt's two fact corrections (79e5ba9, Dec 4 23:44:31). The Sunday Firelight card (e274fa3, Dec 5 08:45:23; approved 76512c0ee8c5bade6f71f0a2c838afba196124f88650267963207bd17a5f7b10, "Yes to that card line"; "Monday to Thursday nights, $2,500 plus tax. A Friday, Saturday or Sunday, $3,750 plus tax. Through June 30, 2027."; the schema's offers Monday to Thursday and Friday to Sunday; llms.txt the same; pushed eight minutes after the Forge's served commit 7e2f711). The Firelight day words written once in pages/elopements.py (a8ab9ca; FIRELIGHT_WEEKDAYS, FIRELIGHT_WEEKEND; the Founding Year price line and the guide's cell read them). The hidden src field on every inquiry form with js/global.js roadSrc (b6afef8, Dec 6 00:06:26; the Marketer's finding, the Chief's route as plumbing, no guest-facing word; check_src 11; the Forge reads the field after its mirror v7, until then it sits on the Netlify submission). The house's own walks marked out of the funnel counts (b73ce2d, Dec 7 07:57:57 ET; the Chief's route on the Forge's spec, loxley-rescue 1802ad0, plumbing, no guest-facing word: the CEO's check of /book that morning added four fake date picks and four fake checkout starts to the day): any page opened with ?house=1 sets localStorage lf_house to "1" in that browser, ?house=0 clears it, anything else changes nothing; while the mark stands js/funnel.js send() adds house: 1 to every beacon, whoever the caller (the page beacon, gatehouse beacon(), the talk card, the giveaway popup all leave through that one door), and the scrub lets house through; the engine keeps a beacon with house=1 apart and no count reads it. TO WALK THE SITE WITHOUT COUNTING: open any page with ?house=1 once in that browser (phone or Chrome), and it stays the house's until ?house=0. check_house 20. The engine also now takes quote_shown, pay_reopened and script_error (loxley-rescue c4a8e94), so their 400s stop once the droplet serves it; no site change. The page hero declaring its candidates (acce76f, Dec 9 23:31:21 ET; the Marketer's Ads read of Dec 9, the Chief's route of Dec 10 under W1, plumbing): on /elopements and the five landing pages pseo.py writes, the hero comes from build_v2.py hero_preload and hero_picture (the phone's source pinned to the 800, the img's srcset 800w/1600w with sizes 100vw, the desk preload with imagesrcset and imagesizes, data-pin-description); measured before and after in Chromium, a phone loads one hero file, the 800 (183 KB on /elopements), never the 1600, so the Marketer's double load did not reproduce and the bytes did not move; /treehouses shares the pattern with its own builder and is untouched.

DARK BRANCHES, every one pushed to origin and checked out in its own worktree under ~/work/ (checks in a worktree need PLAYWRIGHT_CORE=/home/mick/work/loxleyforest/scripts/logo/node_modules/playwright-core; merge main into a branch before its push, rebuild, run the pre-push set: ensure_gtm --check, publish --check, check_forms, check_pseo, check_elopements_schema, check_packages, check_dawn_table, check_checkout, check_offer, check_src, check_house, plus the branch's own check):
(0) w1-open-door (~/work/loxleyforest-w1), THE OPEN DOOR, the Chief's overnight route of Dec 10 (the-plan.md row W1, open-door.md, the claims ledger's one combined hash page, the four-offers sheet, the front-door route): every changed public word under ONE hash in scripts/site/w1.py, 0c79b2eb8b766d4161e3c3008885113f77480230e824a24571dde7a1b38c191e (the Writer's six front-door slots and the Crossing note in since Dec 13, front-door-slots.md; the pastries seam folded in as item 29); off (every committed build) the built pages are byte-identical to main's; the branch's own NEXT-SESSION carries the full record, the hash page is docs/briefs/2026-12-10-w1-hash-page.md there, the preview tmp/w1-preview/index.html (a file:// link; its ten phone screenshots also in Mick's Drive, the Loxley account's folder "W1 preview, the open door (Dec 10)"). WAITS ON Mick's yes by the hash on the Thu Dec 17 evening page, the Forge's F1, F2 and F4 served, and the merge freeze (none Tue Dec 15 noon to Thu Dec 17 noon). THE LINK BUG IS FIXED LIVE (91f690c, Dec 10 08:59:15 ET, on the Chief's line): js/global.js's page transition appended ".html" after a link's whole query, so /book?month=2026-12&src=giveaway-entered landed as "...giveaway-entered.html" with the month and the road tag lost; proven broken on main's build and proven fixed on the live site the same hour (month and src kept). THE GIVEAWAY DRAW, Mon Dec 14: the rules page closes itself by the visitor's clock at 11:59:59 PM ET Dec 13 (the inline script; the pop-up and /book's line stop the same way); FROZEN and RESULT in pages/giveaway.py are the two values to set on the Chief's hand-over (the count by 10:35 AM ET to be live by 11:00; the result after the noon pulse), each a rebuild, check_giveaway, push; the proposed words for the count, the result, the beacon's address (beacon.nist.gov/beacon/2.0/pulse/time/1797267600000) and the claimed and unclaimed lines went to the Chief Dec 13 for Mick's yes. DRAW DAY, Dec 14: the count is LIVE (6cdee45, 05:45:18 AM ET: "The number of entries, fixed before the pulse: 111 entries, at 2026-12-14 10:41:33 UTC.", the approved template with the engine's line). Mick's yes the same morning on the check-it-yourself line ("Yea sure why not. For a time period of your choice though eh? Not forever?"): CHECK_LINE and PULSE_ADDRESS in pages/giveaway.py, outside WORDS so the approved hash stands, shown only once RESULT is set; the result itself goes in the approved template with the Forge's line as it stands (his friendlier fill not ruled). THE RESULT IS LIVE (3127cea, Dec 14 12:37:22 PM ET): pulse bf400aac...5c42 index 2063422; 111 entries; winning entry 43; alternates 44, 45, 46, with the check line and the beacon's address under it; the minute was not missed. Nothing more to publish unless the Chief brings his yes on a claimed or unclaimed line (72 hours run from the winner's email). As it was planned: set RESULT (and PULSE_ADDRESS to the fallback pulse's own address if the minute was missed), rebuild, check_giveaway, push, read the live page, tell the Chief the minute. THE PERIOD (the Chief's): the result and the check line stay up through Sun Jan 31, 2027; the last week of January, put the page's retirement or one closed line to the Chief. No claimed or unclaimed words unless the Chief brings his yes.
(0b) the-question (~/work/loxleyforest-question), THE QUESTION, the proposal offer's page, built dark Dec 15 on the Chief's overnight route: one hash 0a38a068bc2d96ae78630b2320ecf547f82ad26b7b8bf0cef7c3cf3b695b6814 in scripts/site/question.py; off, no page is written and the live guide line stands; the branch's NEXT-SESSION has the full record, its hash page is docs/briefs/2026-12-15-the-question-hash-page.md, the preview tmp/question/index.html. WAITS ON Mick's ruling of the offer and its two prices, then his yes by hash.
(1) founding-year 104228d (~/work/loxleyforest-founding; main merged in at 5006b67): the Founding Year page, scripts/site/pages/founding_year.py, his five answers in (eyebrow "The Founding Year · Through 2027", headline A, the peak-leaf line, version W of the night held, the film slot's caption alone), the price line on the Sunday day words, and the Chief's three re-cuts of Dec 9 under Mick's standing term W1 (build first, approve after; chief docs/terms.md): the torches at the Fire Circle ("Lanterns at the bridge." / "Iron torches at the Fire Circle." / "And there, a fire the two of you light together.", the fire photo's caption following), the sky lead that repeated "Each one goes to one couple" cut whole (the wall's two lines open the section in the lead's type), and six daytime full moons (Jan 22, Mar 22, May 20, Jul 18, Oct 15, Dec 13) reading "The moon is full tonight." with Oct 15's moonrise as its own sentence; words hash 270031ab93c65f150bef53f13641dd0e93188f188b031205beca9e595ae99d19 (was 568089bd...); check_founding_year 44; the changed lines went to the Chief Dec 9 for Mick's read of those alone; WAITS ON his read by the new hash, then APPROVED_SHA256 in the module; the wall's engine is served (the Forge's db7552f) and OFF until Mick runs `python3 -m gatehouse.wall_terminal --client loxley dates docs/briefs/2026-12-05-founding-wall-dates.json` then `... live on`; the page's fourteen dates match the engine's; the page reads state only, a 404 shows no label; the tiles' "Ask for this date." goes to /elopements?src=founding-year&date=...#inquiry.
(2) elopement-guide d410d0e (~/work/loxleyforest-guide; main merged in at 5b9b7cf): /eloping-in-north-georgia, the Writer's draft with the Scout's fixes, the Sunday re-cuts, and Counsel's seventeen ship-now edits of Dec 10 (chief docs/briefs/2026-12-10-counsel-guide-ship-now.md, section 4, under W1), so the page needs no attorney and no court call: every read date December 9, 2026 (Counsel re-read all 21 rival strings that night), the chapel row cut (WeddingWire 403), every "court's page" line now "ask the court", the Vogel/Unicoi and $230 cabin lines cut, "With us, we arrange your officiant" cut, "Not a wedding venue" cut ("venue" nowhere), "No one paid to appear" cut with PAID_LINE ("No business named here paid to be listed, and we have no deal with any of them.") ready behind PAID_LINE_ON for Mick's confirmation of the fact; zero placeholders; words hash fdba06976514905a81fea201ff0f5b7720c44821cfb67826938fe15acb786ff0; check_elope_guide tightened, 0 failed; the full visitor text went to the Chief Dec 9 night; WAITS ON his yes by hash and his word on the paid fact; on the day it goes live every rival quote is re-read in a browser, APPROVED_SHA256 set, sitemap and the one pointer from /elopements added.
(3) anniversary 250754c (~/work/loxleyforest-anniversary): /anniversary, GATEHOUSE-SPEC 40 (pages/anniversary.py, js/anniversary.js, check_anniversary 62; /booked's paid heading via the words block; js/gatehouse.js exports shortVersion and waiverLine); the Writer's a1 to a13 verbatim with the Forge's five answers; words hash d415b587d7d08838b41f701f4a56e511946166b8f02fc5a64c21058708c50a69; the engine served (4da6df1, then 79c04bd with plans, summary per mode and year_word) and OFF behind anniversary_live; WAITS ON his hash, then his switch; the browser title "Your night · Loxley Forest" stands unless he says otherwise.
(4) dawn-table-bundle 469a55e (~/work/loxleyforest-bundle): GATEHOUSE-SPEC 41, a stay with the Dawn Table inside (pages/bundle.py holds the Writer's b1 to b6 and c1 to c6; js/gatehouse.js quotes twice and shows the two plans each with its own whole all-in total; js/gatehouse-stay.js shows "Choose your morning" for a view with included true and /booked's line for plan "dawn"; check_bundle 40); words hash 027631436ee1d31b493277d628a65151042e3634c3170a7617299f3baf1eca63; the engine served (ba8611b) and OFF behind bundle_live (the quote with plan dawn answers the 422 "not offered" until the switch); WAITS ON his hash, then his switch; two seat decisions with no approved word behind them, for him if he wants a word: another stay's morning is not shown at all, and the plan picker's legend reuses /book's "Your stay".
(5) roadbuilder-fixes 9951267 (~/work/loxleyforest-roads; main merged in at 64d8f1a with main's build_v2.py and js/global.js kept on the conflict, and again at f93bd8a, so it carries the live src field, the house mark and the hero srcset): no built page names The Elevation (both ad landing pages read "The Crossing includes our signature rope bridge ceremony.", the held costs page "The Crossing holds everything in The Vow."); "How did you hear" gains WeddingWire and YouTube on every form that shares the list (/elopements, the landing pages, /your-day and the invitation demo); and, the Chief's Ads route of Dec 10 (the Marketer's read: the landing page below average on ten of eleven keywords, "elope in georgia" 0 times on the page), the search in /elopements' first words as two candidates in pages/elopements.py HERO behind SEARCH_LINE: A (built) keeps the H1 and opens the lead "Elope in Georgia with the bridge as your aisle.", hash a2b44df472366c087814df98bc08cdf4e2bc20cf5f2b49527dac5d14d10f8464; B opens the H1 "Elope in Georgia." before the approved aisle line, hash ecc909f54870465bd5c8f190fdd9494013d4054ca78626ea4846b9cb7e977c2e; today's first screen 427eb5bc...; the lines went to the Chief Dec 9 night; WAITS ON his yes by A's or B's hash (set SEARCH_LINE, rebuild, the checks, merge, push; then the Marketer's sheet 3).
(6) headcount-preview 2e6de8b (~/work/loxleyforest-headcount, off the Sunday card): the Writer's head-count lines and the "Up to Twelve" card as a preview-only variant (LF_PREVIEW_HEADCOUNT=1 at build time; off in every committed build); words hash 5ef19ae9dd22c0a1305aa53287ef7d91fb4e0944eb4c437723f1687bf44af785; WAITS ON his yes or no on showing "Up to Twelve"; its button would set the form's list to "twelve", a new value for the Forge.
(7) Older and unchanged: tale-on-the-pillow 165eef9 (31739cd8...), book-counters, guide-check-in-meta, answers, proposals; the two FAQ photographer lines and the held search pages' Dawn Table paragraph; elopements-schema is merged.

THE SITTING PREVIEW, on the workshop, ignored by git, opened as a file:// link in the workshop Chrome: tmp/sitting-2026-12-08/index.html (the four dark builds of Dec 4 at phone width with their hashes, 9.9 MB), headcount.html (the head-count variant, five card captures), anniversary-held-390.png, book-plans-390.png, manage-bundle-set-390.png.

THE NEXT THREE THINGS, in order: (1) Mick's hash on the Founding Year page: set APPROVED_SHA256 in pages/founding_year.py, merge main in, rebuild, the checks, merge to main, push, tell the Chief the served time; after his two wall_terminal lines, read the live wall against the page, read only, and say how many dates read open and spoken for. (2) His hashes on /anniversary (d415b587...) and the breakfast stay (02763143...): the same steps on their branches (APPROVED_SHA256 in pages/anniversary.py and pages/bundle.py), each pushed in the hour its switch line runs (anniversary_live, bundle_live) so site and engine agree; tell the Forge the hour each merges (its mirror v7 then counts the src field and the hear options). (3) On his yes by hash, each in turn: the guide (fdba0697..., plus PAID_LINE_ON on his word about the paid fact), the roadbuilder branch (A a2b44df4... or B ecc909f5...; the Elevation line and the two hear options ride with it), the Founding Year re-cut (270031ab...); the head-count card's yes or no.

THE LAWS, short: words a guest sees go to Mick's ear through the Chief and are approved by hash; nothing merges to main without his yes relayed by the Chief, except fact corrections and removals he ordered, counts with no visible change, and plumbing the Chief routes; every push to main is live on Netlify in about twenty seconds (sometimes twenty minutes; watch the live page before telling anyone); built pages are never hand-edited (edit scripts/site/pages/*.py, run python3 scripts/site/build_v2.py, commit the HTML; css/v2-pages.css is built; your-adventure.html and llms.txt are hand-authored); private pages noindex, no guest names in a file or URL; no guest data on this machine; live reads are read-only (GETs and a made-up token; the page's own funnel beacon is the one POST; never a button that pays); never "venue"; no em dashes in copy; new engine step or source names need the Forge; no force pushes, merges only; this file is updated before a session ends.

**THE FOUNDING YEAR ROUTE, 2026-12-04 (chief docs/routes/loxleyforest/2026-12-04-founding-year-site.md, on Mick's yes to the Founding Year and a weekend of building; everything dark, no guest-facing word without his hash, never "venue"; Mick's layout direction the same day, chief docs/voice.md "The two stages and the thread": the first screen is the bridge as the aisle, the two nights said early, fire through the imagery from lantern to torch to fire; the site and canon say "a hundred feet" / "100-foot" for the bridge, so "100 feet" is safe).** The order and the state: (1) the Dawn Table page, built dark on branch dawn-table-page, waits on Mick's sitting and the Forge's switch. (2) NAMED BY AI, done 2026-12-04: the elopements schema is LIVE (branch elopements-schema merged on Mick's yes, "Yes! Absolutely", main da60734, 14:05 ET; the visible text proven identical before and after; Firelight's offer without the cake; check 79; IndexNow answered 202 for /elopements); Bing Webmaster Tools is VERIFIED by BingSiteAuth.xml at the root and the msvalidate.01 meta tag in the home page's head (main 6e0a649; both stay), the sitemap submitted there (15 URLs, 0 errors, the Chief in Mick's Chrome); the IndexNow key file at the root, 495345107c02ec91bd0c5fa267370dab.txt (the key is public by design; the engines fetch it to prove the host is ours), live on this push, and scripts/site/indexnow.py to tell IndexNow which live pages changed, run by hand only, never for a page that is not live; sitemap.xml's root dates brought to each page's last change (/, /treehouses, /experiences, /faq, /book 2026-12-03; /elopements 2026-12-02; /our-story, /gallery, /local-guide 2026-11-14), live on this push; BING WEBMASTER TOOLS, done the same day as above; the steps as they were: sign in at bing.com/webmasters with a Microsoft account, add loxleyforest.com, and either import from Google Search Console if the site is verified there (one click), or choose the XML file method and send the seat the BingSiteAuth.xml it gives him (the seat commits it at the root and pushes; it is published), or the meta tag method and send the content code (the seat adds it to every page's head); then in Bing, submit https://loxleyforest.com/sitemap.xml, turn on IndexNow (the key is already on the site), and read the AI citation-share report weekly (the Scout's memo). No trace of a Bing verification exists on the site today. (3) the North Georgia elopement guide, BUILT DARK on branch elopement-guide (571795d) at /eloping-in-north-georgia (/how-to-elope-in-georgia is the Counsel's held law page in the landing-page data), the Writer's draft of 2026-11-11 with the Scout's four fixes, closed gaps and her Dec 4 re-cut, our four rows read from the cards; words hash 4736a3bae044bb346af0843c94a92674c508bb3ada47a6a23cb07eb53b51e6c7; check_elope_guide.py green; still open before it can go live: the Lumpkin County Probate Court's page read live by Mick's Chrome or a phone call (the workshop cannot reach it), a Georgia attorney's read, "No one paid to appear" his to ratify, the Morning After line now differs for Firelight (no cake). (4) the date wall is BUILT into the Founding Year page (branch founding-year) to the Forge's contract of 2026-12-04: GET /v1/wall?year=2027 → dates [{date, kind, state open|spoken_for, fits by the /your-day package keys}]; the fourteen dates and the USNO figures stay the page's own data; the Forge builds the read this weekend, dark; the day, the price and the ask or hold stay the Invitation's (branch invitation, 837dd7a: the two demo lines now the Writer's ask_line; the demos on main still carry the old line, Mick's call). (5) the Founding Year page is BUILT DARK on branch founding-year (87584c4), hash 3376a512d55c5d0b14f497ce25b0d92003eb1bfc4e2b64be9d6945845d87b201, four gaps visible, headline A with B selectable; its own block above. THE SITTING PREVIEW (the Chief's ask, 2026-12-04 evening): one self-contained page at tmp/sitting-2026-12-08/index.html (ignored by git, never published; 9.5 MB, the captures inlined) shows the Founding Year page (headline A whole, B's first screen, the wall with and without the engine), the Dawn Table panel in its three states and the guide, each at phone width with its branch, commit and words hash; it opens in the workshop Chrome as a file:// link; a Tailscale-only static server was offered, not set up. The Forge: "pinterest" rides the numbers mirror's v7, not one line; its Falls-card test now reads the card's block, since the schema in the head quotes the card. (6) Pinterest-ready, LIVE (main 17a805e): every picture the builder writes carries data-pin-description equal to its alt; ?src=pinterest is kept by js/funnel.js today and reads "other" in the engine's counts until the Forge's "pinterest" line deploys (agreed 2026-12-04, rides its next merge); the share image on /elopements is still the treehouse at dusk, the bridge is one line if Mick wants it.
**ON MAIN 2026-12-04 night, the Dawn Table page, APPROVED (Mick, by the Chief, the page read to him in its four states with the card-statement line: "Yes and B", then in his own words "yes to the Dawn Table page" against hash 01ef1f66cb51bc70a5fac68eb94d1e8cd6c4c48b46fc67a5ae1201b6dd1641b5; DAWN_APPROVED_SHA256 names it, the mark reads "approved"; his answers of the Forge's sitting in: 10:00 AM, the Sunday line's "We'll let you know either way.", no "for two", and his B, "Orders for this morning have closed."; VISIBLE since the night of 2026-12-04, when Mick ran `extras_sale --client loxley live on` on the droplet (the engine's deploy 496d9b6); while off the engine's GET /v1/stay/extras answered 404 and the page showed nothing; the standing block above says what was confirmed from outside and what is still for Mick's eyes). The record of the build (the Chief's route, chief docs/routes/loxleyforest/2026-12-04-dawn-table-page.md; the Forge's API on loxley-rescue forge/dawn-table-sale):** the Dawn Table on /manage, the one extra, offered only to a booked guest by the link that already carries the stay's token (no public page, no link, not in the sitemap, noindex). js/gatehouse-stay.js: beside the stay, GET /v1/stay/extras?token= (a 404, or a stay that cannot buy: nothing shown); the panel in the Writer's words (pages/guest.py DAWN_WORDS, the JSON block lf-dawn-words on /manage and /booked, mark "writer" until DAWN_APPROVED_SHA256 names the hash the build prints, today f6493616cfde34c4f35192659e85ffcdc6467ba38edb482d73f75df671fa8938); the mornings as radios in date order, one inside the 72-hour line shown and off ("Inside 72 hours"), a Sunday as its own row with the Writer's Sunday line, the five occasion words exactly the engine's (anniversary, birthday, proposal, honeymoon, other) and "Ask about Sunday" (POST /v1/stay/extras/ask, then the thank-you); "Pay $265" from the engine's price_cents, off until a morning is picked, then POST /v1/stay/extras/checkout and Stripe's embedded checkout mounted as /book does (card, Apple Pay, Google Pay); a 409 reads "This morning is being booked right now. Try again in a few minutes." and the view is read again; a bought morning reads "Your Dawn Table is set for {morning} at 10:00 am." with the cancellation sentence and "Cancel my Dawn Table" (a confirm, POST /v1/stay/extras/cancel, the refund line), or past the line the Writer's refusal sentence and no cancel; /booked?session_id= with kind extra_buy says the morning is set, hides the asks list, links to /manage with the key after the # and pushes gh_extra_bought once (dataLayer only; no new beacon step). THE SEAT'S OWN LINES, not the Writer's, for the Chief and Mick's sitting: the set line, the button labels (Cancel my Dawn Table, Yes cancel it, No keep it), "Inside 72 hours", the busy sentence, /booked's heading "Your Dawn Table is set." and its confirming line. Left out, open with Mick: who the $265 covers, cocoa, champagne and juice; the card-statement line is the Forge's. Proven: scripts/site/check_dawn_table.js (66 in two widths, against a faked engine and a stubbed Stripe; SHOTS= saves the phone screenshots); check_checkout 124. EXPECTED FROM THE SITTING (the Chief, 2026-12-04, after seeing it at phone width): "10:00 am" becomes "10:00 AM" wherever the words say it, so page, letter and card statement match the engine (lead_2, cancel_refused, seat_set); and the seat's "Inside 72 hours" is put to Mick against "Orders for this morning have closed." (seat_inside). Both are one line each in DAWN_WORDS; the check's three regexes that quote them follow. To go live: DAWN_APPROVED_SHA256 set to the hash of the hashed words (and the words themselves if they move), rebuild, the checks, merge, push; the Forge flips the switch.

**WAITING ON THE CHIEF'S ROUTE AND THE WRITER'S WORDS, 2026-12-04: the Dawn Table page (the Forge's API, loxley-rescue forge/dawn-table-sale, built dark; a 404 like an unknown path while its switch is off; nothing live until Mick's yes).** The Forge's spec, as sent 2026-12-04: the token is the stay's manage token (/manage#token=, which the confirmation's manage link reaches). GET /v1/stay/extras?token= returns check_in, check_out, item "Dawn Table", price_cents 26500 (tax included), served_at "10:00 AM", mornings [{date, state available|taken|past the line, cancel bool, order_until, refund_until (ISO Eastern)}], sunday_askable [dates]; Sundays never in mornings; both lines 72 hours before 10:00 AM that morning; taken with cancel true is theirs and cancellable. POST /v1/stay/extras/checkout {token, morning} returns {client_secret, morning, amount_cents}: mount Stripe's embedded checkout as /book does (card, Apple Pay, Google Pay); Stripe returns to /booked?session_id=, which answers kind "extra_buy" and extra {morning, state}, where the bought line shows. POST /v1/stay/extras/cancel {token, morning} returns the GET's view; full refund before the line, refused after. POST /v1/stay/extras/ask {token, morning, occasion} returns {ok true}; morning from sunday_askable; occasion exactly one of anniversary, birthday, honeymoon, proposal, other; it rings Mick, promises nothing, once per stay and morning. Refusals {error}: 404 no such stay or it can't buy (a package, Christmas, a comp, not booked, the switch off); 400 an unreadable date; 409 already bought or being bought; 422 a Sunday, past the line, or a word not on the list; 503 Stripe down. The card-statement line "Dawn Table · Monday, December 7, 10:00 AM" is guest-facing and goes on Mick's approval page too. The seat's questions for the route: which page hosts the buying (first thought /manage, which carries the token, with /booked showing the result); the Writer's hash for every word a guest sees. Nothing built.

**LIVE 2026-12-03 afternoon, no extra on the public website (branch extras-private-only merged on Mick's yes, "Good on all of it, love all of it", relayed by the Chief the same day; his midday ruling, chief docs/routes/loxleyforest/2026-12-03-extras-private-only.md: no extra is offered on the public website, the Dawn Table included; extras reach a guest by a link after booking; it supersedes the morning's winter route in that one respect). The record of the build, every line his by that yes:** on /experiences the "Beyond the stay" list is gone; in its place one line, the Chief's PROPOSED words: "Looking for something extra? We keep a few special things in store. Tell us what you have in mind and we'll do everything we can to make it happen." (pages/experiences.py EXTRAS_LINE; ADDONS keeps the Dawn Table for /booked only). On the house rules (/terms, pages/legal.py), the firewood sentence is the PROPOSED one: "Firewood is on us whenever the forest says it's safe to burn. We hold it back when the wood is soaked through, or when wind and dry conditions make a fire a bad idea. S'mores kits are on the house too. Just ask." (was "We provide firewood and s'mores kits."). The built pages differ from main by those two lines (experiences.html, terms.html). ALSO BY HIS YES: /booked ("Things you can ask us for", noindex, robots-blocked, reached only by a booked guest's link) keeps the Dawn Table line and carries the general line under it (pages/guest.py reads both from experiences.py); the guide form your-adventure.html (noindex, linked only from the booking confirmation) keeps its one Dawn Table checkbox, its value dawn-table unchanged so the Forge's list stands, with its help line now "One thing we can have ready this winter. Tick it if you'd like to hear about it and we'll send the details with your guide." KEEP, the seat's reading: the Golden Arrow gift pages and the giveaway's prize card on the seven pop-up pages name the Dawn Table as part of a gift, not an extra on a menu; the search pages' Golden Arrow line likewise; guests' reviews are theirs. CHANGE when those pages are heard: the held search pages' "mornings" paragraph still says "Or take the Dawn Table" (pseo/blocks.json; both pages held, nothing live). The morning's firewood-tea-smores-cake removals and the thirteen add-ons stay off (main 54f6477).

**LIVE 2026-12-03, for the winter the Dawn Table is the only extra (Mick's ruling by the Chief, "I think for the winter, the Dawn table is our only extra offering. If there's any other on the site take them off"; a direct order to remove, so the removals went live on the seat's push; chief docs/routes/loxleyforest/2026-12-03-winter-extras-dawn-table-only.md):** TAKEN OFF, and where: on /experiences ("Beyond the stay") and /booked ("Things you can ask us for", which reads the same list), thirteen extras: Forest Tableau, the Flight Deck, the Landing, the Golden Hour Beer Board, Khachapuri, After Dark, the Romance Package, the Celebration Package, a cake for the occasion, tea service, the s'mores board, firewood, the Loxley Provisions Box; they are kept in pages/experiences.py ADDONS_OFF_FOR_WINTER, unrendered, for spring. On your-adventure.html (the guide form, Netlify form, question seven) four of its five extras checkboxes: firewood, tea, smores, cake; the one value left is dawn-table, and the Forge's TestTheSitesLists holds the engine's list equal to the page's values, so the Forge had the commit the same hour. On /faq, the celebration answer lost "Add our Romance Package or Celebration Package, or" and reads "Possibly the best place to do it. We've hosted hundreds. Ask about custom arrangements. See the experiences." (a removal; the schema follows). LEFT, not extras: the Dawn Table everywhere it stands (the add-ons lists, the Golden Arrow gift pages, the giveaway's prize; no page shows its price or its no-Sundays rule, and none was added); the included things (the pizza dough; legal.py's "We provide firewood and s'mores kits" on the house rules); the elopement packages and their gifts; TreeMail as reworded today; the home page's "After Dark" chapter (the stars, not the add-on); guests' reviews naming Forest Tableau and Morning Moments; the experiences page's "On the horizon" paragraph (not an offer). WAITING ON HIS YES, reworded lines staged nowhere yet, proposed to the Chief: your-adventure.html's help line under "Waiting for you when you arrive" still says "A few things we can have ready. Tick any you'd like to hear about..." over one checkbox (proposed: "One thing we can have ready this winter. Tick it if you'd like to hear about it and we'll send the details with your guide."); the experiences page's heading "There's more when you want it" and /booked's "Things you can ask us for" stand over a one-item list (readable, left as they are). check_pseo, ensure_gtm --check, check_forms and publish --check green.

**LIVE 2026-12-03, TreeMail, the trails and the thunder line (branch treemail-trails-thunder merged on Mick's yes, "Yes all good to go", relayed by the Chief the same day line by line; the Chief's route, chief docs/routes/loxleyforest/2026-12-03-treemail-trails-thunder.md). His yes covers every line below but the held search pages' shared "mornings" paragraph, which the Chief said to leave as it is, so that one edit was taken back before the merge (pseo/blocks.json unchanged from main; its first sentence still promises pastries every morning on two held pages, for his word when those pages are heard); also left: the story page's trails line and the reviews. The record of the build:** (1) TREEMAIL, a gift and a surprise, never a promise, not included in the price: the FAQ's "What's included" answer (pages/faq.py QA, and so the FAQPage schema in the head) now says "TreeMail. There's a mailbox where you step onto the bridges. Peek inside between 8:30 and 9:00 in the morning. You may just find a little surprise from us." in place of the pastries-every-morning promise; the experiences page's TreeMail card (pages/experiences.py) carries the same words without the lead word and its badge is "Mornings" (was "Every morning"); the "What's included" list on / and /treehouses (build_v2.py INCLUDED) loses its TreeMail line ("morning coffee and seasonal treats, delivered"), because a surprise is not an inclusion; /book's day plan line (pages/book.py) is a PROPOSED short form for his yes, "Wake up to birdsong. Peek in the TreeMail box where you step onto the bridges. You may just find a little surprise from us." (it said "Something is waiting inside"). (2) THE TRAILS: a new FAQ question "What are the trails like?" carries his words whole (forest friends, no cut paths, unmarked on purpose, the hidden waterfall, the service trails, shoes with good grip, the offer to add nearby trails to the field guide); the included answer's "Trails across 42 acres." becomes the seat's PROPOSED short form "Forty-two acres of wild, unmarked footpaths made by the animals who live here." for his yes; left as they are and listed for him: our_story.py "42 acres of hardwood cove forest, with trails down to the creek", the search pages' FAQ line "Walk the trails across 42 acres" (pseo/pages.json), legal.py's "Trails are natural and unimproved" (already true). (3) WHEN IT THUNDERS: his words as a "When it thunders" item in the live Dec 5 to 8 guide's "In the rain" section (staged here, not live) and as a standing call-out in scripts/stay-guide/template.html under the forecast, so every guide from now on carries them; no promise of evacuation, only notice and best effort, as he cautioned. Rebuilt: book.html, experiences.html, faq.html, index.html, treehouses.html and the Dec 5 guide differ from main by these lines only. check_pseo, ensure_gtm --check, check_forms, publish --check and the guide's check.py green. To go live: rebase on main, rebuild, the checks, one push, on the Chief's relay of his yes.

**LIVE 2026-12-02, Firelight carries no cake (branch firelight-no-cake merged on Mick's yes to the one after-line shown to him word for word, relayed by the Chief the same afternoon; the Forge's engine half, Firelight's gifts in loxley-rescue gatehouse/offers.py, went live first at f24fd68, 16:01 UTC; the Chief's route, chief docs/routes/loxleyforest/2026-12-02-firelight-no-cake.md: "Yes cake is out of Firelight for good"):** on /elopements only Firelight's card changes, its gift line from "And from us: The Morning After, champagne brunch carried across the bridge, and a small cake." to "And from us: The Morning After, champagne brunch carried across the bridge." (pages/elopements.py GIFTS_FIRELIGHT, picked by card name; the other three cards keep GIFTS and their cake until his next sitting rules a lead time). "An officiant, and photographs of your ceremony." stands word for word on Firelight. The built page differs from main by that one line (elopements.html:121, the third card; the cards run The Crossing, The Vow, Firelight, then the Falls). Flagged to the Chief, unchanged: two FAQ answers imply a photographer for every package, "up to five more, your photographer among them" (How many guests) and "your photographer will love it" (rain); for a Firelight Mick photographs the ceremony himself, so his word on those two. Also for the Forge: loxley-rescue tests/test_gatehouse_offers.py reads the Falls card from elopements.html (section 21) and its line 896 says the package gives the brunch and the cake. ensure_gtm --check, check_forms and publish --check green.

**LIVE 2026-11-28 about 7 AM ET, the field guide for tonight's one-night stay, Nov 28 to 29 (the Chief's urgent route on Mick's word "put it in motion to land with this morning's email"; the form came Nov 20 and nobody built it, the Chief's miss; live on the seat's push as the Nov 20 forecast was, because Mick sends the link himself and reads the page first):** private/stay-guide-2026-11-28-667823/, built from the Nov 21 guide's structure and its approved words wherever they fit a one-night, rest-paced birthday stay (the arrival, the walk and the bridge; dinner tonight booked ahead or pizza night with the dough; the deck, the screen, the fire table and the Fire Circle; the bridge after dark; the birthday thought, The Letter; Sunday sunrise, out by 11, Foothill Grill; one outing at most, the easy waterfall view at Amicalola and DeSoto as the quiet one, Raven Cliff dropped; the square, the museum and the visitors center with their Nov 10 hours; Montaluce named as the winery with a table). The forecast is the National Weather Service's grid forecast updated 09:21 UTC, read 06:55 ET by the Chief and 06:56 by the seat (today sunny near 59 easing to 55, tonight partly cloudy near 36, Sunday mostly cloudy near 61 with showers likely after 3 pm). The sun and the moon are from the house's own sky table (scripts/site/sky on branch dark-nights, PyEphem at the treehouse's spot: sunset 5:30, moonrise 9:53 pm at 74 percent, sunrise 7:18), because the US Naval Observatory's API did not answer from the workshop; the Nov 21 guide's USNO sunsets were 5:27 to 5:28. NOT ON THE PAGE, by the Chief's rule: the five extras the guests ticked (dawn table, firewood, tea, s'mores, cake; Mick rules on them separately), the TreeMail pastries, the helper's number (Mick's 706-502-4823 is the one line), and a river (no approved line fits November). check.py 17 green. Second, the Dec 5 to 8 guide: LIVE 2026-12-03 (the Chief's route carrying Mick's ask that morning, chief docs/routes/loxleyforest/2026-12-03-rain-guide-dec-5.md: the guest wrote that the forecast shows heavy rain and asked about the treehouse in rain and storms; he told her a guide is coming; live on the seat's push, he sends the link himself): private/stay-guide-2026-12-05-ff35c6/, "A Field Guide for a Rainy Weekend", built as a rain-friendly weekend: the forecast from the National Weather Service read 07:17 ET Dec 3 (Saturday showers between sun near 73 and mostly done by evening; Sunday showers and thunderstorms all day near 67; Monday storms before 1 pm then clearing, a clear night near 42; Tuesday mostly sunny near 57), read again 07:00 ET Dec 4 by the scheduled task and corrected the same hour (0b69794: Saturday turned mostly dry, partly sunny near 74 with a 20 percent chance before 7 am; Sunday showers from 7 am and thunderstorms after 1 pm near 68; Monday storms before 1 pm then mostly sunny near 68, a clear night near 44; Tuesday sunny near 60; the few sentences that leaned on Saturday's rain followed; Mick's words unchanged); Mick's words for the storms (the house watches the radar and tells them ahead of anything severe; no lightning or bridge guidance added), the windows rule, what to bring and the wildlife in the rain, plus the sky table's sourced owl and deer lines; the wet-weather walks (the paved paths at Amicalola and Anna Ruby Falls, DeSoto, Lake Zwerner; Raven Cliff and the Amicalola stairs named for a dry stretch; the Forest Service's caution in its words); the town in its Christmas lights (dahlonega.org: lit the day after Thanksgiving through the first week of January, carriage rides at night, the parade Dec 12 after the stay) with the shops each read on its own site that day (the Gold Mine rain or shine, the Gold Museum, the Holly Theater's Annie Dec 4 to 20, the Fudge Factory, Paul Thomas Chocolates, Tea Rabbit's, the Picnic Cafe, the Visitors Center) and the restaurants rechecked; the pizza dough stays (his own answer to her); none of the three extras she ticked and cancelled; Mick's number the one line. Not verified, so not on the page: Jethro's hours (no page of its own), Anna Ruby's fee, which trails turn slick (no source says; the page says paved paths for the wet days). check.py green.

**LIVE 2026-11-16, the three counters on /book (branch book-counters merged on the Chief's call under Mick's standing word of Sat Nov 14 about 11:10 PM ET, "And you have my yes on everything that allows you to make all of this world class and executed", read back to him the same hour as: the team builds, stages and readies everything without asking; a dollar spent and words that go out in his name still get his yes on the item; not corrected. The Chief's ruling: counts with no word, no price and nothing a visitor can see, answering whether real phones are losing guests this week, out with one revert, so live without a separate ask, told to Mick in the 10 PM message. The seat's judgment under this repo's law: allowed; his item-by-item yes is for words a guest sees and for money. Mick did not see these counters. The engine's step list changes only after the deploy stop, about Nov 27; the Forge has the three names, chief routes/loxley-rescue/2026-11-16-three-steps.md. The record of the build follows as written before the merge (the Chief's route on the Oct 27 step in checkouts started per pick, chief docs/routes/loxleyforest/2026-11-16-oct-26-step.md; the seat's read: not the count, not the Oct 26 merges):** three counters in js/gatehouse.js, no switch (counts, not words). quote_shown: the card's button in the page and laid out after a price, once a stay a visit, with the check-in, nights and value; dates_chosen fires when the quote arrives, before the card is drawn, so a pick with no quote_shown after it is a card that failed to draw (the lead the Chief most wants answered: our checks and walks are Chromium with a phone's name, not Safari). script_error: an error in our own scripts (same origin; a third party's or the bare "Script error." is not sent), its words as the funnel's scrub keeps them (letters, digits, space . _ : / -; 120 at most), every address inside stripped of its query and fragment (no code, token or email), the file and line, and the step it broke at in mode (boot, dates, quote, pay); one a distinct error, five a page; caught from window error and unhandledrejection. pay_reopened: an arrival whose link carries step=pay in a visit that did not start that checkout itself (sessionStorage gh_began remembers the stay this visit began), with the check-in and mode; a reload in the visit that started it sends nothing; never a begin_checkout. All three ride step(): the engine's beacon (refused until the Forge adds them; the beacon never looks at the answer), the Tag Manager's dataLayer (gh_quote_shown, gh_script_error with gh_reason and gh_mode, gh_pay_reopened: a tag in the container is the Marketer's or the Chief's to add in GTM, not the site's), and Clarity when GTM has loaded it (clarity('event', 'quote_shown' | 'script_error') and set tags gh_phase, gh_error). Proven: scripts/site/check_counters.js (38: a priced tap sends dates_chosen then quote_shown once with the dataLayer and a Clarity stub carrying it, no repeat on a pay-mode change or the same stay again, one more for a new stay; a planted failure in the card: the pick still counts, no quote_shown, no button, one script_error naming the failure and js/gatehouse.js:line with the address's query gone and the phase named, the same error again nothing, a third party's nothing, five at most; step=pay arrival: pay_reopened once, no start, the pay step shown; dates alone: quote_shown and no pay_reopened; a reload after the Book tap: nothing). check_checkout 124, check_gift 306, check_stay_bar 28; check_offer_stay 40 of 41 (the month-boundary case on main). Not built, by choice: a fallback card when the card fails to draw (the fix, if the beacon proves the failure exists).

**LIVE 2026-11-16, the stay bar on /book (branch price-to-reserve merged on Mick's yes, about 7:46 AM ET by the Chief: "Go ahead with the bar it's brilliant."; the Chief put the one judgment to him as (a) the bar's button opens the pay step directly or (b) terms and pay choices first, and his yes is (a), as built; `var STAY_BAR = true;`). Day zero of the measure is Nov 16: checkouts started per priced visit, seven days before and after. The CEO seat's half-on, half-off split of the offered stay behind the bar (read Nov 27) is a separate branch for later. The record of the build follows as written before the yes (the Chief's route, chief docs/routes/loxleyforest/2026-11-16-book-price-to-reserve.md; since the reel 129 visits were shown a price on /book and 1 started checkout):** on a phone a tap that prices a stay leaves the card at the fold and the Reserve button about 740 px below the bottom of the screen (the Chief's walk; the check measures it at 1,608 px from the top of an 844 px screen). The stay bar, `var STAY_BAR = false;` in js/gatehouse.js (shadow; flips on his word): on a screen under 960 px, where the card sits under the calendar instead of beside it, the moment a price exists a bar fixed to the bottom of the screen carries the dates, "Total $X" and the card's own button ("Reserve for $272.50", the retainer in its words, right under the total; "Book for $X" when paid in full is chosen), which opens the pay step exactly as the card's button does (begin_checkout, the same landing on "Who is coming"); it steps aside while the card's pay choices or its button are on screen, is gone on the pay step, returns on the way back, goes with cleared dates, hides the fixed gold Book button while it is on, never shows on a desk, and never on the pages that hand off to /book. Every word in it is the card's own; no approved hash exists on /book and none moves. Not done, by choice: no automatic scroll on the tap (the offer's own words invite another tap on the calendar). The one judgment for Mick: the bar's button goes to the pay step without the card's "Plans change?" line and the deposit-or-full choice (deposit is the default; the pay step shows the total, what is due today and the full agreement before payment); one line makes it scroll to the card's pay choices instead. Proven: scripts/site/check_stay_bar.js (28, both states: off, no bar and the fault measured; on, the bar inside the screen under 120 px tall while the card's button is below the fold, the words the card's, the button right under the total, the step-aside and return, the pay step opened once, the way back, cleared dates, a desk); check_checkout 124, check_gift 306; check_offer_stay 40 of 41, its one failure ("a Friday whose Saturday is taken selects Thursday to Saturday") identical on main today, a month-boundary case in its made-up calendar (the phone's grid shows one month and the check reads the edges from it), to fix as check_checkout's was on Nov 12. Measure (the Chief's): checkouts started per priced visit, seven days before and after. Follow-up, not built: the same bar on /, /treehouses and /experiences, whose cards hand off to /book.

**LIVE 2026-11-14 night, the reel's next step (branch reel-next-step merged on Mick's yes to version B by hash adec35af, relayed by the Chief about 11:15 PM ET: shown every word of the entered page as built, what left it, and the one line under the form; asked to say yes to adec35af; "Yes"; APPROVED_SHA256 names it and the form reopened in the same push). The record of the build follows as written before the yes (the Chief's route, chief docs/routes/loxleyforest/2026-11-14-reel-next-step.md; Mick from Disney: turn the reel's views into bookings or elopements):** the reel went up Sat Nov 14 about 9:30 PM; the bio link sent 34 visits and 12 of 20 entries, and those visits picked dates 0 times; /giveaway-entered ended "Until then, there's nothing to do." On the branch: the entered page's note now reads the draw line, then "Your entry stands on its own. Nothing you book or buy changes it." (Counsel's rule before any door), then the Writer's passage (version B, the bridge at dusk, the Chief's pick; version A, the calendar, ready in PASSAGES, one line to swap), and its actions are three links in the "Return home / See the open nights" pair's place: See the open nights (/book), Ask on the bridge (/where-to-propose-north-georgia), Your vows by the fire (/elopements), every one tagged ?src=giveaway-entered; the "While you're here" doors row is off on the entered page (ENTERED_DOORS False: two of its three repeated the actions; the seat's call); then, the same night (the Chief: the reel is a Collab whose cover reads "Christmas Treehouse, Just 1 hour from Atlanta", and Dec 18 to 31 were all open; the Writer's Christmas drafts, chief docs/drafts/2026-11-14-writer-reel-christmas.md, B and 2b), a fourth link under the three, "Christmas in the trees: one stay, Dec 23 to 26", to /book?month=2026-12 (the calendar opened on December, the month link live since 2026-11-08), tagged like the others; the rules page carries the Writer's line 2b under the form, "Here for the treehouse itself? See December's nights, or an elopement between Christmas and New Year's.", December's nights to /book?month=2026-12 and the elopement to /christmas-new-years-elopement, both tagged ?src=giveaway-rules (a tagged link keeps one ?; tagged() joins with & when the href has a query), its doors still giveaway-site. The entered page's words sit under the same hash as the rules page's, so the one hash moves: version B adec35af2e50e8703a6fad588a8cddf5514d538a5be4a18aeb8226d7fb3ff291, version A f7d9a7b948a51ff50f0860157d393b408ebee51c0a2c890f5468942a128caadc (the earlier pair, 478cc862 and a7138ba2, were before the Christmas lines); the rules page's words are otherwise untouched. Mick, by the Chief the same night, for the canon (the Forge's): the Christmas lights at the treehouse have been up since November 1. On the branch the form is CLOSED (APPROVED_SHA256 stale) and the pop-up pages carry "open": false, as the gate is built: the merge is Mick's yes by hash, APPROVED_SHA256 set to it (and NEXT_VERSION if he picks A), rebuild, the checks, one push, and the form reopens with the words. The engine: the funnel keeps any plain token as src, but the named counts (loxley-rescue gatehouse/counts.py SOURCES, clock.py SOURCE_NAMES) read giveaway-entered and giveaway-rules as "other" until the Forge adds the two names (one line each); sources.py SITE_PATHS also lacks /giveaway, /giveaway-entered and every search landing page, so their page steps read path "other". Proven: scripts/site/check_next_step.py (new; both versions, the tags, the pages exist, the note's order, the actions, the line's place, the Writer's must-nots), check_giveaway (closed, consistent), check_popup 70, check_boxes 39, check_forms, ensure_gtm and publish --check. The Writer's flag, not fixed here: faq.html's anniversary answer names a Romance Package and a Celebration Package that /experiences does not show (pages/faq.py; for Mick's word with the reply-time lines).

**2026-11-13, the giveaway's two boxes (the Chief's route, chief docs/routes/loxleyforest/2026-11-13-giveaway-boxes.md; Mick's yes by voice from the road, about 07:20 ET, by the Chief: "yes, ship the box fix as long as you can fix it with me on the phone"):** an Instagram comment said "the boxes are not working". The two checkboxes on /giveaway took a tap but showed no tick and drew 20 by 52 px: `.lf-form input` strips the native look from every input (appearance none, min-height 52px, a border and a linen ground) and the giveaway's checkbox rule set only width and height, so a visitor tapped twice, unticked the required box, and the browser refused the entry. Fixed in pages/giveaway.py CSS (the browser draws the box and its tick again: appearance auto, min-height 0, no border or ground; the accent colour kept), built, only css/v2-pages.css moved, no page and no word changed, the approved hash unchanged (4de06ad3...). Proven by the new scripts/site/check_boxes.js (39: every checkbox and radio in an .lf-form on every root page, a phone and a desk: native look, square 20 by 20, a tap on the label ticks it and the pixels change, a second tap unticks it and the pixels are the empty box's again, the required box refuses the form while empty; 12 fail on the old CSS), check_giveaway, check_popup 70, check_forms, ensure_gtm and publish --check green. The sweep: the only checkboxes under .lf-form anywhere are these two (your-adventure.html's are in its own inline styles and not under .lf-form). The one exception to the away freeze, on his word; nothing else goes live before about Nov 27.

**Where the seat stopped, 2026-11-12 3:28 PM ET (the workshop's restart, the Chief's heads-up):** nothing in flight. Main clean and pushed (0794417: the Nov 13 to 15 anniversary guide finished, Mick sends the link). Branch invitation clean and pushed (9bcc12a: the Invitation and the public "Your day" page, dark; the two demos on main; next there: the Critic's round, then the Forge's real responses for the demo dates). Branch elopements-schema clean and pushed (c4707f0). Open on Mick's word: the Nov 21 guide's birthday callout and Raven Cliff line; the reply-time lines on faq.py 137, book.py 51 and 120, pseo.py 754; the Invitation's words by hash after Nov 24; the Netlify ignore rule proposed to the Chief, not added. Nothing merges to main while he is away (Nov 13 to about Nov 27). Pick up from this file and chief docs/routes/loxleyforest/.

**In force**
- Live since 2026-10-19 (merge a246479): the V2 design on every page, /book our own checkout on book.loxleyforest.com, no Hostfully anywhere (Mick's ruling). The look is DIRECTION.md (docs/log/2026-10.md, the 2026-10-19 night block and 2026-10-13).
- Every page is a module in scripts/site/pages/, built by `python3 scripts/site/build_v2.py`: edit the builder, run it, commit the HTML, never hand-edit a built page (docs/log/2026-10.md, 2026-10-13, "Where things are").
- A push to main is the live site. Netlify runs ensure_gtm.py, scripts/site/check_forms.py, then scripts/publish.py: only the site reaches _site/, never *.md, scripts/ or netlify.toml. Before a push: `python3 scripts/ensure_gtm.py --check` and the check_*.js and check_*.py in scripts/site/.
- Every Netlify form carries the ad click's hidden fields and check_forms.py fails a deploy without them; the privacy page says so in Mick's words (the 2026-11-02 block below).
- Words a guest sees go to Mick's ear first. The elopement offer page is approved by hash (APPROVED_SHA256 in scripts/site/pages/offer.py); a changed word closes the page until he approves again (docs/log/2026-10.md, 2026-10-27).
- Private pages: private/<slug>-<random>/, noindex, no GTM, the guest's name only after the # in the link (docs/log/2026-09.md, "Private guest pages"). private/letter-62a1b3/ (2026-11-10, the Chief's route on Mick's word) is The Letter: any guest writes to their future selves on their phone, the draft kept on the phone as they write and cleared once sent, and sends it through the Netlify form anniversary-letter, posted in place to its own path (never /success; check_forms NOT_INQUIRY names it); the letter and the address reach the mailbox the site's form notifications go to and land nowhere on the site, in a log or in analytics; the page names no outside host (fonts embedded) and serves any guest. The words are the experiences page's own ritual, "The Letter", and the promise is only "mail it to you on your anniversary" (the calligraphy and the wax seal are not arranged); Mick approves the words before the link goes to a guest. Proven by scripts/site/check_letter.js (30). To confirm once, in Netlify's Forms settings (the usher or the Chief, read only): the notification for the new form reaches Mick's Loxley mailbox; and the Forge: the clicks puller keeps counts only for this form too. private/stay-guide-2026-11-21-e67855/ (2026-11-10, the Chief's route on Mick's word) is the field guide for the stay of Nov 21 to 23, built from the Forge's draft (loxley-rescue docs/guides/2026-11-21-to-23-field-guide.md, b882e06) on scripts/stay-guide/template.html; the [MICK RATIFIES] lines went to the Chief, not onto the page; the forecast went on it 2026-11-20 on the Chief's word, twice: the morning read (09:31 ET: partly sunny near 66, dry, gusts to 20) and then the evening read that replaced it (21:42 ET, NWS updated 19:26 UTC: Saturday mostly cloudy near 64, a chance of showers after 1 pm, gusts to 25, a low near 52 with showers possible; Sunday showers possible before 7 am then mostly sunny near 68, a low near 51; Monday mostly sunny near 70; the lede "Mild, with a chance of showers from Saturday afternoon through early Sunday, then sunny"; "Checked the evening of November 20, from the National Weather Service."; the two "doesn't reach your weekend yet" sentences gone, no advice added (the packing list's "shoes with good grip, for the walk in" already stands), nothing else on the page touched; check.py 17 green each time); still open from the Nov 10 plan, for the Chief's send when the Scout has them: Public House's weekend hours, Jethro's Sunday hours, the trail after rain. scripts/stay-guide/check.py checks a finished guide. Mick sends the link himself, the names after the #. private/stay-guide-2026-11-13-fda4eb/ (2026-11-12, the Chief's route on Mick's word by voice) is the 22nd Anniversary Celebration Field Guide for the stay of Nov 13 to 15, built from the Forge's draft (loxley-rescue docs/guides/2026-11-13-to-15-field-guide.md, 781bbc4) on the same template in one push: the fireplace's pilot steps near the top in Mick's order and counts, the water line in his phone words, no alcohol word anywhere (Montaluce named as the restaurant, Le Vigne), no house or helper number and no helper's name (the group text is the contact; the one number on it is Montaluce's own), the pizza steps in Friday, pastries Saturday around 9 and nothing more; the four [MICK RATIFIES] lines went to the Chief, not onto the page; three came back ruled the same afternoon (2:35 PM, by the Chief; the Forge's d005af4, one push): both Montaluce rooms offered, Le Vigne the anniversary pick for fine dining and the Trattoria di Montaluce the more casual menu, each with its own Tock link ("Pick the one that suits you"); the trail and bridge lights stay on two to four hours after dark depending on the day's sun, with his humor on the walk back from dinner and a flashlight handy, even the phone's; the shower-and-kettle advice his, and the kettle for coffee under the counter; then (2:55 PM, the Forge's 8f95436) a sixth pilot step in his words (release the knob and turn it counterclockwise to 1 or 2; it runs all night) and the gas line kept for a strong smell only, a faint whiff while lighting called normal. Nothing on the page waits on him now; he sends the link himself. private/always-tea-time-4f9c21 is a guest's invitation: never link it, never delete it without asking. private/johnson-treehouse-cf6993 (2026-11-07, the Chief's route on Mick's ask) is a treehouse design for a family friend, not a guest page: never link it; its slug carries the family's surname, flagged to the Chief. private/the-bridge-21b368 is the house's bridge, for any couple.
- The Golden Arrow (gift cards): /gift, /gift/card, /gift/thanks, /gift/manage; gift_purchase counts only on the engine's paid answer (docs/log/2026-10.md, 2026-10-29).
- Search landing pages from scripts/site/pseo: five live from heard words, seven held until Mick hears their lines (merge 681a1ad).

**Waits on Mick**
- The Google Ads label for "Gift - Golden Arrow": it goes in GIFT_LABEL in scripts/site/check_conversions.js (docs/log/2026-10.md, 2026-10-29).
- your-adventure.html, the arrival questionnaire: a draft, noindex, linked from nowhere; its copy and its last line need his yes, and the link rides only in the booking confirmation (docs/log/2026-09.md).
- Open since 2026-10-19, the pages keep what they say: the Experiences add-ons still offered, s'mores included or an add-on, The Letter, "Most popular" on The Crossing, 2 to 20 ceremony guests against a stay of 6, the Woodland Yurt line, "treehouses" in the home title, Klarna in Stripe, the bell line for disputes (docs/log/2026-10.md, both 2026-10-19 blocks).
- Hostfully's 30-day rollback from 2026-10-19: when it is cancelled, redirect /booking-confirmed and /booking-confirmed.html to /book in netlify.toml and retire booking-confirmed.html (docs/log/2026-10.md, 2026-10-19 night).

- The December 15 to 17 couple's Before the Bridge page says "ready from 3:00 pm" (his standing ruling) while their signed agreement says 4:00 p.m.; his word if he wants the page changed. Their recap went 2026-11-05 at about 17:40 ET from his Gmail (the blocks below); their answers come back to him by reply or as a photo of the pages, and nothing of them belongs in this repo. Their page is live at /private/before-the-bridge-2026-12-15-to-17-7df87e/; it says "ready from 3:00 pm" while their signed agreement says 4:00 p.m., for his word.

- The January giveaway's words (scripts/site/pages/giveaway.py WORDS, the card's and /book's line among them): his yes by hash, the sponsor's mailing address into ADDRESS, then the day and hour he says "live" into OPENS, only after the engine's giveaway_open is on; then LIVE in js/giveaway-popup.js flips to true in the same push and the seat links the page. Open with the yes: the holds (the engine holds nothing until he rules; the page says the winner chooses from the weekends still open), the value ($1,565 by the Marketer's Nov 7 quote; the accountant confirms), champagne 21 or older on the page or 21 to enter (the table's lean, since the card meets paid traffic), which address he writes to the winner from, the pull switch's standing term in chief docs/terms.md by Nov 11 (the two 2026-11-07 blocks below). RULED 2026-11-08 about 21:20 ET (Mick by the Chief: "as written, 21, and (a)"): entry at 21 or older (the rules line and the eligibility box; the champagne line as written), the sponsor line with the LLC's registered office (ADDRESS = '154 Hilburn Rd, Dahlonega, Georgia 30533', public), the winner hears from mic@loxleyforest.com (both pages), OPENS = 'Thursday, November 12, 2026, at 9 AM Eastern Time'; rebuilt and pushed; the words' hash is now 4de06ad37e1a5fb1a723e5ce507344506999fbc92278cd0ee28037ebdd215766, sent to the Chief with the live URL for his read on his phone. HIS YES BY THAT HASH, 2026-11-08 about 22:35 ET by the Chief: APPROVED_SHA256 names it. OPEN SINCE 2026-11-12: Mick ran the engine's open line himself at about 10:12 ET (the droplet: "giveaway open: entries are kept from now to the start of 2026-12-14"; "giveaway OPEN; 0 entries"), the Chief routed the push, and OPEN = True and js/giveaway-popup.js LIVE = true went live together at about 10:20 ET (15b14a0): the form visibly open on /giveaway, the address, the 21 line and the tagged doors as approved, no word changed ("9 AM" stays true as written: entries were not open before it); the card, the folded line and /book's quiet line show by the switch on the seven pop-up pages and /book. check_popup.js now reads the shipped switch and proves both states from the one file (70). THE DOORS (the Chief, 2026-11-12, after the flip): the pop-up, /book's quiet line and Mick's Instagram bio link, and no other link placed; nothing changes on /elopements before Nov 27, and any other placement comes with the Marketer's list and Mick's word through the Chief. STILL TO DO: Dec 14, the FROZEN and RESULT values from the engine through Mick and the Chief; the pull switch's trigger (chief docs/terms.md) turns LIVE false in one push. Same night, his "consider one of these photos instead": the rules page and the entered page carry his daylight aerial (the bridge into the deck, the canvas peak through the green canopy), the wide frame on a desk and the upright one on a phone (images/v2/giveaway-bridge-800/-1600 and giveaway-bridge-tall-800; pic() gained phone= for a second photograph as the phone source); the alt stays "From above: the hundred-foot rope bridge through the canopy to the treehouse", true of both and outside WORDS, so the hash did not move.

**For the seat to rule, next session (the Chief's flags of 2026-11-04; nothing new goes live Nov 13 to about Nov 27 while Mick is away)**
- FIXED 2026-11-12: scripts/site/check_checkout.js was date-dependent (the same on main and on the invitation branch): its second stay is today plus 17 to 19 days, and on Nov 12 the check-out day, Dec 1, sat in the month a phone has not turned to (css/gatehouse.css shows one month under 768 px), so the click waited on a button laid out at zero width; 27 passed, then the timeout. Not a page fault: proven on the live /book the same morning, read only (every POST refused in the browser), at 390 and 1280 px, Nov 29 to Dec 1 ($1,059.98), Nov 30 to Dec 1 ($530.00) and a mid-December control, each to the price and the checkout step with its summary. The check now taps a day as a guest does (tapDay: turns the month with "Later months" when the day is not in view); 124 green on main.
- CLAUDE.md still says "no build system" though scripts/site/build_v2.py builds the pages; README.md is GitHub boilerplate. Fix both, and point CLAUDE.md's session-open line at this block and docs/log/.
- private/new-site-371cf1/ (26 MB, the preview and its reels) was to be deleted at launch and is still on main; Mick shared its links with Livy, so his yes before it goes.
- Branches not on main, kept and untouched: answers (1 commit, 113 behind: two answer pages for AI assistants, a romantic getaway near Atlanta and where to propose; the pseo pages on main cover the same two subjects) and proposals (3 commits, 129 behind: the proposals page with Mick's photos, 2026-10-21 to 22).
- invitation (2026-11-12, the Chief's route and the table of 2026-11-11 on Mick's word "Build it tonight"; the Forge's rulings of 2026-11-12 on the fields; NOTHING MERGES BEFORE MICK'S YES AFTER NOV 24): /elopement/offer grown into the couple's own page, two things by the key in its link (#offer= a made offer as before; #invite= the Invitation, GET /v1/invitation, nothing held, the names after the #): Mick's line, the day hour by hour with the engine's sun, what is provided, four photographs by package, the price to the dollar, the open dates near theirs, then Ask (the default) or Hold (on his word). New words in pages/offer.py WORDS for his ear, so the live page is closed as built until his yes by the new hash. THE TWO DEMOS for his read, the only files carried to main (Nov 12, before the freeze, the Chief's yes): private/invitation-demo-9b4e27/ (the Invitation) and private/invitation-demo-9b4e27/your-day.html (the public door): noindex, no Tag Manager, no page beacon (js/funnel.js and js/v2.js left off), linked from nowhere, the script and styles inline, an invented couple whose names ride after the #, every number made up, a ribbon saying so; the public demo's form posts nowhere. Mick read the first and changed one sentence (the Builder's Tour: "what he and the family built", the tail his too); the real pages, the script and the check stay on the branch. THE PUBLIC DOOR, /your-day (your-day.html on the branch, rooted, noindex, in no nav, sitemap or link; the table of 2026-11-11, the Critic's version): a visitor picks a package (the three live ones with their cards' prices, read from elopements.py's own data) and an arrival day on a one-month picker in the booking calendar's clothes (GET /v1/your-day/dates?package=, the Forge's name), then POST /v1/your-day {package, check_in} renders the Invitation without a name; the one button fills /elopements' own inquiry form on the page (lifted word for word, its page field /your-day, the same door /success-elopement, so check_forms counts it: 12 forms) and asks Mick; it never holds and takes no money. Proven on the branch: check_offer.js 174 (the Invitation, the public door, the demos' shapes, everything before). Next on the branch: the Critic's round; then the real responses for the demo dates from the Forge once GET /v1/invitation exists.
- elopements-schema (main merged into it 2026-12-04 for the Founding Year route's "named by AI" step, merge-ready: Firelight's offer now says its gift is The Morning After alone, as its card has since Dec 2, the other three keep their cake; check_elopements_schema 79 green; the built page differs from main by the head's JSON-LD block only; merges on Mick's word through the Chief. The record from 2026-11-11, the Chief's route from the table on where elopement inquiries come from: structured data on /elopements, a schema.org Service "Elopement stay" provided by the home page's LodgingBusiness, the four packages as Offers at the cards' prices (plus tax as valueAddedTaxIncluded false), the cards' own lines, the line under the cards as the audience, Firelight's and the Falls' dates; never "venue"; written by pages/elopements.py schema_elopements() from the cards' data, proven by scripts/site/check_elopements_schema.py (79; fails on a changed price or name); the visible page unchanged (the rebuilt file differs from main's only by the block in its head). To merge on his word: rebase on main, rebuild, the check, one push. Read only, the same route: the site is not verified in Bing Webmaster Tools by any trace here (no BingSiteAuth.xml, no msvalidate meta; a DNS or a Search Console import would leave none, so the usher reads Bing itself), nothing pings IndexNow (no key file, no code), and /elopements is in sitemap.xml with lastmod 2026-10-19 though the page changed Oct 30, Nov 2 and Nov 8 (the builder does not write lastmod for it).
- Ideas logged, not started: the animated guidebook with the pizza guide as a chapter, seasonal reels and profile pictures, the interior clips still on Mick's laptop (docs/log/2026-10.md, 2026-10-13 and 2026-10-19).

The Janitor (chief docs/v2/janitor.md) runs here weekly: this file keeps this block and the current month's entries; older blocks move word for word to docs/log/<YYYY-MM>.md.

---

# DONE · 2026-11-10 · The field guide for the stay of November 21 to 23 (the Chief's route, on Mick's word by voice: "get that field guide made now")

The Forge drafted it in loxley-rescue docs/guides/2026-11-21-to-23-field-guide.md (b882e06; three
waterfalls, a late-night pizza, a birthday thought in words only, the USNO sun and the nearly full
moon, the town's quiet weekend before Old Fashioned Christmas, every claim sourced). Built here as
private/stay-guide-2026-11-21-e67855/ on scripts/stay-guide/template.html, the shape of the Oct 17
guide (the Nov 7 to 9 draft was never built as a page): noindex, no Tag Manager, nothing of the
guests in the file, the names read from the link after the #. The words are the Forge's between its
two rules; mine on the page are the weather lede and the three day cards (sunrise, sunset and
moonrise from the draft's USNO rows, since the NWS forecast reached only Nov 17), the two "call
ahead" lines that stand where the Scout's Nov 20 rechecks go (Public House's weekend hours,
Jethro's Sunday), the two template ledes, the pills, badges and buttons. The hero is the treehouse
at dusk with bare trees (EQ3A0906), not the golden-leaf frame, which is false by Nov 21. The
[MICK RATIFIES] lines (who answers the number, carries TreeMail and lights the fire while Mick is
away; the birthday paragraph; Raven Cliff's trail in late November) stayed off the page and went to
the Chief in the reply, with the sentences they govern, each a one-line cut on his no. RULED
2026-11-11 just after midnight (Mick by voice, by the Chief), four of the six, edited and pushed the
same night: the weekend's contact is Mary Katherine, the forest concierge, by call or text at
770-301-8355, in Mick's number's place in both spots (the repo's rules name booking numbers, door
codes and addresses as what stays off a private page, not a helper's working number; the repo is
public on GitHub, so the number sits in its history as Mick's own does, said to the Chief); the
dough ready and waiting in the treehouse on arrival, kept in a proofer so it stays fresh for hours,
theirs whenever they're ready, no maker named and no "made fresh"; pastries Sunday morning only,
nothing promised after (the page already said no more); the wood chopped and ready for them to
build a fire, the offer to light it cut. Still unruled, left as drafted: the birthday callout and
Raven Cliff. Proven:
scripts/stay-guide/check.py (new, 17 checks), a phone and desk render (no sideways scroll, no
outside host but Google Fonts, every image answering, no script error, 1,132 KB on a phone),
ensure_gtm --check and publish --check green. template.html: the stale October description is now
{{DESCRIPTION}}, and a three-day stay's last weather card takes the whole row. TO DO NOV 20: the
Scout's recheck, then edit the page (the forecast into the cards and the lede, the two hours lines)
and push. Mick is away Nov 13 to about Nov 27 and nothing new goes live then; this is a fact
update to a guest's private page, so the Chief rules whether it goes.

---

# IN FLIGHT · 2026-11-08 · The booking funnel's five fixes (the Chief's route from the ads overnight sheet)

The route (chief docs/briefs/2026-11-08-ads-overnight/sheet.md, "For the website seat"; the memo):
since Oct 22 Google Ads brought 1,631 visits, 232 picked dates, 213 got a price, 16 started
checkout, 2 booked; 45 quotes were refused on the minimum stay, the largest refusal; 93% of ad clicks
are phones. Five fixes, in the Chief's order, nothing live without its word; estimates sent first.

**1. Offer the stay that works (shadow, `var OFFER_STAY = false;` in js/gatehouse.js).** With the
switch on: a tap on a night whose minimum is two or more selects the shortest valid stay that
includes it (the day itself as arrival first, then earlier days when the nights after are taken),
says so in the calendar's note, and the price card shows its total; the offer keeps its arrival, so
a later tap lengthens the stay instead of starting over (the Critic's weakest claim: without that no
tap could make a weekend stay longer than its minimum); a check-out tapped under the minimum extends
the stay instead of refusing; a night that can make no stay offers the nearest that can; each
arrival night with a minimum shows "2+" or "3+" (10 px) in its corner, "2 nights at least" to a
screen reader. The engine's rules (min_stay, max_stay, gap, no_arrival) do not change; no engine
change needed. A new funnel step stay_offered with reason direct, shifted or nearest: the engine takes it
from 5f43e0c (the Forge, 2026-11-08; counts stay_offered and its reasons as distinct visits a day,
apart from picked_dates and the refusals), once the droplet deploys it. THE WORDS, for the Chief and then Mick's ear (the
dates in the calendar's own shapes): "Arriving Sat, Nov 28 takes 2 nights. Here's Sat, Nov 28 to
Mon, Nov 30, 2026; the price is below. Tap a later day to stay longer." / "Arriving Fri, Dec 11 takes
2 nights. The nights after it are taken, so here's Thu, Dec 10 to Sat, Dec 12, 2026 instead; the
price is below. Tap a later day to stay longer." / "No stay works around Sat, Dec 19: the nights
beside it are taken. The nearest that does is Thu, Dec 17 to Fri, Dec 18, 2026; the price is below.
Tap a later day to stay longer." The Critic's verdict: the switch stays off until Mick hears the
words, and "nearest" (it moves a guest to other dates from one tap) needs his yes on whether it ships
at all; it can be cut to the first two cases with one line. CUT 2026-11-08 (the Critic's site-audit
sheet, the Chief's route): `var OFFER_NEAREST = false;` in js/gatehouse.js, the first two cases
alone; a night that can make no stay now starts a stay there as it always did; the third case
flips on Mick's own yes. No fixed minimum sentence is added above the calendar (false inside 7
days, where a weekend sells one night; the calendar prints each night's real minimum). Proven: scripts/site/check_offer_stay.js,
31 checks in both states (shipped: the old refusal and its quote_refused step; offered: every rule
above, the words, the step reasons); check_checkout (124) with the switch off. LIVE 2026-11-08 as
7832b21 (Mick's yes at about 21:00 ET by the Chief to the two sentences and the "2+" / "3+" corner
labels; OFFER_NEAREST stays off): read back on a phone, Nov 28 carries "3+", the tap gives the
sentence with Sat, Nov 28 to Tue, Dec 1, 2026 and the stay card $1,357.74 for 3 nights; the Forge
told the stay_offered step is live; check_offer_stay.js reads the switch as shipped and proves both
states (38). THE CHRISTMAS GUARD (the Chief's route of 2026-11-09, chief
docs/routes/loxleyforest/2026-11-09-christmas-tail.md; Mick ruled Dec 23 to 26 one fixed stay, the
Forge's engine side on loxley-rescue forge/christmas-guard): the "Tap a later day to stay longer."
tail is left off whenever the engine caps the arrival night (max_stay) at what is offered, so Dec 23
reads "Arriving Wed, Dec 23 takes 3 nights. Here's Wed, Dec 23 to Sat, Dec 26, 2026; the price is
below." and stops; no new words, no switch; proven in check_offer_stay.js (41: a capped night
offers its nights with no tail, an uncapped holiday keeps it; the made-up calendar holds the capped
night's eve at one night, as the engine holds Dec 22). Live, the tail goes the moment the engine
serves Dec 23's cap.

**2. /book on a phone, the calendar first.** PageSpeed Insights' API refused us on its shared daily
quota (retry Nov 9). Measured live on a throttled phone (1.6 Mbps, 150 ms RTT, 4x CPU): /book first
paint 2.1 to 2.2 s, largest paint 3.0 to 3.7 s, the calendar live at 2.9 to 4.0 s, load 4.0 to 4.5 s;
the scripts took 1.3 s to arrive and the two API calls (availability, agreement) started only at 1.7
to 1.9 s. /elopements: first paint 1.6 to 1.8 s, largest paint 3.2 to 3.4 s, load 8.8 to 9.2 s (the
reviews and photos below the fold). THE FIRST CUT, cleared by the Chief to go live once the Critic
read it and the checks were green: build_v2.early_script() puts a few lines in the head of the four
pages that mount the calendar (/book, /, /treehouses, /experiences; never the gift, booked, manage
or offer pages), right after the preconnect, starting the availability fetch (and on /book the
agreement) with the exact URL gatehouse.js builds; gatehouse.api() takes a matching GET once and
falls back to a fresh fetch if the early one failed; the early fetch gives up at 8 s so a stalled
engine still reaches the fallback form (proven: a 20 s stall shows the form at 23 s); a hold in the
link skips the early availability call. The second cut (preconnects) was already in place; the third
(the stylesheets) is dropped: the calendar now waits on gatehouse.js itself, not the stylesheets.
LIVE, 6c7efaf, measured again the same way: the calendar live at 2.1 to 2.3 s (from 2.9 to 4.0), the
availability and agreement calls starting at 0.5 s with the stylesheets (from 1.7 to 1.9 s) and done
by 0.9 s, so the calendar waits only on js/gatehouse.js (84 KB raw, about 1 s to arrive on that
link) and its boot. The next lever, not tonight: a lighter calendar script, the checkout and payment
code split out of the calendar's path.

**3. The month link, LIVE and inert.** /book?month=2026-12 opens the calendar on that month
(js/gatehouse.js readUrl/applyMonth): a month before the calendar's first is clamped to the current
one, one past its last to the last, a bad value is ignored, dates in the link win over it, and the
parameter is dropped from the address once dates are tapped. No words change; no beacon (the utm
marks the visit). Nothing uses it until the Christmas ad's final URL in Google Ads is edited to
/book?month=2026-12&utm_campaign=christmas (the sheet still carries the plain /book URL; the Chief's
or the Marketer's edit, not ours). Proven: check_offer_stay.js (now 36, five on the month link),
check_checkout (124). The Critic: goes as is.

**4. The sticky inquire button on /elopements, LIVE since 2026-11-08 (`var INQUIRE_FAB = true;` in
js/global.js, the Chief's word the same day, /elopements only).** On a phone, every page's fixed
gold button reads "Book your dates" to /book and shows once the reader is past the first screen. On
/elopements alone it now reads "Inquire about your date" (the page's own words), keeps its acorn,
points at the form (#inquiry, which sits below the reviews and the questions; the site's anchor
handler scrolls to it), and steps aside while the form is on screen (css .book-fab.is-away). The
menu still carries "Book your dates". The swap is in the script, not the built page; the five
landing pages' #inquiry forms wait on the read below, then one line each in PAGES. Proven:
scripts/site/check_inquire_fab.js, 10 checks in both states, whichever is shipped. The Critic read
it before it shipped dark (its four test fixes and two code fixes are in: the acorn kept, a stray
transition line cut). THE READ, the Chief's: Netlify elopement form submissions per /elopements phone
visit, Oct 25 to Nov 7 against Nov 8 to Nov 21, 2026 (the Analyst, after Nov 21; the visits from
the engine's funnel counts or Analytics, never a guest's name).

**5. /book's words for its searches (the Writer, 2026-11-08, Mick's ear, nothing on the page).** For
the people arriving from "treehouse rental" and "romantic getaway" (Google rates the landing
experience Below average on most keywords). Today's hero: "Dahlonega, Georgia" / "Book your stay" /
"Book direct. No platform fees, no middleman. Just you, the forest, and the family who built it."
The Writer's three sets, each shorter than today's, every claim already on the site (no rating, no
review count, no price in words, "Book direct" kept): A, for the treehouse search: "Dahlonega,
Georgia" / "Book the treehouse" / "Sixty feet up, reached by a hundred-foot rope bridge. Book direct,
no platform fees." B, for the romance search: "Just over an hour from Atlanta" / "Just the two of
you" / "Book direct. A private deck sixty feet up, and the creek below." (the Writer's warning: the
treehouse sleeps four to six, and "the two of you" is an elopement phrase on the site). C, the
Writer's pick, both searches: "Dahlonega, Georgia" / "A treehouse sixty feet up" / "Book direct. A
private deck in the canopy, just over an hour from Atlanta." And one line to replace, not join, the
line under "Choose your nights": "Every open night shows its rate. Tap your first night, then your
check-out day: the whole price, taxes included." Notes: "A treehouse" stops being exact when
Treehouse 2 opens; reread the calendar line if OFFER_STAY goes on (one tap then prices a stay); the
words go into scripts/site/pages/book.py, built, never typed into book.html. Sent to the Chief for
Mick's ear; nothing changes on the page until his yes on the exact words.

---

# DONE · 2026-11-08 · /book's Golden Arrow line past the card's twelve months names the engine's date, never a fixed one

The Chief's factual fix, on its word: /book said "These nights fall after May 31, 2027, so we ask only
the difference" (gift.py WORDS book_after_window, shown when the quote's gift_card.after_window is
true). The May 31 rule went 2026-10-26 (Mick: twelve months from purchase for everyone, then never
expires, the difference only). The engine already sends the sentence with the card's own last night,
gift_card.after_window_line ("These nights fall after November 8, 2027, so we ask only the
difference."; "" when after_window is false; the Forge confirmed the field 2026-11-08: twelve months
from the day it was bought, or a window Mick held or extended). js/gatehouse.js giftNotice() now
shows that line exactly as sent, and only it: book_after_window is deleted from gift.py WORDS (the
Critic: a dateless fallback of our own would be new words nobody heard, and the engine never sends
the flag without its line), book.html rebuilt. Proven: check_gift.js (230; the new section proves
the engine's line in the notice, the notice ending without it, no book_after_window in the page's
words, no "May 31" in book.html), check_checkout 124, check_offer_stay 36. No other page named May
31 (the card's and letters' words were already "within twelve months of purchase"). What would settle
it: a live quote with a night past a card's last night, which no guest can reach before late 2027.

Same day, the Chief's word, the Forge's files: two more card fronts published for the gift letters,
which read them by URL and nothing links them: images/gift/golden-arrow-card-front-1-night.jpg and
golden-arrow-card-front-2-nights.jpg, from loxley-rescue docs/gift-card/golden-arrow/moo-luxe/
front-1-night.jpg and front-2-nights.jpg, made the way golden-arrow-card-front.jpg (the three-night
card, untouched) was: the 0.08 in bleed trimmed, 5 x 7 at 720 x 1008, JPEG 85, no profile.

---

# DONE · 2026-11-08 · Before the Bridge for the December 11 to 13 stay (The Vow), from the generator

Mick's ask through the Chief ("I need to get their Before the Bridge out"). Made with
scripts/before-the-bridge/new.py from the field guide and day book (loxley-rescue
docs/guides/2026-12-11-to-13-*): The Vow, December 11 to 13, 2026, the ceremony Saturday the 12th at
the Fire Circle with the rope bridge open ("Your vows are at the Fire Circle, and the rope bridge is
yours to choose until the week of"), three boys for the day, no alcohol anywhere (the toast question
offers fresh-squeezed orange juice), their own photographer, no waterfall row, The Morning After,
the cake and pizza night given. The Chief's command said --site either, which writes "at the Fire
Circle or on the deck"; the record (the call of 2026-10-27, log 2853 to 2856 and 2917) and the
Chief's own reason are the Fire Circle with the bridge hers to choose, so the page was made with
--site fire-circle --bridge-open and the Chief told; it is remade in a minute if the Chief wants the
other. Every hold left out as the generator does: the laurel grove row, the pizza sentence ("The
dough, the sauce and the cheese are ours..."), the children's overnight question. Nothing of the
couple in the file: the names ride after the # in the link, which Mick adds. Checked: check.js (10
shapes, 7 refusals, 0 failed); the page itself at 390 px (no sideways scroll, fonts loaded, no script
error, no outside request, "Her and Him," from a test link) and in print (four US-letter sheets, each
read). The page: private/before-the-bridge-2026-12-11-to-13-c344f7/ (noindex, robots blocks
/private/, no Tag Manager, linked from nowhere). Mick sends the link from his own Gmail, in an email
they can reply to.

---

# IN FLIGHT · 2026-11-08 · The site audit's eight (the Chief's route from chief docs/briefs/2026-11-08-site-walkthrough.md and 2026-11-08-critic-site-audit.md, "Thursday's eight", one commit each, before the Nov 12 freeze)

The Chief's ship rules: truth fixes and the two bugs ship on green on its word; everything else behind
a switch until Mick's yes. MICK'S YES, 2026-11-08 about 18:40 ET, by the Chief, to his sheet's five
site lines ("Brother just run it I trust you! If it's legendary and best in class and prints money I
approve."): FLIPPED ON, one commit each, checks green, read back live: PACKAGE_ORDER_V2 (b774af7),
PRICE (5de9860), GIVE_A_STAY (7231db2), REVIEW_COUNT with the rating computed from the list, 5.0
(f2247c6 the code, 9433988 the flip), PHONE_STILL (4a49ce8). Then, his yes by the Chief at about
18:55 ET to the gift page's new lines read to him: SIZES (5372947) and SIZE_WORDS (78604b1), the
block below. Then OFFER_STAY, his yes at about 21:00 ET to the two offer sentences and the "2+" /
"3+" corner labels (the five-fixes block above, item 1; OFFER_NEAREST stays off on his separate
word). Still off, separate yeses: OFFER_NEAREST, the giveaway's hash, the /book hero words. The
paragraphs below describe each piece as built; where one says "shadow" or "flips on", read it against
this line. Too risky for the freeze, not started: the toast move, the /book price card
and calendar layout, "Buying for someone else?", cancellation rewording.

**The hero film on every phone (Mick, 2026-11-08 about 18:45 ET, by the Chief: "I want the video we
made for the hero"; ships on his word).** js/global.js: the film plays on every phone unless the
browser asks for less (Save-Data, or a connection it reports as slow-2g, 2g or 3g); no report counts
as fast, so an iPhone, which reports nothing, now gets it. This reverses the 2026-11-07 rule (only a
phone reporting 4g; DIRECTION.md's video direction and the Forge's tier rule) on the owner's own
word. The poster first, muted, inline, the pause button once playing, as before. hero-phone.mp4 is
659 KB: about 70 GB at the reel's 100,000 phone visits, inside the plan's 150 GB (the credit pack
stays Mick's to buy). Proven: scripts/site/check_hero_film.js (an iPhone-shaped browser that reports
no connection asks for hero-phone.mp4 alone, muted and inline, plays, the pause button drawn and
stopping it; 4g plays; 3g, 2g, slow-2g and Save-Data ask for no film; reduced motion none; a desk
as before). MEASURED on a throttled iPhone-shaped phone (390 px, no connection reported, 1.6 Mbps,
150 ms, 4x CPU, three runs each, our origin's bytes on a landing to load plus 3 s): before, 610 KB,
first paint 2.54 to 2.61 s, load 3.4 s, no film; after, 1,269 KB (the film's 659 KB), first paint 2.42
to 2.76 s, load 3.4 to 3.5 s, the film playing. First paint and load do not move because the phone
asks for the film only after load, the poster already up. THE CRITIC'S CORRECTION, FOR THE CHIEF AND
MICK: the Chief's 70 GB is the film alone; the whole page counts. From the Nov 7 measurements, a
phone landing with the film is about 958 KB and a full scroll about 1,764 KB, so 100,000 phone visits
cost about 96 GB (1,900 credits) on landings and about 176 GB (3,500 credits) on full scrolls, plus
300 to 800 credits of web requests, against the plan's 3,000 credits a month (20 a GB, shared by every
project on the team; at zero every project pauses and forms stop until the next cycle). Without the
film the same week was 600 to 2,200 credits. So the reel's week needs Mick's own action on Netlify
before it: auto recharge on (1,500 credits for $10 each time), or one bought pack (bought credits
never expire). Shipped on his word regardless; the numbers are in js/global.js's comment and
DIRECTION.md's Video section now reads the new rule with the date. Two more of the Critic's: the
first-tap kick for iOS Low Power Mode now listens for touchend and click, which WebKit counts as a
tap that may start a video (touchstart is not); and the browser check's iPhone shape (no
navigator.connection) stands in for the connection rule, not for Safari's autoplay rules, so a real
iPhone in Low Power Mode, one tap on the hero, is what would settle that. check_talk.js now reads
the booking page's quote card as build_v2 writes it (the rating and the count line, never a
platform), since the count line is live.

**The dead pause icon (bug, shipped).** On an iPhone the hero film never plays (only a phone reporting
4g gets it), yet a pause icon showed over the still: css/v2.css `.lf-hero__pause { display: grid }`
overrode the hidden attribute. `.lf-hero__pause[hidden] { display: none; }` added, as .lf-loop__pause
has it; js/global.js unhides it on "playing". Proven in check_inquire_fab.js (a phone: hidden and not
drawn; a desk: shown only once playing).

**The floating button clear of the words (bug, shipped twice).** It sat over package text on
/elopements and over the bridge's lines on the home page. The first fix (c79e23c) stepped it aside
whenever words ran under its band; the Critic measured it blinking, the rework fixed that, and the
number it left (shown on 21% of /elopements' scroll) made the Chief strike the approach: "a button
that shows a fifth of the time doesn't earn its place." Now the pattern guests know: hidden over the
first screen, hidden while the thumb scrolls down, back on a scroll up (6 px of movement, so a tremor
is not a scroll) and at the page's end, out of the way of the open menu and any other Book button,
and on /elopements with INQUIRE_FAB still stepping aside while the form itself is on screen. Proven
in check_inquire_fab.js on /elopements and the home page, both states of INQUIRE_FAB.

**Truth fixes (shipped on the Chief's word; cuts and one narrowing, no new words).** elopements.html's
head no longer tells Google the place is an "EventVenue" (the agreement: "We are not a commercial or
licensed wedding venue"; the head is kept from the file by the builder, so it was cut there). The
rope bridge's tag "The aisle in every package." is cut to "The aisle." (false for Firelight, whose
vows are at the Fire Circle; the Critic struck "The aisle in The Crossing." as reading as the bridge
itself under the card's eyebrow "The crossing", and naming a package there is new words for Mick's
ear). "Every guest is part of your private celebration: your closest people, sharing your night
in the canopy." cut from the elopement FAQ's guest answer and from the inquiry form's help line
(four pages share it): it read as eight overnight in a treehouse that holds six. "The canopy
provides natural protection." cut from the elopement FAQ and "and the canopy gives the deck natural
protection" from /faq: no source.

**OFFER_STAY, the first two cases (item 2):** `var OFFER_NEAREST = false;` in js/gatehouse.js (see the
five-fixes block above); check_offer_stay.js 38, check_checkout 124.

**The package order (item 3, shadow, `PACKAGE_ORDER_V2 = False` in scripts/site/pages/elopements.py,
a build-time switch).** On: the cards read The Crossing, The Vow, Firelight, then The Falls as the
dimmed card that takes no date ("From October 2027"); the form's options follow. Off: as Mick placed
them 2026-11-02 (The Vow, Firelight, The Crossing). In both states, and shipped now since it changes
no words: every card's "Inquire for your date" link carries its package into the form (only
Firelight's did). No "From $2,500" lead is added (the Critic cut it). Proven:
scripts/site/check_packages.py, both states, and the built page matching the shipped one. Flipping
it: the one line, python3 scripts/site/build_v2.py, the checks, one commit, on Mick's yes (he placed
Firelight second). The heading "Four tiers." stays as it is (words).

**The review count line (item 4, shadow, `REVIEW_COUNT = False` in scripts/site/build_v2.py, a
build-time switch).** On: under the 4.9 and its acorns, wherever the rating shows (the reviews
section on /, /elopements and the landing pages; /book's quote card), "129 reviews. 126 of them five
stars.", the numbers never typed: read at build from the review list's own summary line
(loxley-rescue docs/reviews/all.md, "129 reviews in all: 126 five stars, 3 four stars."), so a build
on the day it ships carries that day's counts, and the build stops if the switch is on and the list
cannot be read. FOR MICK'S EAR, PLAINLY (the Critic): his ruling in the review list's own notes
(docs/reviews/all.md, 2026-10-23) was "no count and no platform name, just 4.9 with acorns", so this
line reverses that ruling, as item 7 reverses his Oct 19 one; and 126 five stars of 129 average 4.98,
which rounds to 5.0, so the 4.9 beside the line will read wrong: his call whether the 4.9 stays, goes,
or becomes 5.0 (the Marketer wanted the count line in the 4.9's place). Proven: check_reviews.py
(the built line equals the list's counts, or no page carries one while the switch is off; and the
list's typed summary line must agree with its own headings, 129 and 126 today). Flipping it: the
line, a rebuild the same day, the checks, one commit.

**/giveaway and /giveaway-entered, the reel's door (item 5, behind the giveaway's own gate).** One
bridge photograph (aerial-bridge, as the reel shows it) over the rules and on the entered page in
the dusk photograph's place, and three doors on under each page: Stay (/book), Elope (/elopements),
Give a stay (/gift), each with ?src=giveaway-site. The door words are new, in giveaway.py WORDS
(eyebrow "While you're here"; "Stay" / "The open nights, and what each costs."; "Elope" / "Your vows
on the bridge, or by the fire."; "Give a stay" / "The Golden Arrow: nights in the trees, as a gift."),
so the words hash moved and they reach Mick's ear with the rest; the form stays closed as before
(APPROVED_SHA256 None, OPENS None). The bio link's tag is Mick's to set in Instagram: ?src=giveaway-bio
on the link; the page already keeps any ?src= for the entry. check_giveaway.py green.

**"Give a Stay" (item 6, shadow, `GIVE_A_STAY = False` in scripts/site/build_v2.py, a build-time
switch).** On: "Give a Stay" (/gift) is the menu's second link on every page and /gift's one name
there ("The Golden Arrow" leaves the menu; the footer keeps it). Not the header row: it keeps its six
links, since a seventh pushes the Book button 36 px off a 1280 px screen (the Critic measured; if
Mick wants it in the row, he names the link that leaves; scripts/site/check_header_fit.js lays the
header out at 1280, 1300 and 1366 px in both states). The home page carries a band after the reviews through
December 24 with the Marketer's line "They don't need another thing. Give them a night in the trees."
and a Give a Stay button (built only until that day, Eastern, and the page drops it itself after it);
/gift's "What it is" opens with "The Golden Arrow is our gift card: nights in the treehouse, given."
(my draft, since no page said "gift card"; the Chief said the band's line comes by Mick's ear, so all
three are for his ear). Proven: scripts/site/check_give_a_stay.py (both states, the built pages in the
shipped one); check_gift.js's statics follow the state the built pages are in. Flipping it: the line,
a rebuild, the checks, one commit.

**The engine's price on /gift (item 7, shadow, `var PRICE = false;` in js/gift.js).** On: the price of
the card the form sells, read from /v1/gift/sizes (one read a page load, shared with SIZES), stands
above the names as "$2,000.00 Taxes and fees included." (the engine's figure and the page's existing
words); typed nowhere; nothing shown if the read fails, answers 404, or lists the 3-night at its cap;
with SIZES on too the cards carry the prices and no line doubles them. It reverses Mick's rule of
2026-10-19 (the amount only right before Stripe), so it waits on his yes. Proven: check_gift.js.

**The bridge as a still on phones (shadow, `const PHONE_STILL = false;` in js/crossing.js).** Mick:
"the animated bridge is too clunky"; the audit: pinned 5.6 screens, about 5 fps under a 4x CPU
slowdown, long tasks to 770 ms. With the switch on a phone takes the existing still path (the one
engraving, every line of the words, no pin, one screen, the calendar next); a desk stays animated;
reduced motion is the still either way. Proven: scripts/site/check_crossing_still.js, both states.
MEASURED on a throttled phone (390 px, 1.6 Mbps, 150 ms, 4x CPU, three runs each, the engine
faked): the calendar live at 3.5 to 3.6 s animated and 3.3 to 3.5 s as the still (the walk builds
only when scrolled near, so it never held the calendar back); the walk itself, a thumb's scroll
through it: animated, 5.6 screens, 4.7 to 6 frames a second, 70 to 74 long tasks, the longest 0.9
to 1.0 s, the script's own governor already down to its low-detail mode; the still engraving, 1
screen, 37 to 43 frames a second on the scroll, but its scene still built when the walk came near,
2 long tasks, the longest 0.9 s (the Critic's test: at that, the poster wins); so the switch takes
the POSTER already drawn for no-script browsers (images/crossing/crossing-still-phone.webp, 129 KB)
in place of the engraving: no scene, no canvas, the words shown, no skip link, one screen: no long
task at all when the walk comes near, 43 to 56 frames a second on the scroll, the calendar live at
3.2 to 3.4 s (from 3.5 to 3.7). Flips on the Chief's word.

---

# IN FLIGHT · 2026-11-08 · Romantic Atlanta's shoot on the site (Mick by the Chief, about 19:20 ET: "we own the rights ... Make it legendary. Even the photos for the treehouse page pull from theirs")

The shoot is on the workshop: /home/mick/footage-in/drive/Pictures / (the trailing space is in the
name; 47 stills, no face in any) and Videos / beside it. Two pieces from the Chief.

**1. /treehouses on the stills, LIVE (`RA_PHOTOS = True` in scripts/site/build_v2.py, a build-time
switch; built in shadow as 96caa1e, flipped as 8d156a1 on the Chief's word the same night, Mick's
"Even the photos for the treehouse page pull from theirs ... Make me proud", the Critic's read
taken; read back live: the hero preloads, the og:image and every ra- file answering, the first
screen on a phone shot from the live page). The sheets also sit at the bottom of the loops preview
(private/loops-4ad685/, "The treehouse page: before and after") so he sees them beside the loops.
As built:** A per-state photo table (TREEHOUSE_PHOTOS) feeds every slot of
page_treehouses(); treehouse_two(photo) takes its photo so the home page never changes. On: the hero
is the bridge at dusk straight on (4W6A8086, ra-bridge-dusk-1600) and on a phone an upright crop of
the same frame about the glowing canvas (ra-bridge-dusk-phone-900), the gallery the room, the deck,
the sun through the canopy and the bridge by day, the three "Built, not bought" splits where the
bridge meets the deck, the drone at dusk and the bridge at dusk from the deck, the two 4:5 frames the
room upright and the deck at dusk; the share card (og:image) and the schema images follow the switch
(written from the table in both states, since the head is read back from the file on disk). Off:
the page as it was, byte for byte. 21 files in images/v2/ra-* through scripts/site/v2img.py, none
over 500 KB; a phone's full scroll of the photographs 988 KB (the check's line 1,024), measured in a
browser 764 KB after against 981 before, a desk 1,245 against 1,429; the hero's first-paint file
grows, desk 89 to 214 KB and phone 78 to 158 KB. THE CRITIC'S READ, taken: the first phone hero was
the upright sibling frame with no treehouse in it ("A home in the sky" over no home, the shared alt
false on phones; the fix is the crop of the desk frame); the three splits were one drone shape three
times; the weight line now says it counts images/v2 and logs that the interior film (2,157 KB, Mick's
own, both states) puts the whole page over DIRECTION.md's 1 MB line; og:image in the table. Proven:
scripts/site/check_ra_photos.py, both states. FOR MICK'S EYE: the before/after sheets and the memo in
docs/briefs/2026-11-08-treehouses-ra-photos/ (first screens at 390 and 1440, the whole page side by
side, the gallery and the splits at full size), sent to the Chief. Flipping it: the one line,
build_v2.py, the check, one commit, on his yes. What would settle "legendary": the funnel's phone
picked_dates rate from /treehouses a week on against a week off. Found on the way and fixed:
scripts/publish.py let docs/'s non-markdown files through (the never-list went by pattern), so
"docs" is on it now; the line above that says nothing in docs/ is published is true again.

**2. The crossing as a film on the home page, LIVE as 5f95fc5 (`CROSSING_FILM = True` in
scripts/site/build_v2.py, a build-time switch; Mick's "I agree" to loop B, walking the crossing at
blue hour, at about 20:45 ET by the Chief; read back live on a phone and a desk: the film section
served, the right poster and film each, playing muted inline in a loop about 0.2 s after the section
arrives, the words, the pause button, crossing_start pushed, the calendar next, no error).** The Chief
cut three loops from the July 8 footage (A: drone at canopy height; B: walking the crossing at blue
hour; C: drone glide along the bridge) and Mick picked B from an unlisted preview
(private/loops-4ad685/, deleted in the commit after 5f95fc5 once B was live). As built:
the bridge section is one screen on every shape, the loop's own first frame as the poster painted
first (images/crossing/crossing-poster-phone.webp 41 KB, -desk.webp 70 KB, a <picture>, the video
carrying no poster attribute so a phone never fetches the desk frame), the loop over it once the page
has loaded and the section is on screen (js/v2.js, the in-page film player that already served the
interior loop; its connection rule is now the hero's, slow-2g, 2g, 3g or Save-Data keep the poster,
and its first-tap kick listens for touchend and click), muted, inline, looping, paused off screen, a
pause button top right on a phone where the skip link sat and bottom right on a desk; the walk's four
lines shown at once as the still path showed them; no "Skip to your dates" (one screen needs none);
the calendar next; the words top right on a desk, over the dark trees (the lit canvas walks up the
left half of the frame). The films, re-cut from the Chief's masters with the house's x264 settings
on the Critic's read: crossing-phone.mp4 (540x960 at 24 fps, the direction's phone file, 8.5 s, 395
KB; the Chief's 720x1280 web cut was 753 KB) and crossing-desk.mp4 (1920x1080, 1,385 KB, under the
direction's 1.5 MB line), H.264, silent, the tail crossfaded into the head, force-added past
.gitignore's *.mp4 rule; no WebM (the hero's vp9 came out larger; the Chief's masters are the
cutter's). The film tells the Tag Manager crossing_start once it plays and crossing_end once
through, as the walk did (js/v2.js data-track), so walkers can still be counted beside the calendar's
steps. The scroll-drawn walk (WALK, js/crossing.js, PHONE_STILL, css .lf-walk) stays in the repo
behind the switch for later use as art; check_crossing_still.js renders the home page with the switch
off to keep proving it. Proven: scripts/site/check_crossing_film.js, 60 in both states (the film's
pixels under the words read as dark at 1, 4 and 7.5 s on 1024, 1280, 1440, 390 and 375 px);
check_crossing_still 17, check_inquire_fab 29, check_hero_film 12, check_popup 70, the file checks
green. THE CRITIC'S READ, taken: the first measurement counted only finished downloads, so neither
the hero film nor the crossing film was in its numbers and "lighter" was false; the phone file was
720x1280 against the direction's 540p; the desk file was over 1.5 MB; the desk words sat on the lit
canvas at 1024 and 1280 wide; the walk's Tag Manager events were being dropped. MEASURED HONESTLY
(every byte on the wire from our origin, Chrome's own count, the engine faked, three runs, medians,
before/after; a landing is load plus 3 s, then an 8 s stop at the bridge, then the rest of the page a
screen per 0.25 s): a throttled phone (390 px, 1.6 Mbps, 150 ms, 4x CPU): first paint 2.49/2.53 s,
largest paint 4.06/3.93 s, load 3.45/3.34 s, the calendar live 3.39/3.31 s; a landing 1,151/1,018 KB
(crossing.js's 61 KB and the engraving's 126 KB gone; the hero film's 659 KB in both); after the stop
at the bridge 1,232/1,483 KB (the film's 396 KB arrives and plays about 1 s after the section does);
a full scroll 2,036/2,287 KB, UP 251 KB (12%). A desk (1440 px, 10 Mbps): first paint 0.72/0.62 s,
load 0.97/0.89 s, the calendar 0.84/0.78 s; a landing 1,919/1,778 KB; a full scroll 3,216/4,461 KB
with the 1,385 KB film. The Critic's line was to ship only if the phone full scroll did not rise; it
rose by the film less what left, so it is logged here and in the Chief's report with its cost: at the
reel's 100,000 phone visits, about 25 GB (500 credits at 20 a GB) if every visit scrolled the whole
page, against about 13 GB saved on landings; shipped on the Chief's word to ship after the Critic,
one line to turn off. What would settle it: Netlify's bandwidth for the week after against the week
before (readable by Nov 15), and crossing_start beside picked_dates in the funnel.

---

# DONE · 2026-11-08 · The Golden Arrow in its sizes on /gift (`var SIZES = true;` and `var SIZE_WORDS = true;` in js/gift.js)

LIVE, 2026-11-08 about 19:05 ET, on Mick's yes by the Chief (about 18:55 ET) to the lines read to
him: "How many nights?", "Please choose how many nights.", the lead, the heading "Nights in the
trees", the card lines from the engine, and "Unused, ready for one night" / "two nights". SIZES
5372947 (the one line, the rebuild: only the four gift pages moved, the description on all four,
the lead and the heading on /gift), SIZE_WORDS 78604b1 (the one line; the builder reads only
SIZES, so no page moved). check_gift.js 306 in each state, check_checkout 124, ensure_gtm and
check_forms green; the three-sizes run in check_gift.js now pins SIZE_WORDS off, whatever is
shipped, since the words-on sample card has its own run. READ BACK LIVE at 390 px: both switches
true in the served script; the new description, lead and heading on the page; the engine's health
names golden-arrow alone and /v1/gift/sizes lists the 3-night alone, so the panel is the 3-night
form as it was, no chooser, the price line "$2,000.00 Taxes and fees included." (PRICE), the
"When" row and the sample card in the card's ratified words, one health read and one sizes read,
no sideways scroll, no script error. The Forge told the site line is clear: the chooser appears
by itself the moment /v1/health gift_sizes names a second size and /v1/gift/sizes lists it; no
site push is needed for that. The record of how it was built follows.

The Chief's route, the Golden Arrow's last site piece: the gift page per size, the 1-night (Monday
to Thursday), the 2-night and the 3-night, each with its own card front (images/gift/
golden-arrow-card-front-1-night.jpg, -2-nights.jpg, golden-arrow-card-front.jpg), its price and its
terms in the card's own words, every one from the engine, never typed. The engine's side: /v1/health
gift_sizes names each open size that still sells (Loxley main c78de5b); GET /v1/gift/sizes (the
Forge, 2026-11-08, on Loxley main at ac3bb9a, deployed on the droplet's next timer pass) answers {sizes: [{product, nights,
name, subtitle, price_cents (what the checkout charges), terms, includes, sold_out, sentence}]} in
nights order, the sizes on sale alone, sentence "" while a size sells and the engine's FEWER_NIGHTS
("There are not enough nights left this season for this Golden Arrow. A shorter one is still open,
or call or text Mick at 706-502-4823.", ratified 2026-11-08) or its sold-out sentence at the cap;
404 while the sales door is off. The page, with the switch on: health's gift_sales speaks for the
3-night card alone (false at its cap), so the sizes are read whenever it or gift_sizes says anything
sells, and the page is closed only when both say closed (the Critic's weakest claim: before its
fix the page would have said "can't be bought online just yet" in the one case FEWER_NIGHTS exists
for); one read of the sizes; a size is buyable only while health names it and it is not at the
cap; a size at the cap shows with the engine's sentence, named to a screen reader with its terms,
and takes no tap; a size the engine lists without either is not shown; the 3-night alone (today)
is exactly the page as it was; two or more, or the 3-night at the cap, open with the choice: one
card per size, its front (a size with no front yet takes the width with its words), the engine's
line ("A gift of two nights in the trees"), its price with "Taxes and fees included.", its terms;
the choice sets the product the checkout asks for, the terms line under the panel, a line above
the names with "Change", the purchase step's size, and the thank-you's gift_purchase item. A read
that fails, or lists nothing usable, leaves the page as it was (the form while the 3-night sells,
else call or text Mick). NEW WORDS, for Mick's ear (typed in gift.py WORDS, shown only with the
switch on): the legend "How many nights?" (the Writer's pick; the others were "Which card should
they have?" and "A night, two, or three?") and the ask "Please choose how many nights." Nothing
else new: each card's line, price and terms are the engine's; the prices in the chooser are the
engine's figures, so Mick's rule of 2026-10-19 (no amount typed on the page) holds, as the Critic
read it. Proven: check_gift.js, 270 (40 new: shipped, the 3-night alone, three sizes end to end
through Stripe and the thank-you, the engine's own pair at the 3-night's cap with the fake's health
computed as api.py computes it, health naming fewer than the list, the sales door off, the cap with
the read failing, a size with no front, the read failing four ways).
THE CARD PAGE PER SIZE (the Chief's second route the same night, on the Writer's read, chief
docs/briefs/2026-11-08-writer-gift-page-sizes.md): /gift/card accepts every Golden Arrow product
(it refused all but golden-arrow, so a 1- or 2-night card's link would have read "We could not find
a gift on this link"). TWO GATES, not one (the Critic's weakest claim: a hand-issued card of another
size can exist the day Mick types the open line, before any site push, so the card page must never
read "three nights" for it, and must not wait on SIZES). (a) At once, no switch: a card of one night
or two shows its own subtitle and terms, the printed card's words ruled 2026-10-27, as the engine
sends them on GET /v1/gift (the Forge, Loxley main ac3bb9a: nights,
subtitle, terms, includes on every product, from one helper gifts.card_words that /v1/gift/sizes
reads too), the site's copy of those words by product only when the fields are missing (an older
answer; a field the engine sends empty means none: a gift with its own window carries terms "" and
shows its window's line, a size without its own words sends "" and shows no terms line, never the
twelve-month words from the product; a size priced above its $2,000 line is not listed by the sizes
read at all); and no gift line and no status line at all. (b) `var SIZE_WORDS = false;` in js/gift.js: the Writer's two lines
for such a card, its gift line ("A night in the treehouse, and the Dawn Table: champagne brunch
carried across the bridge to your door." / "Two nights in the treehouse, and the Dawn Table: ...")
and its unused status ("Unused, ready for one night" / "Unused, ready for two nights"), for Mick's
ear; on, they show. The 3-night card is as it was in every state. SIZES governs /gift alone: the
panel, and (built into the page while js/gift.js has SIZES true, gift.py reading the switch at
build) the description "A gift of nights in the treehouse at Loxley Forest, and the Dawn Table."
(all four gift pages), the lead "Nights in the treehouse, and the Dawn Table: champagne brunch
carried across the bridge to their door.", the heading "Nights in the trees"; on /gift, choosing a
size swaps the sample card to that size's line and terms (its gift line too once SIZE_WORDS is on;
the 3-night's own always). The "When" row keeps the card's ratified words as built; the script puts
the Writer's one sentence for every size ("Any weeknight for one night, Monday to Thursday; any two
or three nights, weekends included. Good within twelve months of purchase. After that it never
expires; we ask only the difference if rates have risen.") in its place only while all three sizes
sell, since it names a one-night card (the Critic). Proven: check_gift.js 289 (shipped, a two-night
card with the engine's fields and a one-night from the product alone, no gift line or status; with
SIZE_WORDS on, the Writer's lines; the three-night unchanged in every state; the sample swap, back,
and with the Writer's line; the "When" row swapped only with all three on sale; the page as built
with SIZES on rendered, not only its script; terms sent empty on a card and on a listed size). The Dawn Table is ruled, not a question: Mick,
2026-11-08, "Golden Arrow as written", the brunch given in every size. ORDER (the Critic's, confirmed by the Chief 2026-11-08: "a card always tells the truth about its own size, whatever the switches say"): Mick
hears the Writer's six lines before he types the open line for any size; SIZE_WORDS flips on his
yes (one line, the check, one commit); SIZES flips on the Chief's word once a size is open (the
one line in js/gift.js, python3 scripts/site/build_v2.py, the checks, one commit).

---

# DONE · 2026-11-07 · The home page's phone weight, for the reel's burst (the Chief's bandwidth route)

Why: Netlify bandwidth costs credits (about 150 GB a month on the plan; at zero the site pauses;
chief docs/v2/scout-netlify-limits-2026-11-07.md), and the reel could send 25,000 to 50,000 phone
visits in a week while Mick is away. Measured on the live site, a 3x phone, our origin's bytes as
Netlify serves them: the home page 2,511 KB on load and 4,161 KB after a full scroll, of which
hero-phone.mp4 2,213 KB and the below-the-fold photos at 1600 (a 3x phone at 100vw asks for the
1600); /giveaway about 60 KB cold; /giveaway-entered 92 KB. Outside hosts (Tag Manager 309 KB,
Facebook 220 KB, Google Fonts 110 KB) are not Netlify's bytes. Done, nothing new on any page: (1)
the hero films re-encoded in place with ffmpeg (~/bin, 7.0.2 static), same names, same loop:
hero-phone.mp4 720x1280 30 fps 2,264 KB to 540x960 24 fps crf 31, 659 KB; hero-desk.mp4 1080p
3,994 KB to 720p crf 28, 1,300 KB; hero-desk.webm dropped (a vp9 re-encode came out larger than
the new mp4), so every desktop takes the one mp4. (2) build_v2.pic(): where a 1600 exists the image
is wrapped in <picture> with a phone source of the 800, so a 3x phone takes 800 across 390 px; and
where the page crops the photo into a 4:5 frame (.lf-photo--tall, .lf-chapter on the home and
treehouse pages) the phone source is a centred 684x855 crop of the 1600 (images/v2/<name>-p684x855,
made by the builder), since an 800 in that frame is only 1.25 photo pixels to a screen point and
went soft (the Critic). The home page's nine photos below the fold on a 3x phone: about 850 KB
where they were 1,858. (3) js/global.js, THE DIRECTION APPLIED, not a new ruling: DIRECTION.md
(Video) and the Forge's tier rule say a phone gets the poster alone until the connection is known
to be fast; the code had treated an unknown connection as fast, so every iPhone got the film. Now
only a phone that reports 4g gets the film; an iPhone reports nothing and keeps the poster. Mick
once took a still on his iPhone for a fault (docs/log/2026-10.md:363): it is the direction, and it
is what keeps the reel's week inside the plan's credits. The Critic's arithmetic, at 50,000 visits
credits roughly equal the KB a visit: before, about 2,500 credits on landings alone, 4,100 on full
scrolls, against the plan's 3,000; after, about 300 on a landing and about 940 on a full scroll. The
Critic read before merge; its fixes are in. Measured live after the push (d1821d5), our origin's bytes on a 3x phone: the home page 299 KB on
a landing and 1,105 KB on a full scroll for an iPhone (no film), 958 and 1,764 KB for an Android that
reports 4g (the 659 KB film); /giveaway about 60 KB cold; /giveaway-entered 37 KB plus the shared
CSS and scripts; /experiences 123 KB on a landing, 607 on a full scroll. At 50,000 visits, credits
roughly equal the KB a visit: about 285 to 915 on landings and 1,055 to 1,680 on full scrolls, against
2,400 and 3,970 before, on a plan of 3,000. The next shave if the counts run hot: img_2546-800 (257
KB, the home page's tall deck photo, no 1600 to crop from) and img_1717-800 (301 KB, experiences),
both re-encoded from their sources at a lower quality.

---

# IN FLIGHT · 2026-11-07 · The giveaway's invitation in shadow: js/giveaway-popup.js behind LIVE=false

The Chief's route (09:30 ET) from the table (chief docs/briefs/2026-11-07-table-giveaway-popup.md,
the Critic's fixes whole): the card that points a visitor to /giveaway, built in shadow by Tue Nov
10. THE SWITCH: `var LIVE = false;` in js/giveaway-popup.js, one line; true removes nothing but
shows the card, the folded line and /book's quiet line; false removes all three in one push and
changes nothing else; the rules page and the form never move. On top of it the builder writes the
form's state into each page's words block (open: ready(); closes: the Dec 13 close), so even with
LIVE true nothing shows before Mick's yes, the address and the day, nor after the close by the
visitor's clock. THE PAGES (build_v2 POPUP_PAGES): /, /treehouses, /experiences, /gallery,
/our-story, /local-guide, /faq; the script also loads on /book, where it only reveals the quiet line
under the hero (pages/book.py, hidden in the file with no href until revealed, so check_giveaway's
shadow rule holds), and on /giveaway-entered, where it only remembers the entry. Never /elopements,
/proposals, the landing pages, /gift, checkout, manage, the confirmations or /giveaway. WHEN: on a
phone a bottom sheet 1.5 s into the second page of the visit, never full screen (70% of the screen
at most), never on first landing; on a desktop only when the pointer leaves the top 10 px after 5 s
(talk.js's own trigger; no talk.js page is in the list). Once per visitor (localStorage lf_giveaway),
never after an entry (the mark set on /giveaway-entered), one visitor in three a holdout decided once
and kept, counted at its first exposure like the card. Dismissed, it folds to one line under the
header for the rest of the visit. THE STEPS, agreed with the Forge (its engine commit to come):
popup_shown, popup_close, popup_click, popup_held_out, once each a visit, through window.lfFunnel as
the card's steps go, body visit, step, path, src, referrer. THE ROUTE: the button and the lines carry
?src=giveaway-ads when the visit's first page carried gclid, gbraid, wbraid or utm_source=google (or
gh_entry.src is google-ads), else giveaway-site. THE WORDS are in giveaway.py WORDS (popup_h, popup_p,
popup_button, popup_close, popup_fold, popup_fold_link, book_line, book_link, entered_link), in Mick's
one hash, written into the pages as JSON (#lf-gw-words); the script holds none. The entered page
links the open nights (/book?src=giveaway-site) in place of the treehouse. PROVEN: scripts/site/
check_popup.js, 70 checks in a real browser in both switch states (shipped: nothing anywhere; live:
every rule above, the ad route, the holdout and its step, the clock, the entry mark); check_giveaway,
check_forms, ensure_gtm, publish, check_pseo; check_talk on /book. The Critic's read before merge,
taken: the holdout counted once per visitor (else held-out visits outnumber shown ones and the pull
trigger misreads); the sheet above the Book button (z-index 930, under the menu and header); the
open-and-close gate. Still Mick's: the yes by hash, the address, the day and hour, the pull switch's
standing term by Nov 11, and 21 to enter or not.

---

# IN FLIGHT · 2026-11-07 · The January giveaway in shadow: /giveaway and /giveaway-entered (025de64)

The Chief's route (08:20 ET) on Mick's "we just do our own" after Romantic Atlanta declined: the
engine's half (register, draw, held weekends) is the workshop Forge's, branch forge/giveaway; the
page and the form are the seat's, in shadow by Wed Nov 11. Built in scripts/site/pages/giveaway.py:
the rules (the table of 2026-11-03, chief docs/briefs/2026-11-03-table-january-giveaway.md; Counsel's
list at its line 93; the Critic's fix; Counsel's memo of 2026-10-27 line 71) and the entry form, a
Netlify form named giveaway with the Forge's fields exactly (first_name, email, eligible checkbox
yes required, letters checkbox yes unticked and not required, src hidden from ?src= as a token
[a-z0-9_-]{1,40} else "direct", the honeypot), landing on /giveaway-entered.html, never /success
(check_forms NOT_INQUIRY). Every visitor-facing sentence is in WORDS; APPROVED_SHA256 None, so the
form is in the file (Netlify registers it) but hidden and disabled with the closed line in its
place; the page is noindex, in no nav and not in sitemap.xml; the rules read at the URL for Mick's
eye. scripts/site/check_giveaway.py holds the form to the contract and the pages to shadow
(fails if /giveaway is linked while the form is closed). The page's own clock closes the form after
Sun Dec 13 11:59:59 PM ET; the engine refuses late entries too. The Critic's read, taken: no hold
stated that the engine is not making (the engine holds nothing until Mick rules; the Marketer's
Nov 7 move keeps the weekends on sale), so "the winner chooses from those still open when they claim
the prize"; the value $1,565 (the Marketer's live quote: $1,300.02 all in plus the Dawn Table's
$265), not the table's $1,749; "we publish the seed, the number of entries and the winning number"
without "anyone can check it" (the seed is typed after the close and no entrant knows their number;
a seed hash posted before entries open would make it checkable, the Forge's call); the winner hears
"from an @loxleyforest.com address" since Mick writes from his own mail; "Champagne is for guests
21 or older" (Georgia's alcohol rules unread by Counsel; the entry age is 18); the entered page's
lead "We have your entry. One counts per email address." Then, the Chief's line by way of the Forge
(9951c70): the draw's seed named before entries open, the NIST Randomness Beacon's pulse at 12:00 PM
Eastern on Dec 14, the winning number "that pulse divided by the number of entries, remainder plus
one" [MICK RATIFIES the beacon; the Forge's draw matches the rule, told], and the register's rules
in plain words (Gmail dots and plus-tags are one address; spam-flagged entries checked by hand; late
entries not counted). Netlify rewrites the <form> tag at deploy (attributes reordered, data-netlify
and the honeypot attribute removed), so the closed state sits on a wrapper div, not the form tag.
Then the Forge's own rule and numbering, on the page in plain words (5515ea1): the pulse read as a
hexadecimal number; alternates the next entry number up, wrapping to 1, up to three; entries
numbered in the order counted with no gaps, spam-held ones unnumbered until checked by hand,
entries that do not count never numbered. The words' hash for his yes, the card's and /book's line now among the words:
4b364f292f7fd1610924f5dc1fbb425dd07a21ca079454a512c894bc623f0f02, sent to the Chief with every word. On his yes: APPROVED_SHA256 set, OPENS set to the day and hour he
says live and only after the engine's giveaway_open is on, rebuild, push, then link it where the
Marketer's list says. Counsel's read of 2026-11-07 (chief docs/briefs/2026-11-07-counsel-giveaway-champagne.md):
it can launch Nov 12 without a lawyer; one required change, the sponsor's mailing address (O.C.G.A.
10-1-393(b)(16)), is ADDRESS in giveaway.py, a merge value outside the hash, shown as a bracket until
Mick's choice comes through the Chief (the registered office or a PO box rented before Nov 11), and
the form does not open without it; three tightenings taken (the fallback weekend through March 2027,
"The winner pays nothing to claim or take the stay", "income tax", the odds beside the value).
Entry at 18 with champagne for 21 and older fits the statute, Counsel says, as long as nobody under
21 is poured for; 21 to enter only if the draw ever runs in paid ads. Then the Forge's freeze (its
Critic: nothing fixed the count before the pulse went public): the page says the number of entries
is fixed and published by 11:00 AM ET on Dec 14, names the beacon's outputValue (128 hexadecimal
digits) at 12:00 PM ET, 17:00:00 UTC, at beacon.nist.gov with its index, and the fallback to the
first pulse after a missed minute; the engine's draw refuses without the freeze logged before the
pulse. DEC 14, THE SEAT'S TWO DUTIES: the workshop has no path to the droplet, so the engine's two
lines come through Mick and the Chief, numbers only. Before 11:00 AM ET Mick runs `freeze`, which
prints "RESULT frozen: N entries, at <time UTC>"; it goes into FROZEN in giveaway.py (a value outside
the hash), rebuild, push, live before noon. After the noon pulse he runs `draw`, which prints "RESULT
pulse <outputValue> index <i>; N entries; winning entry W; alternates A, B, C"; it goes into RESULT
the same way. Both slots and their sentences are on the page now, so no word changes that day.
Nothing about any guest on either page.

---

# DONE · 2026-11-06 · The AI channel counted, and llms.txt says what a stay holds (the Chief's route, Mick: "Let's build", 22:10 ET)

Why: the Nov 5 to 6 couple found Loxley because the wife asked ChatGPT for the best place to take
her husband and it named Loxley Forest; the site could not count that. (1) "How did you hear about
us?" on /book's Netlify inquiry form (pages/book.py) and on the elopement form (pages/elopements.py,
reused by the five landing pages) gains "An AI assistant (ChatGPT, Claude, Gemini)", value
ai-assistant, before "Friend / Word of Mouth"; the field stays "referral"; the option is on all
seven built pages, once each. /book's own checkout already had the chip "An AI assistant" sending
heard_from=ai_assistant (js/gatehouse.js; the engine's desk.py HEARD_FROM), so the two vocabularies
stand: Netlify referral=ai-assistant, checkout heard_from=ai_assistant; the workshop Forge told both
in one line. The Forge's answer: nothing in the engine reads a form's referral today (the doors keep
id, form name and time only); counting form referrals would be a new door counter by value, counts
only, likely a mirror field and a contract bump, the Chief's call to route. Until then the value
reaches Mick in each Netlify submission. Live on main as 010b566 (the option, llms.txt and the FAQ
confirmed by fetch). (2) llms.txt: two sections from the site's own words, "What a stay
holds" (the home page's "Your stay is a story, not a checklist"; TreeMail, Fire & Flour, First Light
as "Part of every stay") and "Elopements" (the four cards with their prices and lines, the guest
count, the half-reserves line, The Falls' one weekend a month from October 2027 and its list), and
"Prices are never printed" corrected to nightly prices, since the elopement packages are priced on
the page. The Critic's weakest claim, taken: "at no extra cost" is not the site's phrase, and Stars &
S'mores and The Letter stay out of the file because both are questions Mick has held open since
2026-10-19 (s'mores included or an add-on; The Letter still running); the file hardens nothing he
has not ruled. Also taken: The Falls' line carries its cadence and its list, not "inquire"; the
"three ceremony spaces" sentence dropped rather than sit beside the waterfall. (3) faq.py "Three
packages" became "Four packages", a correction to the page's four cards since Firelight (83a077f,
Mick's yes by ear 2026-11-02), in the visible answer and the FAQPage schema alike. Checks: build_v2,
check_forms (11 forms), ensure_gtm, check_pseo (0 problems). The Critic's standing ask, not built
tonight: a check that fails the build when llms.txt holds a phrase no built page holds.

---

# DONE · 2026-11-05 · Before the Bridge live and the recap drafted for the December 15 to 17 stay (merge 6c349ff)

The page is on main and live (200 at 16:50 ET, noindex, the vows line as below), on Mick's yes by
voice ("Okay amazing ... whatever you think is best", the new lines read to him in the seat's message;
the drone break put to him in the Critic's words first). The branch is merged and deleted. The seat's
calls on "whatever you think is best": the drone stays in as his free gift, worded as the house's own
exception to the no-drones line and flown by him, the videographer the polished option; the page keeps
"ready from 3:00 pm" (his standing ruling) though their signed agreement says 4:00 p.m., for his word
if he wants it changed. The recap is in the Chief's Gmail draft in their thread, updated in place by
the seat on Mick's ask, with four bracketed spots for his own hand: the five bridge pictures
(email-sized copies in the session scratchpad, bridge/), the Drive folder link, the Make Me Up link
and the page link. Found and proven: the Gmail connector rewrites every link it writes, in the HTML
and the plain text alike, into https://www.google.com/url?q=...&source=gmail&ust=<about 24 h
later>&sa=E, the redirect Mick's earlier recipients hit; so links go into a draft by hand in Gmail,
never through the connector. The license paragraph corrects the Sep 15 email's "or a county easier
for y'all": for non-residents the license comes from the ceremony's county (gaprobate.gov). Then the
Chief's last route on Mick's ask for "the elite way" to show the bridge: private/the-bridge-21b368/
(84dd12f), the house's five bridge pictures with captions in the Before the Bridge look, the stay
guide's bridge line under the title, unlisted, nothing about any guest, so it serves any couple
choosing where to say their vows; the draft's picture spot became one hero shot inline (the whole
span at dusk) and the page's link. **Sent by Mick from his Gmail at about 17:40 ET, the hero shot
and the four links pasted by his hand** (the Chief's word, cleared in its queue). The route below is
the record of how it was built.

---

# IN FLIGHT · 2026-11-05 · Before the Bridge and the recap for the December 15 to 17 stay (the build, branch before-the-bridge-2026-12-15, merged above)

The Chief's route (chief docs/log.md, 15:50): the first elopement (The Vow, signed and paid in
September; ceremony Wednesday Dec 16) needs its own questionnaire with Mick's recap tonight; the page
he had in hand was the Dec 11 to 13 couple's. Then Mick, by voice in the seat's session, passed the
seat the torch on the page and the recap email with his call notes of Oct 26 (dates and amounts only
here; nothing of the couple in the repo). His word: the brunch yes; the drone his gift, free; the
cake locked (caramel, cream cheese buttercream); pizza night locked (dough and toppings for two named
pizzas on arrival); the ceremony spot still theirs to lock, the middle of the bridge or the bridge as
the aisle to the Sky Deck; a bold marriage-license reminder; hair and makeup a recommendation only.
The page, made in the branch's worktree by
  python3 scripts/before-the-bridge/new.py --check-in 2026-12-15 --check-out 2026-12-17 \
    --ceremony 2026-12-16 --package the-vow --site deck --bridge-open --alcohol \
    --house-photographs --waterfall --morning-after
into private/before-the-bridge-2026-12-15-to-17-7df87e/ (d9c09bf, pushed; not on main): 4 print
pages, 20 questions, the laurel grove row held; no --cake and no --pizza-night because both are
chosen, so their questions would be moot. The waterfall row on Mick's own Sep 11 promise of shots
"down at the waterfall"; the row claims nothing about the water. Template change on the branch, the
Critic's words: deck with the bridge open now reads "Your vows are out on the rope bridge or on the
Sky Deck at its end, and the choice is yours until the week of" (the deck alone read as fixed beside
a letter offering the middle of the bridge). Mick's own "If your friends described the two of you as
a couple" question was tried and taken out: a sixth question on sheet one spills to a fifth print
page on every shape (two failed checks, then stop). Proven: check.js 10 shapes, 7 refusals, 0 failed;
the page at 390 px with made-up names in the link, no sideways scroll, no outside request, 4 Letter
pages. Private artifact for his eye: https://claude.ai/artifact/PyVDS4c1DM5zmtdaMdo8A3.
The recap email: the Writer's draft in Mick's shape, the Scout's rows (the county rule and the
court's phone primary from gaprobate.gov; the court's address, hours and fee secondary, so the email
says call ahead; December flowers from UGA Extension: camellias, magnolia, cedar, boxwood; Make Me Up's
own $100 fee inside 30 days), the Critic last. The Critic's weakest claim: the drone, against
agreement line 51 (drones not permitted anywhere on the property, signed by them) and the camera
(The Vow's ceremony photographs; who shoots stills while he flies); its fix is to drop the drone
from tonight's letter or name the exception out loud. Put to Mick in the Critic's words. Also to his
word: the page's "ready from 3:00 pm" against their signed agreement's 4:00 p.m. check-in. The
Chief holds the Gmail draft; on Mick's yes the seat merges the branch, pushes, and sends the Chief
the full text with the link (#for=Her%20and%20Him); the Chief places it and "send" is Mick's. They
said no to the marketing release (loxley-rescue docs/log/2026-09.md, 2026-09-15): nothing from their
stay in any marketing, the drone footage included.

---

# DONE · 2026-11-05 · Elopement Inquiry counts on its own label (merge 359c303)

The Chief, in Mick's Chrome on his word: the Google Ads action "Elopement Inquiry" by 08:23 ET on the
box's clock (the Chief's clock ran ahead that morning and read 08:50; the box's commit times bound it)
(docs/elopement-conversion.md step 1: Submit lead form, count One, click-through 90 days, data-driven
attribution, ID 18110631502, label 6ibiCPrZ1LIdEM6c6btD; Google's flow no longer offers "don't use a
value", so it carries "same value for each conversion" at the default $1 where Form Inquiry carries
none, which matters only if a campaign ever bids for value), then Tag Manager GTM-5N4BX66K version 8
"Elopement Inquiry conversion" at 08:26 ET by the Tag Manager page's own time (the Chief first reported
09:26 from the clock that ran ahead; the merge commit's message carries that figure), three changes in
one version: the tag "Ads - Elopement
Inquiry Conversion", its trigger "PV - Elopement Inquiry Success" (Page Path contains
/success-elopement), and the trigger "PV — /success" now also Page Path does not contain
/success-elopement. The seat prepared the switch on branch elopement-label (ELOPEMENT_LABEL in
scripts/site/check_conversions.js and the doc's rows) while the publish waited, proved on the live
site that the branch's check failed in exactly the two lines the publish flips while main's passed,
and merged on the Chief's word. node scripts/site/check_conversions.js on the live site after the
merge, nothing sent:
  fires   Form Inquiry (success) on /success
  fires   Elopement Inquiry (success-elopement) on /success-elopement
  fires   Widget Inquiry on /booking-confirmed
  fires   Booking - direct on /booked
  pushes  gift_purchase on /gift/thanks {value: 2000, currency: USD, transaction_id: lf-…, item: golden-arrow}
  awaiting Mick's label: Gift - Golden Arrow on /gift/thanks
Exit 0, no WRONG line. Before the merge, main's check with the blank label already read MISSING Form
Inquiry on /success-elopement: version 8's exclusion was live. Step 6 closed by 08:30 ET on the box's
clock (the Chief's clock read 09:35), read only: the
Search - Elopements campaign's goals read "Account-default: Purchases, Submit lead forms", so the new
action counts for it, no change made (the Chief). Open only on the Forge's side: step 8, CONFIRM_PATHS
in loxley-rescue gatehouse/funnel.py (SITE_PATHS already carries the path) and the site-tags.md row,
both routed to the workshop Forge by the Chief. Branch elopement-label is merged and can go.

---

# DONE · 2026-11-04 · the elopement form's fixes and its own door (the Chief's routing of the Marketer's item 3)

On /elopements and the three elopement landing pages (one Netlify form, elopement-inquiry): guest
count "Just us" or "2 to 6 guests" (the cards say up to six; 7 to 20 gone), the date hint "e.g. May
2027 or 5/12/2027", "Romantic Atlanta" under How did you hear, and the form lands on its own page,
/success-elopement (pages/confirmations.py: /success's words unchanged, the bridge from above;
noindex, not in the sitemap). Its path holds "/success" on purpose: Form Inquiry's trigger matches by
"contains", so elopement inquiries keep counting under it until Mick's clicks make "Elopement
Inquiry" and scope the old trigger (docs/elopement-conversion.md, one list). check_forms.py holds the
form there (OWN) and keeps the coming giveaway form off any /success path (NOT_INQUIRY);
check_conversions.js wants Form Inquiry on the new page today and, once ELOPEMENT_LABEL is set, the
new label there and Form Inquiry not. Proven on a local render with the live container (a clean-URL
server in the session scratchpad; python3 -m http.server has no clean URLs, so every row reads
MISSING under it): every row fires, nothing sent. The Forge's side, flagged to the Chief:
/success-elopement into loxley-rescue gatehouse/funnel.py CONFIRM_PATHS and gatehouse/sources.py
SITE_PATHS (exact matches today).

---

# DONE · 2026-11-04 · the Janitor's first run (the Chief's routing)

28 clean, fully merged worktrees removed (11 beside this folder, 17 under /tmp) and their 35 branches
deleted, each tagged archive/<branch>-2026-11-04 first and the tags pushed (git tag -l 'archive/*').
Kept: the worktrees loxleyforest-answers and loxleyforest-proposals (unmerged, above). The old
NEXT-SESSION blocks (496 lines, 2026-09-26 to 2026-10-29) moved word for word to docs/log/2026-09.md
and docs/log/2026-10.md; nothing in docs/ is published (scripts/publish.py). Merged remote branches
left on GitHub for the seat's call: origin/cutover, flywheel, launch, next-level, more-reviews,
reviews-final, gatehouse, site-offers, site-story, publish-only-the-site, ceo/priced-cards,
forge/arrow-2000, forge/elopement-offer, forge/gift-window; and forge/form-clicks, whose one commit
is on main as 6b7b75c.

---

# IN FLIGHT · 2026-11-02 · the ad click on every inquiry form (branch forge/form-clicks)

Every Netlify form now carries hidden gclid, gbraid, wbraid, utm_source, utm_campaign and
landing_page (build_v2.ATTR_FIELDS, data-lf-attr). js/global.js fills them from the first ad click
it kept (loxley_attribution, 90 days). your-adventure.html loads no global.js, so it has its own
four-line filler. /book's form keeps its own older fields (pages/book.py). check_forms.py now
fails the deploy if any Netlify form has no gclid field. On the live pages before this branch,
8 of 11 forms failed it, including all four elopement forms. The engine reads them with
loxley-rescue `python3 -m gatehouse.clicks` (GATEHOUSE-SPEC 22): counts only, nothing stored. The
privacy page says so in Mick's words (his yes, 2026-11-02), shipped in the same push.


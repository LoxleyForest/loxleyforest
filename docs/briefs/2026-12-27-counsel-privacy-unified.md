# Counsel · the unified /privacy page, without Clarity, with the text-message paragraph · 2026-12-27

Counsel's follow-up to `2026-12-26-counsel-privacy-pixel.md`, on Mick's Sunday rulings (Clarity killed; the pixel words
and the Go 2 text-message paragraph combined). Saved letter for letter as Counsel returned it, so the staged words in
`scripts/site/privacy_pixel.py` have a source to be held to. NOT a licensed attorney's advice. Every sentence PROPOSED.

---

I've rewritten the page text with every Microsoft and Clarity mention gone. Meta's own page names the industry opt-out page for people without a Facebook account, so that sentence now credits Meta by name. Nothing was written to any repo or sent.

**Company:** Loxley Forest. **State:** Georgia. **Facts:**
- The live wording is from privacy.html on the dark/privacy-pixel branch, which matches main.
- My earlier text is section B of the 2026-12-26 memo.
- I read Tag Manager's public container file today. It is still version 8, still loads Clarity ("clarity.ms" appears 3 times), and has no Bing ads tag.

## A. The page text, in page order (PROPOSED, for your yes)

1. We keep this simple because we believe it should be.
2. When you book a stay, submit an inquiry, or join our email list, we collect the information you provide: your name, email, phone number, and stay preferences.
3. If you type your email at checkout and leave before paying, we keep it with the dates you chose so we can write to you personally about them, and it never joins our email list unless you tick the box.
4. If one of our ads brought you here, your inquiry or booking also keeps that ad's click code, so we can tell which ads bring guests.
5. We use this information to write to you about your stay, your experience, and occasional updates from the forest. We never sell or rent your name, email or phone number, and we never give them to anyone for their own marketing.
6. If you receive emails from us and decide you'd rather not, every email includes an unsubscribe link that works immediately. No hoops.
7. Our pages use cookies and tags from Meta (Facebook and Instagram) and Google, which receive the page you visit, the page you came from, your device and browser, your IP address and their own cookie IDs.
8. Meta and Google use this to measure our ads and to show you our ads after you visit.
9. These tags are set so they do not send them the name, email or phone number you type into our forms.
10. To turn off ads based on your visits, use google.com/settings/ads for Google or optout.aboutads.info for Meta and other ad companies, or block cookies in your browser.
11. Our proposal page, and the page you see after a proposal inquiry, carry none of these tags, so a surprise stays a surprise. *(Prints only while the quiet pages are on.)*
12. Text messages. If you tick a box to get texts from us, we use your mobile number only for the texts you chose. We do not share mobile numbers or text message consent with third parties or affiliates for marketing or promotional purposes.
13. If you have questions about your privacy or want us to remove the information we hold, email stay@loxleyforest.com or call 706-502-4823. We'll take care of it personally.

**What changed and what didn't:**
- **Unchanged from my memo:** 5, 9, 11, 13.
- **Live text, untouched:** 1, 3, 4, 6.
- **The Go 2 paragraph, untouched:** 12.
- **Changed:** 7, 8 and 10 lose Microsoft. In 2, the live em dash becomes a colon.
- **Not proposed text:** the live sign-off "— Mick & Livy" has an em dash. I left it alone; that's your call.
- **The links:** the list of addresses that become links drops to google.com/settings/ads and optout.aboutads.info.

**You confirm before it ships:**
- No guest or inquiry list is ever uploaded to Meta or Google. That rules out the lookalike audience built from inquiries.
- Automatic advanced matching is off in Meta Events Manager, and enhanced conversions is off in Google Ads.
- The Clarity tag is gone and the container is published before the push.
- The quiet-pages switch is on and deployed before paragraph 11 prints.
- No new tag goes into Tag Manager unless this page changes first.

## B. Does the sequencing keep the page true?
Mostly yes. The new words can never be live while Clarity runs. Before the push, the old page stays up with last night's problems, so the sequencing makes nothing worse. Four gaps:
1. **The check only looks for clarity.ms.** It would miss Microsoft's Bing ads tag or any new company. Better: list the tags that are allowed (Google tag, Google Ads conversion, conversion linker, the Meta template) and refuse anything else.
2. **Pause or delete.** I did not verify whether a paused tag's code stays in the public file. If it does, the check stays red even though nothing fires. That fails safe, but deleting the tag and its template avoids a stuck check.
3. **After the push, nothing guards the page.** Tag Manager changes without a deploy, so a tag added later makes the page untrue with no push to catch it. The rule has to be page first, tag second, or the check runs on a schedule.
4. **Old recordings.** Microsoft still holds what Clarity recorded before. Deleting the Clarity project, not just the tag, is worth asking about. I did not verify how long Clarity keeps recordings.

## C. The text-message paragraph
No word changes needed. Place it at 12: after the proposal line, before the questions paragraph. Paragraph 11 must sit directly under 7 to 10, because "these tags" points back to them.

Can it ship before Go 2? **Yes.** "If you tick a box" makes a promise that only applies once a box exists. The no-sharing promise is already true today for the phone numbers you collect, as long as the conditions you confirm hold.

## D. Meta's opt-out route
Verified, and settled, because Meta's own text says it. Meta's Cookies Policy, printable version, under the heading "Everyone" (effective December 12, 2023, read 2026-12-27, quotes matched word for word by script against the page):
- "You can opt out of seeing online interest-based ads from Meta and other participating companies through the Digital Advertising Alliance in the US" (https://www.facebook.com/privacy/policies/cookies/printable/)
- The link behind those words is aboutads.info/choices, which redirected to optout.aboutads.info today.
- Meta adds: "Please note that ad blockers and tools that restrict our cookie use may interfere with these controls."

## E. The five attorney questions
1. Change "the pixel" to "the Meta Pixel and Google's ads tags".
2. No change.
3. Row 9 (Microsoft's consent guidance) drops out. The question now rests on Meta's consent rule (row 3) alone.
4. Replace it with: does the Meta Pixel collecting button clicks and page details on pages with forms invite claims under California Penal Code 631 or 638.51? Does Georgia's recording law change that?
5. Add: does anything more need doing for visitors Clarity recorded before it was removed?

**Needs a licensed attorney:** questions 1, 3 and 4 before launch, at a flat-fee privacy consult with a privacy specialist. That's the same path as last night.

**Second pass:** a script checked the Meta quotes against the original page. The Critic did not run, and no second model checked it.

**Not found:** I did not verify how GTM handles paused tags, how long browsers cache the container file, or how long Clarity keeps recordings.

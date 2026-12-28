# Counsel · /privacy beside the Meta Pixel · 2026-12-26

Counsel's read for the website seat, on Mick's overnight order of Sat Dec 26 (relayed by the Chief). Saved here letter
for letter as Counsel returned it, so the staged words in `scripts/site/privacy_pixel.py` have a source to be held to.
NOT legal advice from a licensed attorney: Counsel's own section D names what a licensed attorney must answer first.
Every sentence under B is PROPOSED and waits on Mick's own yes by hash.

---

I've drafted the new /privacy text below. Nothing was written to any repo, committed or sent.

**Company:** Loxley Forest, Dahlonega, Georgia. **Facts:** the live page text matches main (privacy.html at 751e50b). The tags are as your brief describes them (from the website seat, Tag Manager container version 8). The Meta plan names a site-visitor audience: "URL contains elop", 180 days (chief builds/2026-12-13-engine/meta-plan.md:70). The same plan's later lookalike would be seeded from "couples who inquired" (line 73). The quiet-pages switch is on branch dark/privacy-pixel (6c96757) and is off. The staged text-message line is in chief docs/briefs/2026-12-21-counsel-deposit-texts-alcohol.md:30.

## A. The audit, sentence by sentence
1. True as written.
2. Incomplete. "That's it." is untrue: the site also collects page visits, device details, IP address and cookie IDs, and these go to Meta, Google and Microsoft.
3. True only if Meta's automatic advanced matching is off. That setting lives in Meta's Events Manager, so the container file can't show it. If it is on, the pixel can pick up an email typed into a form.
4. True.
5. Untrue on two counts. "One purpose" is wrong: sentence 4 already names a second purpose, and the pixel adds ad targeting. "Never... share... Period." is also wrong. Visit data and IP addresses go to Meta, Google and Microsoft. California's law counts this kind of data as personal information, and it calls handing it over for ad targeting "sharing". Netlify and Stripe also receive what guests type.
   - **Can it stand beside a Meta Pixel?** Only on a narrow reading: "personal information" means only the name, email and phone listed in sentence 2. Next to sentence 7, which says cookies only "make it better", the page tells a reader nothing goes to ad companies. That is the exposure under the federal rule against deceptive practices (row 12). How sure: a reading.
6. Not touched by these facts.
7. Untrue. The cookies are also used for advertising and session recording, which the sentence doesn't mention. "No personal data is sold" can't be shown under California's definitions.
8. At risk. "Remove your information entirely" can't reach what Meta, Google and Microsoft already hold.

## B. Proposed text (all of it waits on your approval)
**Sentence 2:** delete "That's it."

**Sentence 5, whole, replaced:**
> We use this information to write to you about your stay, your experience, and occasional updates from the forest. We never sell or rent your name, email or phone number, and we never give them to anyone for their own marketing. [OWNER CONFIRMS: no guest or inquiry list is ever uploaded to Meta or Google. This rules out the inquiry-seeded lookalike in the Meta plan.]

**Sentence 7, replaced:**
> Our pages use cookies and tags from Meta (Facebook and Instagram), Google and Microsoft, which receive the page you visit, the page you came from, your device and browser, your IP address and their own cookie IDs.
> Meta and Google use this to measure our ads and to show you our ads after you visit. Microsoft Clarity records how you scroll and click so we can make the site easier, and Microsoft may also use it for advertising.
> These tags are set so they do not send them the name, email or phone number you type into our forms. [OWNER CONFIRMS: automatic advanced matching is off in Meta Events Manager; enhanced conversions is off in Google Ads; Clarity masks typed text.]
> To turn off ads based on your visits, use google.com/settings/ads, account.microsoft.com/privacy/ad-settings or optout.aboutads.info, or block cookies in your browser. Microsoft explains its part at privacy.microsoft.com/privacystatement.

**Add:**
> Our proposal page, and the page you see after a proposal inquiry, carry none of these tags, so a surprise stays a surprise. [OWNER CONFIRMS: the quiet-pages switch is on and deployed first.]

**Sentence 8:** change "remove your information entirely" to "remove the information we hold".

Notes on the proposal line:
- Google Fonts still loads on /proposals, so that page still makes a request to Google. That is why the line says "none of these tags" and not "no tracking".
- Without the switch, `ensure_gtm.py` puts Tag Manager back on /proposals at every deploy, and the line becomes false.

How each opt-out link was checked:
- **google.com/settings/ads:** named on Google's own page (row 5). It loaded on Dec 26.
- **account.microsoft.com/privacy/ad-settings:** linked from Microsoft's Privacy Statement. It loaded.
- **optout.aboutads.info:** Meta's terms name aboutads.info/choices, which now redirects there. **I have not checked that this page opts a visitor out of Meta specifically.** I also didn't check Meta's in-app ad setting.

**The text-message paragraph:** the words don't conflict. Both say mobile numbers aren't handed out for marketing. They would conflict in fact if automatic advanced matching or Google's enhanced conversions is on, if Clarity records typed phone numbers, or if a contact list is ever uploaded.

## C. Sources (all read 2026-12-26; every quote re-checked against the saved text)
| # | Rule | URL | Quote | Version |
|---|---|---|---|---|
| 1 | Meta: notice | facebook.com/legal/businesstech (the live page builds itself with script, so I read the Wayback copy of 2026-11-09) | "For websites, a clear and prominent notice on each web page where our pixels are used that links to a clear explanation" | Effective Nov 3, 2025 |
| 2 | Meta: opt-out | same | "(b) how users can opt-out of the collection and use of information for ad targeting" | same |
| 3 | Meta: consent where required | same | "you must ensure, in a verifiable manner, that an end user provides all necessary consents" | same |
| 4 | Google: what a privacy policy must say | support.google.com/google-ads/answer/2549063 | "A message about how third-party vendors, including Google, use cookies and/or device identifiers to serve ads based on someone's past visits to your website" | No date shown |
| 5 | Google: opt-out | same | "Information about how your visitors can opt out of Google's use of cookies or device identifiers by visiting Google's Ads Settings" | Applies "When you use your data segments" (remarketing audiences) |
| 6 | Clarity Terms 4.4(b) | clarity.microsoft.com/terms | "Your privacy notice will disclose that third parties such as Microsoft may collect Personal Data from individuals visiting Your websites" | No date shown |
| 7 | Clarity Terms 4.4(b) | same | "You will disclose in your privacy notice the fact that Microsoft collects or receives Personal Data from you to provide Microsoft Advertising"; "and provide a link to the Microsoft Privacy Statements" | same |
| 8 | Clarity Terms 4.4(c)(iii) | same | "create user profiles for purposes that include advertising" | same |
| 9 | Clarity consent (Microsoft guidance) | learn.microsoft.com/en-us/clarity/setup-and-installation/cookie-consent | "Clarity begins enforcing consent signal requirements for page visits originating from the European Economic Area (EEA), United Kingdom (UK), and Switzerland (CH)" | Oct 31, 2025 |
| 10 | Meta automatic matching | developers.facebook.com/docs/meta-pixel/advanced/advanced-matching/ | "To automatically implement advanced matching use the Events Manager" | Updated Dec 21, 2023 |
| 11 | Microsoft opt-out | privacy.microsoft.com/en-us/privacystatement | "To opt out of receiving personalized advertising from Microsoft (including Xandr) visit our Personalized ads and offers page" | Last updated Nov 2026 |
| 12 | Federal: deceptive practices, 15 U.S.C. 45(a)(1) | govinfo.gov, USCODE-2023-title15 sec. 45 | "unfair or deceptive acts or practices in or affecting commerce, are hereby declared unlawful" | 2023 edition |
| 13 | California's law (CCPA): "share", Civ. Code 1798.140(ah) | cppa.ca.gov/regulations/pdf/ccpa_statute.pdf | "a consumer's personal information by the business to a third party for cross-context behavioral advertising, whether or not for monetary or other valuable consideration" | Effective Jan 1, 2025; later amendments not checked |
| 14 | California's law: size test, 1798.140(d)(1) | same | "had annual gross revenues in excess of twenty-five million dollars ($25,000,000)"; "annually buys, sells, or shares the personal information of 100,000 or more consumers or households" | same |

Also from Meta's developer page (updated Jan 20, 2026): automatic configuration sends "button click and page metadata".

**Second pass:** a script checked every quote word for word against the saved page text, and all matched. The Critic did not run, and no second model checked it.

**Not verified tonight:**
- California's website privacy-policy law (Bus. & Prof. Code 22575). The state site blocked the request and a second host returned nothing.
- California's wiretap law (Penal Code 631).
- Georgia's recording law and any Georgia privacy statute.
- Whether the industry opt-out page covers Meta.
- Clarity's default masking.
- Google's automatic enhanced conversions.

## D. Questions for a licensed attorney
1. At this size, which state privacy law (if any) reaches a site whose ads cover Georgia and five nearby states? Does the pixel count as a "sale" or "share" under it?
2. Does California's website privacy-policy law (22575) apply to California visitors, including its Do Not Track disclosure?
3. Is a consent banner needed for US visitors? What is required for the few EU or UK visitors, given rows 3 and 9?
4. Does Clarity recording on pages with forms invite wiretap or pen-register claims under California's Penal Code 631 or 638.51? Does Georgia's recording law change that?
5. Is the revised sentence 5 enough to cure the old "never share... Period" for visitors who read it before?

Path: a flat-fee privacy consult (one hour) before Jan 7. A privacy specialist is better than a generalist for this.

## E. What could embarrass you on launch day
- **Clarity on pages with typed details.** It records checkout (book), inquiry forms, giveaway, gift card and /manage. No page uses Clarity's masking marker, so whether recordings hold emails or phones depends on the masking setting in Clarity [OWNER CONFIRMS].
- **Proposal visitors are recorded today.** Clarity and the pixel run on /proposals now.
- **The proposal ideas page stays tagged.** where-to-propose-north-georgia.html is not on the quiet list, so its visitors can still be retargeted. You asked for zero retargeting on proposal visitors.
- **One page has no Privacy link.** your-adventure.html has 34 inputs and the pixel fires there. Meta wants the notice "on each web page".
- **The lookalike seed.** Seeding it from inquiries would break the new sentence 5 and the text-message line.
- **Checked and fine:** booking and gift links have their codes stripped from the address before Tag Manager loads (booked, manage and gift-manage pages, line 8 or 7 versus line 21).

Nothing here touches a dispute, so I stopped short of nothing. Questions 1, 3 and 4 are unsettled, and being wrong could cost more than an attorney's hour. They go to the attorney before launch.

Sources:
- https://www.facebook.com/legal/businesstech (via https://web.archive.org/web/20261109222135/https://www.facebook.com/legal/businesstech)
- https://support.google.com/google-ads/answer/2549063
- https://clarity.microsoft.com/terms
- https://learn.microsoft.com/en-us/clarity/setup-and-installation/cookie-consent
- https://developers.facebook.com/docs/meta-pixel/advanced/
- https://developers.facebook.com/docs/meta-pixel/advanced/advanced-matching/
- https://privacy.microsoft.com/en-us/privacystatement
- https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2-subchapI-sec45.htm
- https://cppa.ca.gov/regulations/pdf/ccpa_statute.pdf

# /privacy beside the advertising tags · hash page · PROPOSED

Branch `dark/privacy-pixel`. Staged dark: nothing here is live. Every new sentence is Counsel's, letter for letter
(`docs/briefs/2026-12-26-counsel-privacy-pixel.md`, section B). The seat wrote none.

**PROPOSED. A licensed attorney reads first** (Counsel's five questions, section D of the memo). Then Mick's own yes by hash.

**The hash: `9a4a78cdb434ae2c496d32571fe4d0af4168ac7e5be03fd8b9fcf322fb0f22eb`**

## Why

The page says today: "We will never sell, rent, or share your personal information with third parties. Period." and "We use cookies to understand how visitors interact with our website so we can make it better. No personal data is sold through these tools."
Tag Manager on every page already loads the Meta Pixel, Google's ads tag and Microsoft Clarity (the container's public
file, version 8). Counsel's read: beside those tags the two sentences are untrue as a visitor would read them.

## 1. The second paragraph loses its last two words

Now: When you book a stay, submit an inquiry, or join our email list, we collect the information you provide — your name, email, phone number, and stay preferences. That's it.

Staged: When you book a stay, submit an inquiry, or join our email list, we collect the information you provide — your name, email, phone number, and stay preferences.

## 2. The never-share paragraph, replaced whole

Now: We use this information for one purpose: to communicate with you about your stay, your experience, and occasional updates from the forest. We will never sell, rent, or share your personal information with third parties. Period.

Staged:

> We use this information to write to you about your stay, your experience, and occasional updates from the forest. We never sell or rent your name, email or phone number, and we never give them to anyone for their own marketing.

## 3. The cookies paragraph, replaced by four

Now: We use cookies to understand how visitors interact with our website so we can make it better. No personal data is sold through these tools.

Staged:

> Our pages use cookies and tags from Meta (Facebook and Instagram), Google and Microsoft, which receive the page you visit, the page you came from, your device and browser, your IP address and their own cookie IDs.
>
> Meta and Google use this to measure our ads and to show you our ads after you visit. Microsoft Clarity records how you scroll and click so we can make the site easier, and Microsoft may also use it for advertising.
>
> These tags are set so they do not send them the name, email or phone number you type into our forms.
>
> To turn off ads based on your visits, use google.com/settings/ads, account.microsoft.com/privacy/ad-settings or optout.aboutads.info, or block cookies in your browser. Microsoft explains its part at privacy.microsoft.com/privacystatement.

The four addresses in the last paragraph open as links (the seat's doing; the words are the addresses themselves).

## 4. One paragraph added after those, ONLY while the quiet pages are on

> Our proposal page, and the page you see after a proposal inquiry, carry none of these tags, so a surprise stays a surprise.

The builder prints it only when `quiet_pages` is on, because without that switch the sentence is untrue.

## 5. The last paragraph, three words changed

Now: "... remove your information entirely ..."   Staged: "... remove the information we hold ..."

## What must be true before this goes on, each his to confirm (none of this prints)

- no guest or inquiry list is ever uploaded to Meta or Google. This rules out the inquiry-seeded lookalike in the Meta plan.
- automatic advanced matching is off in Meta Events Manager; enhanced conversions is off in Google Ads; Clarity masks typed text.
- the quiet-pages switch is on and deployed first (the builder holds the proposal line back until it is).

## What does not change

- Every other sentence on /privacy, the heading, the sign-off.
- The text-message paragraph staged for /privacy at Go 2 is a new paragraph of its own; Counsel: "the words don't conflict."
- No tag is added, moved or removed by this switch. It changes words on one page.

## Not checked by anyone yet (Counsel's own list)

- Whether optout.aboutads.info opts a visitor out of Meta specifically.
- Clarity's default masking; Google's automatic enhanced conversions.
- California's website privacy-policy law, its wiretap law, Georgia's recording law.

To turn it on, Mick names this hash, after the attorney's read.

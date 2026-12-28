# The unified /privacy page · ONE hash page · PROPOSED · for Mick's own yes

Branch `dark/privacy-pixel`. Staged dark: nothing here is live. His order of Sun Dec 27: "Combine Counsel's new
plain-English privacy wording with the Go 2 privacy paragraph and stage the unified update dark for my hash review."
Every new sentence is Counsel's, letter for letter (`docs/briefs/2026-12-27-counsel-privacy-unified.md`, section A).
The seat wrote none.

**The hash: `95b7c64cf0306e2e50f24c2c653bde8da34ef30d9562216ec4539d2e87f04835`**

(The hash of last night's page, 9a4a78cd..., is retired: those words named Microsoft Clarity. It sets nothing.)

## The page as it will read, whole

1. We keep this simple because we believe it should be.

2. When you book a stay, submit an inquiry, or join our email list, we collect the information you provide: your name, email, phone number, and stay preferences.
   ← CHANGED: "That's it." leaves, and the long dash becomes a colon

3. If you type your email at checkout and leave before paying, we keep it with the dates you chose so we can write to you personally about them, and it never joins our email list unless you tick the box.

4. If one of our ads brought you here, your inquiry or booking also keeps that ad's click code, so we can tell which ads bring guests.

5. We use this information to write to you about your stay, your experience, and occasional updates from the forest. We never sell or rent your name, email or phone number, and we never give them to anyone for their own marketing.
   ← NEW, in place of the never-share paragraph

6. If you receive emails from us and decide you'd rather not, every email includes an unsubscribe link that works immediately. No hoops.

7. Our pages use cookies and tags from Meta (Facebook and Instagram) and Google, which receive the page you visit, the page you came from, your device and browser, your IP address and their own cookie IDs.
   ← NEW

8. Meta and Google use this to measure our ads and to show you our ads after you visit.
   ← NEW

9. These tags are set so they do not send them the name, email or phone number you type into our forms.
   ← NEW

10. To turn off ads based on your visits, use google.com/settings/ads for Google or optout.aboutads.info for Meta and other ad companies, or block cookies in your browser.
   ← NEW; the two addresses open as links

11. Our proposal page, and the page you see after a proposal inquiry, carry none of these tags, so a surprise stays a surprise.
   ← NEW; PRINTS ONLY WHILE THE QUIET PAGES ARE ON

12. Text messages. If you tick a box to get texts from us, we use your mobile number only for the texts you chose. We do not share mobile numbers or text message consent with third parties or affiliates for marketing or promotional purposes.
   ← NEW HERE: the Go 2 text-message paragraph, the same letters

13. If you have questions about your privacy or want us to remove the information we hold, email stay@loxleyforest.com or call 706-502-4823. We'll take care of it personally.
   ← CHANGED: "remove the information we hold" was "remove your information entirely"

The heading, the line under it and the sign-off do not change.

## What leaves the page

- "We will never sell, rent, or share your personal information with third parties. Period."
- "We use cookies to understand how visitors interact with our website so we can make it better. No personal data is sold through these tools."
- "That's it."

## Three things that decide WHEN this can go on

1. **Clarity first.** These words name Meta and Google only. They go on only after the Clarity tag is out of Tag
   Manager and published. `scripts/site/check_container.py` reads the container's public file and is red while any tag
   but Meta's and Google's is in it; it is read before this hash is pushed.
2. **The quiet pages before paragraph 11.** The builder prints paragraph 11 only while the quiet pages are on.
3. **A licensed attorney's read**, if he wants it first: Counsel's questions are in the two memos.

## What must be true, each his to confirm in his own accounts (none of this prints)

- No guest or inquiry list is ever uploaded to Meta or Google. That rules out the lookalike audience built from inquiries.
- Automatic advanced matching is off in Meta Events Manager, and enhanced conversions is off in Google Ads.
- The Clarity tag is gone and the container is published before the push.
- The quiet-pages switch is on and deployed before paragraph 11 prints.
- No new tag goes into Tag Manager unless this page changes first.

## The text-message paragraph and the checkout's four hashes

Paragraph 12 is the paragraph staged for /privacy at Go 2, the same letters. Here it rides THIS hash. Nothing in the
checkout branches is changed, so the four checkout hashes (0db0247c, 2806f888, 6f338c6f, 3dbfbaf4) do not move, and
each still carries the same paragraph. Whichever goes on first prints it; the other finds it there and prints it once.
Counsel: it may go on before any text box exists ("If you tick a box" promises nothing until there is a box).

## What does not change

- No tag is added, moved or removed by this switch. It changes words on one page.
- /terms is not touched here; its text-message section still rides Go 2.

To turn it on, Mick names this hash.

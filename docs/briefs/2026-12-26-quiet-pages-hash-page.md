# No tags on /proposals · hash page · staged dark

Branch `dark/privacy-pixel`. Nothing here is live. Your order of Dec 26: "Confirm in the staging diff that the pixel architecture strictly excludes /proposals (zero retargeting on proposal visitors)."

**The hash: `dae2e8599b912a5121e9fbb1a7d9b0f522d91d2b17762778bc27c947e90242a7`**

## What is true today

The site loads one Tag Manager container on every page, and that container fires the Meta Pixel, Microsoft Clarity and Google's tags on every page view. So the pixel loads on /proposals today, and on /success, where a proposal inquiry lands. Which tag fires on which page is set inside the Tag Manager account, in your hands; this repo cannot see or change it.

## What this does, and why it is stronger than a rule in Tag Manager

1. /proposals stops loading Tag Manager at all. No tag in the container, today's or any added later, can run there.
2. The proposal inquiry form lands on a confirmation page of its own, /success-proposal: the same page a general inquiry sees, word for word, with no Tag Manager on it either. The form is unchanged (the same form name and fields reach Netlify and the booking server); only where the browser goes afterwards differs.
3. Both pages tell the browser to send no referrer, so the next page a visitor opens from the menu is not told they came from /proposals.
4. The deploy step that puts Tag Manager back on any page missing it now leaves these two alone, and stops the deploy if either carries it.

## What it costs

- A proposal inquiry is no longer counted as a conversion in Google Ads, and no visit to /proposals is seen by Google Ads, Meta or Clarity. If you ever advertise The Question, those ads would have no conversion count from this page. That is the price of "zero retargeting", and it is yours to weigh.
- Your own booking server's first-party count of visits still runs on these pages; it sends nothing to an advertiser.

## What it does not do

- It does not change what the pixel does on any other page. On /elopements and everywhere else the pixel fires as it does today.
- A visitor who goes from /proposals to another page of the site is seen there as any visitor is. Only the two pages above are quiet.
- Google Fonts are still fetched on these pages (the typefaces); that request goes to Google but carries no advertising tag and, with the referrer line, no page address.

To turn it on, Mick names this hash. No word a visitor reads changes.

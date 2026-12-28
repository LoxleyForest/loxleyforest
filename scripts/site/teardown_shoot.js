#!/usr/bin/env node
/* The teardown's camera (branch dark/teardown, ticket W4): public pages of this site and of the houses it is measured
   against, each as a visitor's phone and desk see them, one screen at a time, with what a first-time visitor meets
   measured on the way. It only reads public pages; it fills no form, clicks nothing and sends nothing.

     node scripts/site/teardown_shoot.js <outdir> name=url [name=url ...]

   Per page: phone 390 x 844 at three device pixels to one (1170 wide, for Mick's phone), screens 1 to 3; desk
   1280 x 900, screens 1 and 2; and <outdir>/facts.json with, per page and width: the seconds to the first picture
   and to the largest thing on the first screen, the page's weight and request count, the words on the first screen,
   its headline, every button or link a thumb can reach there, and the type it is set in. */
'use strict';
const fs = require('fs'), path = require('path'), os = require('os');
let chromium;
for (const p of [process.env.PLAYWRIGHT_CORE, path.join(__dirname, '..', 'logo', 'node_modules', 'playwright-core'), path.join(os.homedir(), 'work/loxleyforest/scripts/logo/node_modules/playwright-core')]) {
  if (!p) continue; try { chromium = require(p).chromium; break; } catch (e) {}
}
const EXE = process.env.CHROME || path.join(os.homedir(), '.cache/ms-playwright/chromium-1243/chrome-linux64/chrome');
const [OUT, ...PAGES] = process.argv.slice(2);
const UA_PHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1';
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const factsFile = path.join(OUT, 'facts.json');
  const facts = fs.existsSync(factsFile) ? JSON.parse(fs.readFileSync(factsFile, 'utf8')) : {};
  const browser = await chromium.launch({ executablePath: EXE });
  for (const spec of PAGES) {
    const name = spec.slice(0, spec.indexOf('=')), url = spec.slice(spec.indexOf('=') + 1);
    for (const kind of ['phone', 'desk']) {
      const ctx = await browser.newContext(kind === 'phone' ? { viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true, userAgent: UA_PHONE }
        : { viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
      const page = await ctx.newPage();
      let bytes = 0, requests = 0;
      page.on('response', async (r) => { requests++; try { const h = r.headers()['content-length']; bytes += h ? +h : (await r.body()).length; } catch (e) {} });
      await page.addInitScript(() => {
        window.__lcp = 0; window.__fcp = 0;
        try { new PerformanceObserver((l) => { l.getEntries().forEach((e) => { window.__lcp = Math.max(window.__lcp, e.startTime); }); }).observe({ type: 'largest-contentful-paint', buffered: true }); } catch (e) {}
        try { new PerformanceObserver((l) => { l.getEntries().forEach((e) => { if (e.name === 'first-contentful-paint') window.__fcp = e.startTime; }); }).observe({ type: 'paint', buffered: true }); } catch (e) {}
      });
      const key = name + '-' + kind;
      try {
        await page.goto(url, { waitUntil: 'load', timeout: 60000 });
        await page.waitForTimeout(4000);
        // A cookie notice is hidden, never answered: nothing is clicked, accepted or refused on anyone's site.
        await page.addStyleTag({ content: '#onetrust-consent-sdk,.onetrust-pc-dark-filter,[id*="cookie-banner"],[class*="cookie-banner"],[aria-label*="cookie" i][role="dialog"]{display:none!important}' }).catch(() => {});
        await page.waitForTimeout(400);
        const f = await page.evaluate(() => {
          const vw = innerWidth, vh = innerHeight;
          const onScreen = (e) => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 4 && r.height > 4 && r.bottom > 0 && r.top < vh && r.right > 0 && r.left < vw && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0.05; };
          const words = [];
          const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
          while (walker.nextNode()) { const t = walker.currentNode.textContent.trim(); const p = walker.currentNode.parentElement; if (t && p && !/^(SCRIPT|STYLE|NOSCRIPT)$/.test(p.tagName) && onScreen(p)) words.push(t.replace(/\s+/g, ' ')); }
          const taps = Array.from(document.querySelectorAll('a[href], button')).filter(onScreen).map((e) => { const r = e.getBoundingClientRect(); return { words: (e.textContent || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 50), w: Math.round(r.width), h: Math.round(r.height), top: Math.round(r.top) }; }).filter((t) => t.words);
          const h1 = document.querySelector('h1');
          const body = getComputedStyle(document.body), hs = h1 ? getComputedStyle(h1) : null;
          const nav = performance.getEntriesByType('navigation')[0] || {};
          return { title: document.title, h1: h1 ? h1.textContent.trim().replace(/\s+/g, ' ') : null, h1_on_first_screen: h1 ? onScreen(h1) : false,
            first_screen_words: words.join(' | ').slice(0, 900), first_screen_word_count: words.join(' ').split(/\s+/).filter(Boolean).length, taps,
            body_font: body.fontFamily.split(',')[0].replace(/["']/g, ''), body_size: body.fontSize, h1_font: hs ? hs.fontFamily.split(',')[0].replace(/["']/g, '') : null, h1_size: hs ? hs.fontSize : null,
            page_height_screens: +(document.documentElement.scrollHeight / vh).toFixed(1), fcp_s: +(window.__fcp / 1000).toFixed(2), lcp_s: +(window.__lcp / 1000).toFixed(2),
            dom_ready_s: +((nav.domContentLoadedEventEnd || 0) / 1000).toFixed(2), load_s: +((nav.loadEventEnd || 0) / 1000).toFixed(2), sideways: document.scrollingElement.scrollWidth > vw + 1 };
        });
        f.url = page.url(); f.weight_mb = +(bytes / 1048576).toFixed(2); f.requests = requests; f.read_at = new Date().toISOString();
        const screens = kind === 'phone' ? 3 : 2;
        for (let i = 1; i <= screens; i++) {
          if (i > 1) { await page.evaluate((n) => window.scrollTo(0, (n - 1) * innerHeight), i); await page.waitForTimeout(1200); }
          await page.screenshot({ path: path.join(OUT, key + '-' + i + '.png') });
        }
        facts[key] = f;
        console.log(key, 'ok', f.lcp_s + 's', f.weight_mb + 'MB');
      } catch (e) { facts[key] = { url, error: String(e.message).slice(0, 200) }; console.log(key, 'FAILED', String(e.message).slice(0, 120)); }
      await ctx.close();
      fs.writeFileSync(factsFile, JSON.stringify(facts, null, 1));
    }
  }
  await browser.close();
})();

/* ============================================================
   THE HOLIDAY BANNER, STAGED (scripts/site/holiday_banner.py; branch
   dark/holiday-banner). Loaded only by a page built with the banner on.

   The page holds an empty, hidden box (#lf-hb) and the banner's three
   words as JSON (#lf-hb-words). This script asks our own booking server
   for the open arrival days:
     GET /v1/your-day/dates?package=<key> -> {dates: [{check_in}, ...]}
                                             (or a bare list of days)
     or, on a page built with the staged 2027 ladder on,
     GET /v1/ladder/dates?package=<key>   -> the same shape (404 while
                                             the engine's switch is off)
   keeps the days inside the window, and ONLY IF there is at least one
   writes the banner: the headline, the dates themselves (the first
   `show`, then "+ N" for the rest, N counted from this answer), and one
   button. The engine down, slow, answering an error or anything
   unexpected, or no open day in the window: the box stays empty and
   hidden. A 404 is the same as down: the engine answers 404 while its
   Invitation switch is off. There is no failure sentence here or in the page: a reader
   that does not run the page must never find one (2026-12-20). No count
   is typed anywhere.
   ============================================================ */
(function () {
  'use strict';
  var box = document.getElementById('lf-hb');
  var api = (document.body.getAttribute('data-lf-api') || '').replace(/\/$/, '');
  var W;
  try { W = JSON.parse(document.getElementById('lf-hb-words').textContent); } catch (e) { return; }
  if (!box || !api || !W || !W.package || !W.start || !W.end || !W.headline || !W.button) return;

  var DAY = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  // "Fri, Feb 12" from "2027-02-12": plain arithmetic on the date's own parts, no time zone in it.
  function label(iso) {
    var p = iso.split('-'), d = new Date(Date.UTC(+p[0], +p[1] - 1, +p[2]));
    return DAY[d.getUTCDay()] + ', ' + MON[d.getUTCMonth()] + ' ' + d.getUTCDate();
  }
  var LONG = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var WD = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  // "Friday, April 30 to Sunday, May 2, 2027" from a Friday: the words /your-day's own button writes, which the
  // engine reads as a stay (js/offer.js fillForm).
  function weekend(iso) {
    var p = iso.split('-'), say = function (k) { var d = new Date(Date.UTC(+p[0], +p[1] - 1, +p[2] + k)); return WD[d.getUTCDay()] + ', ' + LONG[d.getUTCMonth()] + ' ' + d.getUTCDate(); };
    return say(0) + ' to ' + say(2) + ', ' + p[0];
  }
  // A tapped weekend (staged, scripts/site/weekend_strip.py): the form below gets its dates and The Vow, both still the
  // couple's to change, and one line above it says so. Change either and the line goes; type a date and the hidden
  // exact day is cleared, as on /your-day, so their own words are read.
  function choose(iso) {
    var form = document.querySelector('form[name="elopement-inquiry"]');
    if (!form) return;
    var f = function (n) { return form.querySelector('[name="' + n + '"]'); }, date = f('preferred_date'), pkg = f('package'), day = f('check_in');
    if (!date || !pkg) return;
    date.value = weekend(iso); pkg.value = W.package; if (day) day.value = iso;
    pkg.dispatchEvent(new Event('change', { bubbles: true }));
    var said = document.getElementById('lf-hb-said');
    if (!said) {
      said = node('p', 'lf-body'); said.id = 'lf-hb-said'; said.setAttribute('role', 'status'); said.style.cssText = 'margin:0 auto 26px;text-align:center';
      form.parentNode.insertBefore(said, form);
      date.addEventListener('input', function () { if (day) day.value = ''; said.hidden = true; });
      pkg.addEventListener('change', function () { if (pkg.value !== W.package) said.hidden = true; });
    }
    said.textContent = W.chosen.replace('{weekend}', date.value); said.hidden = false;
  }
  function node(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }

  // One read a visitor, not one a page view (the Forge, 2026-12-21: the read is rate limited): the answer is kept
  // in this tab's session for half an hour, the days only. Storage refused or empty: it simply asks.
  // The read is the page's to name (the staged ladder has its own); only one of our two reads is ever asked.
  var PATH = W.path === '/v1/ladder/dates' ? '/v1/ladder/dates' : '/v1/your-day/dates';
  var KEY = 'lf_hb_' + W.package, KEEP = 30 * 60 * 1000;
  function kept() {
    try { var c = JSON.parse(sessionStorage.getItem(KEY) || 'null'); return c && Date.now() - c.at < KEEP && Array.isArray(c.dates) ? c.dates : null; } catch (e) { return null; }
  }
  function keep(dates) { try { sessionStorage.setItem(KEY, JSON.stringify({ at: Date.now(), dates: dates })); } catch (e) {} }
  var ctl = window.AbortController ? new AbortController() : null;
  var timer = setTimeout(function () { if (ctl) ctl.abort(); }, 8000);
  var had = kept();
  // The staged ladder's read answers 404 while the engine's own ladder switch is off (a website-first go). Then, and
  // only then, the banner asks today's read for the open days (W.fallback_path, the read it uses when the ladder is
  // not on the site): dates only, no price, no word. Any other failure: nothing shows, as before.
  function ask(path, pkg) { return fetch(api + path + '?package=' + encodeURIComponent(pkg), ctl ? { signal: ctl.signal } : {}); }
  (had ? Promise.resolve({ dates: had }) : ask(PATH, W.package)
    .then(function (r) {
      if (r.status === 404 && PATH === '/v1/ladder/dates' && W.fallback_path === '/v1/your-day/dates' && W.fallback_package) return ask(W.fallback_path, W.fallback_package);
      return r;
    })
    .then(function (r) { if (!r.ok) throw new Error('no'); return r.json(); })
    .then(function (r) {
      var all = (Array.isArray(r) ? r : (r && r.dates) || [])
        // A weekend (staged, 'fri') is Friday and Saturday nights both: a stay that does not leave two days on is not one.
        .filter(function (d) { return W.only !== 'fri' || !d || typeof d !== 'object' || Date.parse(d.check_out) - Date.parse(d.check_in) === 1728e5; })
        .map(function (d) { return d && typeof d === 'object' ? d.check_in : d; })
        .filter(function (d) { return typeof d === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(d); });
      keep(all);
      return { dates: all };
    }))
    .then(function (r) {
      clearTimeout(timer);
      var today = new Date(); today = today.getFullYear() + '-' + ('0' + (today.getMonth() + 1)).slice(-2) + '-' + ('0' + today.getDate()).slice(-2);
      var seen = {};
      var days = (Array.isArray(r) ? r : (r && r.dates) || [])
        .map(function (d) { return d && typeof d === 'object' ? d.check_in : d; })
        .filter(function (d) { return typeof d === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(d) && d >= W.start && d <= W.end && d > today && !seen[d] && (seen[d] = 1); })
        // His look, one value on the page (scripts/site/holiday_banner.py DAYS): Fridays and Saturdays only.
        // 'fri' (scripts/site/weekend_strip.py, staged): one day to a weekend, its Friday.
        .filter(function (d) { if (W.only !== 'fri-sat' && W.only !== 'fri') return true; var p = d.split('-'), wd = new Date(Date.UTC(+p[0], +p[1] - 1, +p[2])).getUTCDay(); return wd === 5 || (wd === 6 && W.only === 'fri-sat'); })
        .sort();
      if (!days.length) return;
      var show = Math.max(1, +W.show || 6);
      var list = node('ul', W.by === 'month' ? 'lf-hb__months' : 'lf-hb__dates');
      // By month (staged): one line to a month, every day of it, no "+ N".
      if (W.by === 'month') {
        var line = null, last = '';
        days.forEach(function (d) {
          if (d.slice(0, 7) !== last) {
            last = d.slice(0, 7);
            var row = node('li', 'lf-hb__month'); row.appendChild(node('span', 'lf-hb__m', MON[+d.slice(5, 7) - 1]));
            line = node('ul', 'lf-hb__dates'); row.appendChild(line); list.appendChild(row);
          }
          var words = label(d).slice(0, 3) + ' ' + (+d.slice(8)), one = node('li', '', W.chosen ? null : words);
          if (W.chosen) {
            var tap = node('a', '', words); tap.href = W.href; tap.setAttribute('aria-label', weekend(d));
            tap.addEventListener('click', function () { choose(d); });
            one.appendChild(tap);
          }
          one.setAttribute('data-day', d); line.appendChild(one);
        });
        show = days.length;
      } else
      days.slice(0, show).forEach(function (d) { var li = node('li', '', label(d)); li.setAttribute('data-day', d); list.appendChild(li); });
      if (days.length > show) list.appendChild(node('li', 'lf-hb__more', '+ ' + (days.length - show)));
      // The months the title names are the open weekends' own, first to last, so it is true whatever has sold.
      var m0 = LONG[+days[0].slice(5, 7) - 1], m1 = LONG[+days[days.length - 1].slice(5, 7) - 1];
      var title = W.headline.replace('{months}', m0 === m1 ? m0 : m0 + ' to ' + m1);
      var go = node('a', 'lf-btn lf-btn--ghost lf-hb__go', W.button);
      go.href = W.href || '/elopements#inquiry';
      box.textContent = '';
      box.appendChild(node('p', 'lf-hb__h', title));
      if (W.dates_label) box.appendChild(node('p', 'lf-hb__label', W.dates_label));
      box.appendChild(list);
      box.appendChild(go);
      box.setAttribute('aria-label', title);
      box.hidden = false;
    })
    .catch(function () { clearTimeout(timer); });
})();

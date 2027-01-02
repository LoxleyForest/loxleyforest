/* ============================================================
   AN ELOPEMENT PACKAGE OFFER, THE INVITATION, AND YOUR DAY
   One script for three pages that share one design and one set of
   words (scripts/site/pages/offer.py WORDS, in the page's JSON block
   lf-offer-words; while Mick has not approved them, "ready" false,
   every page shows only /book's own "Questions?" line). Loaded after
   js/gatehouse.js, whose helpers it uses (window.Gatehouse: el, api,
   money, long, markdown, mountStripe).

   /elopement/offer#offer=<token>  A MADE OFFER (loxley-rescue
     gatehouse/offers.py; GATEHOUSE-SPEC.md section 16): its nights
     claimed, the agreement to sign, the payment in place.
     POST /v1/offer {token} -> {status: open | booked | expired |
          cancelled, package {key, name, includes[]}, check_in,
          check_out, nights, and, while open: greeting, extras[],
          party, lines[], total_cents, modes [deposit?, full],
          plans, retainer_cents, balance_cents, balance_due,
          check_in_time, expires_at, clearing, agreement {text,
          version, choices[{id, question, options[], default}]},
          and (2026-11-12) note, days}; a bank payment clearing reads
          {status: open, clearing: true} and no more. 404 not found.
     POST /v1/offer/checkout {token, mode, typed_name, accepted:
          true, agreement_version, choices} -> {client_secret, ...};
          409 offer_closed | payment_clearing; 422 agreement_unsigned
          | agreement_changed | agreement_unanswered | mode_not_offered.
     GET  /v1/booked?session_id= -> the stay: reserved or paid (the
          payment succeeded), held (a bank payment clearing).

   /elopement/offer#invite=<token>  THE INVITATION (the Chief's route
     and the table of 2026-11-11; the Forge's rulings of 2026-11-12):
     the couple's page from their first reply, unsigned. It holds
     nothing and the engine keeps no name: the names ride after the #
     (&for=...), as the stay guides' do.
     GET  /v1/invitation?token=&check_in= -> {package, check_in,
          check_out, nights, lines, total_cents, extras, party, modes,
          plans, retainer_cents, balance_cents, balance_due,
          check_in_time, note, days [{date, sunrise, sunset, stops
          [{time | null, title, words, ceremony?}]}], open_dates
          [{check_in, check_out}], hold {mode: "ask" | "hold", hours,
          until}}. No agreement, no expiry. A check_in from open_dates
          reads the same Invitation on that date.
     POST /v1/invitation/ask  {token} -> {asked: true}: one bell to
          Mick, nothing held. The default.
     POST /v1/invitation/hold {token, names} -> {token}: the made
          offer, on Mick's word only; the page moves to it.

   /your-day  THE PUBLIC DOOR (the table's Critic): the same page
     without a name. A visitor picks a package and an arrival day
     and sees their day; the one button fills /elopements' own
     inquiry form on the page and asks Mick. It never holds and takes
     no money.
     GET  /v1/your-day/dates?package= -> {dates: ["YYYY-MM-DD", ...]}
          (or a bare list), the open arrival days under the package's
          rules.
     POST /v1/your-day {package, check_in} -> the Invitation's shape
          with available: true, or {available: false, reason:
          min_nights | taken | no_arrival | not_offered | too_soon,
          open_dates}.

   Everything sent goes to our own booking server and nowhere else:
   never a beacon, never the tag manager. The keys script in the head
   (scripts/site/build_v2.py KEYS_SCRIPT) lifts offer, invite and
   session_id out of the address bar before Tag Manager loads.

   The demos (pages/offer.py DEMO and DEMO_PUBLIC, private pages for
   Mick's read): the words block carries "demo" or "demo_public", an
   invented Invitation, and the page renders it in the engine's
   place, asks the engine nothing and sends nothing. The live pages'
   blocks never carry either.
   ============================================================ */
(function () {
  'use strict';

  var G = window.Gatehouse;
  var root = document.getElementById('eo');
  if (!G || !root) return;
  var el = G.el;
  var API = (root.getAttribute('data-api') || '').replace(/\/$/, '');
  var KEY = root.getAttribute('data-stripe-key') || '';
  var PHONE = (root.getAttribute('data-phone') || '').replace(/\D/g, '');
  var PUBLIC = root.getAttribute('data-mode') === 'public';
  var W = (function () {
    try { var n = document.getElementById('lf-offer-words'); return (n && JSON.parse(n.textContent)) || {}; } catch (e) { return {}; }
  })();
  // THE HOLD, THE 30% AND THE TEXT BOX, STAGED (scripts/site/checkout_hold.py; branch dark/checkout-hold). H is
  // the page's second words block, written only once Mick has approved it by hash (or in the private preview);
  // absent, as on every live page, nothing below changes a thing. The screens show only when the ENGINE sends
  // staged_terms {deposit_pct, hold_cents, hold_hours} and they equal the numbers Counsel's sentences were
  // written for (H.numbers). Staged terms with no words for them, or other numbers: staleTerms(), and the page
  // says only its "Questions?" line, never "Half today" beside a 30% amount. The page computes no amount.
  var H = (function () {
    try { var n = document.getElementById('lf-hold-words'); return (n && JSON.parse(n.textContent)) || null; } catch (e) { return null; }
  })();
  function staged(o) {
    var t = o && o.staged_terms, n = H && H.numbers;
    return !!(t && n && t.deposit_pct === n.deposit_pct && t.hold_cents === n.hold_cents && t.hold_hours === n.hold_hours);
  }
  function staleTerms(o) { return !!(o && o.staged_terms && !staged(o)); }
  // THE PAYMENT PART OF THE AGREEMENT, directly above a Hold button (Counsel, by the Chief, 2026-12-22): the engine's
  // own paragraph, filled from this day's money, read-only, under Counsel's line; and under it, when the engine sends
  // one, the paragraph as it would read a day or two into the hold, under Counsel's heading with the engine's date.
  // Shown only when the engine sends the paragraph WITH its label and the label is, letter for letter, the one
  // approved here; while the label is absent, or any other, nothing of it shows. The heading likewise must be the
  // approved one with a date where {{date}} stands, or the second piece is left out. No word is the page's own.
  function paymentPart(o) {
    if (!H || !H.payment_label || o.payment_paragraph_label !== H.payment_label || typeof o.payment_paragraph !== 'string' || !o.payment_paragraph.trim()) return null;
    var box = el('div', { 'class': 'gh-agreement eo-payterms__box', tabindex: '0', role: 'region', 'aria-labelledby': 'eo-payterms-h' });
    box.appendChild(G.markdown(o.payment_paragraph));
    var kids = [el('p', { 'class': 'eo-sub', id: 'eo-payterms-h', text: H.payment_label }), box];
    return el('section', { 'class': 'eo-part eo-payterms' }, kids.concat(laterPieces(o)));
  }
  // The paragraph as it would read a day or two into the hold: Counsel's heading with the engine's date, then the
  // engine's paragraph. [] unless the engine sends both and the heading is the approved one with a date in it.
  function laterPieces(o) {
    var later = o.payment_paragraph_later, tpl = (H && H.payment_later_heading) || '';
    if (!(later && typeof later.heading === 'string' && typeof later.paragraph === 'string' && later.paragraph.trim() && tpl.indexOf('{{date}}') >= 0)) return [];
    var cut = tpl.split('{{date}}'), hd = later.heading;
    var fits = cut.length === 2 && hd.slice(0, cut[0].length) === cut[0] && hd.slice(hd.length - cut[1].length) === cut[1] && hd.length > cut[0].length + cut[1].length;
    if (!fits) return [];
    var box2 = el('div', { 'class': 'gh-agreement eo-payterms__box', tabindex: '0', role: 'region', 'aria-labelledby': 'eo-payterms-later-h' });
    box2.appendChild(G.markdown(later.paragraph));
    return [el('p', { 'class': 'eo-sub', id: 'eo-payterms-later-h', text: hd }), box2];
  }
  // A MADE OFFER'S HOLD STEP (Counsel, by the Chief, 2026-12-23): the whole agreement already stands there, so no
  // separate payment paragraph. One line above the whole agreement, printed only when the engine sends it
  // (agreement_label) and it is the approved line letter for letter; and below the agreement, above the Hold button,
  // the later paragraph under its heading whenever the engine sends it. No word is the page's own.
  function agreementLabel(o) {
    return H && H.agreement_label && o.agreement_label === H.agreement_label ? el('p', { 'class': 'eo-sub', id: 'eo-ag-label', text: H.agreement_label }) : null;
  }
  function offerLaterPart(o) {
    var kids = laterPieces(o);
    return kids.length ? el('section', { 'class': 'eo-part eo-payterms eo-payterms--later' }, kids) : null;
  }
  // The page's own opening ends "sign at the bottom, and the date is yours." While the Hold is still ahead (a 2027
  // offer whose card is not yet held, or a 2027 Invitation that offers a hold) the bottom is the Hold button, so that
  // one sentence gives way to the Writer's (H.opening_hold, by hash); every other word stays. Once the card is held
  // the sign step is at the bottom and the live sentence stands. An opening Mick wrote himself is never touched.
  function openingFor(o, invite, terms) {
    var own = w('opening');
    if (!terms || !H.opening_hold || !H.opening_was || own.slice(-H.opening_was.length) !== H.opening_was) return own;
    var hs = o.hold || {};
    var ahead = invite ? hs.mode === 'hold' : (typeof hs.state === 'string' && hs.state !== 'authorized' && hs.state !== 'captured' && hs.changed !== true);
    return ahead ? own.slice(0, own.length - H.opening_was.length) + H.opening_hold : own;
  }
  // Counsel's sentences: {{retainer_amount}}, {{balance_amount}}, {{balance_due_date}} filled from what the
  // engine sent, **bold** as <strong>. Text nodes only; nothing is parsed as HTML.
  // THE PAY SCREEN'S LINE, AS THE ENGINE SENDS IT (the Forge's retainer_screen_words, 2026-12-24, on the Chief's
  // ruling). The engine sends the whole text of the block in force for that offer on that day: the retainer screen,
  // its inside-thirty twin, or Counsel's inside-thirty refund words once all four of his blocks are approved there.
  // The page prints it only when it is one of the three staged here, letter for letter. No key (as shipped): the
  // page's own choice, `mine`, exactly as before. A line that is none of the three: no line at all.
  function payLine(o, mine) {
    var sent = o ? o.retainer_screen_words : undefined;
    if (sent === undefined || sent === null) return mine;
    var known = H ? [H.retainer_screen, H.retainer_screen_inside_30, H.retainer_screen_inside_30_parity] : [];
    for (var i = 0; i < known.length; i++) if (known[i] && typeof sent === 'string' && sent && [].concat(known[i]).join(' ') === sent) return known[i];
    return null;
  }
  function rich(sentences, o) {
    var v = { retainer_amount: amt(o.retainer_cents || 0), balance_amount: amt(o.balance_cents || 0),
      balance_due_date: o.balance_due ? G.long(o.balance_due) : '',
      retainer_rest: o.due_today_cents != null ? amt(o.due_today_cents) : '' };
    var text = [].concat(sentences).join(' ').replace(/\{\{(\w+)\}\}/g, function (m, k) { return v[k] != null ? v[k] : ''; });
    return text.split('**').map(function (part, i) { return i % 2 ? el('strong', { text: part }) : part; });
  }
  // The text opt-in box (Twilio: it starts EMPTY, nothing here ever ticks it, it is not required, and it is
  // apart from the agreement's tick). read() is what the post carries.
  function smsBox(o, id) {
    // Held back unless the page's words say the box is on (checkout_hold.py SMS_A): no box, no fine print, no mobile
    // number field, and nothing about texts in any request the page sends.
    if (!H || H.sms_a !== true) return null;
    function one(key, box, fine) {
      var input = el('input', { type: 'checkbox', id: id + '-' + key, name: key });
      var tail = 'Privacy \u00b7 Terms', body = String(fine || '');
      var kids = body.slice(-tail.length) === tail
        ? [body.slice(0, -tail.length), el('a', { href: '/privacy', target: '_blank', rel: 'noopener', text: 'Privacy' }), ' \u00b7 ',
          el('a', { href: '/terms', target: '_blank', rel: 'noopener', text: 'Terms' })] : [body];
      return { input: input, node: el('div', { 'class': 'lf-sms' }, [
        el('label', { 'class': 'lf-sms__box', 'for': input.id }, [input, ' ', el('span', { text: box })]),
        el('p', { 'class': 'lf-sms__fine' }, kids)]) };
    }
    var a = one('sms_opt_in', H.sms_a_box, H.sms_a_disclosure);
    var b = H.sms_b === true && H.sms_b_box ? one('sms_offers', H.sms_b_box, H.sms_b_disclosure) : null;
    var onFile = !!(o && o.sms && o.sms.phone_on_file === true);
    var phone = el('input', { type: 'tel', id: id + '-sms-phone', name: 'sms_phone', autocomplete: 'tel' });
    var phoneRow = el('div', { 'class': 'gh-field lf-sms__phone', hidden: true }, [el('label', { 'for': phone.id, text: H.sms_phone_label }), phone]);
    function sync() { phoneRow.hidden = onFile || !(a.input.checked || (b && b.input.checked)); }
    a.input.addEventListener('change', sync);
    if (b) b.input.addEventListener('change', sync);
    return { node: el('div', { 'class': 'eo-sms' }, [a.node, b && b.node, phoneRow]),
      read: function () {
        var out = { sms_opt_in: a.input.checked === true };
        if (b) out.sms_offers = b.input.checked === true;
        if (!phoneRow.hidden && phone.value.trim()) out.sms_phone = phone.value.trim();
        return out;
      } };
  }
  var DEMO = !PUBLIC && W.demo && typeof W.demo === 'object' ? W.demo : null;
  var DEMO_PUBLIC = PUBLIC && W.demo_public && typeof W.demo_public === 'object' ? W.demo_public : null;
  var keys = window.__ghKeys || {};
  var wait = root.querySelector('[data-eo-wait]');
  var body = root.querySelector('[data-eo-body]');
  var top = { eyebrow: document.querySelector('[data-eo-eyebrow]'), h1: document.querySelector('[data-eo-h1]'),
    lead: document.querySelector('[data-eo-lead]') };

  // The merge values the words may use; filled as the page is read.
  var vars = {};
  // The engine's own words for the Invitation (gatehouse/invite.py: the package file Mick approved by
  // hash sends opening and words {ask_line, hold_line, closed_line}); when sent they win, and the
  // page's own stand in only where the engine sends none (an older engine, a 404 with no body).
  var engineWords = {};
  function w(k, extra) {
    var v = extra ? Object.assign({}, vars, extra) : vars;
    return String(W[k] || '').replace(/\{\{(\w+)\}\}/g, function (m, n) { return v[n] != null ? v[n] : ''; });
  }
  function say(lines) {
    body.hidden = true;
    body.textContent = '';
    wait.hidden = false;
    wait.textContent = [].concat(lines).filter(Boolean).join(' ');
  }
  function show(nodes) {
    wait.hidden = true;
    body.textContent = '';
    nodes.forEach(function (n) { if (n) body.appendChild(n); });
    body.hidden = false;
  }
  // "Friday, December 11 to Sunday, December 13, 2026": the year once when it is one year.
  function dates(a, b) { return (a.slice(0, 4) === b.slice(0, 4) ? G.longNoYear(a) : G.long(a)) + ' to ' + G.long(b); }
  // The names in the link after the # (&for=...), for an Invitation and the demo; never sent.
  function namesInLink() {
    var m = /(?:^|&)for=([^&]*)/.exec(location.hash.replace(/^#/, ''));
    try { return m ? decodeURIComponent(m[1].replace(/\+/g, ' ')).trim().slice(0, 80) : ''; } catch (e) { return ''; }
  }
  function addISO(s, n) { var d = new Date(s + 'T12:00:00Z'); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); }
  function diffISO(a, b) { return Math.round((new Date(b + 'T12:00:00Z') - new Date(a + 'T12:00:00Z')) / 864e5); }

  // Until Mick has approved every word, nothing shows.
  if (W.ready !== true) { say(W.not_ready || ''); return; }

  // ---------------------------------------------------------- the ends
  function ended() { say([engineWords.closed_line || w('expired'), w('questions')]); }
  function failed() { say([w('failure'), w('questions')]); }
  function done(kind, extra) {
    var parts = kind === 'thanks' ? [el('h2', { text: w('thanks_h') }), el('p', { text: w('thanks') })]
      : kind === 'asked' ? [el('h2', { text: w('asked_h') }), el('p', { text: w('asked') })]
      : [el('p', { text: w('clearing') })];
    parts.push(el('p', { 'class': 'eo-call', text: w('questions') }));
    if (extra) parts.push(el('p', { 'class': 'eo-call', text: extra }));
    show([el('div', { 'class': 'eo-done', role: 'status' }, parts)]);
  }
  function stayVars(s) {
    vars.package = s.package || '';
    if (s.check_in && s.check_out) vars.dates = dates(s.check_in, s.check_out);
    if (s.check_in) vars.arrival = G.longNoYear(s.check_in);
    if (s.total_cents != null) vars.total = G.money(s.total_cents);
    if (s.paid_cents != null) vars.today_amount = G.money(s.paid_cents);
    var later = (s.payments || []).filter(function (p) { return p.status === 'scheduled'; })[0];
    if (later) { vars.balance = G.money(later.amount_cents); vars.balance_date = G.long(later.due_on); }
  }

  // ---------------------------------------------------- back from Stripe
  function returned(session) {
    say(w('loading'));
    G.api(API, '/v1/booked?session_id=' + encodeURIComponent(session), null, 20000).then(function (s) {
      stayVars(s);
      if (s.status === 'reserved' || s.status === 'paid') return done('thanks');
      if (s.status === 'held') return done('clearing');
      // Staged: the $750 hold taken on a card; the made offer is theirs to sign for the hold's hours.
      // (The Forge, 2026-12-22: status "hold" with offer_token is a card held and an offer to sign; offer_token with no
      // status is a hold since captured, the stay booked. Either way the offer itself says where it stands.)
      if (H && s.offer_token && (s.status === 'hold' || (s.hold && s.hold.status === 'captured'))) return load(s.offer_token);
      failed();
    }).catch(failed);
  }

  // ------------------------------------------------------- a made offer
  function load(token) {
    say(w('loading'));
    // Whose look it is (the Chief, 2026-12-31): the engine counts the opens of a made offer and keeps the house's apart, by
    // the same mark readInvite reads below. Sent every time, 1 or 0: a read with no mark at all is not counted.
    var house = 0;
    try { house = localStorage.getItem('lf_house') === '1' ? 1 : 0; } catch (e) {}
    G.api(API, '/v1/offer', { token: token, house: house }, 20000).then(function (o) {
      vars.package = o.package && o.package.name || '';
      if (o.check_in && o.check_out) vars.dates = dates(o.check_in, o.check_out);
      if (o.status === 'booked') return done('thanks');
      if (o.status !== 'open') return ended();
      // Staged (the Forge, 2026-12-22): a clearing answer that carries clearing_of is not a bank payment on its
      // way. "card": the charge at signing has no answer yet, so the page says the Writer's line for that (when the
      // approved words carry it) and never the bank sentence. Any other value, or no approved words: no pay button,
      // only the "Questions?" line. No clearing_of at all is a bank payment, exactly as today.
      if (o.clearing && o.clearing_of != null) return say([o.clearing_of === 'card' && H && H.line_payment_unanswered, w('questions')]);
      if (o.clearing) return done('clearing');
      render('offer', token, o);
    }).catch(function (e) {
      if (e && e.status === 404) return ended();
      failed();
    });
  }

  // ----------------------------------------------------- the Invitation
  // A read, on their date or on one of the open dates near it; nothing held, no name kept.
  function readInvite(token, checkIn) {
    say(w('loading'));
    if (DEMO) { render('invite', token, checkIn ? shifted(DEMO, checkIn, DEMO.open_dates) : DEMO); return; }
    // The house's own look at a couple's page (the Chief's route of 2026-12-19; the engine counts the days a couple's page
    // is opened, forge/page-opens): when this browser carries the house's mark (lf_house, kept by the funnel script: set by ?house=1
    // on any page, cleared by ?house=0) the read says house=1, as every funnel step does, and the engine keeps it apart
    // from the couple's own opens. A couple's browser never has the mark, and their read is exactly as before.
    var house = false;
    try { house = localStorage.getItem('lf_house') === '1'; } catch (e) {}
    G.api(API, '/v1/invitation?token=' + encodeURIComponent(token) + (checkIn ? '&check_in=' + encodeURIComponent(checkIn) : '') + (house ? '&house=1' : ''), null, 20000)
      .then(function (o) {
        if (o && o.words && typeof o.words === 'object') engineWords = o.words;
        if (o.status && o.status !== 'open') return ended();
        // Already held (the Forge, 2026-12-04: hold.mode "held", hold.token their offer's): their
        // made offer, the agreement and the payment, not a button.
        if (o.hold && o.hold.mode === 'held' && o.hold.token) return load(o.hold.token);
        render('invite', token, o);
      }).catch(function (e) {
        // 404: unknown, ended or the switch off. 503 invitation_unavailable: the words not ready; no
        // closed_line comes with it, so the page's standing line (the Forge, 2026-12-04).
        if (e && (e.status === 404 || e.status === 503)) return ended();
        failed();
      });
  }
  // A demo's invented stay moved to another day: the same words, its days moved with the dates; the
  // open dates near it are the others in the list.
  function shifted(base, checkIn, openList) {
    var shift = diffISO(base.check_in, checkIn);
    var o = JSON.parse(JSON.stringify(base));
    o.check_in = checkIn;
    o.check_out = addISO(base.check_out, shift);
    if (base.balance_due) o.balance_due = addISO(base.balance_due, shift);
    (o.days || []).forEach(function (d) { if (d.date) d.date = addISO(d.date, shift); });
    var nights = diffISO(base.check_in, base.check_out);
    o.open_dates = (openList || []).map(function (d) { return typeof d === 'string' ? { check_in: d, check_out: addISO(d, nights) } : d; })
      .filter(function (d) { return d.check_in !== checkIn; }).slice(0, 3);
    if (!(openList || []).length) o.open_dates = [];
    return o;
  }

  // The agreement as formatted text (the engine's own words), each of its questions ([[choice:id]])
  // asked in place as a group of choices.
  function agreementBox(ag, answers, labelId) {
    var box = el('div', { 'class': 'gh-agreement', tabindex: '0', role: 'region', 'aria-labelledby': labelId });
    var held = [];
    function flush() { if (held.length) { box.appendChild(G.markdown(held.join('\n'))); held = []; } }
    String(ag.text || '').split('\n').forEach(function (line) {
      var m = /\[\[choice:([\w-]+)\]\]/.exec(line);
      var c = m && (ag.choices || []).filter(function (x) { return x.id === m[1]; })[0];
      if (!c) { held.push(line); return; }
      flush();
      var set = el('fieldset', { 'class': 'eo-choice' }, [el('legend', { text: line.replace(m[0], '').trim() || c.question })]);
      c.options.forEach(function (opt, i) {
        var input = el('input', { type: 'radio', name: 'eo-choice-' + c.id, value: opt, id: 'eo-choice-' + c.id + '-' + i,
          onchange: function () { answers[c.id] = opt; } });
        if (opt === c['default']) { input.checked = true; answers[c.id] = opt; }
        set.appendChild(el('label', { 'for': input.id }, [input, el('span', { text: opt })]));
      });
      box.appendChild(set);
    });
    flush();
    return box;
  }

  // ------------------------------------- the parts the pages share (2026-11-11)
  function part(id, heading, kids) {
    return el('section', { 'class': 'eo-part', 'aria-labelledby': id }, [el('h2', { id: id, text: heading })].concat(kids));
  }
  // The ceremony is the stop the engine flags ceremony: true (the Forge, 2026-11-12: a flag, never
  // the words, which change by hash); its day is the ceremony day, else the second day, else the first.
  function isCeremony(s) { return !!(s && s.ceremony === true); }
  function ceremonyDay(days) {
    var hit = days.filter(function (d) { return (d.stops || []).some(isCeremony); })[0];
    return hit || days[1] || days[0] || null;
  }
  function noteBlock(o) {
    if (!o.note) return null;
    return part('eo-note-h', w('note_h'), [el('div', { 'class': 'eo-note' }, [el('p', { text: o.note })])]);
  }
  function daysBlock(o) {
    var days = o.days || [];
    if (!days.length) return null;
    return part('eo-days-h', w('day_h'), [el('div', { 'class': 'eo-days' }, days.map(function (d) {
      var sun = [d.sunrise ? w('sunrise_label') + ' ' + d.sunrise : '', d.sunset ? w('sunset_label') + ' ' + d.sunset : '']
        .filter(Boolean).join(' · ');
      return el('div', { 'class': 'eo-day' }, [
        el('h3', { 'class': 'eo-day__h', text: d.date ? G.long(d.date) : '' }),
        sun ? el('p', { 'class': 'eo-day__sun', text: sun }) : null,
        el('ol', { 'class': 'eo-stops' }, (d.stops || []).map(function (s) {
          // The ceremony has no clock time (the record has no hour; it is settled together): the
          // day's sunset stands in its place. Another stop without a time shows none.
          var when = s.time || (isCeremony(s) && d.sunset ? w('sunset_label') + ' ' + d.sunset : '');
          return el('li', { 'class': 'eo-stop' }, [
            el('span', { 'class': 'eo-stop__time', text: when }),
            el('span', { 'class': 'eo-stop__title', text: s.title || '' }),
            s.words ? el('p', { 'class': 'eo-stop__words', text: s.words }) : null]);
        }))]);
    }))]);
  }
  function photosBlock(o) {
    var key = o.package && o.package.key || '';
    var t = key && document.querySelector('template[data-eo-photos="' + key + '"]');
    if (!t || !t.content) return null;
    var grid = el('div', { 'class': 'eo-photos' });
    grid.appendChild(t.content.cloneNode(true));
    // Staged (the calm summary's switch): the four photographs load at once, not as each scrolls into view, so a
    // couple scrolling to the price never passes blank blocks.
    if (H && H.polish) Array.prototype.forEach.call(grid.querySelectorAll('img'), function (i) { i.loading = 'eager'; });
    return part('eo-photos-h', w('photos_h'), [grid]);
  }
  // THE CALM SUMMARY, STAGED (scripts/site/checkout_hold.py POLISH; Mick, 2026-12-22). Only when its words are
  // there AND the engine sends summary_lines (its three rows: the package and its price, "Taxes & fees", the
  // total): no heading, those rows, "Total", and the engine's own itemised rows one tap away. An amount is the
  // engine's to the cent; ".00" is left off only when the cents are zero, never rounded. The page adds nothing up:
  // if the last row is not the engine's own total, today's block shows instead.
  function calm(cents) { var m = G.money(cents || 0); return (cents || 0) % 100 === 0 ? m.replace(/\.00$/, '') : m; }
  // The same printer for the pay button and the staged lines beside it, only while the calm summary is on; the
  // agreement's own text is the engine's and is never touched.
  function amt(cents) { return H && H.polish ? calm(cents) : G.money(cents); }
  // The Writer's two lines (a declined card, a payment page already open) are not faults of the couple's: they are
  // drawn as the page's calm note, not in the red of an error (the Chief, 2026-12-22). No word changes. The next
  // press clears it back to an error line's own look.
  function calmNote(node, text) { node.classList.add('eo-note'); node.textContent = text; }
  function calmBlock(o) {
    var P = H && H.polish, rows = (o.summary_lines || []).filter(function (l) { return l && l.label && typeof l.cents === 'number'; });
    if (!P || rows.length < 2 || rows.length !== (o.summary_lines || []).length || rows[rows.length - 1].cents !== o.total_cents) return null;
    var list = el('ul', { 'class': 'eo-price' }, rows.slice(0, -1).map(function (l) {
      return el('li', {}, [el('span', { text: l.label }), el('span', { text: calm(l.cents) })]);
    }));
    var total = el('div', { 'class': 'eo-total' }, [el('span', { 'class': 'eo-total__label', id: 'eo-total-h', text: P.total_label }),
      el('span', { 'class': 'eo-total__sum', text: calm(o.total_cents) })]);
    // The engine's own itemised rows, less any row the summary already shows by the same label and amount (the package).
    var each = (o.lines || []).filter(function (l) { return l && l.label && !rows.some(function (r) { return r.label === l.label && r.cents === l.cents; }); });
    var more = each.length ? el('details', { 'class': 'eo-each' }, [el('summary', { text: P.see_each_tax }),
      el('ul', { 'class': 'eo-price' }, each.map(function (l) { return el('li', {}, [el('span', { text: l.label }), el('span', { text: calm(l.cents || 0) })]); }))]) : null;
    var kids = [list, total, more];
    if (vars.expires) kids.push(el('p', { 'class': 'eo-until', text: w('stands_until') }));
    return el('section', { 'class': 'eo-part', 'aria-labelledby': 'eo-total-h' }, kids);
  }
  function priceBlock(o) {
    var calmed = calmBlock(o);
    if (calmed) return calmed;
    var lines = (o.lines || []).filter(function (l) { return l && l.label; });
    var list = lines.length ? el('ul', { 'class': 'eo-price' }, lines.map(function (l) {
      return el('li', {}, [el('span', { text: l.label }), el('span', { text: G.money(l.cents || 0) })]);
    })) : null;
    var total = el('div', { 'class': 'eo-total' }, [el('span', { 'class': 'eo-total__label', id: 'eo-total-h', text: w('total_label') }),
      el('span', { 'class': 'eo-total__sum', text: vars.total })]);
    // Under the price: the Invitation's own line, or on the public page the Writer's all-in line (2026-12-04).
    var kids = [list, total, el('p', { 'class': 'eo-sub', text: PUBLIC && w('yd_all_in') ? w('yd_all_in') : w('total_sub') })];
    if (vars.expires) kids.push(el('p', { 'class': 'eo-until', text: w('stands_until') }));
    return lines.length ? part('eo-price-h', w('price_h'), kids)
      : el('section', { 'class': 'eo-part', 'aria-labelledby': 'eo-total-h' }, kids.slice(1));
  }
  // The open dates near theirs. On an Invitation or the public page a tap reads the page on that
  // date; on a made offer, whose nights are claimed, a tap composes a text to the house.
  var publicPick = null;
  function openDatesBlock(o, kind, token) {
    var list = (o.open_dates || []).filter(function (d) { return d && d.check_in && d.check_out; });
    if (!list.length) return null;
    var reads = kind !== 'offer';
    return part('eo-dates-h', w('dates_h'), [el('p', { 'class': 'eo-sub', text: w(reads ? 'dates_line' : 'dates_line_offer') }),
      el('ul', { 'class': 'eo-dates-list' }, list.map(function (d) {
        var label = dates(d.check_in, d.check_out);
        if (reads) {
          return el('li', {}, [el('button', { type: 'button', 'class': 'eo-date', text: label,
            onclick: function () {
              if (kind === 'public') { if (publicPick) publicPick(d.check_in); return; }
              readInvite(token, d.check_in); root.scrollIntoView({ block: 'start' });
            } })]);
        }
        var ask = w('dates_ask', { dates: label, our_dates: vars.dates });
        return el('li', {}, [el('a', { 'class': 'eo-date', href: 'sms:' + PHONE + '?&body=' + encodeURIComponent(ask), text: label })]);
      }))]);
  }
  // The public page's button: /elopements' own form on the page, filled in, and the page at it.
  // The Ask carries the stay (the open door, 2026-12-10, spec 1.2, settled with the Forge): preferred_date keeps
  // its words for Mick's eye ("Friday, April 16 to Sunday, April 18, 2027"), which the first reply cannot read,
  // and the hidden check_in carries the stay's own check-in as an ISO date, which it can. Typing in preferred_date
  // by hand after Ask clears check_in, so a date the couple changed is read from their words, as today.
  // THE PICKED DATE RIDES WITH THE COUPLE (2027-01-02, found by the Forge's walk): a couple who picked a date, saw its
  // price and scrolled past the button sent the form below with no date and no package. So the form takes both as soon as
  // the day is shown, and the button does the same and goes there. Both stay theirs to change. Another pick takes back
  // what was carried, unless they have changed it, so a date that turns out not open never stays in the form.
  var carried = null;
  function carry(o) {
    var form = document.querySelector('form[name="elopement-inquiry"]');
    if (!form) return null;
    function set(name, value) { var f = form.querySelector('[name="' + name + '"]'); if (f) f.value = value; }
    set('preferred_date', vars.dates);
    set('check_in', /^\d{4}-\d{2}-\d{2}$/.test(o.check_in || '') ? o.check_in : '');
    var pd = form.querySelector('[name="preferred_date"]');
    if (pd && !pd.hasAttribute('data-clears-check-in')) {
      pd.setAttribute('data-clears-check-in', '');
      pd.addEventListener('input', function () { set('check_in', ''); });
    }
    set('package', o.package && o.package.key || '');
    set('list', '');
    carried = { preferred_date: vars.dates, 'package': o.package && o.package.key || '' };
    return form;
  }
  function uncarry() {
    var form = carried && document.querySelector('form[name="elopement-inquiry"]');
    if (form) ['preferred_date', 'package'].forEach(function (n) {
      var f = form.querySelector('[name="' + n + '"]');
      if (!f || f.value !== carried[n]) return;
      f.value = '';
      var day = n === 'preferred_date' && form.querySelector('[name="check_in"]');
      if (day) day.value = '';
    });
    carried = null;
  }
  function fillForm(o) {
    var form = carry(o);
    if (!form) return;
    var party = form.querySelector('[name="guest_count"]');
    if (party) party.value = 'just-us';
    var sec = document.getElementById('inquiry') || form;
    sec.scrollIntoView({ block: 'start' });
    var names = form.querySelector('[name="names"]');
    if (names) setTimeout(function () { names.focus({ preventScroll: true }); }, 400);
  }

  // ---------------------------------------------------------- the page
  function render(kind, token, o) {
    // THE 2027 TERMS NEED THEIR OWN WORDS (found against the Forge's real engine, 2026-12-22). An answer that carries
    // staged_terms is priced on the 2027 ladder: a 30% retainer, never half. This page's money lines say "Half". The
    // words for the 2027 terms come with the checkout's own block (lf-hold-words, branch dark/checkout-hold); on a
    // page without them, nothing is said about money at all: only the "Questions?" line. Never "Half" beside 30%.
    // A second form, his pick (ladder2027.GUARD_27 'day', the public page only): the day, the engine's own price rows
    // and "Ask for this date" stand as today, and ONE line is left out: the payment-terms line. No word is written.
    var bare27 = !!(o && o.staged_terms && !document.getElementById('lf-hold-words'));
    var invite = kind === 'invite', pub = kind === 'public';
    if (bare27 && !(pub && root.getAttribute('data-guard27') === 'day')) { say([w('questions')]); return; }
    vars.package = o.package && o.package.name || '';
    vars.dates = o.check_in && o.check_out ? dates(o.check_in, o.check_out) : '';
    vars.first_names = invite ? (namesInLink() || (DEMO ? 'The two of you' : '')) : (o.greeting || '');
    vars.arrival = o.check_in ? G.longNoYear(o.check_in) : '';
    vars.check_in_time = o.check_in_time || '';
    vars.total = G.money(o.total_cents || 0);
    vars.retainer = G.money(o.retainer_cents || 0);
    vars.balance = G.money(o.balance_cents || 0);
    vars.balance_date = o.balance_due ? G.long(o.balance_due) : '';
    vars.expires = o.expires_at ? G.long(String(o.expires_at).slice(0, 10)) : '';
    vars.hold_hours = o.hold && o.hold.hours ? String(o.hold.hours) : '';
    var cday = ceremonyDay(o.days || []);
    vars.sunset = cday && cday.sunset || '';
    // (bare27: no approved words at all, and the ladder's guard above has already decided what this page may show.)
    if (staleTerms(o) && !bare27) return failed();
    var terms = staged(o);
    var modes = o.modes || [];
    var mode = modes.indexOf('deposit') >= 0 ? 'deposit' : 'full';
    // Staged: the retainer less a hold already paid is the engine's own figure (due_today_cents), never worked out here.
    // Staged, and the engine offers no retainer (a booking made inside thirty days of arrival): Counsel's twin of the
    // retainer pair stands where the live whole-amount lines did, and today's figure is again the engine's own.
    var inside30 = terms && modes.indexOf('deposit') < 0 && !!H.retainer_screen_inside_30;
    // (With the calm summary on, the pay button and the lines beside it drop ".00" as the summary does: amt().)
    function today() {
      var pr = terms ? amt : G.money;
      if (mode === 'deposit') return pr(terms && o.due_today_cents != null ? o.due_today_cents : o.retainer_cents);
      return pr(inside30 && o.due_today_cents != null ? o.due_today_cents : o.total_cents);
    }
    vars.today_amount = today();

    top.eyebrow.textContent = [vars.package, vars.dates].filter(Boolean).join(' · ');
    if (!pub) {
      top.h1.textContent = w('headline');
      top.lead.textContent = (typeof o.opening === 'string' && o.opening.trim()) || openingFor(o, invite, terms);
      top.lead.hidden = !top.lead.textContent;
    }

    var provided = el('section', { 'class': 'eo-part', 'aria-labelledby': 'eo-day-h' }, [
      el('h2', { id: 'eo-day-h', text: w('package_h') }),
      el('p', { 'class': 'eo-dates', text: vars.dates }),
      vars.sunset ? el('p', { 'class': 'eo-sun', text: w('sunset_line') }) : null,
      el('ul', { 'class': 'eo-list' }, ((o.package || {}).includes || []).map(function (x) { return el('li', { text: x }); }))]);
    var gifts = (o.extras || []).length ? el('section', { 'class': 'eo-part', 'aria-labelledby': 'eo-gifts-h' }, [
      el('h2', { id: 'eo-gifts-h', text: w('extras_h') }),
      el('ul', { 'class': 'eo-list' }, o.extras.map(function (x) { return el('li', { text: x }); }))]) : null;
    var common = [noteBlock(o), daysBlock(o), provided, gifts, photosBlock(o), priceBlock(o)];
    var call = el('p', { 'class': 'eo-call', text: w('questions') });
    // (The ladder branch's guard, merged: a 2027 answer on a public page with no approved checkout words has no payment line at all.)
    // /your-day AND THE INVITATION, a couple who has held nothing (Counsel, 2026-12-22): the engine sends the sentence
    // for the day asked (day_page_words: its day-page block, or the inside-thirty one). The page prints it only when
    // it is, letter for letter, one of the two approved here; anything else, or none (The Falls and The Question,
    // whose agreement the engine cannot fill yet: price only), and the page shows no money line at all. The retainer
    // screen's own pair belongs to the made offer's sign step alone.
    var dayWords = (pub || invite) && terms ? ((o.day_page_words === H.day_page || o.day_page_words === H.day_page_inside_30 || o.day_page_words === H.day_page_inside_30_parity) && o.day_page_words ? el('p', { 'class': 'eo-sub' }, rich(o.day_page_words, o)) : null) : undefined;
    // PRICE ONLY (the Forge, 2026-12-22, on Counsel's ruling): for The Falls and The Question the engine's answer says
    // price_only true and carries no terms at all (no retainer, no balance, no ways to pay). Then no payment line is
    // printed either: never "Half, $0.00" or "Inside thirty days the whole of it..." from an answer with no terms.
    var priceOnly = !!(o && o.price_only === true);
    var plan = bare27 || priceOnly ? null
      : dayWords !== undefined ? dayWords
      : terms && modes.indexOf('deposit') >= 0 ? (payLine(o, H.retainer_screen) ? el('p', { 'class': 'eo-sub' }, rich(payLine(o, H.retainer_screen), o)) : null)
      : inside30 ? (payLine(o, H.retainer_screen_inside_30) ? el('p', { 'class': 'eo-sub' }, rich(payLine(o, H.retainer_screen_inside_30), o)) : null)
      : el('p', { 'class': 'eo-sub', text: w(modes.indexOf('deposit') >= 0 ? 'invite_plan' : 'invite_plan_whole') });

    if (pub) {
      // The public door: how the money would go, the open days near it, and the one button, which
      // fills the form below and asks Mick. Nothing held, nothing charged.
      var askBox = part('eo-ask-h', w('yd_ask_h'), [el('p', { 'class': 'eo-hold', text: w('yd_ask_line') })]);
      var askBtn = el('button', { type: 'button', 'class': 'lf-btn gh-btn--dark', id: 'eo-askbtn', text: w('yd_ask_button'),
        onclick: function () { fillForm(o); } });
      show(common.concat([plan, openDatesBlock(o, 'public', null), askBox, el('section', { 'class': 'eo-part eo-sign', 'aria-label': askBtn.textContent }, [askBtn]), call]));
      carry(o);
      return;
    }

    if (invite) {
      // The Invitation's foot: how the money goes once Mick sends the agreement, the open dates,
      // and one button: Ask (nothing held) or, on Mick's word, Hold.
      var holding = !!(o.hold && o.hold.mode === 'hold');
      var footKey = holding ? 'hold_line' : 'ask_line';
      // Staged: a hold on a card. Counsel's sentences 1 and 2 stand in place of the hold line, and the text box under them.
      var paidHold = holding && terms;
      var sms = paidHold ? smsBox(o, 'eo-hold') : null;
      var holdPay = paidHold ? el('div', { 'class': 'eo-pay', id: 'eo-pay', tabindex: '-1' }) : null;
      var foot = part(holding ? 'eo-hold-h' : 'eo-ask-h', w(holding ? 'hold_h' : 'ask_h'),
        [paidHold ? el('p', { 'class': 'eo-hold' }, rich(H.hold_screen, o))
          : el('p', { 'class': 'eo-hold', text: (o.words && typeof o.words[footKey] === 'string' && o.words[footKey].trim()) || w(footKey) }),
        sms && sms.node]);
      var err = el('p', { 'class': 'gh-error', id: 'eo-error', role: 'alert' });
      var btn = el('button', { type: 'button', 'class': 'lf-btn gh-btn--dark', id: 'eo-askbtn', text: w(holding ? 'hold_button' : 'ask_button') });
      var act = el('section', { 'class': 'eo-part eo-sign', 'aria-label': btn.textContent }, [err, btn]);
      var payPart = paidHold ? paymentPart(o) : null;      // above the Hold button on a Hold Invitation (never the Ask kind)
      show(common.concat([plan, openDatesBlock(o, 'invite', token), payPart, foot, act, holdPay, call]));
      btn.addEventListener('click', function () {
        err.textContent = '';
        // The demo sends nothing, holds nothing and charges nothing.
        if (DEMO) { done('asked', String(o.demo_line || '')); return; }
        btn.disabled = true;
        var holdBody = { token: token, names: vars.first_names };
        if (sms) Object.assign(holdBody, sms.read());
        var req = holding ? G.api(API, '/v1/invitation/hold', holdBody, 30000)
          : G.api(API, '/v1/invitation/ask', { token: token }, 30000);
        req.then(function (r) {
          // Staged: the engine answers a hold on a card with Stripe's secret; the card step opens in place.
          if (paidHold && r && r.client_secret) {
            [payPart, foot, act].forEach(function (n) { if (n) { n.hidden = true; n.style.display = 'none'; } });   // as on the offer's own Hold step
            return G.mountStripe(KEY, r.client_secret, '#eo-pay').then(function () {
              holdPay.focus({ preventScroll: true }); holdPay.scrollIntoView({ block: 'start' });
            });
          }
          if (holding) { if (r && r.token) return load(r.token); return failed(); }
          if (r && r.asked) return done('asked');
          failed();
        }).catch(function (e) {
          btn.disabled = false;
          [payPart, foot, act].forEach(function (n) { if (n) { n.hidden = false; n.style.display = ''; } });   // as on the offer's own Hold step
          if (e && e.status === 404) return ended();
          // A hold refused (409: taken, not_open, too_soon, balance_date, not_held, held_before; the
          // Forge, 2026-12-04): the Invitation read again, and the engine's mode now decides the foot
          // (Ask, with the open dates near theirs) so the page never says a hold it cannot make.
          if (e && e.status === 409) { readInvite(token); root.scrollIntoView({ block: 'start' }); return; }
          err.textContent = [w('failure'), w('questions')].join(' ');
          err.scrollIntoView({ block: 'center' });
        });
      });
      return;
    }

    // Staged (the engine's F16): a made offer whose $750 is not yet held on a card (hold.state none, paying,
    // failed or released) shows the Hold step in place of the sign step: the live heading and button, Counsel's
    // hold pair, then Stripe's page for the hold, mounted in place. Back from Stripe, /v1/booked says "hold" and
    // the offer is read again, held, with the sign step.
    var hs = terms && o.hold && typeof o.hold.state === 'string' ? o.hold.state : null;
    // "captured" on an offer still open should never be (the Forge, 2026-12-22: the $750 is taken only after the
    // rest is paid, and then the offer is booked). If it ever is, money is already taken: no pay button, no Hold;
    // the page says only its "Questions?" line.
    if (hs === 'captured') { say([w('questions')]); return; }
    // hold.changed (the Forge's ruling, 2026-12-22): the card is held for an amount that no longer fits this offer's
    // money, which only an offer priced by hand can reach. Neither signing nor a new Hold can mend it; it is Mick's
    // to settle by hand. No sign step, no Hold step: only the "Questions?" line.
    if (terms && o.hold && o.hold.changed === true) { say([w('questions')]); return; }
    if (hs && hs !== 'authorized') {
      var hErr = el('p', { 'class': 'gh-error', id: 'eo-error', role: 'alert' });
      var hBtn = el('button', { type: 'button', 'class': 'lf-btn gh-btn--dark', id: 'eo-holdbtn', text: w('hold_button') });
      var hFoot = part('eo-hold-h', w('hold_h'), [el('p', { 'class': 'eo-hold' }, rich(H.hold_screen, o))]);
      var hAct = el('section', { 'class': 'eo-part eo-sign', 'aria-label': hBtn.textContent }, [hErr, hBtn]);
      var hPay = el('div', { 'class': 'eo-pay', id: 'eo-pay', tabindex: '-1' });
      // The agreement, one step earlier (Counsel, by the Chief, 2026-12-22): the engine's own text in the sign step's
      // box, above the Hold button, so a couple can read what they will sign before a card is held. READ-ONLY here:
      // each question the agreement asks ([[choice:id]]) is left out, since the sign step asks it once and an answer
      // given twice, the first thrown away, would confuse. No line stands above it (the sign step's "Last, the
      // agreement..." is not last here); the box is named by the agreement's own first heading. No word is written.
      var hAg = null;
      if (o.agreement && o.agreement.text) {
        var plainText = String(o.agreement.text).split('\n').filter(function (line) { return !/\[\[choice:[\w-]+\]\]/.test(line); }).join('\n');
        var hBox = agreementBox({ text: plainText, choices: [] }, {}, 'eo-ag-title');
        var hTitle = hBox.querySelector('h1, h2, h3');
        if (hTitle) hTitle.id = 'eo-ag-title'; else hBox.removeAttribute('aria-labelledby');
        var hLabel = agreementLabel(o);                 // Counsel's one line over the whole agreement, or nothing
        hAg = el('section', { 'class': 'eo-part' }, hLabel ? [hLabel, hBox] : [hBox]);
      }
      var hPart = offerLaterPart(o);                    // below the whole agreement, directly above this step's Hold button
      show(common.concat([openDatesBlock(o, 'offer', token), hAg, hPart, hFoot, hAct, hPay, call]));
      hBtn.addEventListener('click', function () {
        hErr.textContent = ''; hErr.classList.remove('eo-note');
        hBtn.disabled = true;
        G.api(API, '/v1/offer/hold', { token: token }, 30000).then(function (r) {
          if (r && r.client_secret) {
            // Taken off the screen in fact: the stylesheet's display on these sections outranks the hidden attribute
            // (found against a running engine, 2026-12-22), and the Hold button must not sit above the card form.
            [hAg, hPart, hFoot, hAct].forEach(function (n) { if (n) { n.hidden = true; n.style.display = 'none'; } });
            return G.mountStripe(KEY, r.client_secret, '#eo-pay').then(function () {
              hPay.focus({ preventScroll: true }); hPay.scrollIntoView({ block: 'start' });
            });
          }
          // No page to open: the card is already held (or the engine says so), so the offer is read again.
          return load(token);
        }).catch(function (e) {
          // The card form could not open: the step comes back, so its error line is on the screen (2026-12-30).
          [hAg, hPart, hFoot, hAct].forEach(function (n) { if (n) { n.hidden = false; n.style.display = ''; } });
          var code = e && e.body && e.body.error;
          if (code === 'offer_closed' || (e && e.status === 404)) return ended();
          // rest_page_open: a payment page for this stay is still open, so pressing again cannot help yet.
          hBtn.disabled = false;
          // The Writer's line for it (after Counsel's read), when the approved words carry it: they may try again here later.
          if (code === 'rest_page_open' && H.line_rest_page_open) { calmNote(hErr, H.line_rest_page_open); return; }
          if (code === 'rest_page_open') { hBtn.disabled = true; hErr.textContent = w('questions'); return; }
          hErr.textContent = [w('failure'), w('questions')].join(' ');
          hErr.scrollIntoView({ block: 'center' });
        });
      });
      return;
    }

    // A made offer: the ways to pay, the agreement, the signature, the payment.
    var payBtn = el('button', { type: 'button', 'class': 'lf-btn gh-btn--dark', id: 'eo-paybtn' });
    function label() { vars.today_amount = today(); payBtn.textContent = w('pay'); }
    var wayLines = [];
    var ways = el('fieldset', { 'class': 'eo-ways', 'aria-labelledby': 'eo-total-h' }, modes.map(function (m) {
      var input = el('input', { type: 'radio', name: 'eo-way', value: m, id: 'eo-way-' + m,
        onchange: function () { mode = m; label(); } });
      if (m === mode) input.checked = true;
      var line = el('span', { 'class': 'eo-way__line' });
      wayLines.push([m, line]);
      return el('label', { 'class': 'eo-way', 'for': input.id }, [input,
        el('span', { 'class': 'eo-way__label', text: m === 'deposit' && terms ? H.retainer_label : w(m === 'deposit' ? 'half_label' : 'whole_label') }), line]);
    }));
    // Each way's own line names its own amount today.
    wayLines.forEach(function (pair) {
      var keep = mode; mode = pair[0]; vars.today_amount = today();
      if (pair[0] === 'deposit' && terms) pair[1].replaceChildren.apply(pair[1], payLine(o, H.retainer_screen) ? rich(payLine(o, H.retainer_screen), o) : []);
      else if (pair[0] === 'full' && inside30) pair[1].replaceChildren.apply(pair[1], payLine(o, H.retainer_screen_inside_30) ? rich(payLine(o, H.retainer_screen_inside_30), o) : []);
      else pair[1].textContent = w(pair[0] === 'deposit' ? 'half_line' : 'whole_line');
      mode = keep;
    });
    label();

    var answers = {};
    var lead = el('p', { 'class': 'eo-lead-in', id: 'eo-ag-h', text: w('agreement_lead') });
    var box = agreementBox(o.agreement || {}, answers, 'eo-ag-h');
    var agreement = el('section', { 'class': 'eo-part', 'aria-labelledby': 'eo-ag-h' }, [lead, box]);

    var name = el('input', { id: 'eo-name', name: 'name', type: 'text', autocomplete: 'name', autocapitalize: 'words', required: true });
    var tick = el('input', { id: 'eo-tick', type: 'checkbox', required: true });
    var error = el('p', { 'class': 'gh-error', id: 'eo-error', role: 'alert' });
    // Staged: the text box, its own box under the agreement's tick; never read by the checks below.
    var offerSms = terms ? smsBox(o, 'eo') : null;
    var sign = el('section', { 'class': 'eo-part eo-sign', 'aria-label': w('sign_label') }, [
      el('div', { 'class': 'gh-field' }, [el('label', { 'for': 'eo-name', text: w('sign_label') }), name]),
      el('label', { 'class': 'gh-agree', 'for': 'eo-tick' }, [tick, el('span', { text: w('tick') })]),
      offerSms && offerSms.node, error, payBtn]);
    var pay = el('div', { 'class': 'eo-pay', id: 'eo-pay', tabindex: '-1' });
    show(common.concat([openDatesBlock(o, 'offer', token), ways, agreement, sign, pay, call]));

    payBtn.addEventListener('click', function () {
      var typed = name.value.trim();
      var choices = (o.agreement && o.agreement.choices) || [];
      var missing = typed.replace(/[^A-Za-zÀ-ɏ]/g, '').length < 2 ? name
        : !tick.checked ? tick
        : choices.some(function (c) { return !answers[c.id]; }) ? box : null;
      if (missing) { error.textContent = w(choices.length ? 'need_sign' : 'need_sign_plain'); missing.focus(); return; }
      error.textContent = ''; error.classList.remove('eo-note');
      payBtn.disabled = true;
      var sent = { token: token, mode: mode, typed_name: typed, accepted: true,
        agreement_version: o.agreement.version, choices: answers };
      if (offerSms) Object.assign(sent, offerSms.read());
      G.api(API, '/v1/offer/checkout', sent, 30000).then(function (r) {
        // Staged (the engine's F16): the rest went on the card already held. Booked: the live end. Not yet
        // booked and no page to open: the offer is read again and says where it stands. Never a card form
        // mounted on nothing.
        if (terms && r && !r.client_secret) return r.confirmed === true ? done('thanks') : load(token);
        [ways, agreement, sign].forEach(function (n) { n.hidden = true; });
        return G.mountStripe(KEY, r.client_secret, '#eo-pay').then(function () {
          pay.focus({ preventScroll: true });
          pay.scrollIntoView({ block: 'start' });
        });
      }).catch(function (e) {
        payBtn.disabled = false;
        [ways, agreement, sign].forEach(function (n) { n.hidden = false; });
        var code = e && e.body && e.body.error;
        if (code === 'payment_clearing') return done('clearing');
        if (code === 'offer_closed' || (e && e.status === 404)) return ended();
        if (code === 'agreement_changed') return load(token);
        // Staged (the engine's F16). The card is not held, or its hold no longer fits today's money: the offer
        // is read again and shows the Hold step. We do not know whether the charge went through: the couple must
        // not pay again, so the sign step is taken away and the page says the Writer's line for it (after Counsel's
        // read, from the approved words) with its "Questions?" line.
        if (terms && code === 'hold_changed') { say([w('questions')]); return; }      // as hold.changed above: no loop
        if (terms && code === 'hold_needed') return load(token);
        if (terms && code === 'payment_unanswered') { say([H.line_payment_unanswered, w('questions')]); return; }
        // Declined: nothing was taken and the hold stands; the Writer's line says so, and the button works again.
        if (terms && code === 'card_declined' && H.line_card_declined) { calmNote(error, H.line_card_declined); return; }
        error.textContent = [w('failure'), w('questions')].join(' ');
      });
    });
  }

  // ------------------------------------------------------ the public door
  function publicPage() {
    var PK = (function () { try { var n = document.getElementById('lf-yd-packages'); return (n && JSON.parse(n.textContent)) || []; } catch (e) { return []; } })();
    var pickBox = root.querySelector('[data-yd-pick]');
    var pkg = PK[0] && PK[0].key || '', open = [], month = null, picked = null, turn = 0;   // turn: only the last pick's answer is shown or carried
    top.eyebrow.textContent = w('yd_eyebrow');
    top.h1.textContent = w('yd_h1');
    top.lead.textContent = w('yd_lead');
    top.lead.hidden = false;
    var fe = document.querySelector('[data-yd-form-eyebrow]'), fh = document.querySelector('[data-yd-form-h]'), fl = document.querySelector('[data-yd-form-lead]');
    if (fe) fe.textContent = w('yd_ask_h');
    if (fh) fh.textContent = w('yd_form_h');
    if (fl) { fl.textContent = w('yd_form_lead'); fl.hidden = false; }
    // The demo's form posts nowhere: a submit shows the ribbon's words.
    var form = document.querySelector('form[name="elopement-inquiry"]');
    if (DEMO_PUBLIC && form && form.hasAttribute('data-demo-form')) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var p = form.querySelector('.gh-error') || form.appendChild(el('p', { 'class': 'gh-error', role: 'alert' }));
        p.textContent = String(DEMO_PUBLIC.demo_line || '');
      });
    }

    function loadDates() {
      open = []; picked = null; month = null; turn++; uncarry();
      body.hidden = true; body.textContent = '';
      wait.hidden = false; wait.textContent = w('yd_dates_loading');
      // The 2027 ladder, STAGED (scripts/site/ladder2027.py; branch dark/ladder-2027-pages): a package row that names
      // the Forge's staged read is asked there, GET /v1/ladder/dates?package= (the same shape; loxley-rescue
      // dark/ladder-2027-days). That read answers 404 while the engine's own ladder switch is off, which is no fault
      // to tell a couple about: it is read as no open days. No live row names it, so the live page asks as before.
      var row = PK.filter(function (p) { return p.key === pkg; })[0] || {};
      var stagedRead = row.dates === '/v1/ladder/dates';
      var got = DEMO_PUBLIC ? Promise.resolve({ dates: (DEMO_PUBLIC.open || {})[pkg] || [] })
        : G.api(API, (stagedRead ? '/v1/ladder/dates' : '/v1/your-day/dates') + '?package=' + encodeURIComponent(pkg), null, 20000)
          .catch(function (e) { if (stagedRead && e && e.status === 404) return { dates: [] }; throw e; });
      got.then(function (r) {
        // The engine answers {package, from, to, dates: [{check_in, check_out}]} (gatehouse/your_day.py, live 2026-12-05);
        // a bare list of ISO days is read the same way.
        open = (Array.isArray(r) ? r : (r && r.dates) || []).map(function (d) { return d && typeof d === 'object' ? d.check_in : d; })
          .filter(function (d) { return typeof d === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(d); }).sort();
        month = open.length ? open[0].slice(0, 7) : null;
        wait.hidden = true; wait.textContent = '';
        if (!open.length) { wait.hidden = false; wait.textContent = w('yd_no_dates'); }
        drawPick();
      }).catch(function () {
        wait.hidden = false; wait.textContent = [w('failure'), w('questions')].join(' ');
        drawPick();
      });
    }
    function drawPick() {
      pickBox.textContent = '';
      var pk = el('fieldset', { 'class': 'yd-pkgs' }, [el('legend', { 'class': 'yd-pick__h', text: w('yd_package_h') })].concat(PK.map(function (p) {
        var input = el('input', { type: 'radio', name: 'yd-pkg', value: p.key, id: 'yd-pkg-' + p.key,
          onchange: function () { pkg = p.key; loadDates(); } });
        if (p.key === pkg) input.checked = true;
        return el('label', { 'class': 'yd-pkg', 'for': input.id }, [input, el('span', { 'class': 'yd-pkg__name', text: p.name }),
          el('span', { 'class': 'yd-pkg__price', text: p.price || '' })]);
      })));
      var falls = el('p', { 'class': 'yd-note', text: w('yd_falls_note') });
      var cal = el('div', { 'class': 'yd-cal' }, [el('h2', { 'class': 'yd-pick__h', text: w('yd_date_h') }),
        month ? calendar() : null, el('p', { 'class': 'yd-note', text: month ? w('yd_date_hint') : '' })]);
      pickBox.appendChild(el('div', { 'class': 'yd-pick__pkg' }, [pk, falls]));
      pickBox.appendChild(cal);
    }
    // One month of open arrival days, in the booking calendar's own clothes (css/gatehouse.css).
    function calendar() {
      var y = +month.slice(0, 4), m = +month.slice(5, 7) - 1;
      var first = new Date(y, m, 1), label = first.toLocaleDateString('en-US', { month: 'long', year: 'numeric' });
      var seen = {}; open.forEach(function (d) { seen[d.slice(0, 7)] = 1; });
      var months = Object.keys(seen).sort(), i = months.indexOf(month);
      var nav = el('div', { 'class': 'gh-nav' }, [
        el('button', { type: 'button', 'class': 'gh-arrow', 'aria-label': 'Earlier months', text: '‹', disabled: i <= 0 ? 'disabled' : null,
          onclick: function () { month = months[i - 1]; drawPick(); } }),
        el('span', { 'class': 'gh-hint', text: label }),
        el('button', { type: 'button', 'class': 'gh-arrow', 'aria-label': 'Later months', text: '›', disabled: i >= months.length - 1 ? 'disabled' : null,
          onclick: function () { month = months[i + 1]; drawPick(); } })]);
      var g = el('div', { 'class': 'gh-grid', role: 'group', 'aria-label': label });
      ['S', 'M', 'T', 'W', 'T', 'F', 'S'].forEach(function (x) { g.appendChild(el('span', { 'class': 'gh-dow', 'aria-hidden': 'true', text: x })); });
      for (var k = 0, lead = first.getDay(); k < lead; k++) g.appendChild(el('span', { 'class': 'gh-pad' }));
      for (var d = 1, days = new Date(y, m + 1, 0).getDate(); d <= days; d++) {
        var day = month + '-' + (d < 10 ? '0' + d : d), ok = open.indexOf(day) >= 0;
        g.appendChild(el('button', { type: 'button', 'class': 'gh-day' + (ok ? '' : ' gh-day--taken') + (day === picked ? ' gh-day--edge' : ''),
          'data-day': day, 'aria-pressed': day === picked ? 'true' : 'false', disabled: ok ? null : 'disabled',
          onclick: (function (x) { return function () { pick(x); }; })(day) },
          [el('span', { 'class': 'gh-num', text: String(d) }), el('span', { 'class': 'gh-sr', text: ' ' + G.long(day) + (ok ? '' : ', not open') })]));
      }
      return el('div', { 'class': 'gh-calendar' }, [nav, el('div', { 'class': 'gh-months' }, [el('div', { 'class': 'gh-month' }, [g])])]);
    }
    function pick(day) {
      picked = day;
      var mine = ++turn; uncarry();
      if (day.slice(0, 7) !== month && open.indexOf(day) >= 0) month = day.slice(0, 7);
      drawPick();
      say(w('loading'));
      var got = DEMO_PUBLIC ? Promise.resolve(shifted((DEMO_PUBLIC.days || {})[pkg] || {}, day, (DEMO_PUBLIC.open || {})[pkg] || []))
        // A staged row (the 2027 ladder) says so to the engine, which answers the 2027 ladder's money only to a page
        // that sends ladder "2027" (the Forge's F16, 2026-12-22); a live row sends what it always has.
        : G.api(API, '/v1/your-day', (PK.filter(function (p) { return p.key === pkg; })[0] || {}).dates === '/v1/ladder/dates'
          ? { package: pkg, check_in: day, ladder: '2027' } : { package: pkg, check_in: day }, 20000);
      got.then(function (o) {
        if (mine !== turn) return;
        if (!o || o.available === false) {
          var why = o && o.reason === 'too_soon' ? w('yd_too_soon') : w('yd_not_open');
          show([el('p', { 'class': 'eo-lead-in', role: 'alert', text: why }), openDatesBlock(o || {}, 'public', null), el('p', { 'class': 'eo-call', text: w('questions') })]);
          return;
        }
        render('public', null, o);
        body.scrollIntoView({ block: 'start' });
      }).catch(function (e) {
        if (mine !== turn) return;
        if (e && e.status === 404) { say([w('yd_not_open'), w('questions')]); return; }
        failed();
      });
    }
    publicPick = pick;
    loadDates();
  }

  if (PUBLIC) { publicPage(); return; }
  // The demo: the invented Invitation in the engine's place.
  if (DEMO) { readInvite('demo'); return; }
  // No offer, no invitation and no payment in the address: there is nothing to try again, so the
  // page stands closed, as it does when the words are not the approved ones (/book's own line).
  if (keys.session_id) returned(keys.session_id);
  else if (keys.offer) load(keys.offer);
  else if (keys.invite) readInvite(keys.invite);
  else say(W.not_ready || '');
})();

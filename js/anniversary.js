/* ============================================================
   /anniversary: a founding couple's yearly night (loxley-rescue GATEHOUSE-SPEC 40;
   pages/anniversary.py). The token rides the fragment and the head's keys script
   lifts it before anything loads (window.__ghKeys.token), as /manage.

   The words are the Writer's by Mick's hash, read from the page's own block
   (lf-anniversary-words); while "ready" is false the page shows /book's line and
   asks the engine nothing. The lines approved on /book already (the fields, the
   ways to pay, the agreement, the validation) come in the block's "reused".

   The engine (the Forge's contract, 2026-12-05):
     GET  /v1/anniversary?token=   held | offered_other, 404 for everything else
     GET  /v1/agreement            the stay agreement, as /book reads it
     POST /v1/anniversary/claim    {token, mode, guests, dogs, agreement_version,
                                    typed_name} -> /book's checkout shape; Stripe's
                                    embedded checkout mounts in place
   Everything sent goes to our own booking server and nowhere else.
   ============================================================ */
(function () {
  var root = document.getElementById('an');
  var G = window.Gatehouse;
  if (!G || !root) return;
  var el = G.el, money = G.money, long = G.long;
  var API = (root.getAttribute('data-api') || '').replace(/\/$/, '');
  var KEY = root.getAttribute('data-stripe-key') || '';
  var W = (function () {
    try { var n = document.getElementById('lf-anniversary-words'); return (n && JSON.parse(n.textContent)) || {}; } catch (e) { return {}; }
  })();
  var R = W.reused || {};
  var keys = window.__ghKeys || {};
  var wait = root.querySelector('[data-an-wait]');
  var body = root.querySelector('[data-an-body]');
  var top = { eyebrow: document.querySelector('[data-an-eyebrow]'), h1: document.querySelector('[data-an-h1]'), lead: document.querySelector('[data-an-lead]') };

  // The merge values the words may use; filled as the night is read.
  var vars = {};
  function fill(s, extra) {
    var v = extra ? Object.assign({}, vars, extra) : vars;
    return String(s || '').replace(/\{\{(\w+)\}\}/g, function (m, k) { return v[k] !== undefined && v[k] !== '' ? v[k] : m; });
  }
  function w(k, extra) { return fill(W[k], extra); }
  function r(k, extra) { return fill(R[k], extra); }
  function say(lines) {
    body.hidden = true;
    body.textContent = '';
    wait.textContent = [].concat(lines).filter(Boolean).join(' ');
    wait.hidden = false;
  }
  function show(nodes) {
    wait.hidden = true;
    wait.textContent = '';
    body.textContent = '';
    nodes.forEach(function (n) { if (n) body.appendChild(n); });
    body.hidden = false;
  }

  // Until Mick has approved every word, nothing shows.
  if (W.ready !== true) { say(W.not_ready || ''); return; }
  if (W.title) document.title = W.title;

  function closed() { say([w('closed')]); }
  function failed() { say([r('failure'), r('questions')]); }

  var token = keys.token || '';
  if (!token) { closed(); return; }

  // ------------------------------------------------------------ the read
  var agreement = null;
  function readAgreement() {
    return G.api(API, '/v1/agreement', null, 20000).then(function (ag) { agreement = ag && ag.text ? ag : null; return agreement; })
      .catch(function () { agreement = null; return null; });
  }
  say(r('loading'));
  var first = readAgreement();
  G.api(API, '/v1/anniversary?token=' + encodeURIComponent(token), null, 20000).then(function (a) {
    return first.then(function () { render(a); });
  }).catch(function (e) {
    if (e && e.status === 404) return closed();
    failed();
  });

  // The amount due today for a way to pay. The engine's own per-mode summary when it sends one (asked of
  // the Forge, 2026-12-05); the whole total for "full"; for "deposit" the engine's deposit_cents, else
  // half, the site's own rule, until the engine says.
  function dueFor(a, mode) {
    var s = a.summary && a.summary[mode];
    if (s && typeof s.today_cents === 'number') return { today_cents: s.today_cents, balance_cents: s.balance_cents || 0, balance_on: s.balance_on || '' };
    var total = a.total_cents || 0;
    if (mode !== 'deposit') return { today_cents: total, balance_cents: 0, balance_on: '' };
    var dep = typeof a.deposit_cents === 'number' ? a.deposit_cents : Math.round(total / 2);
    return { today_cents: dep, balance_cents: total - dep, balance_on: a.balance_due || '' };
  }

  // ------------------------------------------------------------ the page
  function render(a) {
    var offered = a.state === 'offered_other';
    vars = {
      night_long: a.night ? long(a.night) : '',
      check_out_long: a.check_out ? long(a.check_out) : '',
      year: a.year ? String(a.year) : '',
      year_word: a.year_word ? String(a.year_word) : '',   // "first" to "fifth", the engine's (79c04bd)
      price: money(a.price_cents || 0),
      all_in: money(a.total_cents || 0),
      last_day_long: a.last_day ? long(a.last_day) : ''
    };
    var modes = (a.modes && a.modes.length ? a.modes : ['full']).filter(function (m) { return m === 'deposit' || m === 'full'; });
    if (!modes.length) modes = ['full'];
    var mode = modes.indexOf('deposit') >= 0 ? 'deposit' : 'full';
    function today() {
      var s = dueFor(a, mode);
      vars.today_amount = money(s.today_cents);
      vars.balance = s.balance_cents ? money(s.balance_cents) : '';
      vars.balance_date = s.balance_on ? long(s.balance_on) : '';
      return s;
    }
    today();

    top.eyebrow.textContent = vars.night_long;
    top.h1.textContent = w(offered ? 'offered_h1' : 'held_h1');
    top.lead.textContent = w(offered ? 'offered_lead' : 'held_lead');
    top.lead.hidden = false;

    // The night, the lines and the total, the price line, the hold or the offer.
    function summaryDl() {
      var s = dueFor(a, mode);
      var kids = [];
      (a.lines || []).forEach(function (l) { if (l && l.label) { kids.push(el('dt', { text: l.label })); kids.push(el('dd', { text: money(l.cents || 0) })); } });
      kids.push(el('dt', { 'class': 'gh-total', text: r('total') }), el('dd', { 'class': 'gh-total', text: vars.all_in }));
      kids.push(el('dt', { text: r('due_today') }), el('dd', { text: money(s.today_cents) }));
      if (s.balance_cents) {
        kids.push(el('dt', { text: s.balance_on ? r('balance_on') : r('balance_on').replace(/,.*$/, '') }), el('dd', { text: money(s.balance_cents) }));
      }
      return el('dl', { 'class': 'gh-lines gh-lines--summary', id: 'an-summary' }, kids);
    }
    var dl = summaryDl();
    var night = el('section', { 'class': 'eo-part gh-booking', 'aria-labelledby': 'an-night-h' }, [
      el('h2', { 'class': 'gh-eyebrow', id: 'an-night-h', text: r('summary_h') }),
      el('p', { 'class': 'eo-night', text: w('night_line') }),
      dl,
      el('p', { 'class': 'eo-sub', text: w('price_line') }),
      el('p', { 'class': 'an-until', text: w(offered ? 'offer_until' : 'held_until') })
    ]);

    // The ways to pay, in /book's own titles and lines.
    var payBtn = el('button', { type: 'submit', 'class': 'lf-btn gh-cta', id: 'an-paybtn' });
    function label() { today(); payBtn.textContent = w('pay'); }
    var wayLines = {};
    function wayWords(m) {
      var keep = mode; mode = m; var s = today(); mode = keep; today();
      if (m === 'deposit') {
        return { title: fill(R.deposit_title, { today_amount: money(s.today_cents) }),
                 sub: r('deposit_sub') + (s.balance_cents && s.balance_on ? ' ' + fill(R.deposit_rest, { balance: money(s.balance_cents), balance_date: long(s.balance_on) }) : '') };
      }
      return { title: r('full_title'), sub: r('full_sub') };
    }
    var ways = modes.length > 1 ? el('fieldset', { 'class': 'eo-ways', 'aria-label': r('due_today') }, modes.map(function (m) {
      var ww = wayWords(m);
      var input = el('input', { type: 'radio', name: 'an-way', value: m, id: 'an-way-' + m,
        onchange: function () { mode = m; label(); var fresh = summaryDl(); dl.replaceWith(fresh); dl = fresh; } });
      if (m === mode) input.checked = true;
      return el('label', { 'class': 'eo-way', 'for': input.id }, [input,
        el('span', { 'class': 'eo-way__label', text: ww.title }), el('span', { 'class': 'eo-way__line', text: ww.sub })]);
    })) : null;

    // Who is coming: the two things /book asks, and no more. The engine knows the couple by the token.
    function choice(name, labelText, options, chosen) {
      var sel = el('select', { id: 'an-' + name, name: name, required: 'required' });
      options.forEach(function (o) { sel.appendChild(el('option', { value: o[0], text: o[1], selected: String(o[0]) === String(chosen) ? 'selected' : null })); });
      return el('div', { 'class': 'gh-field' }, [el('label', { 'for': 'an-' + name, text: labelText }), sel]);
    }
    var guests = choice('guests', r('guests_label'), [['', 'Choose'], [1, '1 guest'], [2, '2 guests'], [3, '3 guests'], [4, '4 guests'], [5, '5 guests'], [6, '6 guests']], '');
    var dogs = choice('dogs', r('dogs_label'), [[0, 'No dogs'], [1, '1 dog'], [2, '2 dogs']], 0);
    var who = el('fieldset', { 'class': 'gh-fields' }, [el('legend', { 'class': 'gh-eyebrow', text: r('who_h') }), el('div', { 'class': 'gh-row' }, [guests, dogs])]);

    // The stay agreement, exactly as /book shows it: its own short version first, the whole one tap away.
    function agreementBlock() {
      var ag = agreement;
      if (!ag) return el('p', { 'class': 'gh-agreement gh-agreement--missing', role: 'alert', text: r('agreement_missing') });
      var full = el('div', { 'class': 'gh-agreement', tabindex: '0', role: 'region', 'aria-label': 'The stay agreement, in full' }, [G.markdown(ag.text)]);
      var brief = G.shortVersion ? G.shortVersion(ag.text) : '';
      if (!brief) return full;
      var short = el('div', { 'class': 'gh-agreement-short', role: 'region', 'aria-label': 'The stay agreement, in short' }, [G.markdown(brief)]);
      if (G.waiverLine) G.waiverLine(short);
      return el('div', { 'class': 'gh-agreement-both' }, [short, el('details', { 'class': 'gh-agreement-full' }, [el('summary', { text: r('agreement_more') }), full])]);
    }
    var agBox = agreementBlock();
    var brief = agreement && G.shortVersion ? G.shortVersion(agreement.text) : '';
    var terms = el('section', { 'class': 'gh-terms', 'aria-labelledby': 'an-terms-h' }, [
      el('h3', { 'class': 'gh-eyebrow', id: 'an-terms-h', text: r('agreement_h') }),
      el('p', { 'class': 'gh-fine', text: agreement ? (brief ? r('agreement_brief') : r('agreement_full')) : '' }),
      agBox
    ]);
    var release = agreement ? G.releaseText(agreement.text) : '';
    var tick = el('input', { type: 'checkbox', id: 'an-agree', name: 'agree', required: 'required' });
    var agreeLine = el('label', { 'class': 'gh-agree', 'for': 'an-agree' }, [tick, el('span', { text: release ? r('tick_release') : r('tick_plain') })]);
    var typed = el('input', { id: 'an-typed_name', name: 'typed_name', type: 'text', autocomplete: 'name', autocapitalize: 'words', required: 'required' });
    var sign = el('div', { 'class': 'gh-sign' }, [agreeLine, el('div', { 'class': 'gh-field gh-sign__name' }, [el('label', { 'for': 'an-typed_name', text: r('sign_label') }), typed])]);
    var err = el('p', { 'class': 'gh-error', id: 'an-error', role: 'alert' });
    label();
    payBtn.disabled = agreement ? null : 'disabled';

    var form = el('form', { 'class': 'gh-form', id: 'an-form', novalidate: 'novalidate', onsubmit: submit }, [
      ways, who, terms, sign, err, payBtn,
      el('p', { 'class': 'gh-fine gh-center', text: r('stripe_fine') })
    ]);
    var paying = el('div', { 'class': 'gh-paying', id: 'an-paying', hidden: 'hidden' });
    var pay = el('div', { id: 'an-pay', 'class': 'gh-pay' });
    show([night, el('div', { 'class': 'gh-checkout' }, [form, paying, pay])]);

    function submit(ev) {
      ev.preventDefault();
      var g = String(guests.querySelector('select').value || ''), d = String(dogs.querySelector('select').value || ''), name = typed.value.trim();
      var problem = null, focus = null;
      if (!/^[1-6]$/.test(g)) { problem = r('need_guests'); focus = guests.querySelector('select'); }
      else if (!/^[0-2]$/.test(d)) { problem = r('need_dogs'); focus = dogs.querySelector('select'); }
      else if (!tick.checked) { problem = r('need_tick'); focus = tick; }
      else if (name.replace(/[^A-Za-zÀ-ɏ]/g, '').length < 2) { problem = r('need_sign'); focus = typed; }
      if (problem) { err.textContent = problem; try { focus.focus(); } catch (e) {} return; }
      err.textContent = '';
      payBtn.disabled = true;
      var ag = agreement;
      G.api(API, '/v1/anniversary/claim', { token: token, mode: mode, guests: +g, dogs: +d, agreement_version: ag && ag.version, typed_name: name }, 30000).then(function (res) {
        var due = res.summary && res.summary.today_cents !== undefined ? res.summary.today_cents
          : res.due_now_cents !== undefined ? res.due_now_cents : dueFor(a, mode).today_cents;
        var total = res.total_cents || a.total_cents || 0;
        return G.mountStripe(KEY, res.client_secret, '#an-pay').then(function () {
          form.hidden = true;
          paying.replaceChildren(
            el('p', { 'class': 'gh-eyebrow', text: r('paying_h') }),
            el('p', { 'class': 'gh-dates', text: vars.night_long }),
            el('p', { 'class': 'gh-lead', text: fill(R.paying_line, { today_amount: money(due), all_in: money(total) }) }),
            el('button', { type: 'button', 'class': 'gh-back', text: r('paying_back'), onclick: function () {
              form.hidden = false; paying.hidden = true; pay.replaceChildren(); payBtn.disabled = false; label();
            } }));
          paying.hidden = false;
          if (paying.scrollIntoView) paying.scrollIntoView({ block: 'start' });
        });
      }).catch(function (e) {
        payBtn.disabled = false;
        label();
        var code = e && e.body && e.body.error ? String(e.body.error) : '';
        if (e && e.status === 404) return closed();
        if (e && e.status === 409) return say([w('taken')]);
        if (e && e.status === 503) return failed();
        if (e && e.status === 422 && /anniversary night/i.test(code)) return say([w('cannot')]);
        // An agreement out of date: the engine's own sentence, and the agreement read again to sign what it says now.
        if (e && e.status === 422 && /agreement/i.test(code)) {
          err.textContent = code;
          readAgreement().then(function () { var fresh = agreementBlock(); agBox.replaceWith(fresh); agBox = fresh; });
          return;
        }
        err.textContent = code || (e && e.message) || r('failure');
      });
    }
  }
})();

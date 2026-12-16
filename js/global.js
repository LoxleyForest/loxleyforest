/* ============================================================
   LOXLEY FOREST — AD ATTRIBUTION CAPTURE
   ------------------------------------------------------------
   Keeps the ad click ID with the visitor so a booking can later
   be reported back to Google as an offline conversion carrying
   real dollars. Without this, a booking cannot be traced to the
   click that paid for it.

   Runs on every page (global.js is included site-wide), so a
   visitor who lands on "/" and wanders to "/book" still arrives
   carrying whatever brought them.

   90 days to match the conversion window set on both Google Ads
   conversion actions. Stored first-party, in this site's own
   localStorage. Nothing is sent anywhere by this file.

   It also fills the hidden ad fields on the site's inquiry forms
   (data-lf-attr, 2026-11-02, loxley-rescue GATEHOUSE-SPEC 22), so
   an inquiry carries the click that brought it when the guest sends it.
   ============================================================ */
(function () {
  var KEY = 'loxley_attribution';
  var MAX_AGE_MS = 90 * 24 * 60 * 60 * 1000;
  var FIELDS = ['gclid', 'gbraid', 'wbraid', 'fbclid', 'msclkid',
                'utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'];

  function read() {
    try {
      var raw = window.localStorage.getItem(KEY);
      if (!raw) return null;
      var saved = JSON.parse(raw);
      if (!saved || !saved.t) return null;
      if (Date.now() - saved.t > MAX_AGE_MS) {
        window.localStorage.removeItem(KEY);
        return null;
      }
      return saved;
    } catch (e) { return null; }
  }

  function capture() {
    var params;
    try { params = new URLSearchParams(window.location.search); } catch (e) { return read(); }

    var fresh = {};
    var found = false;
    FIELDS.forEach(function (f) {
      var v = params.get(f);
      if (v) { fresh[f] = v; found = true; }
    });
    if (!found) return read();

    // A new click overwrites an older one: last touch is what Google
    // will attribute the conversion to, so it is what we must store.
    fresh.t = Date.now();
    fresh.landing = window.location.pathname;
    if (document.referrer) fresh.referrer = document.referrer;
    try { window.localStorage.setItem(KEY, JSON.stringify(fresh)); } catch (e) {}
    return fresh;
  }

  var current = capture() || {};

  window.loxleyAttribution = {
    all: function () { return current; },
    get: function (field) { return current[field] || ''; },
    clickId: function () {
      return current.gclid || current.gbraid || current.wbraid || '';
    }
  };

  // The road the visit came in by (2026-12-06, the Marketer's finding: an ad click carries Google's
  // click id, not a tag, so inquiries counted "none"; ?src= never reached the form). In order: the
  // token js/funnel.js keeps for the visit (sessionStorage gh_entry, which already reads google-ads
  // for an ad click); the ?src= on this page's own address; else google-ads when an ad click is on
  // the address or kept from the visit's first click and no utm_source names the road. A plain
  // token only, [a-z0-9_-]{1,40}: never a name or an id.
  function roadSrc() {
    var ok = function (s) { s = String(s || '').toLowerCase(); return /^[a-z0-9_-]{1,40}$/.test(s) ? s : ''; };
    try { var e = JSON.parse(window.sessionStorage.getItem('gh_entry') || 'null'); if (e && ok(e.src)) return ok(e.src); } catch (err) {}
    var q = null;
    try { q = new URLSearchParams(window.location.search); } catch (err) {}
    var s = q ? ok(q.get('src')) : '';
    if (s) return s;
    var clicked = (q && (q.get('gclid') || q.get('gbraid') || q.get('wbraid'))) || current.gclid || current.gbraid || current.wbraid;
    var utm = (q && q.get('utm_source')) || current.utm_source;
    return clicked && !utm ? 'google-ads' : '';
  }

  function fill() {
    var inputs = document.querySelectorAll('input[data-lf-attr]');
    for (var i = 0; i < inputs.length; i++) {
      var attr = inputs[i].getAttribute('data-lf-attr');
      var v = attr === 'src' ? roadSrc() : current[attr];
      if (v && !inputs[i].value) inputs[i].value = String(v).slice(0, 300);
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fill);
  else fill();
})();

/* ============================================================
   LOXLEY FOREST — GLOBAL JAVASCRIPT
   ============================================================ */

document.addEventListener('DOMContentLoaded', () => {

  /* --- Announcement Bar --- */
  const announcementBar = document.querySelector('.announcement-bar');
  const messages = document.querySelectorAll('.announcement-bar__message');
  const closeBtn = document.querySelector('.announcement-bar__close');
  let msgIndex = 0;
  let msgInterval;

  function rotateMessages() {
    if (!messages.length) return;
    messages.forEach(m => m.classList.remove('active'));
    msgIndex = (msgIndex + 1) % messages.length;
    messages[msgIndex].classList.add('active');
  }

  if (messages.length > 1) {
    msgInterval = setInterval(rotateMessages, 6000);
  }

  if (closeBtn && announcementBar) {
    closeBtn.addEventListener('click', () => {
      announcementBar.style.opacity = '0';
      announcementBar.style.transition = 'opacity 0.3s ease, height 0.4s ease 0.2s';
      setTimeout(() => {
        announcementBar.style.height = '0';
        announcementBar.style.overflow = 'hidden';
        document.querySelector('.nav').classList.add('nav--no-bar');
      }, 100);
      clearInterval(msgInterval);
    });
  }

  /* --- Navigation: transparent → solid on scroll --- */
  const nav = document.querySelector('.nav');
  const hero = document.querySelector('.hero');

  function handleNavScroll() {
    if (!nav) return;
    const threshold = 80;
    if (window.scrollY > threshold) {
      nav.classList.add('nav--scrolled');
      nav.classList.remove('nav--transparent');
    } else {
      nav.classList.remove('nav--scrolled');
      if (hero) nav.classList.add('nav--transparent');
    }
  }

  if (hero && nav) {
    nav.classList.add('nav--transparent');
  }

  window.addEventListener('scroll', handleNavScroll, { passive: true });
  handleNavScroll();

  /* --- Mobile Menu --- */
  const hamburger = document.querySelector('.nav__hamburger');
  const overlay = document.querySelector('.nav__overlay');

  if (hamburger && overlay) {
    hamburger.addEventListener('click', () => {
      hamburger.classList.toggle('open');
      overlay.classList.toggle('open');
      document.body.style.overflow = overlay.classList.contains('open') ? 'hidden' : '';
    });

    overlay.querySelectorAll('.nav__link').forEach(link => {
      link.addEventListener('click', () => {
        hamburger.classList.remove('open');
        overlay.classList.remove('open');
        document.body.style.overflow = '';
      });
    });
  }

  /* --- Scroll Reveal (Intersection Observer) --- */
  const reveals = document.querySelectorAll('.reveal');

  if ('IntersectionObserver' in window) {
    const revealObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('revealed');
          revealObserver.unobserve(entry.target);
        }
      });
    }, {
      threshold: 0.15,
      rootMargin: '0px 0px -40px 0px'
    });

    reveals.forEach(el => revealObserver.observe(el));
  } else {
    reveals.forEach(el => el.classList.add('revealed'));
  }

  /* --- Image Parallax --- */
  const parallaxEls = document.querySelectorAll('[data-parallax]');

  function handleParallax() {
    parallaxEls.forEach(el => {
      const rect = el.getBoundingClientRect();
      const rate = parseFloat(el.dataset.parallax) || 0.2;
      if (rect.bottom > 0 && rect.top < window.innerHeight) {
        const offset = (rect.top - window.innerHeight / 2) * rate;
        el.style.transform = `translateY(${offset}px)`;
      }
    });
  }

  if (parallaxEls.length) {
    window.addEventListener('scroll', handleParallax, { passive: true });
  }

  /* --- Hero Image Subtle Parallax --- */
  const heroMedia = document.querySelector('.hero__media img');
  if (heroMedia) {
    window.addEventListener('scroll', () => {
      const scrolled = window.scrollY;
      const heroHeight = document.querySelector('.hero')?.offsetHeight || 800;
      if (scrolled < heroHeight) {
        const translateY = scrolled * 0.15;
        heroMedia.style.transform = `scale(1.05) translateY(${translateY}px)`;
      }
    }, { passive: true });
  }

  /* --- Testimonial Carousel --- */
  const track = document.querySelector('.testimonials__track');
  const dots = document.querySelectorAll('.testimonials__dot');
  let currentSlide = 0;
  let autoAdvance;

  function getVisibleCount() {
    if (window.innerWidth < 768) return 1;
    if (window.innerWidth < 1200) return 2;
    return 3;
  }

  function updateCarousel(index) {
    if (!track) return;
    const visible = getVisibleCount();
    const slides = track.children.length;
    const maxIndex = Math.max(0, slides - visible);
    currentSlide = Math.min(index, maxIndex);
    const offset = currentSlide * (100 / visible);
    track.style.transform = `translateX(-${offset}%)`;

    dots.forEach((dot, i) => {
      dot.classList.toggle('active', i === currentSlide);
    });
  }

  dots.forEach((dot, i) => {
    dot.addEventListener('click', () => {
      updateCarousel(i);
      resetAutoAdvance();
    });
  });

  function advanceCarousel() {
    const visible = getVisibleCount();
    const slides = track ? track.children.length : 0;
    const maxIndex = Math.max(0, slides - visible);
    const next = currentSlide >= maxIndex ? 0 : currentSlide + 1;
    updateCarousel(next);
  }

  function resetAutoAdvance() {
    clearInterval(autoAdvance);
    autoAdvance = setInterval(advanceCarousel, 6000);
  }

  if (track && track.children.length) {
    resetAutoAdvance();
    window.addEventListener('resize', () => updateCarousel(currentSlide));
  }

  /* --- Carousel Touch Support --- */
  if (track) {
    let touchStartX = 0;
    let touchEndX = 0;

    track.addEventListener('touchstart', (e) => {
      touchStartX = e.changedTouches[0].screenX;
    }, { passive: true });

    track.addEventListener('touchend', (e) => {
      touchEndX = e.changedTouches[0].screenX;
      const diff = touchStartX - touchEndX;
      if (Math.abs(diff) > 50) {
        if (diff > 0) {
          // Swipe left — next
          const visible = getVisibleCount();
          const slides = track.children.length;
          const maxIndex = Math.max(0, slides - visible);
          updateCarousel(Math.min(currentSlide + 1, maxIndex));
        } else {
          // Swipe right — prev
          updateCarousel(Math.max(currentSlide - 1, 0));
        }
        resetAutoAdvance();
      }
    }, { passive: true });
  }

  /* --- Smooth scroll for anchor links --- */
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', (e) => {
      const target = document.querySelector(anchor.getAttribute('href'));
      if (target) {
        e.preventDefault();
        const hdr = document.querySelector('.lf-hdr');
        if (window.lfLenis) window.lfLenis.scrollTo(target, { offset: hdr ? -hdr.offsetHeight : 0 });
        else target.scrollIntoView({ behavior: 'smooth' });
      }
    });
  });

  /* --- Scroll Progress Bar --- */
  const progressBar = document.createElement('div');
  progressBar.className = 'scroll-progress';
  document.body.prepend(progressBar);

  window.addEventListener('scroll', () => {
    const scrollTop = window.scrollY;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    const progress = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
    progressBar.style.width = progress + '%';
  }, { passive: true });

  /* --- Hero Load Animation --- */
  const heroEl = document.querySelector('.hero');
  if (heroEl) {
    heroEl.classList.add('hero--loading');
    const revealHero = () => {
      requestAnimationFrame(() => {
        heroEl.classList.remove('hero--loading');
        heroEl.classList.add('hero--loaded');
      });
    };
    if (document.readyState === 'complete') {
      revealHero();
    } else {
      window.addEventListener('load', revealHero);
      // Fallback in case load already fired
      setTimeout(revealHero, 2000);
    }
  }

  /* --- Sticky Mobile Booking Bar --- */
  /* Phone-only quiet CTA on every guest page except book + booking-confirmed.
     Styled in global.css (.mobile-book-bar); appears after the first viewport. */
  (function () {
    const page = (location.pathname.split('/').pop() || 'index').replace('.html', '');
    if (page === 'book' || page === 'booking-confirmed') return;
    if (document.querySelector('.book-fab')) return; // the one fixed Book button already carries it

    const bookBar = document.createElement('a');
    bookBar.className = 'mobile-book-bar';
    bookBar.href = '/book';
    bookBar.textContent = 'CHECK AVAILABILITY';
    document.body.appendChild(bookBar);
    document.body.classList.add('has-book-bar');

    function toggleBookBar() {
      bookBar.classList.toggle('mobile-book-bar--visible', window.scrollY > window.innerHeight);
    }
    window.addEventListener('scroll', toggleBookBar, { passive: true });
    toggleBookBar();
  })();

  /* --- Page Transitions --- */
  const transitionOverlay = document.createElement('div');
  transitionOverlay.className = 'page-transition page-transition--hidden';
  document.body.appendChild(transitionOverlay);

  document.querySelectorAll('a[href]').forEach(link => {
    const href = link.getAttribute('href');
    // Only apply to internal navigation links (not anchors, mailto, tel, external)
    if (!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:') || href.startsWith('http') || link.getAttribute('target') === '_blank') return;
    // Skip skip-link
    if (link.classList.contains('skip-link')) return;

    link.addEventListener('click', (e) => {
      e.preventDefault();
      transitionOverlay.classList.remove('page-transition--hidden');
      // Resolve href: /treehouses -> treehouses.html for local dev, or keep as-is for production
      // (split off any ?query and #anchor first so both survive the rewrite: until 2026-12-10 the query
      // rode along and ".html" landed on its last value, so /book?month=2026-12 asked for "2026-12.html"
      // and a ?src= tag on an internal link reached the next page unreadable)
      let dest = href;
      let hash = '';
      let query = '';
      const hashIndex = dest.indexOf('#');
      if (hashIndex !== -1) {
        hash = dest.slice(hashIndex);
        dest = dest.slice(0, hashIndex);
      }
      const queryIndex = dest.indexOf('?');
      if (queryIndex !== -1) {
        query = dest.slice(queryIndex);
        dest = dest.slice(0, queryIndex);
      }
      if (dest.startsWith('/') && !dest.includes('.')) {
        dest = dest.slice(1) + '.html';
      }
      if (dest === '.html' || dest === '') dest = 'index.html';
      setTimeout(() => {
        window.location.href = dest + query + hash;
      }, 400);
    });
  });

  /* --- Lightbox Enhancements --- */
  const lbImageWrap = document.querySelector('.lightbox__image-wrap');

  // Add counter element
  const lbCounter = document.createElement('div');
  lbCounter.className = 'lightbox__counter';
  const lightboxEl = document.getElementById('lightbox');
  if (lightboxEl) {
    lightboxEl.appendChild(lbCounter);
  }

  // Enhance the updateLightbox to use crossfade and counter
  if (lightboxEl && typeof updateLightbox === 'function') {
    const originalUpdate = updateLightbox;
    // We can't easily override since it's in a closure, but we can add counter update
    // Use MutationObserver to detect when lightbox image changes
    const lbImg = document.getElementById('lightbox-image');
    if (lbImg) {
      const observer = new MutationObserver(() => {
        if (lightboxEl.classList.contains('open')) {
          const total = getVisibleItems ? getVisibleItems().length : 0;
          const current = (typeof currentLbIndex !== 'undefined') ? currentLbIndex + 1 : 0;
          if (total > 0) {
            lbCounter.textContent = current + ' of ' + total;
          }
        }
      });
      observer.observe(lbImg, { attributes: true, attributeFilter: ['src'] });
    }
  }

});

/* ============================================================
   SMOOTH SCROLL (Lenis, vendored in js/vendor)
   Off for anyone who asks the system for reduced motion.
   ============================================================ */
(function () {
  if (!window.Lenis) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const lenis = new window.Lenis({ lerp: 0.1, smoothWheel: true });
  function raf(time) { lenis.raf(time); requestAnimationFrame(raf); }
  requestAnimationFrame(raf);
  window.lfLenis = lenis;
})();

/* ============================================================
   THE BOOK BUTTON (phones): hides while the menu is open,
   since the menu carries its own Book button.
   ============================================================ */
document.addEventListener('DOMContentLoaded', () => {
  const fab = document.querySelector('.book-fab');
  const overlay = document.querySelector('.nav__overlay');
  if (!fab) return;
  // One gold Book button per screen: step aside while another one is in view, or the menu is open.
  let menuOpen = false;
  const inView = new Set();
  // The pattern guests know (the Chief, 2026-11-08, on the audit's finding that the button sat over
  // the words): it waits until the first screen has been read, hides while the thumb scrolls down,
  // comes back on a scroll up and at the page's end, and stays out of the way of any other Book
  // button and the open menu. A first version stepped aside whenever words ran under it; it showed
  // on a fifth of /elopements and the Chief struck it.
  const pastFirst = () => window.scrollY > window.innerHeight * 0.6;
  const atEnd = () => window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
  let lastY = window.scrollY, goingDown = false;
  const direction = () => {
    const y = window.scrollY, d = y - lastY;
    if (Math.abs(d) < 6) return;           // a tremor, not a scroll
    goingDown = d > 0; lastY = y;
  };
  // The presentation route's B6 (scripts/site/presentation.py; the Chief, 2026-12-16), only on a page built with its
  // mark (body data-lf-pr) and only on /elopements: once she is past the short ask (where the page has one) the button
  // stays while the thumb moves down; it steps aside only while the short ask or the form is on screen (is-away,
  // below). Without the mark, the pattern above.
  const prStay = !!document.body.getAttribute('data-lf-pr') && document.body.getAttribute('data-lf-path') === '/elopements';
  const shortAsk = prStay ? document.getElementById('ask') : null;
  const pastAsk = () => !shortAsk || shortAsk.getBoundingClientRect().bottom < 0;
  const wantHidden = () => !pastFirst() || menuOpen || document.documentElement.classList.contains('lf-menu-open') || inView.size > 0 || (prStay ? !pastAsk() : (goingDown && !atEnd()));
  const update = () => fab.classList.toggle('is-hidden', wantHidden());
  window.addEventListener('scroll', () => { direction(); update(); }, { passive: true });
  update();
  if ('MutationObserver' in window) new MutationObserver(update).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) inView.add(e.target); else inView.delete(e.target); });
      update();
    });
    document.querySelectorAll('main a.btn--primary[href="/book"], main a.lf-btn[href="#book"], main #book').forEach((el) => io.observe(el));
  }
  if (overlay && 'MutationObserver' in window) {
    new MutationObserver(() => {
      menuOpen = overlay.classList.contains('open');
      update();
      if (window.lfLenis) { if (menuOpen) window.lfLenis.stop(); else window.lfLenis.start(); }
    }).observe(overlay, { attributes: true, attributeFilter: ['class'] });
  }
});

/* ============================================================
   HERO LOOP
   The poster photo stays the first thing painted (it is what the
   ads' landing-page score measures). The clip loads after that:
   on desktop right away, on phones after the page has finished
   loading, and never on Save-Data or a slow connection.
   Dormant until the <video> carries data-ready.
   ============================================================ */
/* ============================================================
   The one fixed button on a phone (.book-fab, "Book your dates"):
   on the elopement page it becomes "Inquire about your date" and
   points at the form, which sits below fourteen reviews and the
   questions (the Chief's funnel route, item 4, 2026-11-08), and it
   steps aside while the form itself is on screen. The words are the
   page's own (its hero button and the form's button say the same).
   INQUIRE_FAB false: nothing changes anywhere. On since 2026-11-08
   on the Chief's word, /elopements only; the five landing pages wait
   on the before/after read. scripts/site/check_inquire_fab.js proves
   both states.
   ============================================================ */
(function () {
  var INQUIRE_FAB = true;
  var PAGES = { '/elopements': '#inquiry' };
  var body = document.body;
  // The presentation route's D13 (scripts/site/presentation.py; the Chief's call of 2026-12-16, which ends the wait
  // above), only on a page built with its mark (body data-lf-pr): the three elopement landing pages' button points at
  // their form too, in the page's own ask words. Without the mark, /elopements alone, as above.
  if (body && body.getAttribute('data-lf-pr')) ['/elope-in-dahlonega', '/eloping-from-atlanta', '/christmas-new-years-elopement'].forEach(function (p) { PAGES[p] = '#inquiry'; });
  if (!INQUIRE_FAB || !body) return;
  var target = PAGES[body.getAttribute('data-lf-path') || ''];
  var fab = document.querySelector('.book-fab');
  var form = target && document.querySelector(target);
  if (!target || !fab || !form) return;
  fab.setAttribute('href', target);
  fab.classList.add('book-fab--inquire');
  var t = fab.lastChild; // the words after the acorn
  if (t && t.nodeType === 3) t.nodeValue = 'Inquire about your date'; else fab.textContent = 'Inquire about your date';
  if (!('IntersectionObserver' in window)) return;
  new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { fab.classList.toggle('is-away', e.isIntersecting); });
  }, { threshold: 0.15 }).observe(form);
})();

(function () {
  const v = document.querySelector('.hero__video');
  if (!v || !v.hasAttribute('data-ready')) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const c = navigator.connection || navigator.mozConnection || navigator.webkitConnection;
  const phone = window.matchMedia('(max-width: 767px)').matches;
  // Every phone gets the film (Mick, 2026-11-08 about 18:45 ET, by the Chief: "I want the video we
  // made for the hero"; it reverses the 2026-11-07 rule that only a phone reporting 4g got it, which
  // kept it from every iPhone), unless the browser asks for less: Save-Data, or a connection it reports
  // as slow (slow-2g, 2g, 3g). No report counts as fast: an iPhone reports nothing. The poster shows
  // first so nothing jumps; muted, inline; the pause button once it is playing. The cost (the Critic,
  // 2026-11-08, from the Nov 7 measurements): hero-phone.mp4 is 659 KB, so a phone landing is about
  // 958 KB and a full scroll about 1,764 KB; at the reel's 100,000 phone visits that is about 1,900
  // credits on landings and about 3,500 on full scrolls against the plan's 3,000 a month (20 a GB,
  // shared by every project), so the reel's week needs Mick's auto recharge or a bought pack.
  if (c && (c.saveData || /^(slow-2g|2g|3g)$/.test(c.effectiveType || ''))) return;
  const btn = document.querySelector('.lf-hero__pause');
  const tryPlay = () => { const p = v.play(); if (p && p.catch) p.catch(() => {}); };
  const start = () => {
    // iPhones want these set as properties, not only as attributes, before the source arrives
    v.muted = true; v.defaultMuted = true; v.playsInline = true;
    v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.setAttribute('autoplay', '');
    const webm = !phone && v.dataset.deskWebm && v.canPlayType('video/webm; codecs="vp9"');
    v.src = phone ? v.dataset.phone : (webm ? v.dataset.deskWebm : v.dataset.desk);
    v.load();
    v.addEventListener('playing', () => { v.classList.add('is-playing'); if (btn) btn.hidden = false; }, { once: true });
    tryPlay();
    // An iPhone in Low Power Mode refuses autoplay; the first touch starts the loop instead. WebKit
    // counts touchend and click as the tap that may start a video, not touchstart (the Critic,
    // 2026-11-08), so those are listened for too; each fires once.
    const kick = () => { if (v.paused && !v.dataset.userPaused) tryPlay(); };
    ['touchend', 'click', 'touchstart', 'pointerdown', 'keydown'].forEach((ev) => window.addEventListener(ev, kick, { once: true, passive: true }));
  };
  if (btn) btn.addEventListener('click', () => {
    if (v.paused) { delete v.dataset.userPaused; tryPlay(); btn.setAttribute('aria-label', 'Pause the video'); btn.classList.remove('is-paused'); }
    else { v.dataset.userPaused = '1'; v.pause(); btn.setAttribute('aria-label', 'Play the video'); btn.classList.add('is-paused'); }
  });
  if (phone) { if (document.readyState === 'complete') start(); else window.addEventListener('load', start, { once: true }); }
  else start();
})();

(function () {
  var doc = document.documentElement;
  var page = document.body.getAttribute('data-page');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover:hover) and (pointer:fine)').matches;
  var isDesk = window.matchMedia('(min-width: 901px)').matches;
  var nav = document.getElementById('nav');
  var loader = document.getElementById('loader');
  var mb = document.getElementById('menuBtn');
  function $(s) { return document.querySelector(s); }
  function $$(s) { return [].slice.call(document.querySelectorAll(s)); }

  /* ---------- behaviour that works without GSAP ---------- */
  mb.addEventListener('click', function () {
    var o = nav.classList.toggle('open');
    mb.setAttribute('aria-expanded', o);
    doc.style.overflow = o ? 'hidden' : '';
    doc.classList.toggle('menu-open', o);
    if (window.__lenis) { if (o) window.__lenis.stop(); else window.__lenis.start(); }
  });

  var form = document.getElementById('enquiry');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var t = 'Hello Sipi Valley Adventures, I am ' + (form.name.value || 'a visitor') + '. I need: ' + form.type.value + '. ' + (form.msg.value || '');
    window.open('https://wa.me/256775715352?text=' + encodeURIComponent(t), '_blank', 'noopener');
  });
  var cb = document.getElementById('callback');
  if (cb) cb.addEventListener('submit', function (e) {
    e.preventDefault();
    var t = 'Hello Sipi Valley Adventures, please call me back on ' + (cb.phone.value || '(my number)') + '.';
    window.open('https://wa.me/256775715352?text=' + encodeURIComponent(t), '_blank', 'noopener');
  });

  /* projects: filter + lightbox */
  var mas = document.getElementById('masonry');
  if (mas) {
    var figs = $$('#masonry figure');
    $$('.filters button').forEach(function (b) {
      b.addEventListener('click', function () {
        $$('.filters button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
        var f = b.dataset.filter;
        figs.forEach(function (fg) { fg.hidden = !(f === 'All' || fg.dataset.cat === f); });
      });
    });
    var lb = document.getElementById('lb'), lbImg = document.getElementById('lbImg'), lbCap = document.getElementById('lbCap');
    var idx = 0;
    var vis = function () { return figs.filter(function (f) { return !f.hidden; }); };
    var show = function (i) {
      var v = vis(); if (!v.length) return;
      idx = (i + v.length) % v.length;
      var im = v[idx].querySelector('img');
      lbImg.src = im.src; lbImg.alt = im.alt; lbCap.textContent = im.alt;
    };
    figs.forEach(function (f) {
      f.querySelector('button').addEventListener('click', function () {
        show(vis().indexOf(f));
        if (lb.showModal) lb.showModal(); else lb.setAttribute('open', '');
      });
    });
    document.getElementById('lbPrev').addEventListener('click', function () { show(idx - 1); });
    document.getElementById('lbNext').addEventListener('click', function () { show(idx + 1); });
    document.getElementById('lbClose').addEventListener('click', function () { lb.close(); });
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
    lb.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') show(idx - 1);
      if (e.key === 'ArrowRight') show(idx + 1);
    });
  }

  /* plan your build: two-step form -> WhatsApp */
  var pf = document.getElementById('planForm');
  if (pf) {
    var pSteps = [].slice.call(pf.querySelectorAll('.plan-step'));
    var pTabs = [].slice.call(pf.querySelectorAll('.plan-steps li'));
    var showStep = function (n) {
      pSteps.forEach(function (s) { s.hidden = +s.dataset.step !== n; });
      pTabs.forEach(function (t) { t.classList.toggle('on', +t.dataset.step === n); });
      var inDlg = pf.closest('dialog');
      if (inDlg) { inDlg.scrollTo({ top: 0, behavior: 'smooth' }); return; }
      var top = pf.getBoundingClientRect().top + window.scrollY - 110;
      if (window.__lenis) window.__lenis.scrollTo(top, { duration: .8 }); else window.scrollTo({ top: top, behavior: 'smooth' });
    };
    var msgs = pf.querySelectorAll('.plan-msg');
    pf.querySelector('[data-next]').addEventListener('click', function () {
      if (!pf.querySelector('input[name="what"]:checked')) { msgs[0].textContent = 'Please choose what you would like to do.'; return; }
      msgs[0].textContent = ''; showStep(2);
    });
    pf.querySelector('[data-back]').addEventListener('click', function () { showStep(1); });
    pf.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = pf.elements;
      if (!f.name.value.trim() || !f.phone.value.trim()) { msgs[1].textContent = 'Please add your name and phone number.'; return; }
      var what = pf.querySelector('input[name="what"]:checked');
      var lines = ['Hello Sipi Valley Adventures, I would like to book a trip.',
        'Trip: ' + (what ? what.value : 'Not sure yet'),
        f.where.value ? 'Coming from: ' + f.where.value : '',
        f.when.value ? 'Date: ' + f.when.value : '',
        f.size.value ? 'People: ' + f.size.value : '',
        f.notes.value ? 'Notes: ' + f.notes.value : '',
        'Name: ' + f.name.value, 'Phone: ' + f.phone.value,
        ''].filter(Boolean);
      window.open('https://wa.me/256775715352?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    });
  }

  /* plan pop-up: every "Book a trip" button opens it; book.html stays as its own page */
  var pDlg = document.getElementById('planDialog');
  if (pDlg) {
    var pOpen = function () {
      var navEl = document.getElementById('nav');
      if (navEl) { navEl.classList.remove('open'); document.documentElement.classList.remove('menu-open'); document.documentElement.style.overflow = ''; }
      if (window.__lenis) window.__lenis.stop();
      if (pDlg.showModal) pDlg.showModal(); else pDlg.setAttribute('open', '');
    };
    [].slice.call(document.querySelectorAll('a[data-plan]')).forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); pOpen(); });
    });
    document.getElementById('pdClose').addEventListener('click', function () { pDlg.close(); });
    pDlg.addEventListener('click', function (e) { if (e.target === pDlg) pDlg.close(); });
    pDlg.addEventListener('close', function () { if (window.__lenis) window.__lenis.start(); });
    var pForm = pDlg.querySelector('form');
    if (pForm) pForm.addEventListener('submit', function () { setTimeout(function () { pDlg.close(); }, 400); });
  }

  /* chat widget -> WhatsApp */
  var chatEl = document.getElementById('chat');
  if (chatEl) {
    var cBtn = document.getElementById('chatBtn'), cPanel = document.getElementById('chatPanel'), cTease = document.getElementById('chatTeaser');
    var cOpen = function (o) {
      cPanel.hidden = !o; cBtn.setAttribute('aria-expanded', o);
      if (o) cTease.hidden = true;
    };
    var seen = false; try { seen = !!sessionStorage.getItem('sipiChatX'); } catch (e) {}
    if (!seen) {
      var showTease = function () { if (cPanel.hidden) cTease.hidden = false; window.removeEventListener('scroll', onTeaseScroll); };
      var onTeaseScroll = function () { if (window.scrollY > 360) setTimeout(showTease, 600); };
      window.addEventListener('scroll', onTeaseScroll, { passive: true });
    }
    document.getElementById('chatX').addEventListener('click', function () { cTease.hidden = true; try { sessionStorage.setItem('sipiChatX', '1'); } catch (e) {} });
    cBtn.addEventListener('click', function () { cOpen(cPanel.hidden); });
    document.getElementById('chatClose').addEventListener('click', function () { cOpen(false); });
    var sendWA = function (t) { window.open('https://wa.me/256775715352?text=' + encodeURIComponent(t), '_blank', 'noopener'); };
    [].slice.call(chatEl.querySelectorAll('.quick button')).forEach(function (b) { b.addEventListener('click', function () { sendWA('Hello Sipi Valley Adventures. ' + b.dataset.q); }); });
    document.getElementById('chatForm').addEventListener('submit', function (e) {
      e.preventDefault(); var v = e.target.elements.msg.value.trim();
      sendWA('Hello Sipi Valley Adventures. ' + (v || 'I would like to ask about a trip.'));
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') cOpen(false); });
  }

  function noAnim() { doc.classList.add('no-anim'); if (loader) loader.remove(); }
  if (reduce || !window.gsap || !window.ScrollTrigger) { noAnim(); return; }
  gsap.registerPlugin(ScrollTrigger);

  /* ---------- smooth scroll ---------- */
  var lenis = null;
  if (window.Lenis) {
    lenis = new Lenis({ lerp: 0.09 });
    window.__lenis = lenis;
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
  }
  function closeMenu() {
    nav.classList.remove('open'); mb.setAttribute('aria-expanded', false);
    doc.style.overflow = ''; doc.classList.remove('menu-open'); if (lenis) lenis.start();
  }

  /* ---------- page transitions: sand curtain wipes between pages ---------- */
  var first = false;
  try { first = !sessionStorage.getItem('sipi'); sessionStorage.setItem('sipi', '1'); } catch (e) {}
  var logoImg = loader.querySelector('img');
  gsap.set(logoImg, { y: 14 });

  function revealPage(done) {
    var splash = page === 'index' && first;
    var tl = gsap.timeline({ onComplete: function () { gsap.set(loader, { display: 'none' }); } });
    if (splash) {
      tl.to(logoImg, { opacity: 1, y: 0, duration: .7, ease: 'expo.out' }, 0)
        .to(logoImg, { opacity: 0, duration: .35, ease: 'power2.in' }, '+=.3');
    }
    tl.to(loader, { yPercent: -100, duration: .9, ease: 'expo.inOut' }, splash ? '>' : .05);
    tl.add(function () { if (done) done(); }, '-=.55');
    return tl;
  }

  function go(url) {
    closeMenu();
    gsap.set(loader, { display: 'flex', yPercent: 100 });
    gsap.set(logoImg, { opacity: 0 });
    gsap.to(loader, { yPercent: 0, duration: .65, ease: 'expo.inOut', onComplete: function () { window.location.href = url; } });
  }
  $$('a[href]').forEach(function (a) {
    var h = a.getAttribute('href');
    if (!h || a.target === '_blank' || /^(tel:|mailto:|https?:)/.test(h)) return;
    if (a.hasAttribute('data-plan') && document.getElementById('planDialog')) return;
    a.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
      var hashIdx = h.indexOf('#');
      var path = hashIdx >= 0 ? h.slice(0, hashIdx) : h;
      var here = location.pathname.split('/').pop() || 'index.html';
      if (h.charAt(0) === '#' || path === '' || path === here) {
        if (hashIdx >= 0 && lenis && $(h.slice(hashIdx))) { e.preventDefault(); lenis.scrollTo(h.slice(hashIdx), { offset: -90, duration: 1.4 }); closeMenu(); }
        return;
      }
      e.preventDefault(); go(h);
    });
  });
  window.addEventListener('pageshow', function (e) { if (e.persisted) gsap.set(loader, { display: 'none' }); });
  if (location.hash && lenis) setTimeout(function () { var t = $(location.hash); if (t) lenis.scrollTo(t, { offset: -90, immediate: true }); }, 150);

  /* ---------- nav theme: dark chapters flip the nav light ---------- */
  var heroOpen = false;
  var darkSecs = $$('[data-theme="dark"]');
  var navTick = false;
  function setNav() {
    var dark = heroOpen;
    for (var i = 0; i < darkSecs.length && !dark; i++) {
      var r = darkSecs[i].getBoundingClientRect();
      if (r.top <= 42 && r.bottom > 42) dark = true;
    }
    nav.classList.toggle('on-dark', dark);
    nav.classList.toggle('solid', window.scrollY > 80);
  }
  function queueNav() { if (navTick) return; navTick = true; requestAnimationFrame(function () { navTick = false; setNav(); }); }
  window.addEventListener('scroll', queueNav, { passive: true });
  ScrollTrigger.addEventListener('refresh', setNav);
  setNav();

  /* ---------- reveals ---------- */
  gsap.set('[data-r]', { opacity: 0, y: 40 });
  ScrollTrigger.batch('[data-r]', {
    start: 'top 90%', once: true,
    onEnter: function (els) { gsap.to(els, { opacity: 1, y: 0, duration: 1.1, ease: 'expo.out', stagger: .1 }); }
  });
  $$('.blk .ph img, .two img').forEach(function (im) {
    gsap.fromTo(im, { scale: 1.15 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: im.parentElement, start: 'top bottom', end: 'center center', scrub: true } });
  });

  /* ---------- footer wordmark ---------- */
  gsap.fromTo('.mega', { yPercent: 30 }, { yPercent: 8, ease: 'none', scrollTrigger: { trigger: 'footer', start: 'top bottom', end: 'bottom bottom', scrub: true } });

  /* ---------- HOME ---------- */
  if (page === 'index') {
    gsap.set('.hero2-bg img', { scale: 1.25 });
    gsap.set('.hero2-h .ln > span', { yPercent: 115 });
    gsap.set('.hero2-sub, .hero2-act, .discover', { opacity: 0, y: 24 });
    revealPage(function () {
      gsap.timeline({ defaults: { ease: 'expo.out' } })
        .to('.hero2-bg img', { scale: 1, duration: 2.4 }, 0)
        .to('.hero2-h .ln > span', { yPercent: 0, duration: 1.4, stagger: .14 }, .1)
        .to('.hero2-sub', { opacity: 1, y: 0, duration: 1.1 }, .8)
        .to('.hero2-act', { opacity: 1, y: 0, duration: 1.1 }, .95)
        .to('.discover', { opacity: 1, y: 0, duration: 1.1 }, 1.1);
    });
    gsap.timeline({ scrollTrigger: { trigger: '.hero2', start: 'top top', end: 'bottom top', scrub: true } })
      .to('.hero2-bg img', { yPercent: 14, scale: 1.1, ease: 'none' }, 0)
      .to('.hero2-in', { y: -70, opacity: 0, ease: 'none' }, 0);

    /* build sequence */
    var figs2 = gsap.utils.toArray('.seq-frame figure');
    var wds = gsap.utils.toArray('.seq-words span');
    var caps = gsap.utils.toArray('.seq-caps p');
    gsap.set(figs2.slice(1), { clipPath: 'inset(100% 0% 0% 0%)' });
    gsap.set(wds.slice(1), { yPercent: 115 });
    gsap.set(caps.slice(1), { opacity: 0, y: 16 });
    var seq = gsap.timeline({
      defaults: { ease: 'power2.inOut' },
      scrollTrigger: { trigger: '.seq', start: 'top top', end: '+=470%', pin: '.seq-pin', scrub: .6, anticipatePin: 1 }
    });
    seq.to('.seq-prog i', { scaleX: 1, ease: 'none', duration: 7.2 }, 0);
    var L = 2.5;
    for (var i = 1; i < figs2.length; i++) {
      var t = (i - 1) * L + .9;
      seq.to(figs2[i], { clipPath: 'inset(0% 0% 0% 0%)', duration: 1.1 }, t)
         .fromTo(figs2[i].querySelector('img'), { scale: 1.25 }, { scale: 1, duration: 1.5 }, t)
         .to(wds[i - 1], { yPercent: -125, opacity: 0, duration: .5, ease: 'power2.in' }, t)
         .fromTo(wds[i], { yPercent: 125, opacity: 0 }, { yPercent: 0, opacity: 1, duration: .6, ease: 'power2.out', immediateRender: false }, t + .55)
         .to(caps[i - 1], { opacity: 0, y: -16, duration: .5 }, t)
         .to(caps[i], { opacity: 1, y: 0, duration: .6 }, t + .6);
    }
    seq.to({}, { duration: .9 });

    /* services: scroll-driven 3D curved carousel */
    var cards = $$('.car-card'), cn = cards.length, cs = { pos: 0 };
    var carNo = document.getElementById('carNo');
    function carRender() {
      var sp = cards[0].offsetWidth * (isDesk ? .66 : .72);
      var rotMax = isDesk ? 44 : 38, zMax = isDesk ? 170 : 120;
      cards.forEach(function (card, i) {
        var d = i - cs.pos, a = Math.abs(d), ac = Math.min(a, 3);
        var x = d * sp * (1 - ac * .05);
        var rot = gsap.utils.clamp(-80, 80, -d * rotMax);
        var z = -ac * zMax;
        var s = 1 - ac * .09;
        card.style.transform = 'translate(-50%,-50%) translate3d(' + x.toFixed(1) + 'px,0,' + z.toFixed(1) + 'px) rotateY(' + rot.toFixed(1) + 'deg) scale(' + s.toFixed(3) + ')';
        card.style.opacity = Math.max(.12, 1 - a * .32).toFixed(2);
        card.style.zIndex = 100 - Math.round(a * 10);
        card.classList.toggle('on', a < .5);
      });
      carNo.textContent = ('0' + (Math.round(cs.pos) + 1)).slice(-2);
    }
    carRender();
    var carTween = gsap.to(cs, { pos: cn - 1, ease: 'none', onUpdate: carRender,
      scrollTrigger: { trigger: '.car', start: 'top top', end: '+=' + (cn * 75) + '%', pin: '.car-pin', scrub: .8, anticipatePin: 1 } });
    function carGo(idx) {
      idx = Math.max(0, Math.min(cn - 1, idx));
      var st = carTween.scrollTrigger;
      var y = st.start + (st.end - st.start) * (idx / (cn - 1));
      if (lenis) lenis.scrollTo(y, { duration: 1.1 }); else window.scrollTo({ top: y, behavior: 'smooth' });
    }
    document.getElementById('carPrev').addEventListener('click', function () { carGo(Math.round(cs.pos) - 1); });
    document.getElementById('carNext').addEventListener('click', function () { carGo(Math.round(cs.pos) + 1); });
    cards.forEach(function (card, i) {
      card.addEventListener('click', function (e) { if (Math.abs(i - cs.pos) > .5) { e.preventDefault(); carGo(i); } });
    });
    window.addEventListener('resize', carRender);

    /* statement fills in word by word; stat cards pop up; event cards stack (after gravelleduparc.com) */
    var ti = $('.trio-intro');
    ti.innerHTML = ti.textContent.trim().split(/\s+/).map(function (w) { return '<span class="sw">' + w + '</span>'; }).join(' ');
    gsap.set('.sw', { opacity: .2 });
    gsap.from('.trio-label', { y: 20, opacity: 0, duration: .9, ease: 'power2.out', scrollTrigger: { trigger: '.trio-label', start: 'top 90%', once: true } });
    gsap.to('.sw', { opacity: 1, stagger: .12, ease: 'none',
      scrollTrigger: { trigger: ti, start: 'top 82%', end: 'bottom 48%', scrub: true } });

    var stats = gsap.utils.toArray('.stat');
    if (isDesk) {
      gsap.from(stats, { y: 150, opacity: 0, scale: .8, rotate: function (k) { return (k % 2 ? 1 : -1) * 14; }, stagger: .22, ease: 'back.out(1.5)',
        scrollTrigger: { trigger: '.stats', start: 'top 98%', end: 'top 52%', scrub: .7 } });
    } else {
      /* mobile: the four cards pile up, each new one landing on top of the earlier ones */
      stats.forEach(function (s, k) {
        gsap.set(s, { xPercent: -50, yPercent: -50, y: 260, opacity: 0, rotate: (k % 2 ? 1 : -1) * 12, scale: .92, zIndex: k + 1 });
      });
      var sl = gsap.timeline({ scrollTrigger: { trigger: '.trio-top', start: 'top 96px', end: '+=' + (stats.length * 55) + '%', pin: true, scrub: .6, anticipatePin: 1 } });
      stats.forEach(function (s, k) {
        var tilt = (k % 2 ? 1 : -1) * (3 + k * .6);
        sl.to(s, { y: 0, opacity: 1, scale: 1, rotate: tilt, duration: 1, ease: 'back.out(1.25)' }, k * 1.1);
        for (var q = 0; q < k; q++) {
          sl.to(stats[q], { y: -(k - q) * 20, scale: 1 - (k - q) * .045, duration: .7, ease: 'power2.out' }, k * 1.1 + .15);
        }
      });
      sl.to({}, { duration: .6 });
    }

    var tc = gsap.utils.toArray('.tcard');
    tc.forEach(function (card, k) {
      gsap.from(card, { y: 120, opacity: 0, duration: 1.1, ease: 'power3.out', scrollTrigger: { trigger: card, start: 'top 92%', once: true } });
      var next = tc[k + 1];
      if (next) gsap.to(card, { scale: isDesk ? .93 : .95, ease: 'none', transformOrigin: '50% 0',
        scrollTrigger: { trigger: next, start: 'top 88%', end: 'top 26%', scrub: true } });
    });

    /* finale */
    var fl = gsap.utils.toArray('.finale-word span');
    gsap.set(fl, { yPercent: 110 });
    gsap.set('.finale-line', { opacity: 0, y: 20 });
    gsap.fromTo('.finale-pin > img', { scale: 1.3 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: '.finale', start: 'top bottom', end: '+=200%', scrub: true } });
    gsap.timeline({ defaults: { ease: 'power2.out' },
      scrollTrigger: { trigger: '.finale', start: 'top top', end: '+=120%', pin: '.finale-pin', scrub: .6, anticipatePin: 1 } })
      .to(fl, { yPercent: 0, stagger: .12, duration: 1 })
      .to('.finale-line', { opacity: 1, y: 0, duration: .8 }, '-=.2')
      .to({}, { duration: .8 });
  } else {
    /* inner pages: curtain lifts, then the headline rises */
    revealPage(function () {
      
    });
  }

  /* ---------- cursor + magnetic buttons ---------- */
  if (fine) {
    var cur = document.getElementById('cursor');
    var cx = gsap.quickTo(cur, 'x', { duration: .25, ease: 'power3' });
    var cy = gsap.quickTo(cur, 'y', { duration: .25, ease: 'power3' });
    window.addEventListener('pointermove', function (e) { cur.style.opacity = 1; cx(e.clientX); cy(e.clientY); }, { passive: true });
    $$('a,button,.pcard,.masonry figure').forEach(function (el) {
      el.addEventListener('pointerenter', function () { cur.classList.add('big'); });
      el.addEventListener('pointerleave', function () { cur.classList.remove('big'); });
    });
    $$('.btn').forEach(function (b) {
      var bx = gsap.quickTo(b, 'x', { duration: .4, ease: 'power3' }), by = gsap.quickTo(b, 'y', { duration: .4, ease: 'power3' });
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect();
        bx((e.clientX - r.left - r.width / 2) * .25); by((e.clientY - r.top - r.height / 2) * .35);
      });
      b.addEventListener('pointerleave', function () { bx(0); by(0); });
    });
  }

  window.addEventListener('load', function () { ScrollTrigger.refresh(); });
})();

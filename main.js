(function () {
  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return [].slice.call(document.querySelectorAll(s)); };
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var send = function (text) { window.open('https://wa.me/256775715352?text=' + encodeURIComponent(text), '_blank', 'noopener'); };

  /* header and floating button follow the scroll */
  var nav = $('#nav'), float = $('.wa-float'), foot = $('.foot');
  function onScroll() {
    nav.classList.toggle('stuck', window.scrollY > 40);
    var form = $('#enquiry'), r = form && form.getBoundingClientRect();
    var onForm = !!r && r.top < window.innerHeight && r.bottom > 0; /* never cover the form's send button */
    float.classList.toggle('show', !onForm && window.scrollY > window.innerHeight * .6 && foot.getBoundingClientRect().top > window.innerHeight);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  var menu = $('#menu');
  $('#open').addEventListener('click', function () { menu.showModal(); });
  $('#close').addEventListener('click', function () { menu.close(); });

  /* hero video: wide or tall file, pause button, stays still when motion is reduced or data saver is on */
  var v = $('#heroVideo');
  if (v) {
    var tall = window.matchMedia('(max-width: 700px) and (orientation: portrait)').matches;
    var pause = $('#pause');
    var label = function () { pause.textContent = v.paused ? 'Play video' : 'Pause video'; };
    if (tall) v.poster = v.dataset.tallPoster;
    v.src = tall ? v.dataset.tall : v.dataset.wide;
    v.muted = true;
    pause.hidden = false;
    v.addEventListener('play', label);
    v.addEventListener('pause', label);
    pause.addEventListener('click', function () { if (v.paused) v.play(); else v.pause(); });
    if (!still && !(navigator.connection && navigator.connection.saveData)) v.play().catch(label);
    label();
  }

  /* highlight slides */
  var slides = $$('.slide'), dots = $$('.dots button'), current = 0;
  function show(i) {
    current = (i + slides.length) % slides.length;
    slides.forEach(function (s, n) { s.classList.toggle('on', n === current); });
    dots.forEach(function (d, n) { d.setAttribute('aria-selected', n === current); d.tabIndex = n === current ? 0 : -1; });
  }
  if (slides.length) {
    dots.forEach(function (d, i) {
      d.addEventListener('click', function () { show(i); });
      d.addEventListener('keydown', function (e) {
        var step = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (step) { show(i + step); dots[current].focus(); }
      });
    });
    var x0 = 0, box = $('#slides');
    box.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    box.addEventListener('touchend', function (e) {
      var d = e.changedTouches[0].clientX - x0;
      if (Math.abs(d) > 50) show(current + (d < 0 ? 1 : -1));
    }, { passive: true });
    show(0);
  }

  /* gallery filter and viewer */
  $$('.filters button').forEach(function (b) {
    b.addEventListener('click', function () {
      $$('.filters button').forEach(function (o) { o.setAttribute('aria-pressed', o === b); });
      $$('#masonry figure').forEach(function (f) { f.hidden = b.dataset.filter !== 'All' && f.dataset.cat !== b.dataset.filter; });
    });
  });
  var lb = $('#lb');
  if (lb) {
    var at = 0;
    var visible = function () { return $$('#masonry figure:not([hidden]) a'); };
    var open = function (i) {
      var list = visible();
      at = (i + list.length) % list.length;
      var img = $('#lbImg');
      img.src = list[at].href;
      img.alt = list[at].querySelector('img').alt;
      $('#lbCap').textContent = list[at].dataset.lb;
      if (!lb.open) lb.showModal();
    };
    $$('#masonry a').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); open(visible().indexOf(a)); }); });
    $$('#lb button').forEach(function (b) { b.addEventListener('click', function () { var s = +b.dataset.step; if (s) open(at + s); else lb.close(); }); });
    lb.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') open(at + 1); if (e.key === 'ArrowLeft') open(at - 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
  }

  /* map of Uganda: pins and buttons choose the same place */
  var places = $$('.places button');
  if (places.length) {
    var choose = function (i) {
      $$('.places button, .ug .pin').forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.i === i); });
      $('#placeName').textContent = places[i].dataset.name;
      $('#placeText').textContent = places[i].dataset.text;
      $('#placePic').src = places[i].dataset.pic;
      $('#placeIcon').innerHTML = places[i].querySelector('svg').outerHTML;
    };
    $$('.places button, .ug .pin').forEach(function (b) { b.addEventListener('click', function () { choose(+b.dataset.i); }); });
  }

  /* GSAP motion. Everything is already visible without it, and none of it runs when motion is reduced. */
  if (window.gsap && window.ScrollTrigger && !still) {
    var gsap = window.gsap, ST = window.ScrollTrigger;
    gsap.registerPlugin(ST);
    var each = function (s, fn) { $$(s).forEach(fn); };
    var scrub = function (trigger, start, end) { return { trigger: trigger, start: start || 'top bottom', end: end || 'bottom top', scrub: .6 }; };
    var arrive = function (s, from, trigger) {
      if (!$(s)) return;
      from.scrollTrigger = { trigger: trigger || s, start: 'top 85%', once: true };
      gsap.from(s, from);
    };

    /* hero entrances */
    if ($('.hero')) {
      gsap.timeline({ defaults: { ease: 'expo.out' } })
        .from('.giant i', { yPercent: 110, duration: 1.4, stagger: .09 }, .15)
        .from('.hero-line', { y: 40, opacity: 0, duration: 1.1 }, .65)
        .from('.hero-act', { y: 30, opacity: 0, duration: 1 }, .85);
      gsap.to('.hero-in', { yPercent: -22, opacity: .15, ease: 'none', scrollTrigger: scrub('.hero', 'top top', 'bottom top') });
      gsap.to('.hero video', { scale: 1.18, ease: 'none', scrollTrigger: scrub('.hero', 'top top', 'bottom top') });
    }
    if ($('.page-hero')) {
      gsap.from('.page-hero .wrap > *', { y: 60, opacity: 0, duration: 1.1, stagger: .12, ease: 'expo.out' });
      gsap.fromTo('.page-hero > img', { scale: 1.2 }, { scale: 1, duration: 2.2, ease: 'power3.out' });
    }

    /* sections */
    each('.polas figure', function (f) {
      var cs = getComputedStyle(f);
      gsap.fromTo(f, { '--tx': cs.getPropertyValue('--x').trim(), '--ty': cs.getPropertyValue('--y').trim() }, { '--tx': '0%', '--ty': '0%', ease: 'none', scrollTrigger: scrub('.polas', 'top 95%', 'center 55%') });
    });
    each('.heading', function (h) { gsap.from(h.children, { y: 50, opacity: 0, duration: 1.1, stagger: .12, ease: 'expo.out', scrollTrigger: { trigger: h, start: 'top 85%', once: true } }); });
    arrive('.rate-list li', { y: 60, opacity: 0, duration: .8, stagger: .08, ease: 'power3.out' }, '.rate-list');
    arrive('.memories-tx', { y: 60, opacity: 0, duration: 1.1, ease: 'expo.out' });
    arrive('.tile', { y: 90, opacity: 0, duration: 1.1, stagger: .12, ease: 'expo.out' }, '.tiles');
    arrive('.band-in h2', { x: -70, opacity: 0, duration: 1.1, ease: 'expo.out' });
    arrive('.rope li', { y: 60, opacity: 0, duration: .9, stagger: .18, ease: 'back.out(1.6)' }, '.rope');
    each('.band > img, .enquire > img', function (im) { gsap.fromTo(im, { yPercent: -10, scale: 1.2 }, { yPercent: 10, scale: 1.2, ease: 'none', scrollTrigger: scrub(im.parentElement) }); });
    if ($('.ug')) {
      gsap.fromTo('.ug .edge', { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 2.2, ease: 'power2.inOut', scrollTrigger: { trigger: '.ug', start: 'top 80%', once: true } });
      arrive('.ug .towns li', { opacity: 0, duration: .5, stagger: .05, delay: .6 }, '.ug');
      arrive('.ug .pin', { scale: 0, duration: .8, stagger: .15, delay: 1.1, ease: 'back.out(2)' }, '.ug');
      arrive('.map-photo', { x: -60, opacity: 0, duration: 1.1, ease: 'expo.out' });
    }
    if ($('.rope-line')) gsap.fromTo('.rope-line', { clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0% 0 0)', ease: 'none', scrollTrigger: scrub('.journey-in', 'top 85%', 'center 55%') });
    arrive('.journey li', { y: 100, opacity: 0, rotate: 4, duration: 1, stagger: .16, ease: 'expo.out' }, '.journey-in');
    arrive('.steps li', { y: 50, opacity: 0, duration: .9, stagger: .12, ease: 'expo.out' }, '.steps');
    arrive('.trail > *', { scale: .85, opacity: 0, duration: 1, stagger: .1, ease: 'expo.out' }, '.trail');
    each('.split', function (row) {
      gsap.from(row.querySelector('.split-ph'), { clipPath: 'inset(0 0 100% 0)', duration: .8, ease: 'power3.out', scrollTrigger: { trigger: row, start: 'top 95%', once: true } });
      gsap.from(row.querySelector('.split-tx').children, { y: 40, opacity: 0, duration: .9, stagger: .08, ease: 'expo.out', scrollTrigger: { trigger: row, start: 'top 65%', once: true } });
    });
    arrive('.reveal', { clipPath: 'inset(0 100% 0 0)', duration: .8, ease: 'power3.out' });
    var again, remeasure = function () { clearTimeout(again); again = setTimeout(function () { ST.refresh(); }, 150); };
    window.addEventListener('load', remeasure);
    each('img[loading="lazy"]', function (im) { if (!im.complete) im.addEventListener('load', remeasure, { once: true }); });
  }

  /* forms open WhatsApp with the message filled in */
  var f = $('#enquiry');
  if (f) f.addEventListener('submit', function (e) {
    e.preventDefault();
    var msg = f.querySelector('.msg'), el = f.elements;
    if (!el.namedItem('name').value.trim()) { msg.textContent = 'Please add your name.'; el.namedItem('name').focus(); return; }
    msg.textContent = '';
    send(['Hello Sipi Valley Adventures, I would like to book a trip.', 'Trip: ' + el.trip.value,
      el.date.value && 'Date: ' + el.date.value, el.people.value && 'People: ' + el.people.value,
      'Name: ' + el.namedItem('name').value.trim(), el.notes.value && 'Notes: ' + el.notes.value].filter(Boolean).join('\n'));
  });
  var cb = $('#callback');
  if (cb) cb.addEventListener('submit', function (e) {
    e.preventDefault();
    var phone = cb.elements.phone.value.trim(), msg = cb.querySelector('.msg');
    if (phone.replace(/\D/g, '').length < 9) { msg.textContent = 'Please add your phone number.'; return; }
    msg.textContent = '';
    send('Hello Sipi Valley Adventures, please call me back on ' + phone + '.');
  });
})();

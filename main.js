(function () {
  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return [].slice.call(document.querySelectorAll(s)); };
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var send = function (text) { window.open('https://wa.me/256775715352?text=' + encodeURIComponent(text), '_blank', 'noopener'); };

  /* header and floating button follow the scroll */
  var nav = $('#nav'), float = $('.wa-float'), foot = $('.foot');
  function onScroll() {
    nav.classList.toggle('stuck', window.scrollY > 40);
    float.classList.toggle('show', window.scrollY > window.innerHeight * .6 && foot.getBoundingClientRect().top > window.innerHeight);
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

  /* map: Leaflet loads only when the section is close, to save mobile data */
  var mapEl = $('#sipiMap');
  if (mapEl && 'IntersectionObserver' in window) {
    var picks = $$('.places button'), map = null, pins = [], chosen = 0;
    var choose = function (i, move) {
      chosen = i;
      picks.forEach(function (b, n) { b.setAttribute('aria-pressed', n === i); });
      $('#placeName').textContent = picks[i].querySelector('span').textContent;
      $('#placeText').textContent = picks[i].dataset.text;
      pins.forEach(function (p, n) { p.getElement().firstChild.classList.toggle('on', n === i); p.setZIndexOffset(n === i ? 500 : 0); });
      if (map && move) {
        var to = [+picks[i].dataset.lat, +picks[i].dataset.lon];
        if (still) map.setView(to, 16); else map.flyTo(to, 16, { duration: 1.6 });
      }
    };
    picks.forEach(function (b, i) { b.addEventListener('click', function () { choose(i, true); }); });
    var draw = function () {
      mapEl.textContent = '';
      map = L.map(mapEl, { scrollWheelZoom: false, dragging: !L.Browser.mobile });
      L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 18, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors' }).addTo(map);
      var points = picks.map(function (b) { return [+b.dataset.lat, +b.dataset.lon]; });
      /* on wide screens keep every pin clear of the card and the chips */
      map.fitBounds(points, window.innerWidth > 1000 ? { paddingTopLeft: [480, 110], paddingBottomRight: [80, 150] } : { padding: [48, 48] });
      pins = points.map(function (p, i) {
        return L.marker(p, { icon: L.divIcon({ className: '', html: '<span class="pin">' + (i + 1) + '</span>', iconSize: [34, 34] }), title: picks[i].querySelector('span').textContent })
          .addTo(map).on('click', function () { choose(i, false); });
      });
      choose(chosen, false);
    };
    var watch = new IntersectionObserver(function (found) {
      if (!found[0].isIntersecting) return;
      watch.disconnect();
      var css = document.createElement('link'), js = document.createElement('script');
      css.rel = 'stylesheet'; css.href = 'https://unpkg.com/leaflet@1.9.4/dist/leaflet.css';
      js.src = 'https://unpkg.com/leaflet@1.9.4/dist/leaflet.js';
      css.onload = function () { document.head.appendChild(js); };
      js.onload = draw;
      document.head.appendChild(css);
    }, { rootMargin: '600px' });
    watch.observe(mapEl);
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
    if ($('.h-tours')) {
      gsap.from('.h-tours .h-copy > *', { y: 60, opacity: 0, duration: 1.1, stagger: .12, ease: 'expo.out' });
      gsap.from('.col img', { yPercent: 100, duration: 1.5, stagger: .15, ease: 'expo.out' });
      each('.col img', function (im, i) { gsap.fromTo(im, { scale: 1.25 }, { scale: 1, objectPosition: i === 1 ? '50% 80%' : '50% 20%', ease: 'none', scrollTrigger: scrub('.h-tours', 'top top') }); });
    }
    if ($('.h-gallery')) {
      gsap.from('.h-gallery h1', { yPercent: 60, opacity: 0, duration: 1.3, ease: 'expo.out' });
      each('.row', function (r, i) { gsap.fromTo(r, { x: i ? -260 : 0 }, { x: i ? 160 : -520, ease: 'none', scrollTrigger: scrub('.h-gallery', 'top top') }); });
    }
    if ($('.h-about')) {
      gsap.from('.h-about-top > *', { y: 70, opacity: 0, duration: 1.2, stagger: .15, ease: 'expo.out' });
      gsap.fromTo('.grow', { width: '82%', borderRadius: 60 }, { width: '100%', borderRadius: 0, ease: 'none', scrollTrigger: scrub('.grow', 'top 85%', 'top 15%') });
      gsap.fromTo('.grow img', { scale: 1.3 }, { scale: 1, ease: 'none', scrollTrigger: scrub('.grow') });
    }
    if ($('.h-contact')) {
      gsap.from('.glass', { x: -80, opacity: 0, duration: 1.3, ease: 'expo.out', delay: .2 });
      gsap.fromTo('.h-contact > img', { scale: 1.2 }, { scale: 1, duration: 2.2, ease: 'power3.out' });
    }
    if ($('.book-pic')) {
      gsap.from('.book-pic', { clipPath: 'inset(100% 0 0 0 round 28px)', duration: 1.3, ease: 'expo.inOut' });
      gsap.from('.book .enquiry > label, .book .enquiry > .two', { y: 30, opacity: 0, duration: .8, stagger: .07, ease: 'power3.out', delay: .3 });
    }

    /* sections */
    each('.ribbon-track', function (t) { gsap.fromTo(t, { xPercent: 0 }, { xPercent: -45, ease: 'none', scrollTrigger: scrub('.ribbon') }); });
    each('.polas figure', function (f) {
      var cs = getComputedStyle(f);
      gsap.fromTo(f, { '--tx': cs.getPropertyValue('--x').trim(), '--ty': cs.getPropertyValue('--y').trim() }, { '--tx': '0%', '--ty': '0%', ease: 'none', scrollTrigger: scrub('.polas', 'top 95%', 'center 55%') });
    });
    each('.heading', function (h) { gsap.from(h.children, { y: 50, opacity: 0, duration: 1.1, stagger: .12, ease: 'expo.out', scrollTrigger: { trigger: h, start: 'top 85%', once: true } }); });
    arrive('.memories-tx', { y: 60, opacity: 0, duration: 1.1, ease: 'expo.out' });
    arrive('.tile', { y: 90, opacity: 0, duration: 1.1, stagger: .12, ease: 'expo.out' }, '.tiles');
    arrive('.band-in h2', { x: -70, opacity: 0, duration: 1.1, ease: 'expo.out' });
    arrive('.rope li', { y: 60, opacity: 0, duration: .9, stagger: .18, ease: 'back.out(1.6)' }, '.rope');
    each('.band > img, .enquire > img', function (im) { gsap.fromTo(im, { yPercent: -10, scale: 1.2 }, { yPercent: 10, scale: 1.2, ease: 'none', scrollTrigger: scrub(im.parentElement) }); });
    arrive('.map-head h2', { yPercent: 50, opacity: 0, duration: 1.2, ease: 'expo.out' }, '.map-head');
    if ($('.rope-line')) gsap.fromTo('.rope-line', { clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0% 0 0)', ease: 'none', scrollTrigger: scrub('.journey-in', 'top 85%', 'center 55%') });
    arrive('.journey li', { y: 100, opacity: 0, rotate: 4, duration: 1, stagger: .16, ease: 'expo.out' }, '.journey-in');
    arrive('.steps li', { y: 50, opacity: 0, duration: .9, stagger: .12, ease: 'expo.out' }, '.steps');
    arrive('.trail > *', { scale: .85, opacity: 0, duration: 1, stagger: .1, ease: 'expo.out' }, '.trail');
    each('.split', function (row) {
      gsap.from(row.querySelector('.split-ph'), { clipPath: 'inset(0 0 100% 0)', duration: 1.3, ease: 'expo.inOut', scrollTrigger: { trigger: row, start: 'top 75%', once: true } });
      gsap.from(row.querySelector('.split-tx').children, { y: 40, opacity: 0, duration: .9, stagger: .08, ease: 'expo.out', scrollTrigger: { trigger: row, start: 'top 65%', once: true } });
    });
    arrive('.reveal', { clipPath: 'inset(0 100% 0 0)', duration: 1.4, ease: 'expo.inOut' });
    window.addEventListener('load', function () { ST.refresh(); });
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

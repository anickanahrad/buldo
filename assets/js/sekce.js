/* Sekce homepage: hero slider, rozsvěcení textu, skládané karty, pro koho, reference */
(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));

  /* ---------- Hero slider: přepínání podle průběhu v tečkách ---------- */
  const slider = document.querySelector('.hero-slider');
  if (slider) {
    const slides = [...slider.querySelectorAll('.hero-slide')];
    const dots = [...slider.querySelectorAll('.hero-dots button')];
    const video = slider.querySelector('.hero-video');
    let cur = 0;
    const go = i => {
      cur = (i + slides.length) % slides.length;
      slides.forEach((s, j) => { s.classList.toggle('is-active', j === cur); s.setAttribute('aria-hidden', String(j !== cur)); });
      dots.forEach((d, j) => {
        d.setAttribute('aria-selected', String(j === cur));
        const fill = d.querySelector('i'); fill.style.animation = 'none'; void fill.offsetWidth; fill.style.animation = '';
      });
      if (video) { if (cur === 0) { const p = video.play(); if (p) p.catch(() => {}); } else video.pause(); }
    };
    dots.forEach((d, j) => {
      d.addEventListener('click', () => go(j));
      d.querySelector('i').addEventListener('animationend', () => { if (j === cur) go(cur + 1); });
    });
    if (reduce) dots.forEach(d => d.addEventListener('click', () => {}));
    slider.addEventListener('mouseenter', () => slider.classList.add('is-paused'));
    slider.addEventListener('mouseleave', () => slider.classList.remove('is-paused'));
    // swipe na mobilu
    let x0 = null;
    slider.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
    slider.addEventListener('touchend', e => {
      if (x0 === null) return;
      const dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 50) go(cur + (dx < 0 ? 1 : -1));
    });
    // mimo obrazovku slider stojí
    new IntersectionObserver(([e]) => slider.classList.toggle('is-paused', !e.isIntersecting), { threshold: .2 }).observe(slider);
  }

  /* ---------- Text se rozsvěcuje slovo po slově ---------- */
  const st = document.querySelector('.statement');
  const words = st ? [...st.querySelectorAll('.w')] : [];
  ['BULDO'].forEach(k => words.forEach(w => { if (w.textContent.startsWith(k)) w.classList.add('hl'); }));

  /* ---------- Skládané karty ---------- */
  const steps = [...document.querySelectorAll('.step')];

  // ukázky v kartách: psaní textu a postupné zobrazení, jakmile je karta vidět
  const typeIn = el => {
    const txt = el.dataset.type, box = el.parentElement; let i = 0;
    setTimeout(() => {
      box.classList.add('is-typing');
      const t = setInterval(() => { el.textContent = txt.slice(0, ++i); if (i >= txt.length) { clearInterval(t); setTimeout(() => box.classList.remove('is-typing'), 400); } }, 45);
    }, +(el.dataset.delay || 300));
  };
  const stepIO = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting || e.target.classList.contains('play')) return;
    e.target.classList.add('play');
    e.target.querySelectorAll('[data-type]').forEach(el => reduce ? (el.textContent = el.dataset.type) : typeIn(el));
  }), { threshold: .45 });
  steps.forEach(c => stepIO.observe(c));
  const audIO = new IntersectionObserver(entries => entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('play'); audIO.unobserve(e.target); } }), { threshold: .5 });
  document.querySelectorAll('.aud').forEach(c => reduce ? c.classList.add('play') : audIO.observe(c));

  let ticking = false;
  const update = () => {
    ticking = false;
    if (st) {
      const r = st.getBoundingClientRect();
      const p = clamp(-r.top / (st.offsetHeight - window.innerHeight) * 1.15);
      const n = Math.round(p * words.length);
      words.forEach((w, i) => w.classList.toggle('on', i < n));
    }
    steps.forEach((card, i) => {
      const next = steps[i + 1];
      if (!next || reduce) { card.style.transform = ''; return; }
      const top = parseFloat(getComputedStyle(card).top);
      const nr = next.getBoundingClientRect();
      // jak moc už další karta zakryla tuhle (0 až 1)
      const p = clamp(1 - (nr.top - top) / (card.offsetHeight + 48));
      card.style.transform = p > 0 ? `scale(${1 - p * .06})` : '';
      card.style.filter = p > 0 ? `brightness(${1 - p * .12})` : '';
    });
  };
  const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  update();

  /* ---------- Pro koho: svislý scroll posouvá pás karet do strany ---------- */
  const who = document.querySelector('.who');
  if (who && !reduce) {
    const track = who.querySelector('.who-track'), bar = who.querySelector('.who-progress');
    let dist = 0;
    const size = () => {
      if (window.innerWidth <= 960) { who.style.height = ''; dist = 0; return; }
      dist = Math.max(0, track.scrollWidth - window.innerWidth);
      who.style.height = `calc(100vh + ${dist}px)`;
    };
    const move = () => {
      if (!dist) return;
      const r = who.getBoundingClientRect();
      const p = clamp(-r.top / (who.offsetHeight - window.innerHeight));
      track.style.transform = `translateX(${-p * dist}px)`;
      bar.style.setProperty('--p', p);
    };
    size(); move();
    window.addEventListener('resize', () => { size(); move(); });
    window.addEventListener('scroll', () => requestAnimationFrame(move), { passive: true });
  }

  /* ---------- Reference: karusel s hlavní kartou uprostřed ---------- */
  const stage = document.querySelector('.refs-stage');
  if (stage) {
    const cards = [...stage.querySelectorAll('.quote')], n = cards.length;
    const count = document.querySelector('.refs-count');
    let cur = 0;
    const show = i => {
      cur = (i + n) % n;
      cards.forEach((c, j) => {
        let pos = j - cur;
        if (pos > n / 2) pos -= n;
        if (pos < -n / 2) pos += n;
        c.style.setProperty('--pos', pos);
        c.style.setProperty('--abs', Math.min(Math.abs(pos), 2));
        c.classList.toggle('is-active', pos === 0);
        c.classList.toggle('is-far', Math.abs(pos) > 1);
        c.setAttribute('aria-hidden', String(pos !== 0));
      });
      if (count) count.textContent = `${cur + 1} / ${n}`;
    };
    document.querySelector('.r-prev').addEventListener('click', () => show(cur - 1));
    document.querySelector('.r-next').addEventListener('click', () => show(cur + 1));
    cards.forEach((c, j) => c.addEventListener('click', () => { if (j !== cur) show(j); }));
    let sx = null;
    stage.addEventListener('touchstart', e => { sx = e.touches[0].clientX; }, { passive: true });
    stage.addEventListener('touchend', e => {
      if (sx === null) return;
      const dx = e.changedTouches[0].clientX - sx; sx = null;
      if (Math.abs(dx) > 40) show(cur + (dx < 0 ? 1 : -1));
    });
    show(0);
  }
})();

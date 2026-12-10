/* Shared interactions for www.rashedrahman.com */
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // Scroll progress bar
  const bar = document.createElement('div'); bar.className = 'sprog'; bar.setAttribute('aria-hidden', 'true');
  document.body.prepend(bar);

  // Back to top button
  const top = document.createElement('button');
  top.className = 'totop'; top.type = 'button'; top.setAttribute('aria-label', 'Back to top');
  top.innerHTML = '<svg viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';
  top.addEventListener('click', () => scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }));
  document.body.append(top);

  const nav = $('.nav');
  let ticking = false;
  const onScroll = () => {
    const h = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = `scaleX(${h > 0 ? Math.min(1, scrollY / h) : 0})`;
    nav && nav.classList.toggle('scrolled', scrollY > 8);
    top.classList.toggle('on', scrollY > innerHeight * 1.2);
    const tl = $('.tl');
    if (tl) {
      const r = tl.getBoundingClientRect(), mid = innerHeight * 0.6;
      tl.style.setProperty('--fill', Math.max(0, Math.min(100, (mid - r.top) / r.height * 100)) + '%');
    }
    ticking = false;
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', onScroll);
  onScroll();

  // Mobile menu: Escape, outside click, scroll lock
  const menu = $('#menu'), links = $('#links');
  if (menu && links) {
    const close = () => { links.classList.remove('open'); menu.setAttribute('aria-expanded', 'false'); document.body.classList.remove('menu-open'); };
    new MutationObserver(() => document.body.classList.toggle('menu-open', links.classList.contains('open') && innerWidth <= 860))
      .observe(links, { attributes: true, attributeFilter: ['class'] });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && links.classList.contains('open')) { close(); menu.focus(); } });
    document.addEventListener('click', e => { if (links.classList.contains('open') && !links.contains(e.target) && !menu.contains(e.target)) close(); });
    links.addEventListener('click', e => { if (e.target.closest('a')) close(); });
    addEventListener('resize', () => { if (innerWidth > 860) close(); });
  }

  // Scrollspy: highlight the nav link for the section in view
  const spy = $$('.nav ul a').map(a => { const id = (a.getAttribute('href') || '').replace(/^\/?#/, ''); const sec = id && !id.includes('/') && document.getElementById(id); return sec ? [a, sec] : null; }).filter(Boolean);
  if (spy.length) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) spy.forEach(([a, s]) => a.classList.toggle('active', s === e.target));
    }), { rootMargin: '-45% 0px -50% 0px' });
    spy.forEach(([, s]) => io.observe(s));
  }

  // Reveal on scroll (only for content not already on screen)
  if (!reduce && 'IntersectionObserver' in window) {
    const groups = ['.svhead', '.sv', '.case', '.tq', '.tl > li', '.edu > div', '.skills > div', '.help > div', '.faq details', '.steps > div', '.pc', '.contact form', '#reviews .head', '.xp > div:first-child', '.story > div:first-child'];
    const rio = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); rio.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
    groups.forEach(sel => $$(sel).forEach((el, i) => {
      if (el.getBoundingClientRect().top < innerHeight) return;
      el.classList.add('rv'); el.style.setProperty('--d', (i % 4) * 0.07 + 's'); rio.observe(el);
    }));
  }

  // Count-up numbers in the stats strip
  const counters = $$('.stat b, .kp b');
  if (counters.length && !reduce) {
    const cio = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return; cio.unobserve(e.target);
      const el = e.target, txt = el.textContent.trim(), m = txt.match(/^([^\d]*)([\d,]+(?:\.\d+)?)(.*)$/);
      if (!m) return;
      const end = parseFloat(m[2].replace(/,/g, '')), dec = (m[2].split('.')[1] || '').length, comma = m[2].includes(','), t0 = performance.now(), dur = 1200;
      const fmt = v => { let s = v.toFixed(dec); if (comma) s = Number(s).toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec }); return m[1] + s + m[3]; };
      const step = t => { const k = Math.min(1, (t - t0) / dur), ease = 1 - Math.pow(1 - k, 3); el.textContent = fmt(end * ease); if (k < 1) requestAnimationFrame(step); else el.textContent = txt; };
      requestAnimationFrame(step);
    }), { threshold: .6 });
    counters.forEach(c => cio.observe(c));
  }

  // Hero portrait: gentle tilt that follows the pointer (desktop only)
  const vis = $('.visual'), me = $('.visual .me');
  if (vis && !reduce && matchMedia('(hover: hover) and (min-width: 901px)').matches) {
    const hero = $('.hero');
    hero.addEventListener('pointermove', e => {
      const r = hero.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      vis.style.transform = `perspective(900px) rotateY(${x * 5}deg) rotateX(${-y * 4}deg)`;
      if (me) me.style.transform = `translate(${x * 10}px, ${y * 6}px)`;
    });
    hero.addEventListener('pointerleave', () => { vis.style.transform = ''; if (me) me.style.transform = ''; });
  }

  // Contact form: field-by-field feedback
  const form = $('#form');
  if (form) {
    const rules = {
      'f-name': v => v.length > 1 || 'Enter your name.',
      'f-email': v => /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v) || 'Enter a valid email address, like name@company.com.',
      'f-phone': v => !v || /^[+\d][\d\s()-]{6,}$/.test(v) || 'Enter a valid phone number, or leave it blank.',
      'f-msg': v => v.length > 4 || 'Tell me a little about what you need.'
    };
    const checks = {};
    Object.keys(rules).forEach(id => {
      const f = document.getElementById(id); if (!f) return;
      const msg = document.createElement('span'); msg.className = 'err-msg'; msg.id = id + '-err'; msg.setAttribute('aria-live', 'polite');
      f.insertAdjacentElement('afterend', msg); f.setAttribute('aria-describedby', msg.id);
      const check = () => { const r = rules[id](f.value.trim()); const ok = r === true; f.classList.toggle('invalid', !ok); f.classList.toggle('valid', ok && !!f.value.trim()); f.setAttribute('aria-invalid', !ok); msg.textContent = ok ? '' : r; return ok; };
      checks[id] = check;
      f.addEventListener('blur', () => { if (f.value.trim() || f.dataset.touched) check(); f.dataset.touched = 1; });
      f.addEventListener('input', () => { if (f.classList.contains('invalid')) check(); });
    });
    form.addEventListener('submit', () => { Object.values(checks).forEach(c => c()); const bad = form.querySelector('.invalid'); if (bad) bad.focus(); }, true);
  }
})();

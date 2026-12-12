(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // header shadow
  const hdr = $('.hdr');
  const onScroll = () => hdr && hdr.classList.toggle('scrolled', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // mega menu (click / keyboard)
  $$('.has-mega > button').forEach(b => b.addEventListener('click', () => {
    const p = b.parentElement; const o = p.classList.toggle('open');
    b.setAttribute('aria-expanded', o);
  }));
  document.addEventListener('click', e => {
    $$('.has-mega.open').forEach(m => { if (!m.contains(e.target)) { m.classList.remove('open'); m.firstElementChild.setAttribute('aria-expanded', false); } });
  });

  // mobile drawer
  const drawer = $('.drawer');
  $$('[data-drawer]').forEach(b => b.addEventListener('click', () => {
    const o = drawer.classList.toggle('open');
    document.body.style.overflow = o ? 'hidden' : '';
    $('.burger')?.setAttribute('aria-expanded', o);
  }));
  addEventListener('keydown', e => { if (e.key === 'Escape') { drawer?.classList.remove('open'); document.body.style.overflow = ''; closeLb(); } });

  // reveal on scroll
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(en => {
    if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
  }), { rootMargin: '0px 0px -8% 0px' }) : null;
  $$('.rv').forEach((el, i) => io ? io.observe(el) : el.classList.add('in'));

  // count-up stats
  $$('[data-count]').forEach(el => {
    const end = +el.dataset.count; let done = false;
    const run = () => { if (done) return; done = true; const t0 = performance.now();
      const tick = t => { const k = Math.min(1, (t - t0) / 1400); el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(tick); };
      requestAnimationFrame(tick); };
    if (!io || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    new IntersectionObserver((es, o) => es.forEach(en => { if (en.isIntersecting) { run(); o.disconnect(); } })).observe(el);
  });

  // product filters
  const fbtns = $$('.filters button');
  const applyFilter = c => {
    fbtns.forEach(x => x.setAttribute('aria-pressed', x.dataset.f === c));
    $$('.pgrid[data-filterable] .pcard').forEach(p => p.hidden = c !== 'all' && p.dataset.cat !== c);
  };
  fbtns.forEach(b => b.addEventListener('click', () => {
    applyFilter(b.dataset.f);
    history.replaceState(null, '', b.dataset.f === 'all' ? location.pathname : '#' + b.dataset.f);
  }));
  if (fbtns.length && location.hash && fbtns.some(b => b.dataset.f === location.hash.slice(1))) applyFilter(location.hash.slice(1));

  // lightbox
  const lb = $('.lightbox');
  function closeLb() { lb?.classList.remove('open'); }
  $$('.gal figure').forEach(f => f.addEventListener('click', () => {
    if (!lb) return; const img = f.querySelector('img');
    $('img', lb).src = img.dataset.full || img.src; $('img', lb).alt = img.alt;
    $('p', lb).textContent = f.querySelector('figcaption')?.textContent || '';
    lb.classList.add('open'); $('button', lb).focus();
  }));
  lb?.addEventListener('click', e => { if (e.target === lb || e.target.closest('button')) closeLb(); });

  // enquiry form → WhatsApp / email
  const form = $('#enquiry');
  if (form) {
    const qp = new URLSearchParams(location.search).get('product');
    if (qp) { const sel = form.elements.product; [...sel.options].forEach(o => { if (o.value === qp) sel.value = qp; }); }
    const compose = () => {
      const f = form.elements;
      if (!f.name.value.trim() || !f.phone.value.trim()) { $('.err', form).style.display = 'block'; return null; }
      $('.err', form).style.display = 'none';
      const lines = [
        'Enquiry from website — Shree Meenakshi Polymers', '',
        'Name: ' + f.name.value.trim(),
        f.company.value.trim() && 'Company: ' + f.company.value.trim(),
        'Phone: ' + f.phone.value.trim(),
        f.email.value.trim() && 'Email: ' + f.email.value.trim(),
        f.city.value.trim() && 'City: ' + f.city.value.trim(),
        f.product.value && 'Product: ' + f.product.value,
        f.qty.value.trim() && 'Quantity / size: ' + f.qty.value.trim(),
        f.message.value.trim() && '', f.message.value.trim()
      ].filter(x => x !== '' && x !== false && x != null);
      return lines.join('\n');
    };
    $('[data-send="wa"]', form).addEventListener('click', () => {
      const m = compose(); if (m) window.open('https://wa.me/' + form.dataset.wa + '?text=' + encodeURIComponent(m), '_blank', 'noopener');
    });
    $('[data-send="mail"]', form).addEventListener('click', () => {
      const m = compose(); if (m) location.href = 'mailto:' + form.dataset.mail + '?subject=' + encodeURIComponent('Enquiry: ' + (form.elements.product.value || 'Products')) + '&body=' + encodeURIComponent(m);
    });
  }
  $$('[data-year]').forEach(e => e.textContent = new Date().getFullYear());
})();

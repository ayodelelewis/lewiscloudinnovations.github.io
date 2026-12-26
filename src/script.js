{
  const menu = document.getElementById('menu'), nav = document.getElementById('nav');
  const main = document.getElementById('main');
  const toggle = open => {
    nav.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', open);
    menu.setAttribute('aria-label', open ? 'Close menu' : 'Menu');
    document.body.style.overflow = open ? 'hidden' : '';
  };
  menu.addEventListener('click', () => toggle(!nav.classList.contains('open')));
  nav.addEventListener('click', e => { if (e.target.closest('a')) toggle(false); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { toggle(false); menu.focus(); } });
  matchMedia('(min-width:1001px)').addEventListener('change', () => toggle(false));

  const copy = document.getElementById('copy'), addr = document.getElementById('addr');
  if (copy) copy.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(addr.textContent); copy.textContent = 'Copied'; }
    catch { getSelection().selectAllChildren(addr); copy.textContent = 'Selected, now copy it'; }
    setTimeout(() => copy.textContent = 'Copy the address', 2500);
  });

  // Preview only: every page sits in one file, and the address after # picks one.
  const pages = [...document.querySelectorAll('[data-page]')];
  if (pages.length) {
    const show = first => {
      const name = location.hash.slice(1) || 'home', page = pages.find(p => p.dataset.page === name);
      if (!page) return;
      for (const p of pages) p.hidden = p !== page;
      for (const a of nav.children) a.getAttribute('href') === '#' + name ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current');
      document.title = page.dataset.title;
      scrollTo({ top: 0, behavior: 'instant' });
      if (first !== true) main.focus({ preventScroll: true });
    };
    addEventListener('hashchange', show);
    show(true);
  }
}

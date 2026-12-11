(() => {
  const root = document.documentElement;
  let t; try { t = localStorage.getItem('edi-theme') } catch {}
  root.dataset.theme = t === 'light' ? 'light' : 'dark';
  addEventListener('DOMContentLoaded', () => document.querySelector('.theme').onclick = () => {
    const next = root.dataset.theme === 'light' ? 'dark' : 'light';
    root.dataset.theme = next;
    try { localStorage.setItem('edi-theme', next) } catch {}
  });
})();

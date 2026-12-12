(() => {
  const s = document.currentScript, r = document.documentElement;
  let l = 'en', t = s.dataset.t;
  try { l = localStorage.getItem('edi-lang') === 'fa' ? 'fa' : 'en'; t = localStorage.getItem(s.dataset.k) || t } catch {}
  r.lang = l; r.dir = l === 'fa' ? 'rtl' : 'ltr'; r.dataset.theme = t;
})();

const root = document.documentElement;
const get = (k, d) => { try { return localStorage.getItem(k) || d } catch { return d } };
const put = (k, v) => { try { localStorage.setItem(k, v) } catch {} };
let L = get('showcase-lang', get('edi-lang', 'en') === 'fa' ? 'fa' : 'en'), T = get('showcase-theme', 'dark');
const lb = document.querySelector('[data-act=lang]');
const apply = () => {
  root.lang = L; root.dir = L === 'fa' ? 'rtl' : 'ltr'; root.dataset.theme = T;
  document.querySelectorAll('[data-en]').forEach(el => el.textContent = el.dataset[L]);
  lb.textContent = L === 'fa' ? 'EN' : 'FA';
};
lb.onclick = () => { L = L === 'fa' ? 'en' : 'fa'; put('showcase-lang', L); apply() };
document.querySelector('[data-act=theme]').onclick = () => { T = T === 'dark' ? 'light' : 'dark'; put('showcase-theme', T); apply() };
apply();
const io = new IntersectionObserver(es => es.forEach(x => {
  if (!x.isIntersecting) return;
  x.target.classList.add('in');
  const f = x.target.querySelector('iframe[data-src]'); if (f) { f.src = f.dataset.src; f.removeAttribute('data-src') }
  io.unobserve(x.target);
}), {rootMargin: '200px'});
document.querySelectorAll('.reveal').forEach((el, i) => { el.style.transitionDelay = (i % 3) * 90 + 'ms'; io.observe(el) });
document.querySelectorAll('.sw').forEach(s => s.style.background = s.dataset.c);
document.querySelectorAll('.chips [data-f]').forEach(b => b.onclick = () => {
  document.querySelectorAll('.chips button').forEach(x => x.classList.toggle('on', x === b));
  document.querySelectorAll('.sc').forEach(c => c.hidden = b.dataset.f !== 'all' && c.dataset.cat !== b.dataset.f);
});
document.querySelectorAll('.sc').forEach(c => {
  c.onpointermove = e => { const r = c.getBoundingClientRect(); c.style.setProperty('--ry', ((e.clientX - r.x) / r.width - .5) * 8 + 'deg'); c.style.setProperty('--rx', (.5 - (e.clientY - r.y) / r.height) * 8 + 'deg') };
  c.onpointerleave = () => { c.style.setProperty('--rx', '0deg'); c.style.setProperty('--ry', '0deg') };
});
const st = document.getElementById('stage');
if (st) { const f = st.querySelector('iframe'); f.src = f.dataset.src; f.removeAttribute('data-src') }
document.querySelectorAll('[data-dev]').forEach(b => b.onclick = () => {
  document.querySelectorAll('[data-dev]').forEach(x => x.classList.toggle('on', x === b)); st.classList.toggle('mob', b.dataset.dev === 'mob');
});

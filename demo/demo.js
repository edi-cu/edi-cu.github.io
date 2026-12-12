const b = document.body, id = b.dataset.id, root = document.documentElement;
const get = (k, d) => { try { return localStorage.getItem(`d-${id}-${k}`) || d } catch { return d } };
const put = (k, v) => { try { localStorage.setItem(`d-${id}-${k}`, v) } catch {} };
let L = get('l', b.dataset.l), T = get('t', b.dataset.t);
const lb = document.querySelector('[data-act=lang]'), toast = document.getElementById('toast');
const apply = () => {
  root.lang = L; root.dir = L === 'fa' ? 'rtl' : 'ltr'; root.dataset.theme = T;
  document.querySelectorAll('[data-en]').forEach(el => el.textContent = el.dataset[L]);
  document.querySelectorAll('[data-ph-fa]').forEach(el => el.placeholder = L === 'fa' ? el.dataset.phFa : 'Search…');
  document.querySelectorAll('[data-per]').forEach(el => el.textContent = (L === 'fa' ? '/' : '/') + (yearly ? (L === 'fa' ? 'سال' : 'yr') : (L === 'fa' ? 'ماه' : 'mo')));
  lb.textContent = L === 'fa' ? 'EN' : 'FA';
};
const say = (en, fa) => { toast.textContent = L === 'fa' ? fa : en; toast.classList.add('on'); setTimeout(() => toast.classList.remove('on'), 1800) };
let yearly = false;
document.querySelector('[data-act=theme]').onclick = () => { T = T === 'dark' ? 'light' : 'dark'; put('t', T); apply() };
lb.onclick = () => { L = L === 'fa' ? 'en' : 'fa'; put('l', L); apply() };
let cart = 0;
document.querySelectorAll('[data-cart]').forEach(x => x.onclick = () => {
  const c = document.getElementById('cart'); if (c) c.textContent = ++cart;
  x.classList.add('on'); say(x.dataset.toastEn, x.dataset.toastFa);
});
document.querySelectorAll('.tabs2 [data-t]').forEach(x => x.onclick = () => {
  document.querySelectorAll('.tabs2 button').forEach(y => y.classList.toggle('on', y === x));
  document.querySelectorAll('[data-c]').forEach(c => c.hidden = x.dataset.t !== '' && c.dataset.c !== x.dataset.t);
});
const q = document.getElementById('q');
if (q) q.oninput = () => document.querySelectorAll('[data-s]').forEach(c => c.hidden = !c.dataset.s.includes(q.value.trim().toLowerCase()) && !c.textContent.toLowerCase().includes(q.value.trim().toLowerCase()));
document.querySelectorAll('.slot').forEach(s => s.onclick = () => document.querySelectorAll('.slot').forEach(o => o.classList.toggle('on', o === s)));
const bk = document.getElementById('book-btn');
if (bk) bk.onclick = () => document.querySelector('.slot.on') ? say(bk.dataset.okEn, bk.dataset.okFa) : say(bk.dataset.noEn, bk.dataset.noFa);
document.querySelectorAll('#bill [data-y]').forEach(x => x.onclick = () => {
  yearly = x.dataset.y === '1';
  document.querySelectorAll('#bill button').forEach(y => y.classList.toggle('on', y === x));
  document.querySelectorAll('[data-m]').forEach(p => p.textContent = yearly ? p.dataset.y : p.dataset.m); apply();
});
const bars = document.getElementById('bars');
const draw = i => bars && [...bars.children].forEach((el, n) => el.style.height = JSON.parse(bars.dataset.b)[i][n] + '%');
document.querySelectorAll('#range [data-r]').forEach(x => x.onclick = () => {
  document.querySelectorAll('#range button').forEach(y => y.classList.toggle('on', y === x)); draw(+x.dataset.r);
});
draw(0);
setTimeout(() => document.querySelectorAll('[data-w]').forEach(i => i.style.width = i.dataset.w + '%'), 300);
apply();

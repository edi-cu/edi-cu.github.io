const save = l => { try { localStorage.setItem('edi-lang', l) } catch {} };
document.querySelectorAll('[data-lang]').forEach(a => a.onclick = () => { save(a.dataset.lang); a.href += location.hash });
const btn = document.querySelector('.menu'), nav = document.querySelector('nav');
const toggle = open => { nav.classList.toggle('open', open); btn.setAttribute('aria-expanded', open) };
btn.onclick = () => toggle(!nav.classList.contains('open'));
nav.onclick = () => toggle(false);
document.getElementById('year').textContent = new Date().getFullYear();
document.querySelectorAll('.discord').forEach(b => b.onclick = async () => {
  const old = b.innerHTML;
  try { await navigator.clipboard.writeText(b.dataset.id) } catch { return }
  b.textContent = b.dataset.done; setTimeout(() => b.innerHTML = old, 1500);
});
document.documentElement.classList.add('js');
const io = new IntersectionObserver(es => es.forEach(e => e.isIntersecting && e.target.classList.add('in')));
document.querySelectorAll('.reveal').forEach(el => io.observe(el));
document.querySelectorAll('.project').forEach(c => c.onpointermove = e => {
  const r = c.getBoundingClientRect(); c.style.setProperty('--x', e.clientX - r.left + 'px'); c.style.setProperty('--y', e.clientY - r.top + 'px');
});
const cv = document.getElementById('net'), g = cv.getContext('2d');
const dots = Array.from({length: 38}, () => [Math.random(), Math.random(), Math.random() - .5, Math.random() - .5]);
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
(function draw() {
  const w = cv.width = cv.clientWidth, h = cv.height = cv.clientHeight;
  g.fillStyle = g.strokeStyle = '#a855f7';
  dots.forEach((d, i) => {
    d[0] = (d[0] + d[2] * .0008 + 1) % 1; d[1] = (d[1] + d[3] * .0008 + 1) % 1;
    g.globalAlpha = 1; g.fillRect(d[0] * w, d[1] * h, 2, 2);
    dots.slice(i + 1).forEach(o => {
      const x = (d[0] - o[0]) * w, y = (d[1] - o[1]) * h, n = Math.hypot(x, y);
      if (n < 120) { g.globalAlpha = 1 - n / 120; g.beginPath(); g.moveTo(d[0] * w, d[1] * h); g.lineTo(o[0] * w, o[1] * h); g.stroke(); }
    });
  });
  if (!still) requestAnimationFrame(draw);
})();

try { localStorage.setItem('edi-lang', document.documentElement.lang) } catch {}

// keep the address hash in sync with the section you are viewing
if (location.hash === '#projects') { history.replaceState(null, '', location.pathname + '#showcase'); addEventListener('load', () => document.getElementById('showcase').scrollIntoView()) }
const spy = [...document.querySelectorAll('main section[id]')];
let ticking = false;
addEventListener('scroll', () => {
  if (ticking) return; ticking = true;
  requestAnimationFrame(() => {
    ticking = false;
    let id = '';
    if (scrollY > 200) spy.forEach(s => { if (s.getBoundingClientRect().top <= 140) id = s.id });
    if (location.hash !== (id ? '#' + id : '') && (id || location.hash)) history.replaceState(null, '', location.pathname + location.search + (id ? '#' + id : ''));
  });
}, {passive: true});

document.querySelectorAll('.mail').forEach(a => a.href = 'mailto:' + a.dataset.u + '@' + a.dataset.d);

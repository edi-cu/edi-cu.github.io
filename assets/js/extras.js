const cat = document.querySelector('.cat'), box = document.getElementById('catbox');
const T = JSON.parse(box.dataset.t), out = document.getElementById('out'), input = document.getElementById('cmd');
addEventListener('pointermove', e => cat.querySelectorAll('.pupil').forEach(p => {
  const r = p.previousElementSibling.getBoundingClientRect(), a = Math.atan2(e.clientY - r.y - r.height / 2, e.clientX - r.x - r.width / 2);
  p.style.transform = `translate(${Math.cos(a) * 4}px, ${Math.sin(a) * 4}px)`;
}));
document.querySelectorAll('.road .locked').forEach(li => li.onclick = () =>
  li.animate([{translate: '0'}, {translate: '-8px'}, {translate: '8px'}, {translate: '0'}], 300));

const nudge = document.getElementById('nudge');
setTimeout(() => { if (box.hidden) { nudge.hidden = false; setTimeout(() => nudge.hidden = true, 7000) } }, 8000);
const say = (txt, me) => {
  const p = document.createElement('p'); p.dir = 'auto'; p.className = me ? 'me' : 'bot';
  p.textContent = txt; out.append(p); out.scrollTop = out.scrollHeight;
};
const list = sel => [...document.querySelectorAll(sel)].map(el => '• ' + el.textContent.trim()).join('\n');
const go = id => { document.getElementById(id).scrollIntoView({behavior: 'smooth'}); return T.go };
const cmds = {
  help: () => T.help,
  about: () => document.querySelector('#about p').textContent + '\n' + go('about'),
  skills: () => list('.road strong') + '\n' + go('skills'),
  projects: () => list('.project h3') + '\n' + go('projects'),
  education: () => list('.timeline h3') + '\n' + go('education'),
  game: () => go('projects'),
  contact: () => go('contact'),
  notes: () => go('notes'),
  meow: () => '=^.^=',
};
const run = raw => {
  const c = raw.trim().toLowerCase(); if (!c) return;
  if (c === 'clear') { out.textContent = ''; return }
  say(c, true); say(Object.hasOwn(cmds, c) ? cmds[c]() : T.none);
};
cat.onclick = () => {
  nudge.hidden = true;
  box.hidden = !box.hidden;
  cat.classList.add('meow'); setTimeout(() => cat.classList.remove('meow'), 1000);
  if (!box.hidden) { if (!out.children.length) say(T.hi); input.focus({preventScroll: true}) }
};
box.querySelectorAll('[data-c]').forEach(b => b.onclick = () => run(b.dataset.c));
input.onkeydown = e => { if (e.key === 'Enter') { run(input.value); input.value = '' } };
addEventListener('keydown', e => { if (e.key === 'Escape') box.hidden = true });

const h = document.querySelector('h1');
if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const phrases = [h.textContent, h.dataset.alt]; h.setAttribute('aria-label', phrases[0]);
  let p = 0, n = 0, step = 1;
  (function type() {
    n += step; h.textContent = phrases[p].slice(0, n) || '\u00a0';
    let wait = step > 0 ? 70 : 30;
    if (n >= phrases[p].length) { step = -1; wait = 2500 }
    else if (n <= 0) { step = 1; p = 1 - p; wait = 300 }
    setTimeout(type, wait);
  })();
}

const cat = document.querySelector('.cat');
addEventListener('pointermove', e => cat.querySelectorAll('i').forEach(p => {
  const r = p.parentElement.getBoundingClientRect(), a = Math.atan2(e.clientY - r.y - r.height / 2, e.clientX - r.x - r.width / 2);
  p.style.transform = `translate(${Math.cos(a) * 3}px, ${Math.sin(a) * 4}px)`;
}));
cat.onclick = () => { cat.classList.add('meow'); setTimeout(() => cat.classList.remove('meow'), 1200) };

const out = document.getElementById('out');
const text = sel => [...document.querySelectorAll(sel)].map(el => el.textContent.trim()).join('\n');
const cmds = new Map([
  ['help', () => 'about, skills, projects, education, meow, clear'],
  ['about', () => text('#about p')],
  ['skills', () => text('.skills li > span:last-child')],
  ['projects', () => text('.project h3')],
  ['education', () => text('.timeline h3')],
  ['meow', () => { cat.click(); return '=^.^=' }],
]);
document.getElementById('cmd').onkeydown = e => {
  if (e.key !== 'Enter') return;
  const c = e.target.value.trim().toLowerCase(); e.target.value = '';
  if (!c) return;
  if (c === 'clear') { out.textContent = ''; return }
  const line = document.createElement('p');
  line.dir = 'auto'; line.textContent = `$ ${c}\n${cmds.has(c) ? cmds.get(c)() : out.dataset.none}`;
  out.append(line); out.scrollTop = out.scrollHeight;
};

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

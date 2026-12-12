from showcase import e, tx, DEMOS, CATS, ORDER
CAT={c[0]:c for c in CATS}
def cat_t(k): return (CAT[k][2],CAT[k][3])
HEAD='''<!doctype html><html lang="en" dir="ltr" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self'; frame-src 'self'; base-uri 'none'">
<script src="{u}assets/js/boot.js" data-k="showcase-theme" data-t="dark"></script><title>{title}</title><meta name="description" content="{desc}"><link rel="icon" href="{u}assets/img/favicon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;700&family=Vazirmatn:wght@400;700&display=swap"><link rel="stylesheet" href="{b}showcase.css"></head><body>
<header class="sh"><a class="back" href="{u}">{back}</a><a class="logo" href="{b}"><img src="{u}assets/img/logo.png" alt="EDI" width="56" height="50"><b>{tx_title}</b></a><div class="ctl"><button type="button" data-act="theme" aria-label="Theme">🌓</button><button type="button" data-act="lang" aria-label="Language">FA</button></div></header>
'''
def head(title,desc,depth):
    u="../"*depth; b="" if depth==1 else "../"
    return HEAD.format(title=e(title),desc=e(desc),u=u,b=b,back=tx(("← EDI site","← سایت EDI")),tx_title=tx(("Website Showcase","نمایشگاه وب‌سایت")))
TAIL='<script src="{b}showcase.js"></script></body></html>'
def card(d,i):
    return f'''<article class="sc reveal" data-cat="{d["cat"]}" style-i="{i}"><div class="shot"><span class="num">{i+1:02d}</span><span class="cb">{CAT[d["cat"]][1]}</span><iframe data-src="../demo/{d["id"]}/" title="{e(d["name"][0])}" tabindex="-1" aria-hidden="true"></iframe></div><div class="meta"><small>{CAT[d["cat"]][1]} {tx(cat_t(d["cat"]))}</small>{tx(d["name"],"h3")}{tx(d["cap"],"p")}<div class="acts"><a class="btn" href="{d["id"]}/">{tx(("Details","جزئیات"))}</a><a class="btn ghost" href="../demo/{d["id"]}/">{tx(("Live preview ↗","پیش‌نمایش زنده ↗"))}</a></div></div></article>'''
def gallery(root):
    chips='<button type="button" class="on" data-f="all">'+tx(("All","همه"))+f' <i>{len(DEMOS)}</i></button>'+"".join(f'<button type="button" data-f="{c[0]}">{c[1]} {tx((c[2],c[3]))}</button>' for c in CATS)
    mq="".join(f'<span>{c[1]} {c[2]}</span>' for c in CATS)*2
    h=head("Website Showcase · EDI","Twelve concept website designs across twelve industries, each with its own style, language and theme.",1)
    h+=f'''<main><section class="top"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div>
<small class="kick">{tx(("12 concepts in 12 industries","۱۲ طرح در ۱۲ حوزه"))}</small>{tx(("Websites with their own personality","وب‌سایت‌هایی با شخصیت مستقل"),"h1")}
{tx(("Every demo is a standalone site with its own look, fonts and light/dark mode.","هر دمو یک سایت مستقل با ظاهر، فونت و حالت روشن/تاریک خودش است."),"p")}
<p class="note">{tx(("Concept designs, not client work.","طرح‌های مفهومی هستند، نه کار مشتری."))}</p><div class="stats2">{"".join(f'<div><b data-n="{n}">{n}</b>{tx(t)}</div>' for n,t in [(12,("Concept sites","طرح وب‌سایت")),(12,("Industries","حوزه")),(2,("Languages","زبان")),(2,("Themes","تم"))])}</div></section>
<div class="marquee" aria-hidden="true"><div>{mq}</div></div>
<nav class="chips" aria-label="Categories">{chips}</nav>
<section class="grid">{"".join(card(d,i) for i,d in enumerate(DEMOS))}</section>
<section class="cta2">{tx(("Want a site with this level of care?","سایتی با همین دقت می‌خواهی؟"),"h2")}<a class="btn" href="../#contact">{tx(ORDER)}</a></section></main>'''
    h+=TAIL.format(b="")
    (root/"showcase"/"index.html").write_text(h.replace(' style-i="0"','').replace('style-i=','data-i='),encoding="utf-8")
def detail(root,d,i):
    sw="".join(f'<span class="sw" data-c="{c}" title="{c}"></span>' for c in d["dark"].values())
    sw2="".join(f'<span class="sw" data-c="{c}" title="{c}"></span>' for c in d["light"].values())
    feats="".join(f"<li>{it[0] if len(it[0])>2 else d['emoji']} {tx(it[1])}</li>" for it in d["items"])
    p=DEMOS[i-1]; n=DEMOS[(i+1)%len(DEMOS)]
    h=head(d["name"][0]+" · Website Showcase",d["cap"][0],2)
    h+=f'''<main class="detail"><nav class="crumb"><a href="../">{tx(("Showcase","نمایشگاه"))}</a> / {tx(cat_t(d["cat"]))}</nav>
<section class="dhead"><div><small>{CAT[d["cat"]][1]} {tx(cat_t(d["cat"]))}</small>{tx(d["name"],"h1")}{tx(d["tag"],"p","lead")}{tx(d["cap"],"p")}
<div class="acts"><a class="btn" href="../../demo/{d["id"]}/">{tx(("Open live preview ↗","باز کردن پیش‌نمایش زنده ↗"))}</a><a class="btn ghost" href="../../#contact">{tx(ORDER)}</a></div></div>
<aside class="facts"><h3>{tx(("Inside this design","داخل این طرح"))}</h3><ul>{feats}</ul><h3>{tx(("Palette","پالت"))}</h3><div class="sws">{sw}</div><div class="sws">{sw2}</div><h3>{tx(("Fonts","فونت‌ها"))}</h3><p dir="ltr">{d["fe"]} · {d["ff"]}</p>
<p class="dim">{tx(("Default theme","تم پیش‌فرض"))}: {tx(("dark","تاریک") if d["t"]=="dark" else ("light","روشن"))}</p></aside></section>
<section class="stagewrap"><div class="devs"><button type="button" class="on" data-dev="desk">🖥️ {tx(("Desktop","دسکتاپ"))}</button><button type="button" data-dev="mob">📱 {tx(("Mobile","موبایل"))}</button></div>
<div class="stage" id="stage"><iframe data-src="../../demo/{d["id"]}/" title="{e(d["name"][0])}"></iframe></div></section>
<nav class="pn"><a href="../{p["id"]}/">← {tx(p["name"])}</a><a href="../{n["id"]}/">{tx(n["name"])} →</a></nav></main>'''
    h+=TAIL.format(b="../")
    (root/"showcase"/d["id"]).mkdir(exist_ok=True); (root/"showcase"/d["id"]/"index.html").write_text(h,encoding="utf-8")
CSS='''*{box-sizing:border-box}html{scroll-behavior:smooth}
:root{--bg:#0b0813;--ink:#f1ecf8;--mut:#b7abc9;--card:#151022;--line:#2d2144;--v:#a855f7;--v2:#ec4899}
[data-theme=light]{--bg:#f7f3fc;--ink:#1d1230;--mut:#5a4a74;--card:#fff;--line:#ddd0f0;--v:#7c3aed;--v2:#db2777}
body{margin:0;background:var(--bg);color:var(--ink);font:400 1.05rem/1.7 "Space Grotesk",Vazirmatn,sans-serif;transition:background .4s,color .4s}[dir=rtl] body{font-family:Vazirmatn,sans-serif}
a{color:inherit}h1,h2,h3,p{margin:0}main{overflow:hidden}
.sh{position:sticky;top:0;z-index:10;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:8px max(16px,calc((100% - 1200px)/2));background:color-mix(in srgb,var(--bg) 85%,transparent);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none}.logo img{filter:drop-shadow(0 0 8px #a855f788)}.back{text-decoration:none;color:var(--mut)}.back:hover{color:var(--v)}
.ctl{display:flex;gap:8px}.ctl button{font:inherit;min-width:40px;height:36px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:inherit;cursor:pointer;transition:.2s}.ctl button:hover{border-color:var(--v);transform:translateY(-2px)}
.btn{display:inline-block;padding:8px 22px;border-radius:999px;background:linear-gradient(135deg,var(--v),var(--v2));color:#fff;font-weight:700;text-decoration:none;border:0;transition:transform .2s,box-shadow .2s}.btn:hover{transform:translateY(-3px);box-shadow:0 10px 28px #a855f777}.btn.ghost{background:none;border:1px solid var(--v);color:var(--ink)}
.top{position:relative;text-align:center;padding:90px max(20px,calc((100% - 800px)/2)) 50px}.top h1{font-size:clamp(2.4rem,7vw,5rem);line-height:1.1;background:linear-gradient(120deg,var(--ink),var(--v),var(--v2));background-size:200%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shift 6s ease infinite}@keyframes shift{50%{background-position:100% 0}}
.top p{color:var(--mut);margin-top:14px}.kick{display:inline-block;margin-bottom:14px;padding:2px 16px;border:1px solid var(--v);border-radius:999px;color:var(--v);font-weight:700}.note{font-size:.9rem}
.blob{position:absolute;z-index:-1;width:340px;height:340px;border-radius:50%;filter:blur(80px);opacity:.45;animation:float 12s ease-in-out infinite}.b1{background:var(--v);top:-60px;left:8%}.b2{background:var(--v2);top:40px;right:8%;animation-delay:-4s}.b3{background:#38bdf8;bottom:-120px;left:40%;animation-delay:-8s}@keyframes float{50%{transform:translate(40px,30px) scale(1.15)}}
.marquee{overflow:hidden;border-block:1px solid var(--line);padding-block:10px;margin-bottom:30px;direction:ltr}.marquee div{display:flex;gap:40px;width:max-content;animation:mq 40s linear infinite;color:var(--mut)}@keyframes mq{to{transform:translateX(-50%)}}
.chips{display:flex;flex-wrap:wrap;gap:10px;padding:0 max(16px,calc((100% - 1200px)/2)) 26px}.chips button{font:inherit;padding:5px 16px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:inherit;cursor:pointer;transition:.25s}.chips button:hover{border-color:var(--v);transform:translateY(-2px)}.chips .on{background:linear-gradient(135deg,var(--v),var(--v2));border-color:transparent;color:#fff}.chips i{font-style:normal;opacity:.7}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:26px;padding:0 max(16px,calc((100% - 1200px)/2)) 60px;perspective:1200px}
.sc{position:relative;border-radius:22px;background:var(--card);padding:2px;transition:transform .2s,opacity .6s;transform:rotateX(var(--rx,0)) rotateY(var(--ry,0));will-change:transform}
.sc::before{content:"";position:absolute;inset:0;border-radius:22px;background:conic-gradient(from var(--a,0deg),var(--v),var(--v2),#38bdf8,var(--v));opacity:0;transition:opacity .3s;animation:spin 4s linear infinite}@property --a{syntax:"<angle>";inherits:false;initial-value:0deg}@keyframes spin{to{--a:360deg}}.sc:hover::before{opacity:1}
.sc>*{position:relative}.sc .shot,.sc .meta{background:var(--card)}.shot{height:220px;overflow:hidden;border-radius:20px 20px 0 0;direction:ltr}.shot iframe{width:400%;height:880px;border:0;transform:scale(.25);transform-origin:0 0;pointer-events:none;background:#fff}
.meta{padding:16px 20px 20px;border-radius:0 0 20px 20px}.meta small{color:var(--v);font-weight:700}.meta h3{font-size:1.4rem}.meta p{color:var(--mut);margin:4px 0 12px;font-size:.95rem}.acts{display:flex;flex-wrap:wrap;gap:8px}.acts .btn{padding:5px 16px;font-size:.9rem}
.reveal{opacity:0;transform:translateY(30px)}.reveal.in{opacity:1;transform:none}.sc[hidden]{display:none}
.cta2{text-align:center;padding:50px 20px 90px}.cta2 h2{font-size:2rem;margin-bottom:16px}
.detail{padding:20px max(16px,calc((100% - 1200px)/2)) 60px}.crumb{color:var(--mut);margin-bottom:20px}.crumb a{text-decoration:none}
.dhead{display:grid;grid-template-columns:1.5fr 1fr;gap:34px}.dhead h1{font-size:clamp(2.4rem,6vw,4.4rem);line-height:1.1}.dhead small{color:var(--v);font-weight:700}.lead{font-size:1.4rem;margin-block:8px}.dhead p{color:var(--mut)}.dhead .acts{margin-top:20px}.dhead .acts .btn{padding:10px 26px}
.facts{padding:22px;border:1px solid var(--line);border-radius:20px;background:var(--card)}.facts h3{margin:14px 0 6px;font-size:1rem;color:var(--v)}.facts h3:first-child{margin-top:0}.facts ul{margin:0;padding:0;list-style:none}.sws{display:flex;gap:8px;margin-block:6px}.sw{width:34px;height:34px;border-radius:50%;border:2px solid var(--line)}.dim{font-size:.85rem}
.devs{display:flex;gap:10px;margin:36px 0 14px}.devs button{font:inherit;padding:5px 18px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:inherit;cursor:pointer}.devs .on{background:linear-gradient(135deg,var(--v),var(--v2));color:#fff;border-color:transparent}
.stage{margin-inline:auto;width:100%;max-width:100%;height:640px;border:10px solid var(--card);outline:1px solid var(--line);border-radius:22px;overflow:hidden;transition:max-width .5s;background:#fff}.stage.mob{max-width:390px;border-radius:36px}.stage iframe{width:100%;height:100%;border:0}
.pn{display:flex;justify-content:space-between;margin-top:30px}.pn a{text-decoration:none;padding:8px 18px;border:1px solid var(--line);border-radius:999px;transition:.2s}.pn a:hover{border-color:var(--v)}

.sc.in{transform:rotateX(var(--rx,0)) rotateY(var(--ry,0))}
@media(max-width:800px){.dhead{grid-template-columns:1fr}.sh .logo b{display:none}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.reveal{opacity:1;transform:none}}
'''
JS='''const root = document.documentElement;
const get = (k, d) => { try { return localStorage.getItem(k) || d } catch { return d } };
const put = (k, v) => { try { localStorage.setItem(k, v) } catch {} };
let L = get('edi-lang', 'en') === 'fa' ? 'fa' : 'en', T = get('showcase-theme', 'dark');
const lb = document.querySelector('[data-act=lang]');
const apply = () => {
  root.lang = L; root.dir = L === 'fa' ? 'rtl' : 'ltr'; root.dataset.theme = T;
  document.querySelectorAll('[data-en]').forEach(el => el.textContent = el.dataset[L]);
  lb.textContent = L === 'fa' ? 'EN' : 'FA';
};
lb.onclick = () => { L = L === 'fa' ? 'en' : 'fa'; put('edi-lang', L); apply(); document.querySelectorAll('iframe').forEach(f => { if (f.src) f.contentWindow.location.reload() }) };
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
document.querySelectorAll('[data-n]').forEach(el => {
  const n = +el.dataset.n; if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  let k = 0; el.textContent = 0; const t = setInterval(() => { el.textContent = ++k; if (k >= n) clearInterval(t) }, 1100 / n);
});
const st = document.getElementById('stage');
if (st) { const f = st.querySelector('iframe'); f.src = f.dataset.src; f.removeAttribute('data-src') }
document.querySelectorAll('[data-dev]').forEach(b => b.onclick = () => {
  document.querySelectorAll('[data-dev]').forEach(x => x.classList.toggle('on', x === b)); st.classList.toggle('mob', b.dataset.dev === 'mob');
});
'''
EXTRA='''
.sh{position:sticky;top:10px;margin:10px auto 0;width:min(1200px,100% - 20px);padding:6px 14px;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;direction:ltr;border:1px solid transparent;border-radius:28px;background:linear-gradient(color-mix(in srgb,var(--card) 88%,transparent),color-mix(in srgb,var(--card) 88%,transparent)) padding-box,linear-gradient(110deg,var(--line) 30%,var(--v) 50%,var(--line) 70%) border-box;background-size:100%,250% 100%;backdrop-filter:blur(14px);box-shadow:0 8px 30px #0006;animation:sweep 6s linear infinite}
@keyframes sweep{from{background-position:0 0,125% 0}to{background-position:0 0,-125% 0}}
.sh .back{justify-self:start;padding:4px 16px;border:1px solid var(--line);border-radius:999px;white-space:nowrap}.sh .ctl{justify-self:end}.ctl button{min-width:44px}
.top::before{content:"";position:absolute;inset:0;z-index:-1;background-image:linear-gradient(var(--line) 1px,transparent 1px),linear-gradient(90deg,var(--line) 1px,transparent 1px);background-size:44px 44px;-webkit-mask-image:radial-gradient(ellipse at center,#000 25%,transparent 70%);mask-image:radial-gradient(ellipse at center,#000 25%,transparent 70%);opacity:.55}
.stats2{display:flex;flex-wrap:wrap;justify-content:center;gap:14px;margin-top:34px}.stats2>div{min-width:130px;padding:14px 22px;border:1px solid var(--line);border-radius:18px;background:color-mix(in srgb,var(--card) 70%,transparent);backdrop-filter:blur(10px);transition:transform .3s,border-color .3s}.stats2>div:hover{transform:translateY(-6px);border-color:var(--v)}.stats2 b{display:block;font-size:2.4rem;line-height:1.1;background:linear-gradient(135deg,var(--v),var(--v2));-webkit-background-clip:text;background-clip:text;color:transparent}.stats2 span{color:var(--mut);font-size:.9rem}
.shot{position:relative}.num,.cb{position:absolute;top:10px;z-index:2;padding:0 12px;border-radius:999px;background:#000a;color:#fff;font-weight:700;font-size:.85rem;backdrop-filter:blur(6px)}.num{inset-inline-start:12px}.cb{inset-inline-end:12px}
.shot::after{content:"";position:absolute;inset:0;background:linear-gradient(transparent 55%,#0009);opacity:0;transition:opacity .3s;pointer-events:none}.sc:hover .shot::after{opacity:1}.sc:hover iframe{transform:scale(.27)}.shot iframe{transition:transform .6s}
'''
def build(root):
    global CSS
    s=root/"showcase"; s.mkdir(exist_ok=True)
    (s/"showcase.css").write_text(CSS+EXTRA,encoding="utf-8"); (s/"showcase.js").write_text(JS,encoding="utf-8")
    gallery(root)
    for i,d in enumerate(DEMOS): detail(root,d,i)

import html, json
from pathlib import Path
from showcase_data import CATS, DEMOS
e=lambda s:html.escape(str(s),quote=True)
def tx(v,tag="span",cls=""):
    c=f' class="{cls}"' if cls else ""
    if isinstance(v,tuple): return f'<{tag}{c} data-en="{e(v[0])}" data-fa="{e(v[1])}">{e(v[0])}</{tag}>'
    return f'<{tag}{c}>{e(v)}</{tag}>'
ORDER=("Order a design like this","سفارش طراحی مثل این")
BACK=("← Showcase","← نمایشگاه")
def cards(d,cls="pc",btn=None):
    out=""
    for it in d["items"]:
        em,t,x,m=it[:4]; ex=it[4] if len(it)>4 else ""
        out+=f'<article class="{cls}" data-c="{ex}" data-s="{e(t[0]+" "+t[1]).lower()}"><div class="art">{em}</div>{tx(t,"h3")}{tx(x,"p")}{tx(m,"b") if m!="" else ""}{btn(it) if btn else ""}</article>'
    return out
def tabs(d,allp=("All","همه")):
    return '<div class="tabs2">'+''.join(f'<button type="button" data-t="{i-1 if i else ""}" class="{"on" if i==0 else ""}">{tx(c)}</button>' for i,c in enumerate([allp]+d["cats"]))+'</div>'
def A_shop(d):
    b=lambda it:f'<button class="btn" data-cart data-toast-en="Added to cart" data-toast-fa="به سبد اضافه شد">{tx(("Add to cart","افزودن به سبد"))}</button>'
    return f'<section class="hero"><div>{tx(d["tag"],"h1")}<a class="cta" href="#items">{tx(d["cta"])}</a></div><div class="bigart">{d["emoji"]}</div></section><section id="items" class="grid g4">{cards(d,"pc",b)}</section>'
def A_corp(d):
    st="".join(f'<div class="stat"><b>{it[3]}</b>{tx(it[1])}</div>' for it in d["items"])
    sv="".join(f'<article class="pc"><div class="art">{it[0]}</div>{tx(it[1],"h3")}{tx(it[2],"p")}</article>' for it in d["items"])
    return f'<section class="hero c"><small>{d["emoji"]}</small>{tx(d["tag"],"h1")}<a class="cta" href="#items">{tx(d["cta"])}</a></section><section class="stats">{st}</section><section id="items" class="grid">{sv}</section>'
def A_folio(d):
    r="".join(f'<a class="row2" href="#"><i>{it[0]}</i>{tx(it[1],"h3")}{tx(it[2],"span","dim")}<em>{it[3]}</em></a>' for it in d["items"])
    return f'<section class="hero"><span class="pill">● {tx(("Available for work","آماده همکاری"))}</span>{tx(d["name"],"h1")}{tx(d["tag"],"p")}</section><section id="items" class="rows">{r}</section>'
def A_menu(d):
    its="".join(f'<article class="mi" data-c="{it[4]}"><span class="art">{it[0]}</span><div>{tx(it[1],"h3")}{tx(it[2],"p")}</div><b>{it[3]}</b></article>' for it in d["items"])
    return f'<section class="hero"><div>{tx(d["tag"],"h1")}<a class="cta" href="#items">{tx(d["cta"])}</a></div><div class="plate">{d["emoji"]}</div></section><section id="items">{tabs(d)}<div class="menu">{its}</div></section>'
def A_listing(d):
    return f'<section class="hero c">{tx(d["tag"],"h1")}<input id="q" type="search" placeholder="Search…" data-ph-fa="جست‌وجو…"></section><section id="items">{tabs(d)}<div class="grid">{cards(d,"pc")}</div></section>'
def A_course(d):
    b=lambda it:f'<div class="pg"><i data-w="{it[4]}"></i></div><button class="btn" data-cart data-toast-en="You are enrolled!" data-toast-fa="ثبت‌نام شدی!">{tx(("Enroll","ثبت‌نام"))}</button>'
    return f'<section class="hero"><div>{tx(d["tag"],"h1")}<a class="cta" href="#items">{tx(d["cta"])}</a></div><div class="bigart">{d["emoji"]}</div></section><section id="items" class="grid">{cards(d,"pc",b)}</section>'
def A_travel(d):
    s=f'<div class="search"><label>{tx(("Where","کجا"))}<input value="Anywhere"></label><label>{tx(("When","کی"))}<input value="Summer"></label><a class="cta" href="#items">{tx(d["cta"])}</a></div>'
    t="".join(f'<article class="dest"><span>{it[0]}</span><div>{tx(it[1],"h3")}{tx(it[2],"p")}<b>{it[3]}</b></div></article>' for it in d["items"])
    return f'<section class="hero c">{tx(d["tag"],"h1")}{s}</section><section id="items" class="grid">{t}</section>'
def A_clinic(d):
    sl="".join(f'<button type="button" class="slot">{s}</button>' for s in d["slots"])
    return f'<section class="hero"><div>{tx(d["tag"],"h1")}<a class="cta" href="#book">{tx(d["cta"])}</a></div><div class="bigart">{d["emoji"]}</div></section><section class="grid">{cards(d)}</section><section id="book" class="book"><h2>{tx(("Pick a time","ساعت را انتخاب کن"))}</h2><div class="slots">{sl}</div><button class="cta" id="book-btn" data-ok-en="Appointment booked ✔" data-ok-fa="نوبت ثبت شد ✔" data-no-en="Pick a time first" data-no-fa="اول یک ساعت انتخاب کن">{tx(("Confirm","تأیید"))}</button></section>'
def A_news(d):
    L=d["items"][0]; S="".join(f'<article>{tx(it[3],"small")}{tx(it[1],"h3")}</article>' for it in d["items"][1:])
    return f'<section class="mast">{tx(d["name"],"h1")}<div class="rule">{tx(d["tag"])}</div></section><section id="items" class="front"><article class="lead"><div class="art">{L[0]}</div>{tx(L[3],"small")}{tx(L[1],"h2")}{tx(L[2],"p")}<a class="cta" href="#">{tx(d["cta"])}</a></article><div class="side">{S}</div></section>'
def A_dash(d):
    k="".join(f'<article class="kpi"><span>{it[0]}</span>{tx(it[1],"p")}<b>{it[3]}</b>{tx(it[2],"small")}</article>' for it in d["items"])
    bars="".join('<i></i>' for _ in d["bars"][0])
    return f'<div class="app"><aside>{"".join(f"<span>{x}</span>" for x in "▦ ☰ ◔ ⚙".split())}</aside><main2><div class="top">{tx(d["tag"],"h1")}<div class="seg" id="range"><button class="on" data-r="0">{tx(("Week","هفته"))}</button><button data-r="1">{tx(("Month","ماه"))}</button></div></div><div class="kpis">{k}</div><div class="bars" id="bars" data-b=\'{json.dumps(d["bars"])}\'>{bars}</div></main2></div>'
def A_plans(d):
    p="".join(f'<article class="pc{" hot" if i==1 else ""}"><div class="art">{it[0]}</div>{tx(it[1],"h3")}<div class="price">$<b data-m="{it[3][0]}" data-y="{it[3][1]}">{it[3][0]}</b><small data-per>/mo</small></div>{tx(it[2],"p")}<button class="btn" data-cart data-toast-en="Welcome to the team!" data-toast-fa="به تیم خوش آمدی!">{tx(d["cta"])}</button></article>' for i,it in enumerate(d["items"]))
    return f'<section class="hero c">{tx(d["tag"],"h1")}<div class="seg" id="bill"><button class="on" data-y="0">{tx(("Monthly","ماهانه"))}</button><button data-y="1">{tx(("Yearly","سالانه"))}</button></div></section><section id="items" class="grid">{p}</section>'
def A_gallery(d):
    t="".join(f'<article class="tile"><div class="art">{it[0]}</div><div class="cap">{tx(it[1],"h3")}{tx(it[2],"small")}</div></article>' for it in d["items"])
    return f'<section class="hero">{tx(d["tag"],"h1")}</section><section id="items" class="mas">{t}</section>'
ARCH={k[2:]:v for k,v in globals().items() if k.startswith("A_")}
def demo_css(d):
    f=lambda p:"".join(f"--{k}:{v};" for k,v in p.items())
    return f':root{{--fe:"{d["fe"]}";--ff:"{d["ff"]}";--r:{d["r"]}}}\n[data-theme=dark]{{{f(d["dark"])}}}\n[data-theme=light]{{{f(d["light"])}}}\n'
def demo_page(d,i):
    fam="&family=".join(x.replace(" ","+")+":wght@400;700" for x in (d["fe"],d["ff"]))
    body=ARCH[d["arch"]](d)
    cart='<span class="cart">🛒 <b id="cart">0</b></span>' if d["arch"] in("shop","course","plans") else ""
    nxt=DEMOS[(i+1)%len(DEMOS)]
    return f'''<!doctype html>
<html lang="{d["l"]}" dir="{"rtl" if d["l"]=="fa" else "ltr"}" data-theme="{d["t"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self'; base-uri 'none'">
<title>{e(d["name"][0])} · concept design</title><meta name="description" content="{e(d["cap"][0])}">
<script src="../../assets/js/boot.js" data-k="d-{d["id"]}-t" data-t="{d["t"]}"></script>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={fam}&display=swap"><link rel="stylesheet" href="../base.css"><link rel="stylesheet" href="style.css"></head>
<body class="a-{d["arch"]}" data-id="{d["id"]}" data-l="{d["l"]}" data-t="{d["t"]}">
<header class="h"><a class="brand" href="#">{d["emoji"]} {tx(d["name"])}</a><div class="ctl">{cart}<button type="button" data-act="theme" aria-label="Theme">◐</button><button type="button" data-act="lang" aria-label="Language">FA</button></div></header>
<main>{body}</main>
<footer><span>{tx(("Concept design by EDI. Not a real business.","طرح مفهومی از EDI. کسب‌وکار واقعی نیست."))}</span><a href="../../showcase/{d["id"]}/">{tx(BACK)}</a></footer>
<a class="order" href="../../#contact">{tx(ORDER)}</a><div id="toast" role="status"></div>
<script src="../demo.js"></script></body></html>
'''
BASE_CSS='''*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);line-height:1.7;font-family:var(--fe),var(--ff),sans-serif;transition:background .4s,color .4s}[dir=rtl] body{font-family:var(--ff),var(--fe),sans-serif}
h1,h2,h3,p{margin:0}a{color:inherit}main>section,.h,footer{padding-inline:max(20px,calc((100% - 1100px)/2))}main>section{padding-block:40px}
.h{position:sticky;top:0;z-index:5;display:flex;justify-content:space-between;align-items:center;padding-block:14px;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(10px)}.brand{font-weight:700;font-size:1.25rem;text-decoration:none}
.ctl{display:flex;gap:8px;align-items:center}.ctl button{font:inherit;min-width:36px;padding:2px 10px;border-radius:999px;border:1px solid var(--ac);background:none;color:inherit;cursor:pointer}.cart b{color:var(--ac)}
.cta,.btn{display:inline-block;margin-top:16px;padding:10px 26px;border:0;border-radius:var(--r);background:var(--ac);color:var(--bg);font:inherit;font-weight:700;text-decoration:none;cursor:pointer;transition:transform .2s,filter .2s}.cta:hover,.btn:hover{transform:translateY(-2px);filter:brightness(1.12)}.btn.on{filter:saturate(.3)}
.hero{display:grid;grid-template-columns:1.3fr 1fr;align-items:center;gap:30px;min-height:56vh}.hero.c{grid-template-columns:1fr;text-align:center;justify-items:center}
h1{font-size:clamp(2.2rem,6vw,4.2rem);line-height:1.12}.bigart,.plate{font-size:min(13rem,30vw);text-align:center;filter:drop-shadow(0 24px 40px color-mix(in srgb,var(--ac) 55%,transparent))}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:20px}.pc,.kpi,.dest,.mi{background:var(--card);border:1px solid color-mix(in srgb,var(--ink) 14%,transparent);border-radius:var(--r);padding:22px;transition:transform .3s,box-shadow .3s}.pc:hover{transform:translateY(-6px);box-shadow:0 16px 36px color-mix(in srgb,var(--ac) 30%,transparent)}
.art{font-size:3rem}.pc p,.mi p{opacity:.7}.pc b{color:var(--ac)}.pc .btn{display:block;margin-top:12px;width:100%}[hidden]{display:none!important}
.tabs2,.seg,.slots{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:20px}.tabs2 button,.seg button,.slot{font:inherit;padding:4px 18px;border-radius:999px;border:1px solid var(--ac);background:none;color:inherit;cursor:pointer}.tabs2 .on,.seg .on,.slot.on{background:var(--ac);color:var(--bg)}
footer{display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;padding-block:28px 90px;opacity:.7;font-size:.9rem}
.order{position:fixed;inset-inline-end:16px;bottom:16px;z-index:9;padding:8px 18px;border-radius:999px;background:var(--ac);color:var(--bg);font-weight:700;text-decoration:none;box-shadow:0 8px 24px #0006}
#toast{position:fixed;left:50%;bottom:70px;transform:translate(-50%,30px);opacity:0;padding:8px 20px;border-radius:999px;background:var(--ink);color:var(--bg);transition:.3s;z-index:20}#toast.on{opacity:1;transform:translate(-50%,0)}
.a-shop .hero h1{font-weight:400;letter-spacing:.04em}.a-shop .pc{text-align:center;border-radius:0}.a-shop .pc h3{font-weight:400;font-size:1.3rem}.g4{grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.a-corp .hero h1{background:linear-gradient(90deg,var(--ac),var(--ink));-webkit-background-clip:text;background-clip:text;color:transparent;max-width:16ch}.stats{display:flex;justify-content:space-around;flex-wrap:wrap;gap:20px;border-block:1px solid color-mix(in srgb,var(--ink) 15%,transparent)}.stat{text-align:center}.stat b{display:block;font-size:2.6rem;color:var(--ac)}
.a-folio h1{font-size:clamp(3.2rem,13vw,10rem);font-weight:800;letter-spacing:-.04em;line-height:.95}.a-folio .hero{display:block;padding-top:50px}.pill{display:inline-block;padding:2px 16px;border:1px solid var(--ac);color:var(--ac);margin-bottom:20px}.a-folio .hero p{max-width:34ch;margin-top:20px;font-size:1.3rem}
.row2{display:grid;grid-template-columns:60px 1fr 1fr auto;gap:16px;align-items:center;padding:22px 0;border-top:1px solid var(--ink);text-decoration:none;transition:padding .3s,background .3s,color .3s}.row2:hover{padding-inline:20px;background:var(--ac);color:var(--bg)}.row2 h3{font-size:1.8rem}.row2 i,.dim{font-style:normal;opacity:.6}
.a-menu .hero h1{font-weight:700}.plate{background:var(--card);border-radius:50%;aspect-ratio:1;display:grid;place-items:center;border:8px double var(--ac)}.menu{display:grid;gap:12px}.mi{display:flex;align-items:center;gap:16px;border-radius:var(--r)}.mi>div{flex:1}.mi b{color:var(--ac);font-size:1.2rem}
.a-listing .hero{min-height:34vh}#q{width:min(520px,100%);margin-top:20px;padding:14px 22px;border-radius:999px;border:2px solid var(--ac);background:var(--card);color:inherit;font:inherit}
.pg{height:8px;border-radius:8px;background:color-mix(in srgb,var(--ink) 15%,transparent);margin-top:14px}.pg i{display:block;height:100%;width:0;border-radius:8px;background:var(--ac);transition:width 1s}
.a-travel .hero{min-height:62vh;background:radial-gradient(circle at 70% 20%,color-mix(in srgb,var(--ac) 40%,transparent),transparent 60%)}.search{display:flex;flex-wrap:wrap;gap:10px;align-items:end;margin-top:26px;padding:16px;background:var(--card);border-radius:var(--r)}.search label{display:grid;text-align:start;font-size:.8rem}.search input{padding:8px 12px;border-radius:12px;border:1px solid color-mix(in srgb,var(--ink) 20%,transparent);background:var(--bg);color:inherit;font:inherit}.search .cta{margin:0}
.dest{min-height:300px;display:flex;flex-direction:column;justify-content:space-between;background:linear-gradient(160deg,color-mix(in srgb,var(--ac) 45%,var(--card)),var(--card))}.dest span{font-size:4.5rem}.dest:hover{transform:scale(1.03)}
.a-clinic .pc{border-radius:var(--r)}.book{text-align:center}.slot{padding:8px 22px}
.mast{text-align:center;border-bottom:4px double var(--ink)}.mast h1{font-size:clamp(2.6rem,8vw,6rem);font-weight:900}.rule{margin-top:6px;border-top:1px solid var(--ink);padding-top:6px;font-style:italic}.front{display:grid;grid-template-columns:2fr 1fr;gap:30px}.lead .art{font-size:7rem;background:var(--card);text-align:center;margin-bottom:12px}.lead h2{font-size:2.4rem;line-height:1.2}.side article{padding-block:16px;border-bottom:1px solid color-mix(in srgb,var(--ink) 25%,transparent)}small{color:var(--ac);font-weight:700;text-transform:uppercase}
.app{display:grid;grid-template-columns:64px 1fr;min-height:80vh}.app aside{display:grid;align-content:start;gap:22px;padding:24px 0;text-align:center;background:var(--card);font-size:1.3rem}main2{display:block;padding:24px}.top{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px}.top h1{font-size:1.8rem}.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px;margin-block:22px}.kpi b{display:block;font-size:2rem;color:var(--ac)}
.bars{display:flex;align-items:end;gap:12px;height:260px;padding:20px;background:var(--card);border-radius:var(--r)}.bars i{flex:1;border-radius:6px 6px 0 0;background:linear-gradient(var(--ac),transparent);transition:height .6s}
.a-plans h1{text-transform:uppercase;font-weight:700;letter-spacing:.03em}.a-plans .pc{border-width:2px}.a-plans .hot{border-color:var(--ac);transform:scale(1.04)}.price{font-size:3rem;font-weight:700}.price b{font-size:3rem}.price small{font-size:1rem;text-transform:none;color:inherit;opacity:.6}
.a-gallery .hero{display:block;min-height:40vh}.a-gallery h1{font-weight:300;letter-spacing:.02em;max-width:14ch}.mas{columns:3 220px;gap:16px}.tile{position:relative;break-inside:avoid;margin-bottom:16px;background:var(--card);overflow:hidden}.tile:nth-child(odd) .art{height:340px}.tile .art{display:grid;place-items:center;height:230px;font-size:5rem;filter:grayscale(1);transition:filter .4s,transform .6s}.tile:hover .art{filter:none;transform:scale(1.08)}.cap{position:absolute;inset:auto 0 0;padding:14px;background:linear-gradient(transparent,#000a);color:#fff;transform:translateY(100%);transition:transform .3s}.tile:hover .cap{transform:none}.tile small{color:#fff}
@media(max-width:760px){.hero,.front{grid-template-columns:1fr}.row2{grid-template-columns:40px 1fr auto}.dim{display:none}.bigart,.plate{order:-1;font-size:7rem}}
'''
DEMO_JS='''const b = document.body, id = b.dataset.id, root = document.documentElement;
const get = (k, d) => { try { return localStorage.getItem(`d-${id}-${k}`) || d } catch { return d } };
const put = (k, v) => { try { localStorage.setItem(`d-${id}-${k}`, v) } catch {} };
let L = 'en'; try { L = localStorage.getItem('edi-lang') === 'fa' ? 'fa' : 'en' } catch {}
let T = get('t', b.dataset.t);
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
lb.onclick = () => { L = L === 'fa' ? 'en' : 'fa'; try { localStorage.setItem('edi-lang', L) } catch {} apply() };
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
'''
LOCKED=True  # set to False and rebuild to publish the Website Showcase again
STUB='''<!doctype html><html lang="en" dir="ltr" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self'">
<script src="{u}assets/js/boot.js" data-k="edi-theme" data-t="dark"></script><title>EDI</title><link rel="icon" href="{u}assets/img/favicon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;700&family=Vazirmatn:wght@400;700&display=swap"><link rel="stylesheet" href="{u}assets/css/style.css"><link rel="stylesheet" href="{u}assets/css/lock.css"></head>
<body><main class="lockpage"><img src="{u}assets/img/logo.png" alt="EDI" width="160"><h1 data-en="Coming soon 🔒" data-fa="به‌زودی 🔒">Coming soon 🔒</h1><p data-en="This section is being polished. Check back later." data-fa="این بخش در حال صیقل خوردن است. بعداً سر بزن.">This section is being polished. Check back later.</p><a class="btn" href="{u}" data-en="Back to EDI" data-fa="برگشت به سایت">Back to EDI</a></main><script src="{u}assets/js/lock.js"></script></body></html>
'''
def lock(root):
    import shutil
    for n in ("demo","showcase"): shutil.rmtree(root/n,ignore_errors=True)
    pages=[("showcase",1)]+[("showcase/"+d["id"],2) for d in DEMOS]+[("demo/"+d["id"],2) for d in DEMOS]
    for rel,depth in pages:
        p=root/rel; p.mkdir(parents=True,exist_ok=True); (p/"index.html").write_text(STUB.format(u="../"*depth),encoding="utf-8")
def build(root):
    if LOCKED: return lock(root)
    d0=root/"demo"; d0.mkdir(exist_ok=True)
    (d0/"base.css").write_text(BASE_CSS,encoding="utf-8"); (d0/"demo.js").write_text(DEMO_JS,encoding="utf-8")
    for i,d in enumerate(DEMOS):
        p=d0/d["id"]; p.mkdir(exist_ok=True)
        (p/"index.html").write_text(demo_page(d,i),encoding="utf-8"); (p/"style.css").write_text(demo_css(d),encoding="utf-8")
    import showcase_pages; showcase_pages.build(root)

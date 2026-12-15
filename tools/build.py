# Edit the text here, then run: python tools/build.py
from pathlib import Path
import json
import sys; sys.path.insert(0,str(Path(__file__).resolve().parent))
import showcase
GITHUB="https://github.com/edi-cu"; TELEGRAM="https://t.me/Edi_cu"; DISCORD="edi_cu"; X="https://x.com/_mobinz_"
T={
"en":dict(dir="ltr",title="EDI 🐾 Code, learn, create",desc="EDI’s portfolio: Computer Engineering, web development, AI and Multi-Agent systems.",
 skip="Skip to content",menu="Menu",nav=["About","Skills","Showcase","Education","Contact"],
 h1="Learning today. Creating tomorrow.",lead="Junior engineer stepping into web development, with a mind full of things not built yet.",cta="Showcase",cta2="Contact me",
 about=["I’m a junior engineer heading into web development. Every bug is a small boss fight, and every fix is a level up.","My goal is simple: be better than yesterday and keep turning ideas into things you can actually use."],
 learnl=["HTML and CSS","Git and GitHub","JavaScript","React and TypeScript","Backend: Node.js and databases","Full-stack project"],learn="Learning now",
 projects=[("🤖","EDI AI Matrix","An intelligent chatbot based on RAG and Multi-Agent architecture.","It combines information retrieval with cooperating agents."),("🍾","Truth or Dare","A Persian web game with a spin-the-bottle twist.","Normal and bottle modes, selectable bottles and rugs, sound effects and animation. Built with AI assistance."),("🧩","Extension development","Building a browser extension.","")],
 more="Details",repo="GitHub repository",
 edu=[("M.Sc. Computer Engineering and Science, Software","In progress"),("B.Sc. Computer Engineering","Completed")],
 contact="Have a question or an idea? Say hi.",copy="Copy Discord ID",done="Copied!",tg="Telegram"),
"fa":dict(dir="rtl",title="EDI 🐾 کد، یادگیری، خلق",desc="نمونه‌کارهای EDI: مهندسی کامپیوتر، توسعه وب، هوش مصنوعی و سیستم‌های چندعاملی.",
 skip="رفتن به محتوا",menu="منو",nav=["درباره من","مهارت‌ها","نمونه‌کارها","تحصیلات","تماس"],
 h1="امروز یاد می‌گیرم، فردا خلق می‌کنم",lead="مهندس جونیور در مسیر توسعه وب، با ذهنی پر از چیزهایی که هنوز ساخته نشده‌اند.",cta="نمونه‌کارها",cta2="تماس با من",
 about=["یک مهندس جونیورم که مسیر توسعه وب را در پیش گرفته است. هر باگ برایم یک غول مرحله است و هر رفع خطا یعنی یک مرحله بالاتر.","هدفم ساده است: هر روز بهتر از دیروز باشم و ایده‌ها را به چیزهایی واقعی و کاربردی تبدیل کنم."],
 learnl=["HTML و CSS","Git و GitHub","JavaScript","React و TypeScript","بک‌اند: Node.js و دیتابیس","پروژه فول‌استک"],learn="در حال یادگیری",
 projects=[("🤖","EDI AI Matrix","چت‌بات هوشمند بر پایه معماری RAG و چندعاملی.","ترکیب بازیابی اطلاعات با عامل‌هایی که با هم همکاری می‌کنند."),("🍾","جرات یا حقیقت","بازی تحت وب فارسی با چرخاندن بطری.","حالت عادی و بطری، انتخاب بطری و قالی، صدا و انیمیشن. ساخته‌شده با کمک هوش مصنوعی."),("🧩","ساخت افزونه","ساخت افزونه مرورگر.","")],
 more="جزئیات",repo="مخزن گیت‌هاب",
 edu=[("کارشناسی ارشد مهندسی و علم کامپیوتر، نرم‌افزار","در حال تحصیل"),("کارشناسی مهندسی کامپیوتر","فارغ‌التحصیل")],
 contact="سؤال یا ایده‌ای داری؟ سلام کن.",copy="کپی آیدی دیسکورد",done="کپی شد!",tg="تلگرام")}
ids=["about","skills","showcase","education","contact"]
root=Path(__file__).resolve().parent.parent
for l,t in T.items():
    N=t["nav"]; li=lambda x:"".join(f"<li>{i}</li>" for i in x)
    links="".join(f'<a href="#{i}">{n}</a>' for i,n in zip(ids,N))
    ic=lambda n:(Path(__file__).resolve().parent.parent/"assets/img/icons"/f"{n}.svg").read_text().replace("<svg ",'<svg aria-hidden="true" ',1)
    social=f'<a href="{GITHUB}" target="_blank" rel="noopener noreferrer" aria-label="GitHub" title="GitHub">{ic("github")}</a><a href="{TELEGRAM}" target="_blank" rel="noopener noreferrer" aria-label="{t["tg"]}" title="{t["tg"]}">{ic("telegram")}</a><a href="{X}" target="_blank" rel="noopener noreferrer" aria-label="X" title="X">{ic("x")}</a><a href="https://discord.gg/pbYJfBNGqv" target="_blank" rel="noopener noreferrer" aria-label="Discord" title="Discord">{ic("discord")}</a><a href="#" class="mail" data-u="edicore.official" data-d="gmail.com" aria-label="Email" title="Email">{ic("gmail")}</a>'
    keys=[["html5","css3"],["git","github"],["javascript"],["react","typescript"],["nodedotjs"],"👑"]
    skill=lambda i,n:f'<li><span class="logos" aria-hidden="true">{keys[i] if isinstance(keys[i],str) else "".join(f"<b class={k}>{ic(k)}</b>" for k in keys[i])}</span><span>{n}</span></li>'
    x=dict(road="Learning quest",sub="Every skill is a level. Unlock them one by one.",lv="Level",lock="Locked",now="Playing now",notes="Learning notes",soon="The first note is on its way 🐾",cat="Ask the cat",meow="Meow!",nudge="Meow! I can help you… if you pet me 🐾",work="Showcase",all="All",code="Code and games",web="Web design",concept="Concept design",open="Open live demo",
 lines=["Meow! I can help you… if you pet me 🐾","Psst… want to play? Type game 🎮","Meow! I can help you… if you pet me 🐾","Try the 🌙 switch. It changes the whole mood","Need a website? Tap Contact 💜"],alt="Creating tomorrow. Learning today.",play="Play now",me="EDI with his cup",
 hi="Meow! I’m EDI’s cat 🐈‍⬛ I know everything. Ask me, or tap a button.",gogame="Opening the game… 🎮",help="Try: about, skills, showcase, education, game, contact, notes, meow, clear",none="Unknown command. Try help",go="Here you go 🐾",chips=["about","skills","projects","game","contact"]) if l=="en" else dict(road="مسیر یادگیری",sub="هر مهارت یک مرحله است. یکی‌یکی بازشان می‌کنم.",lv="مرحله",lock="قفل",now="در حال بازی",notes="یادداشت‌های یادگیری",soon="اولین یادداشت در راه است 🐾",cat="از گربه بپرس",meow="میو!",nudge="میو! اگه نازم کنی می‌تونم کمکت کنم 🐾",work="نمونه‌کارها",all="همه",code="کد و بازی",web="طراحی سایت",concept="طرح مفهومی",open="دیدن دموی زنده",
 lines=["میو! اگه نازم کنی می‌تونم کمکت کنم 🐾","هی… بازی می‌کنی؟ بنویس game 🎮","میو! اگه نازم کنی می‌تونم کمکت کنم 🐾","کلید 🌙 رو امتحان کن، حال‌وهوای کل سایت عوض می‌شه","سایت لازم داری؟ برو سراغ تماس 💜"],alt="فردا خلق می‌کنم، امروز یاد می‌گیرم",play="بازی کن",me="EDI با لیوانش",
 hi="میو! من گربه EDI هستم 🐈‍⬛ همچیو میدونم ازم بپرس یا یکی از دکمه‌ها را بزن.",gogame="دارم بازی رو باز می‌کنم… 🎮",help="امتحان کن: about، skills، showcase، education، game، contact، notes، meow، clear",none="دستور ناشناخته. help را امتحان کن",go="بفرما 🐾",chips=["about","skills","projects","game","contact"])
    labels={"en":dict(about="About",skills="Skills",projects="Showcase",game="Game",contact="Contact"),"fa":dict(about="درباره من",skills="مهارت‌ها",projects="نمایشگاه",game="بازی",contact="تماس")}[l]
    num=lambda i:str(i+1) if l=="en" else "۱۲۳۴۵۶۷۸۹"[i]
    road="".join(f'<li class="reveal {"open" if i==0 else "locked"}"><span class="logos" aria-hidden="true">{keys[i] if isinstance(keys[i],str) else "".join(f"<b class={k}>{ic(k)}</b>" for k in keys[i])}</span><div><small>{x["lv"]} {num(i)} · {x["now"] if i==0 else "🔒 "+x["lock"]}</small><strong>{n}</strong>{"<i class=bar></i>" if i==0 else ""}</div></li>' for i,n in enumerate(t["learnl"]))
    extra=f'<section id="notes"><h2>{x["notes"]}</h2><article class="note"><span class="tag">#1</span><h3>✍️ ...</h3><p>{x["soon"]}</p><i class="bar"></i></article></section>'
    tdata=json.dumps(dict(lines=x["lines"],gogame=x["gogame"],hi=x["hi"],help=x["help"],none=x["none"],go=x["go"]),ensure_ascii=False)
    chips="".join(f'<button type="button" data-c="{c}">{labels[c]}</button>' for c in x["chips"])
    cat=f'<div class="nudge" id="nudge" hidden>{x["nudge"]}</div><div class="catbox" id="catbox" hidden data-t=\'{tdata}\'><div id="out" aria-live="polite"></div><div class="chips2">{chips}</div><input id="cmd" dir="auto" autocomplete="off" spellcheck="false" aria-label="{x["cat"]}" placeholder="help"></div><button class="cat" type="button" aria-label="{x["cat"]}" aria-controls="catbox" data-meow="{x["meow"]}"><svg viewBox="0 0 120 104" aria-hidden="true"><path class="tail" d="M92 96C122 96 116 62 104 58"/><path class="fur" d="M22 56L18 6L46 24Q60 20 74 24L102 6L98 56Q100 92 60 92Q20 92 22 56Z"/><path class="inner" d="M26 20L40 28L28 38ZM94 20L80 28L92 38Z"/><ellipse class="eye" cx="43" cy="52" rx="10" ry="11"/><circle class="pupil" cx="43" cy="52" r="6"/><ellipse class="eye" cx="77" cy="52" rx="10" ry="11"/><circle class="pupil" cx="77" cy="52" r="6"/><path class="nose" d="M55 66H65L60 72Z"/><path class="line" d="M60 72Q55 80 49 75M60 72Q65 80 71 75M34 68L6 63M34 75L8 80M86 68L114 63M86 75L112 80"/><path class="fur" d="M32 104Q32 86 44 86T56 104ZM64 104Q64 86 76 86T88 104Z"/></svg></button>'
    play=f'<a class="btn play" href="../game/">▶ {x["play"]}</a>'
    P={"en":[("🤖","EDI AI Matrix","An intelligent chatbot built on RAG and a team of cooperating agents.",["RAG","Multi-Agent","Chatbot"]),("🍾","Truth or Dare","A Persian party game: spin the bottle, pick your fate, and let the night get interesting.",["HTML","CSS","JavaScript"]),("🧩","Colorful Flag Extension","A custom browser extension with a colorful flag. My first step into building extensions.",["Browser extension"])],
"fa":[("🤖","EDI AI Matrix","چت‌بات هوشمند بر پایه RAG و تیمی از عامل‌های همکار.",["RAG","چندعاملی","چت‌بات"]),("🍾","جرات یا حقیقت","بازی دورهمی فارسی: بطری را بچرخان، سرنوشتت را انتخاب کن و بگذار شب جذاب شود.",["HTML","CSS","JavaScript"]),("🧩","افزونه پرچم رنگی","افزونه کاستوم مرورگر با پرچم رنگی؛ اولین قدمم در دنیای ساخت افزونه.",["افزونه مرورگر"])]}[l]
    pr="".join(f'<article class="project reveal" data-k="code"><span class="idx">0{i+1}</span><div class="preview" aria-hidden="true"><span>{e}</span></div><h3 dir="auto">{n}</h3><p>{d}</p><div class="tags">{"".join(f"<span>{g}</span>" for g in tg)}</div>{play if i==1 else ""}<a class="link" href="{GITHUB}" target="_blank" rel="noopener noreferrer">GitHub</a></article>' for i,(e,n,d,tg) in enumerate(P))
    dg=""
    tabs=""
    say="Not ready yet… I’m polishing it so it’s worth your time 🐾" if l=="en" else "هنوز آماده نیست… دارم صیقلش می‌دم که ارزش وقتت رو داشته باشه 🐾"
    ban=f'<div class="sc-banner locked reveal" role="button" tabindex="0" data-say="{say}"><span class="lockbadge" aria-hidden="true">🔒</span><div class="stack" aria-hidden="true"><i class="win w1"></i><i class="win w2"></i><i class="win w3"></i></div><div><small>{x["web"]}</small><h3>{"Website Showcase" if l=="en" else "نمایشگاه وب‌سایت"}</h3><p>{"A gallery of website designs is on its way." if l=="en" else "گالری طراحی وب‌سایت در راه است."}</p><span class="btn play">{"🔒 Coming soon" if l=="en" else "🔒 به‌زودی"}</span></div></div>'
    sw="".join(f'<a href="../{c}/" data-lang="{c}" lang="{c}"{" aria-current=page" if c==l else ""}>{c.upper()}</a>' for c in T)
    (root/l/"index.html").write_text(f'''<!doctype html>
<html lang="{l}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; frame-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self'; base-uri 'none'; form-action 'none'; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<script src="../assets/js/theme.js"></script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:type" content="website"><meta property="og:site_name" content="EDI"><meta property="og:url" content="https://edi-core.cv/{l}/"><meta property="og:image" content="https://edi-core.cv/assets/img/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://edi-core.cv/assets/img/og.png"><link rel="canonical" href="https://edi-core.cv/{l}/">
<meta property="og:description" content="{t["desc"]}">
<meta name="theme-color" content="#0c0912">
<link rel="icon" href="../assets/img/favicon.png">
<link rel="apple-touch-icon" href="../assets/img/favicon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=Vazirmatn:wght@400;500;700&display=swap">
<link rel="stylesheet" href="../assets/css/style.css"><link rel="stylesheet" href="../assets/css/extras.css">
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<header><a href="#main" aria-label="EDI"><img src="../assets/img/logo.png" alt="EDI" class="brand"></a>
<button class="menu" aria-expanded="false"aria-label="{t["menu"]}">☰</button><nav>{links}</nav><button class="theme" type="button" aria-label="{"Light / dark mode" if l=="en" else "حالت روشن / تاریک"}"><span></span></button><div class="lang">{sw}</div></header>
<main id="main">
<section class="hero"><canvas id="net" aria-hidden="true"></canvas><div><h1 data-alt="{x["alt"]}">{t["h1"]}</h1><p>{t["lead"]}</p><a class="btn" href="#showcase">{t["cta"]}</a> <a class="btn ghost" href="#contact">{t["cta2"]}</a></div>
<img src="../assets/img/logo.png" alt="" class="mark"></section>
<section id="about"><h2>{N[0]}</h2><div class="aboutgrid"><img class="me" src="../assets/img/me.jpg" alt="{x["me"]}" width="260" height="260" loading="lazy"><div>{"".join(f"<p>{p}</p>" for p in t["about"])}</div></div></section>
<section id="skills"><h2>{N[1]} · {x["road"]}</h2><p>{x["sub"]}</p><ol class="road">{road}</ol></section>
<section id="showcase"><h2>{x["work"]}</h2>{ban}</section>
<section id="education"><h2>{N[3]}</h2><ol class="timeline">{"".join(f'<li class="reveal {"now" if i==0 else "done"}"><i aria-hidden="true">{"🚀" if i==0 else "🎓"}</i><h3>{a}</h3><span class="badge">{b}</span></li>' for i,(a,b) in enumerate(t["edu"]))}</ol></section>
{extra}
<section id="contact"><h2>{N[4]}</h2><p>{t["contact"]}</p><div class="social">{social}</div></section>
</main>
<footer><img src="../assets/img/logo.png" alt="EDI" class="brand"><p class="love">{"Made with <b>💜</b> and a little cat magic <span>🐈‍⬛</span>" if l=="en" else "ساخته‌شده با <b>💜</b> و کمی جادوی گربه‌ای <span>🐈‍⬛</span>"}</p><small>© <span id="year">2026</span> EDI</small></footer>{cat}
<script src="../assets/js/main.js"></script><script src="../assets/js/extras.js"></script>
</body></html>
''',encoding="utf-8")

showcase.build(root)

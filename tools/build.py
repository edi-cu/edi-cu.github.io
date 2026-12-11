# Edit the text here, then run: python tools/build.py
from pathlib import Path
GITHUB="https://github.com/edi-cu"; TELEGRAM="https://t.me/Edi_cu"; DISCORD="edi_cu"
T={
"en":dict(dir="ltr",title="EDI 🐾 Code, learn, create",desc="EDI’s portfolio: Computer Engineering, Python, AI, RAG and Multi-Agent systems.",
 skip="Skip to content",menu="Menu",nav=["About","Skills","Projects","Education","Contact"],
 h1="Learning today. Creating tomorrow.",lead="Junior engineer, fresh Python explorer, and a mind full of things not built yet.",cta="See my projects",cta2="Contact me",
 about=["I’m a junior engineer just getting started with Python. Every bug is a small boss fight, and every fix is a level up.","My goal is simple: be better than yesterday and keep turning ideas into things you can actually use."],
 learnl=["Python","Git and GitHub","HTML, CSS, JavaScript","Artificial Intelligence","RAG architecture","Multi-Agent systems"],learn="Learning now",
 projects=[("🤖","EDI AI Matrix","An intelligent chatbot based on RAG and Multi-Agent architecture.","It combines information retrieval with cooperating agents."),("🍾","Truth or Dare","A Persian web game with a spin-the-bottle twist.","Normal and bottle modes, selectable bottles and rugs, sound effects and animation. Built with AI assistance."),("🧩","Extension development","Building a browser extension.","")],
 more="Details",repo="GitHub repository",
 edu=[("M.Sc. Computer Engineering and Science, Software","In progress"),("B.Sc. Computer Engineering","Completed")],
 contact="Have a question or an idea? Say hi.",copy="Copy Discord ID",done="Copied!",tg="Telegram"),
"fa":dict(dir="rtl",title="EDI 🐾 کد، یادگیری، خلق",desc="نمونه‌کارهای EDI: مهندسی کامپیوتر، پایتون، هوش مصنوعی، RAG و سیستم‌های چندعاملی.",
 skip="رفتن به محتوا",menu="منو",nav=["درباره من","مهارت‌ها","پروژه‌ها","تحصیلات","تماس"],
 h1="امروز یاد می‌گیرم، فردا خلق می‌کنم",lead="مهندس جونیور، تازه‌وارد دنیای پایتون، با ذهنی پر از چیزهایی که هنوز ساخته نشده‌اند.",cta="دیدن پروژه‌ها",cta2="تماس با من",
 about=["یک مهندس جونیورم که تازه پایتون یاد می‌گیرد. هر باگ برایم یک غول مرحله است و هر رفع خطا یعنی یک مرحله بالاتر.","هدفم ساده است: هر روز بهتر از دیروز باشم و ایده‌ها را به چیزهایی واقعی و کاربردی تبدیل کنم."],
 learnl=["پایتون","Git و GitHub","HTML، CSS و JavaScript","هوش مصنوعی","معماری RAG","سیستم‌های چندعاملی"],learn="در حال یادگیری",
 projects=[("🤖","EDI AI Matrix","چت‌بات هوشمند بر پایه معماری RAG و چندعاملی.","ترکیب بازیابی اطلاعات با عامل‌هایی که با هم همکاری می‌کنند."),("🍾","جرات یا حقیقت","بازی تحت وب فارسی با چرخاندن بطری.","حالت عادی و بطری، انتخاب بطری و قالی، صدا و انیمیشن. ساخته‌شده با کمک هوش مصنوعی."),("🧩","ساخت افزونه","ساخت افزونه مرورگر.","")],
 more="جزئیات",repo="مخزن گیت‌هاب",
 edu=[("کارشناسی ارشد مهندسی و علم کامپیوتر، نرم‌افزار","در حال تحصیل"),("کارشناسی مهندسی کامپیوتر","فارغ‌التحصیل")],
 contact="سؤال یا ایده‌ای داری؟ سلام کن.",copy="کپی آیدی دیسکورد",done="کپی شد!",tg="تلگرام")}
ids=["about","skills","projects","education","contact"]
root=Path(__file__).resolve().parent.parent
for l,t in T.items():
    N=t["nav"]; li=lambda x:"".join(f"<li>{i}</li>" for i in x)
    links="".join(f'<a href="#{i}">{n}</a>' for i,n in zip(ids,N))
    ic=lambda n:(Path(__file__).resolve().parent.parent/"assets/img/icons"/f"{n}.svg").read_text().replace("<svg ",'<svg aria-hidden="true" ',1)
    social=f'<a href="{GITHUB}" target="_blank" rel="noopener noreferrer" aria-label="GitHub" title="GitHub">{ic("github")}</a><a href="{TELEGRAM}" target="_blank" rel="noopener noreferrer" aria-label="{t["tg"]}" title="{t["tg"]}">{ic("telegram")}</a><button class="discord" data-id="{DISCORD}" data-done="{t["done"]}" aria-label="{t["copy"]}: {DISCORD}" title="Discord: {DISCORD}">{ic("discord")}</button>'
    keys=[["python"],["git","github"],["html5","css3","javascript"],"🧠","📚","🤝"]
    skill=lambda i,n:f'<li><span class="logos" aria-hidden="true">{keys[i] if isinstance(keys[i],str) else "".join(f"<b class={k}>{ic(k)}</b>" for k in keys[i])}</span><span>{n}</span></li>'
    x=dict(road="Learning quest",term="Secret terminal",hint="Type help and press Enter",notes="Learning notes",soon="The first note is coming soon 🐾",cat="Pet the cat",meow="Meow!",alt="Creating tomorrow. Learning today.",none="Unknown command. Try help") if l=="en" else dict(road="مسیر یادگیری",term="ترمینال مخفی",hint="بنویس help و Enter بزن",notes="یادداشت‌های یادگیری",soon="اولین یادداشت به‌زودی 🐾",cat="گربه را ناز کن",meow="میو!",alt="فردا خلق می‌کنم، امروز یاد می‌گیرم",none="دستور ناشناخته. help را امتحان کن")
    road="".join(f'<li class="{"open" if i==0 else ""}"><b aria-hidden="true">{"⭐" if i==0 else "🔒"}</b>{n}</li>' for i,n in enumerate(t["learnl"]))
    extra=f'<section id="road"><h2>{x["road"]}</h2><ol class="road">{road}</ol></section><section id="notes"><h2>{x["notes"]}</h2><p>{x["soon"]}</p></section><section id="terminal"><h2>{x["term"]}</h2><div class="term" dir="ltr"><div id="out" aria-live="polite" data-none="{x["none"]}"></div><label>$ <input id="cmd" autocomplete="off" spellcheck="false" aria-label="{x["hint"]}" placeholder="help"></label></div><p>{x["hint"]}</p></section>'
    cat=f'<button class="cat" type="button" aria-label="{x["cat"]}" data-meow="{x["meow"]}"><span class="eye"><i></i></span><span class="eye"><i></i></span></button>'
    pr="".join(f'<article class="project reveal"><div class="preview" aria-hidden="true">{e}</div><h3 dir="auto">{n}</h3><p>{d}</p>{"<details><summary>"+t["more"]+"</summary><p>"+x+"</p></details>" if x else ""}<a class="link" href="{GITHUB}" target="_blank" rel="noopener noreferrer">GitHub</a></article>' for e,n,d,x in t["projects"])
    sw="".join(f'<a href="../{c}/" data-lang="{c}" lang="{c}"{" aria-current=page" if c==l else ""}>{c.upper()}</a>' for c in T)
    (root/l/"index.html").write_text(f'''<!doctype html>
<html lang="{l}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self'; base-uri 'none'; form-action 'none'; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<script src="../assets/js/theme.js"></script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta property="og:title" content="{t["title"]}">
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
<button class="menu" aria-expanded="false">{t["menu"]}</button><nav>{links}</nav><button class="theme" type="button" aria-label="{"Light / dark mode" if l=="en" else "حالت روشن / تاریک"}">🌓</button><div class="lang">{sw}</div></header>
<main id="main">
<section class="hero"><canvas id="net" aria-hidden="true"></canvas><div><h1 data-alt="{x["alt"]}">{t["h1"]}</h1><p>{t["lead"]}</p><a class="btn" href="#projects">{t["cta"]}</a> <a class="btn ghost" href="#contact">{t["cta2"]}</a></div>
<img src="../assets/img/logo.png" alt="" class="mark"></section>
<section id="about"><h2>{N[0]}</h2>{"".join(f"<p>{p}</p>" for p in t["about"])}</section>
<section id="skills"><h2>{N[1]}</h2><div class="panel reveal"><h3>{t["learn"]}</h3><ul class="skills">{"".join(skill(i,n) for i,n in enumerate(t["learnl"]))}</ul></div></section>
<section id="projects"><h2>{N[2]}</h2><div class="grid">{pr}</div></section>
<section id="education"><h2>{N[3]}</h2><ol class="timeline">{"".join(f'<li class="reveal {"now" if i==0 else "done"}"><i aria-hidden="true">{"🚀" if i==0 else "🎓"}</i><h3>{a}</h3><span class="badge">{b}</span></li>' for i,(a,b) in enumerate(t["edu"]))}</ol></section>
{extra}
<section id="contact"><h2>{N[4]}</h2><p>{t["contact"]}</p><div class="social">{social}</div></section>
</main>
<footer><img src="../assets/img/logo.png" alt="EDI" class="brand"><p class="love">{"Made with <b>💜</b> and a little cat magic <span>🐈‍⬛</span>" if l=="en" else "ساخته‌شده با <b>💜</b> و کمی جادوی گربه‌ای <span>🐈‍⬛</span>"}</p><small>© <span id="year">2026</span> EDI</small></footer>{cat}
<script src="../assets/js/main.js"></script><script src="../assets/js/extras.js"></script>
</body></html>
''',encoding="utf-8")

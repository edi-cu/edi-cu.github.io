# EDI — Personal Portfolio

🌐 **Live site:** https://edi-core.cv  ·  🇬🇧 [English](https://edi-core.cv/en/)  ·  🇮🇷 [فارسی](https://edi-core.cv/fa/)

A bilingual (English / Persian) personal portfolio for **EDI**, a junior engineer heading into front-end web development.
Built with plain **HTML, CSS and vanilla JavaScript**, with no frameworks, and hosted free on **GitHub Pages**.

## Features
- Full English (LTR) and Persian (RTL) versions, with the chosen language remembered
- Dark and light themes
- A game-style learning path, a typing headline and an interactive cat guide
- Responsive layout, accessible navigation and a strict Content Security Policy
- A small Persian party game, reachable through the cat

## Project structure
```
index.html      → sends visitors to /en/ or /fa/
en/  fa/        → the two language versions (generated)
assets/         → css, js, images, icons
game/           → Truth or Dare game
tools/          → build scripts that generate the pages
```

## Run locally
```
python tools/build.py        # regenerates en/ and fa/
python -m http.server 8000   # then open http://localhost:8000
```

---

# EDI — سایت شخصی (فارسی)

سایت شخصی دوزبانه (فارسی و انگلیسی) برای **EDI**؛ مهندس جونیور در مسیر توسعه وب و به‌ویژه فرانت‌اند.
ساخته‌شده با **HTML، CSS و JavaScript** ساده، بدون فریم‌ورک، و میزبانی‌شده رایگان روی **GitHub Pages**.

🌐 آدرس سایت: https://edi-core.cv

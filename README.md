<div align="center">

# 🚀 Krishna Dua — Portfolio Website

**Software Engineer · Full-Stack Developer · Data Analyst · AI Automation Engineer** — Delhi, India

A premium, fully responsive, 26-page portfolio with **research-style case studies**, real production
screenshots, an interactive 3D hero, and honest-first content — built in pure HTML/CSS/JS, no build step.

[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)](https://developer.mozilla.org/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)](https://developer.mozilla.org/docs/Web/CSS)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)](https://developer.mozilla.org/docs/Web/JavaScript)
[![Three.js](https://img.shields.io/badge/Three.js-black?style=flat-square&logo=three.js&logoColor=white)](https://threejs.org)
[![Responsive](https://img.shields.io/badge/Responsive-375px--4K-blue?style=flat-square)](#)
[![GitHub Pages](https://img.shields.io/badge/Hosted%20on-GitHub%20Pages-222222?style=flat-square&logo=githubpages)](#-deploy-to-github-pages)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

**[🌐 View Live Demo](https://krishna-dua.github.io/krishna-dua-portfolio/)** · [Case Studies](https://krishna-dua.github.io/krishna-dua-portfolio/projects.html) · [Pricing](https://krishna-dua.github.io/krishna-dua-portfolio/pricing.html) · [LinkedIn](https://www.linkedin.com/in/krishna-dua-807771267/)

![Portfolio homepage — interactive 3D hero](docs/screenshots/home.png)

</div>

---

## ✨ Highlights

| | Feature |
|---|---|
| 🔬 | **Research-style case studies** — every project documented like a paper: Abstract + Keywords → Problem → Objectives → Methodology & Architecture → Challenges → Solutions → Results & Evidence → Conclusion |
| 🖼 | **Lightbox screenshot viewer** — click any screenshot anywhere for a full-screen viewer with arrow-key / swipe browsing (55+ genuine screenshots) |
| 🧊 | **Interactive 3D hero** — Three.js sphere with orbit rings and satellites; drag to rotate, mouse parallax, graceful CSS fallback |
| 🏷 | **Real brand icons** — official Simple Icons SVGs (Python, Django, React, PostgreSQL…) bundled locally, works offline |
| 💰 | **Transparent pricing page** — free first discussion, hourly tiers from $2/hr, fixed all-inclusive project quotes |
| 🔒 | **Privacy by design** — no phone/email displayed anywhere; contact happens on LinkedIn or via a mailto form that stores nothing |
| 🔍 | **SEO-ready** — per-page titles/keywords, Open Graph + Twitter cards, FAQPage & BreadcrumbList JSON-LD, sitemap, robots.txt |
| ♿ | **Accessible & fast** — semantic landmarks, skip-link, ARIA, `prefers-reduced-motion`, lazy images, 40fps-capped 3D |
| 🤝 | **Honesty-first content** — genuine screenshots only; illustrative covers clearly labelled; zero invented metrics, testimonials or certificates |

## 📄 Pages (26)

`Home` · `About` · `Skills dashboard` · `Experience` · `Projects` · `12 case studies` · `Client Work` · `Services` · `Pricing` · `Resume` · `Certifications` · `Blog` · `Contact` · `Privacy Policy`

## 📸 Screenshots

| Case studies (research format + lightbox) | Pricing & rates |
|---|---|
| ![Case study](docs/screenshots/case-study.png) | ![Pricing](docs/screenshots/pricing.png) |
| **Skills — real brand icons & filters** | **Fully responsive (375 px)** |
| ![Skills](docs/screenshots/skills.png) | ![Mobile](docs/screenshots/mobile.png) |

## ⚡ Quick start

**Option A — just open it**

Double-click `index.html`. Everything works from the filesystem (the contact form uses a
`mailto:` flow, which needs an email app installed).

**Option B — local server (recommended)**

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

No dependencies. No build step. No framework — pure HTML5, CSS3 and vanilla JavaScript.

## 🚀 Deploy to GitHub Pages

The canonical URLs, Open Graph tags and sitemap in this repo are **already configured** for:

```
https://krishna-dua.github.io/krishna-dua-portfolio/
```

1. Create a GitHub repository named **`krishna-dua-portfolio`** (public).
2. Push everything to `main`:
   ```bash
   git init
   git add .
   git commit -m "Portfolio website — initial release"
   git remote add origin https://github.com/krishna-dua/krishna-dua-portfolio.git
   git push -u origin main
   ```
3. Settings → Pages → **Deploy from a branch** → `main` / `(root)` → Save.
4. Live in ~1 minute at the URL above. `.nojekyll` is included so all asset folders serve as-is.

> **Different repo name?** Update one constant — `SITE_URL` at the top of
> `generator/sitegen_core.py` — run `python generator/gen_all.py`, and every canonical URL,
> Open Graph tag and sitemap entry regenerates to match.

## 🛠 Updating content (projects, skills, rates…)

See **[CONTENT-GUIDE.md](CONTENT-GUIDE.md)** for the full walkthrough. Two supported paths:

- **Easy path — generator:** edit `data/*.json` (projects, skills, experience,
  profile), drop new screenshots into `assets/images/projects/<slug>/`, then run
  `python generator/gen_all.py`. All 26 pages, the sitemap and every case study regenerate
  automatically (only dependency: Python 3 + Pillow for new project covers).
- **Direct path:** edit the HTML — every case study follows the same copy-paste section
  pattern documented in the guide.

## 🗂 Project structure

```
krishna-dua-portfolio/
├── index.html … privacy.html     14 core pages
├── project-details/              12 research-style case studies
├── assets/
│   ├── css/          6 stylesheets (design tokens → responsive)
│   ├── js/           navigation, filters, lightbox, 3D scene, contact, utilities
│   ├── images/       80 project screenshots & covers, profile, 20 brand icons
│   └── documents/    Krishna-Dua-Resume.pdf
├── data/                         JSON source data (profile, projects, skills, experience)
├── docs/screenshots/             README gallery images
├── generator/                    Python generator — regenerate all pages from data/*.json
├── CONTENT-GUIDE.md              How to add projects, skills, certificates…
├── sitemap.xml · robots.txt · .nojekyll · LICENSE
```

## 🔐 Privacy & content integrity

- Krishna's phone number and email address are **never displayed as text** anywhere —
  visible contact is LinkedIn/GitHub; the form composes a `mailto:` to the hidden address
  and this website stores nothing.
- All screenshots are genuine (public build-in-public posts or live sites). Covers marked
  *“Illustrative”* exist only where no public screenshot is possible — always labelled, never faked.
- No invented metrics, testimonials, certifications or articles.

## 🧰 Tech stack

| Layer | Choice |
|---|---|
| Markup | Semantic HTML5 |
| Styling | CSS3 custom properties, Grid/Flexbox, fluid `clamp()` typography |
| Behavior | Vanilla ES2017+ JavaScript, module pattern, no framework |
| 3D | Three.js r158 (CDN) with CSS fallback for reduced-motion / no WebGL / CDN failure |
| Icons | Font Awesome 6.5 (CDN) + 20 local Simple Icons brand SVGs |
| Fonts | Manrope + DM Sans (Google Fonts, system fallbacks) |

## 📄 License

Released under the [MIT License](LICENSE) — free to use and adapt with attribution.

---

<div align="center">

**Built and maintained solo by [Krishna Dua](https://www.linkedin.com/in/krishna-dua-807771267/)** ·
Need custom software built? [Start a free discussion](https://krishna-dua.github.io/krishna-dua-portfolio/pricing.html)

</div>

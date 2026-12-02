# 📖 Content Guide — Updating Your Portfolio

Everything you need to add **projects, skills, experience, certificates or rates** —
two supported paths, pick whichever you prefer.

---

## Path A — The generator (recommended, keeps everything consistent)

All page content comes from JSON files in `data/`. Edit the JSON, re-run one
command, and every page + the sitemap regenerate automatically.

**Requirements:** Python 3.8+ and Pillow (`pip install pillow`) — Pillow is only needed
when adding a *new* project cover.

```bash
python generator/gen_all.py
```

### ➕ Add a new project (case study included)

1. **Add screenshots** — create `assets/images/projects/<your-slug>/` and drop in
   `01-<name>.jpg`, `02-<name>.jpg`, …
2. **Register the project** in `data/projects.json` — copy an existing entry and
   set: `slug`, `title`, `cat`, `cats`, `status`, `desc`, `tech[]`, `cover`, `coverAlt`,
   `coverIllustration`, `live` (URL or omit), `screens` (number displayed in the case study).
3. **Write the case study** in `generator/gen_cases.py` — copy one `CASES["<slug>"]` block
   and fill in the 14 research-paper sections (Abstract + keywords, Introduction, Problem,
   Objectives, Features, Methodology, Tech, Role, Challenges, Solutions, Evidence, related
   projects, conclusion). Add the slug to the build list at the bottom of the file.
4. **Add a cover** — either a real screenshot (`coverIllustration: false`) or let the
   generator create a labelled illustrative cover (`coverIllustration: true`).
5. Run `python generator/gen_all.py`. Done: card, filters, search, sitemap entry and the
   case-study page all appear.

### ➕ Add a skill

Edit `data/skills.json`: add an item to a category with `name`, `icon`
(Font Awesome class), optional `si` (a Simple Icons slug saved in `assets/images/icons/`),
optional `color`, `where` and `tip`. Re-run the generator.

### ➕ Add experience / change rates

- Experience entries: `data/experience.json`.
- Hourly rates & pricing copy: `build_pricing()` in `generator/gen_pages2.py`.
- Profile links / location: `data/profile.json`.

### ⚠️ After regenerating

Commit everything. If your GitHub repo name ever changes, update `SITE_URL` at the top of
`generator/sitegen_core.py` first — canonical URLs, Open Graph tags and `sitemap.xml`
all derive from it.

---

## Path B — Direct HTML editing

Every case study (`project-details/*.html`) follows the same skeleton — copy a section,
change the number and heading, keep the classes:

```html
<section class="case-section" id="my-id">
  <h2><span class="n">15</span>New Section <i class="fa-solid fa-star" aria-hidden="true" style="color:var(--primary)"></i></h2>
  <p>Section text…</p>
</section>
```

Screenshots for the lightbox (any image inside these classes is click-to-enlarge):

```html
<div class="shot-grid">
  <figure class="shot-frame"><img src="../assets/images/projects/<slug>/05-new.jpg" alt="caption" loading="lazy" data-fade>
  <figcaption>Caption shown under the screenshot</figcaption></figure>
</div>
```

- **Skills** — duplicate a `.skill-item` card in `skills.html`.
- **Rates** — edit the rate cards in `pricing.html`.
- **Certificates** — when a real certificate arrives, replace a `.cert-slot` in
  `certifications.html` with the scan image, title, issuer, date and credential link.

---

## 📄 Files that matter

| File | Purpose |
|---|---|
| `data/*.json` | Source of truth for projects, skills, experience, profile |
| `generator/sitegen_core.py` | Layout engine, privacy contact logic, `SITE_URL` |
| `assets/js/contact.js` | Hidden contact email constant (`EMAIL`) |
| `assets/images/icons/` | Local brand SVG icons (Simple Icons) |
| `sitemap.xml` / `robots.txt` | Auto-generated — never edit by hand |

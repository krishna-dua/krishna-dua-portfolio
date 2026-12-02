#!/usr/bin/env python3
"""sitegen_core.py — layout engine + shared components for the portfolio site."""
import json, os, html as H
from urllib.parse import quote as _urlquote

ROOT = os.environ.get("KD_SITE_ROOT") or os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# Canonical site URL — GitHub Pages deployment (repo: krishna-dua-portfolio).
# If the repo name differs, change this one constant and regenerate (see generator/README.md).
SITE_URL = "https://krishna-dua.github.io/krishna-dua-portfolio"

with open(f"{ROOT}/data/profile.json") as f: PROFILE = json.load(f)
with open(f"{ROOT}/data/projects.json") as f: PROJECTS = json.load(f)["projects"]
with open(f"{ROOT}/data/projects.json") as f: FILTERS = json.load(f)["filters"]
with open(f"{ROOT}/data/skills.json") as f: SKILLS = json.load(f)["categories"]
with open(f"{ROOT}/data/experience.json") as f: EXPERIENCE = json.load(f)["roles"]

PROJ_BY_SLUG = {p["slug"]: p for p in PROJECTS}

E = H.escape

# ---------------------------------------------------------------- privacy-first contact
# Krishna's real email/phone are NEVER displayed as text on the site.
# The contact form composes a mailto to the hidden address; visible
# contact channels are LinkedIn / GitHub only.
HIDDEN_EMAIL = PROFILE["email"]
LINKEDIN = PROFILE["links"]["linkedin"]
GITHUB = PROFILE["links"]["github"]
AVATAR_REL = "assets/images/profile/krishna-dua.png"
AVATAR_ABS = "https://avatars.githubusercontent.com/u/363354463?v=4"
AVATAR_LOCAL = f"{ROOT}/assets/images/profile/krishna-dua.png"

def mailto_href(subject="Enquiry"):
    """mailto link to the hidden address — address not shown as text anywhere."""
    return "mailto:%s?subject=%s" % (HIDDEN_EMAIL, _urlquote(subject))

def skill_icon(base, si, fa, size=22):
    """Brand icon (local Simple Icons SVG) if available, Font Awesome fallback otherwise."""
    if si and os.path.exists(f"{ROOT}/assets/images/icons/{si}.svg"):
        return ('<img class="si-img" src="%sassets/images/icons/%s.svg" alt="" width="%d" height="%d" loading="lazy">'
                % (base, si, size, size))
    return '<i class="%s" aria-hidden="true" style="font-size:%dpx"></i>' % (fa, size)

# ---------------------------------------------------------------- components
def sec_head(kicker, title, sub="", center=False):
    cls = "sec-head center" if center else "sec-head"
    return ('<div class="%s"><span class="sec-kicker">%s</span><h2>%s</h2>%s</div>'
            % (cls, E(kicker), E(title), '<p>%s</p>' % E(sub) if sub else ""))

def btn(href, label, style="btn-primary", icon="", extra_cls=""):
    ic = '<i class="%s" aria-hidden="true"></i> ' % icon if icon else ""
    return '<a class="btn %s %s" href="%s">%s%s</a>' % (style, extra_cls, href, ic, E(label))

def badge(label, style="badge-blue"):
    return '<span class="badge %s">%s</span>' % (style, E(label))

def shot(slug, name, caption, tag=None):
    src = "assets/images/projects/%s/%s" % (slug, name)
    t = ('<span class="ill-tag">%s</span>' % E(tag)) if tag else ""
    cap = "<figcaption>%s</figcaption>" % E(caption) if caption else ""
    return ('<figure class="shot-frame img-skeleton">%s<img src="%s" alt="%s" loading="lazy" data-fade>%s</figure>'
            % (t, E(src), E(caption or slug), cap))

def page_cover(p, base=""):
    """Cover for project cards: real image or generated SVG illustration."""
    src = p["cover"]
    alt = p["coverAlt"]
    ill = ('<span class="ill-tag">Illustrative cover</span>') if p.get("coverIllustration") else ""
    return '<img src="%s%s" alt="%s" loading="lazy" data-fade>%s' % (base, E(src), E(alt), ill)

def project_card(p, base="", detail=True):
    live = ""
    if p.get("live"):
        live = btn(p["live"], "Live Site", "btn-ghost btn-sm", "fa-solid fa-arrow-up-right-from-square")
    case = ""
    if detail:
        case = btn("%sproject-details/%s.html" % (base, p["slug"]), "Case Study", "btn-secondary btn-sm", "fa-solid fa-book-open")
    else:
        case = btn("#" + p["slug"], "Case Study", "btn-secondary btn-sm", "fa-solid fa-book-open")
    tags = "".join("<span>%s</span>" % E(t) for t in p["tech"][:5])
    st_style = "badge-green" if "production" in p["status"].lower() else ("badge-amber" if "development" in p["status"].lower() else "badge-navy")
    return ('<article class="proj-card tilt" data-cats="%s" data-search="%s">'
            '<div class="proj-media">%s%s%s</div>'
            '<div class="proj-body"><h3>%s</h3><p class="desc">%s</p>'
            '<div class="card-tags">%s</div>'
            '<div class="proj-foot">%s%s</div></div></article>'
            % (E(",".join(p["cats"])), E((p["title"] + " " + p["desc"] + " " + " ".join(p["tech"])).lower()),
               page_cover(p, base), badge(p["cat"], "badge-blue"), badge(p["status"], st_style),
               E(p["title"]), E(p["desc"]), tags, case, live))

def contact_line(icon, color, label, value, href=None):
    inner = '<strong>%s</strong><span>%s</span>' % (E(label), E(value))
    if href:
        inner = '<strong>%s</strong><span><a href="%s">%s</a></span>' % (E(label), E(href), E(value))
    return ('<div class="contact-line"><span class="ci %s"><i class="%s" aria-hidden="true"></i></span>%s</div>'
            % (color, icon, inner))

def stat(num, lbl):
    return '<div class="stat-card"><div class="num">%s</div><div class="lbl">%s</div></div>' % (E(num), E(lbl))

# ---------------------------------------------------------------- SVG covers
COVER_PALETTE = [
    ("#2463EB", "#10284A"), ("#13B8C8", "#10284A"), ("#1D4FD8", "#13B8C8"), ("#10284A", "#2463EB"),
]

def make_cover(slug, title, subtitle="Illustrative cover — screenshot not available"):
    """Generate a clean abstract SVG cover, honestly labeled."""
    idx = abs(hash(slug)) % len(COVER_PALETTE)
    c1, c2 = COVER_PALETTE[idx]
    title = title.split("—")[0].strip()
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="780" viewBox="0 0 1200 780" role="img" aria-label="{t} — illustrative cover">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/>
    </linearGradient>
    <pattern id="p" width="46" height="46" patternUnits="userSpaceOnUse">
      <path d="M46 0H0v46" fill="none" stroke="rgba(255,255,255,.10)" stroke-width="1.4"/>
    </pattern>
  </defs>
  <rect width="1200" height="780" fill="url(#g)"/>
  <rect width="1200" height="780" fill="url(#p)"/>
  <g fill="none" stroke="rgba(255,255,255,.5)" stroke-width="2.4">
    <circle cx="960" cy="220" r="130"/>
    <circle cx="960" cy="220" r="86"/>
    <path d="M960 90l112 65v130l-112 65-112-65v-130z"/>
    <path d="M848 155l224 130M960 90v260M848 285l224-130" stroke="rgba(255,255,255,.28)"/>
  </g>
  <circle cx="960" cy="220" r="10" fill="#fff"/>
  <circle cx="736" cy="155" r="7" fill="rgba(255,255,255,.8)"/>
  <circle cx="1184" cy="285" r="7" fill="rgba(255,255,255,.8)"/>
  <text x="90" y="520" font-family="Segoe UI,Arial,sans-serif" font-size="64" font-weight="800" fill="#FFFFFF">{t}</text>
  <text x="92" y="586" font-family="Segoe UI,Arial,sans-serif" font-size="30" fill="rgba(255,255,255,.85)">{s}</text>
  <rect x="92" y="640" width="300" height="52" rx="26" fill="rgba(255,255,255,.16)" stroke="rgba(255,255,255,.5)"/>
  <text x="242" y="674" text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" font-size="22" font-weight="600" fill="#fff">Illustrative cover</text>
</svg>'''.replace("{t}", E(title)).replace("{s}", E(subtitle)).replace("{c1}", c1).replace("{c2}", c2)
    path = f"{ROOT}/assets/images/projects/{slug}/cover.svg"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(svg)
    return path

# ---------------------------------------------------------------- layout
NAV_DESKTOP = [
    ("home", "index.html", "Home"),
    ("about", "about.html", "About"),
    ("skills", "skills.html", "Skills"),
    ("experience", "experience.html", "Experience"),
    ("projects", "projects.html", "Projects"),
    ("services", "services.html", "Services"),
    ("pricing", "pricing.html", "Pricing"),
    ("contact", "contact.html", "Contact"),
]
NAV_MOBILE = NAV_DESKTOP + [
    ("clients", "clients.html", "Client Work"),
    ("resume", "resume.html", "Resume"),
    ("certifications", "certifications.html", "Certifications"),
    ("blog", "blog.html", "Blog"),
    ("privacy", "privacy.html", "Privacy Policy"),
]

def nav(base, page_key):
    items = "".join('<li><a href="%s%s" data-nav="%s">%s</a></li>'
                    % (base, href, key, E(label))
                    for key, href, label in NAV_DESKTOP)
    cta = ('<a class="btn btn-primary btn-sm nav-cta desktop-only" href="%sassets/documents/Krishna-Dua-Resume.pdf" download>'
           '<i class="fa-solid fa-download" aria-hidden="true"></i> Resume</a>' % base)
    mitems = "".join('<li><a href="%s%s" data-nav="%s"><i class="fa-solid %s" aria-hidden="true"></i> %s</a></li>'
                     % (base, href, key, MICON.get(key, "fa-file"), E(label))
                     for key, href, label in NAV_MOBILE)
    return ('<header class="site-header"><div class="nav-inner">'
            '<a class="brand" href="%sindex.html" aria-label="Krishna Dua — home">'
            '<span class="brand-mark">KD</span><span><span class="brand-name">KRISHNA DUA</span>'
            '<span class="brand-role">Software Engineer</span></span></a>'
            '<nav aria-label="Primary"><ul class="nav-links">%s</ul></nav>%s'
            '<button class="nav-toggle" aria-label="Toggle navigation menu" aria-expanded="false" aria-controls="mobile-nav">'
            '<i class="fa-solid fa-bars" aria-hidden="true"></i></button></div></header>'
            '<nav id="mobile-nav" class="mobile-nav" aria-label="Mobile"><ul>%s</ul>'
            '<div class="mnav-cta">%s</div></nav>'
            % (base, items, cta, mitems,
               btn(base + "assets/documents/Krishna-Dua-Resume.pdf", "Download Resume", "btn-primary", "fa-solid fa-download")))

MICON = {"home": "fa-house", "about": "fa-user", "skills": "fa-layer-group", "experience": "fa-briefcase",
         "projects": "fa-diagram-project", "services": "fa-gears", "resume": "fa-file-lines",
         "contact": "fa-envelope", "certifications": "fa-certificate", "blog": "fa-pen-nib",
         "privacy": "fa-shield-halved", "clients": "fa-handshake", "pricing": "fa-tags"}

def footer(base):
    def links(items):
        return "".join('<li><a href="%s%s">%s</a></li>' % (base, href, E(l)) for href, l in items)
    quick = links([("index.html", "Home"), ("about.html", "About"), ("skills.html", "Skills"),
                   ("experience.html", "Experience"), ("projects.html", "Projects"), ("services.html", "Services")])
    more = links([("clients.html", "Client Work"), ("pricing.html", "Pricing"), ("resume.html", "Resume"), ("certifications.html", "Certifications"),
                  ("blog.html", "Blog"), ("contact.html", "Contact"), ("privacy.html", "Privacy Policy")])
    social = ('<a href="%s" aria-label="Message Krishna on LinkedIn"><i class="fa-brands fa-linkedin-in" aria-hidden="true"></i></a>'
              '<a href="%s" aria-label="GitHub profile"><i class="fa-brands fa-github" aria-hidden="true"></i></a>'
              '<a href="%scontact.html" aria-label="Contact page"><i class="fa-solid fa-envelope" aria-hidden="true"></i></a>'
              % (LINKEDIN, GITHUB, base))
    return ('<footer class="site-footer"><div class="container">'
            '<div class="footer-grid">'
            '<div><div class="footer-brand"><span class="brand-mark">KD</span>'
            '<span class="brand-name">KRISHNA DUA</span></div>'
            '<p>Software engineer building enterprise software, intelligent automation systems, '
            'scalable web applications and analytics dashboards — turning operational problems into '
            'practical digital products.</p>'
            '<div class="footer-social">%s</div></div>'
            '<div><h4>Quick Links</h4><ul class="footer-links">%s</ul></div>'
            '<div><h4>More</h4><ul class="footer-links">%s</ul></div>'
            '<div><h4>Get in Touch</h4>'
            '<div class="footer-contact-line"><i class="fa-brands fa-linkedin" aria-hidden="true"></i>'
            '<a href="%s" target="_blank" rel="noopener">Message me on LinkedIn</a></div>'
            '<div class="footer-contact-line"><i class="fa-brands fa-github" aria-hidden="true"></i>'
            '<a href="%s" target="_blank" rel="noopener">github.com/krishna-dua</a></div>'
            '<div class="footer-contact-line"><i class="fa-solid fa-location-dot" aria-hidden="true"></i>'
            '<span>%s</span></div>'
            '<div class="footer-contact-line"><i class="fa-solid fa-paper-plane" aria-hidden="true"></i>'
            '<a href="%scontact.html">Or use the enquiry form</a></div></div></div>'
            '<div class="footer-bottom"><span>&copy; <span data-year>%s</span> Krishna Dua. All rights reserved.</span>'
            '<span>Built with HTML5 &middot; CSS3 &middot; Vanilla JS &middot; Three.js</span></div>'
            '</div></footer>'
            '<button class="back-top" aria-label="Back to top"><i class="fa-solid fa-arrow-up" aria-hidden="true"></i></button>'
            % (social, quick, more, LINKEDIN, GITHUB, PROFILE["locationShort"], base, "2026"))

def page(fname, title, desc, body, page_key, base="", breadcrumb=None, extra_head="", three=False, keywords=""):
    # Sanitize meta strings: strip tags + unescape entities so E() single-escapes correctly.
    import re as _re
    def _meta(s):
        return _re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", " ", H.unescape(s))).strip()
    title, desc = _meta(title), _meta(desc)
    bc = ""
    if breadcrumb:
        crumb = ' <span class="sep">/</span> '.join(
            ('<a href="%s">%s</a>' % (b[1], E(b[0])) if b[1] else '<span class="current">%s</span>' % E(b[0]))
            for b in breadcrumb)
        bc = '<div class="container"><nav class="breadcrumb" aria-label="Breadcrumb">%s</nav></div>' % crumb
    canonical = SITE_URL + "/" + (fname if fname != "index.html" else "")
    kw = keywords or ("Krishna Dua, software developer Delhi, custom software development, low cost software developer, "
          "hire django developer, build web application, custom android apk app, ERP development, "
          "AI automation developer, data analytics dashboard")
    ld_extra = ""
    if breadcrumb and len(breadcrumb) > 1:
        items = []
        pos = 1
        for label, href in breadcrumb[:-1]:
            items.append('{"@type":"ListItem","position":%d,"name":%s,"item":"%s/%s"}'
                         % (pos, json.dumps(label), SITE_URL, href))
            pos += 1
        items.append('{"@type":"ListItem","position":%d,"name":%s}' % (pos, json.dumps(breadcrumb[-1][0])))
        ld_extra = ('<script type="application/ld+json">'
                    '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[%s]}</script>'
                    % ",".join(items))
    head = ('<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s">'
            '<meta name="keywords" content="%s">'
            '<meta name="author" content="Krishna Dua">'
            '<meta name="robots" content="index, follow">'
            '<link rel="canonical" href="%s">'
            '<meta property="og:type" content="website"><meta property="og:site_name" content="Krishna Dua Portfolio">'
            '<meta property="og:title" content="%s">'
            '<meta property="og:description" content="%s"><meta property="og:url" content="%s">'
            '<meta property="og:image" content="%s">'
            '<meta name="twitter:card" content="summary_large_image">'
            '<meta name="twitter:title" content="%s">'
            '<meta name="twitter:description" content="%s">'
            '<meta name="twitter:image" content="%s">'
            '<meta name="theme-color" content="#2463EB">'
            '<link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 64 64\'%%3E%%3Crect width=\'64\' height=\'64\' rx=\'14\' fill=\'%%2310284A\'/%%3E%%3Ctext x=\'32\' y=\'42\' font-size=\'28\' font-weight=\'800\' font-family=\'Arial\' text-anchor=\'middle\' fill=\'white\'%%3EKD%%3C/text%%3E%%3C/svg%%3E">'
            '<link rel="preconnect" href="https://fonts.googleapis.com">'
            '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&family=Manrope:wght@500;600;700;800&display=swap" rel="stylesheet">'
            '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">'
            '<link rel="stylesheet" href="%sassets/css/variables.css">'
            '<link rel="stylesheet" href="%sassets/css/global.css">'
            '<link rel="stylesheet" href="%sassets/css/components.css">'
            '<link rel="stylesheet" href="%sassets/css/animations.css">'
            '<link rel="stylesheet" href="%sassets/css/pages.css">'
            '<link rel="stylesheet" href="%sassets/css/responsive.css">'
            '%s%s' % (E(title), E(desc), E(kw), E(canonical), E(title), E(desc), E(canonical),
                      AVATAR_ABS, E(title), E(desc), AVATAR_ABS,
                      base, base, base, base, base, base, ld_extra, extra_head))
    scripts = ('<script src="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/js/all.min.js" defer></script>'
               if False else "")  # FA CSS webfont is enough; JS not required
    if three:
        scripts += ('<script src="https://unpkg.com/three@0.149.0/build/three.min.js" '
                    'crossorigin="anonymous" defer></script>')
    scripts += ('<script src="%sassets/js/utilities.js" defer></script>'
                '<script src="%sassets/js/main.js" defer></script>'
                '<script src="%sassets/js/navigation.js" defer></script>'
                '<script src="%sassets/js/animations.js" defer></script>'
                '<script src="%sassets/js/filters.js" defer></script>'
                '<script src="%sassets/js/projects.js" defer></script>'
                '<script src="%sassets/js/contact.js" defer></script>'
                '<script src="%sassets/js/lightbox.js" defer></script>'
                '<script src="%sassets/js/three-scene.js" defer></script>'
                % (base, base, base, base, base, base, base, base, base))
    doc = ('<!DOCTYPE html><html lang="en"><head>%s</head>'
           '<body data-page="%s"><a class="skip-link" href="#main">Skip to main content</a>'
           '%s%s<main id="main">%s</main>%s%s</body></html>'
           % (head, page_key, nav(base, page_key), bc, body, footer(base), scripts))
    path = os.path.join(ROOT, base or "", fname) if not fname.startswith("project-details/") else os.path.join(ROOT, fname)
    path = os.path.join(ROOT, fname)
    os.makedirs(os.path.dirname(path) or ROOT, exist_ok=True)
    with open(path, "w") as f:
        f.write(doc)
    return fname

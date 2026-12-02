#!/usr/bin/env python3
"""gen_pages.py — part 1: index, about, skills, experience."""
import sys, json
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitegen_core import (ROOT, PROFILE, PROJECTS, PROJ_BY_SLUG, SKILLS, EXPERIENCE,
                          E, sec_head, btn, badge, stat, project_card, page, contact_line,
                          skill_icon, AVATAR_REL, AVATAR_ABS, mailto_href)

# ============================================================ index.html
def build_index():
    chips = [
        ("fa-brands fa-python", "Python"), ("fa-solid fa-robot", "AI Agents"), ("fa-solid fa-server", "Django"),
        ("fa-brands fa-react", "React"), ("fa-solid fa-database", "PostgreSQL"),
        ("fa-solid fa-bolt", "Automation"), ("fa-solid fa-chart-line", "Data Analytics"),
        ("fa-brands fa-whatsapp", "WhatsApp API"), ("fa-solid fa-code", "REST APIs"),
    ]
    float_chips = (
        '<span class="float-chip c1">%s Python</span>' % skill_icon("", "python", "fa-brands fa-python", 18)
        + '<span class="float-chip c2"><i class="fa-solid fa-robot"></i> AI Agents</span>'
        + '<span class="float-chip c3">%s PostgreSQL</span>' % skill_icon("", "postgresql", "fa-solid fa-database", 18)
        + '<span class="float-chip c4"><i class="fa-solid fa-chart-line"></i> Analytics</span>'
        + '<span class="float-chip c5">%s Django</span>' % skill_icon("", "django", "fa-solid fa-server", 18)
    )

    hero = (
        '<section class="hero"><div class="hero-bg" aria-hidden="true"></div>'
        '<span class="hero-glow g1" aria-hidden="true"></span><span class="hero-glow g2" aria-hidden="true"></span>'
        '<div class="hero-inner"><div>'
        '<span class="hero-badge"><span class="pulse" aria-hidden="true"></span>SOFTWARE ENGINEER &middot; DELHI, INDIA</span>'
        '<h1>Building Useful Software.<br><span class="grad">Making Work Flow.</span></h1>'
        '<p class="lede">I&rsquo;m Krishna Dua &mdash; a software engineer working across full-stack development, '
        'enterprise ERP systems, data analytics and AI-powered automation. I turn operational problems '
        'into practical digital products.</p>'
        '<div class="hero-actions">'
        + btn("projects.html", "Explore My Projects", "btn-primary", "fa-solid fa-diagram-project")
        + btn("assets/documents/Krishna-Dua-Resume.pdf", "Download Resume", "btn-secondary", "fa-solid fa-download")
        + btn("contact.html", "Contact Me", "btn-ghost", "fa-solid fa-envelope")
        + '</div>'
        '<ul class="hero-highlights">'
        + "".join('<li><i class="fa-solid fa-circle-check" aria-hidden="true"></i>%s</li>' % E(h) for h in PROFILE["highlights"])
        + '</ul></div>'
        '<div class="hero-visual">'
        '<canvas id="hero-canvas" aria-label="Interactive 3D technology sphere" role="img"></canvas>'
        + float_chips +
        '<div class="hero-visual-fallback"><div class="fallback-orb"><div class="inner">Full-Stack &middot; ERP &middot; AI &middot; Analytics</div></div></div>'
        '<span class="glass-note">Move your mouse — the scene responds</span>'
        '</div></div></section>'
    )

    marquee_items = [
        "Python", "Django", "React", "PostgreSQL", "AI Agents", "WebSockets", "Power BI",
        "Flutter", "WebAuthn", "Razorpay", "Firebase", "Barcoding", "SIMCOM 7600", "WordPress",
    ]
    SI_BY_LABEL = {"Python": "python", "Django": "django", "React": "react", "PostgreSQL": "postgresql",
                   "Flutter": "flutter", "Razorpay": "razorpay", "Firebase": "firebase", "WordPress": "wordpress"}
    track = "".join('<span>%s%s</span>' % (
        skill_icon("", SI_BY_LABEL.get(i[1]), "fa-solid fa-" + i[0], 17), E(i[1])) for i in [
        ("cube", "Python"), ("server", "Django"), ("atom", "React"), ("database", "PostgreSQL"),
        ("robot", "AI Agents"), ("bolt", "WebSockets"), ("chart-pie", "Power BI"), ("mobile-screen-button", "Flutter"),
        ("fingerprint", "WebAuthn"), ("credit-card", "Razorpay"), ("bell", "Firebase"), ("barcode", "Barcoding"),
        ("sim-card", "SIMCOM 7600"), ("wordpress", "WordPress")])
    marquee = ('<div class="tech-marquee" aria-hidden="true"><div class="track">'
               + track + track + '</div></div>')

    overview = (
        '<section class="section"><div class="container split">'
        '<div class="reveal">'
        '<div class="avatar-row" style="margin-bottom:18px">'
        '<img class="avatar avatar-sm" src="%s" alt="Krishna Dua — profile photo" width="64" height="64">'
        '<div><strong style="font-family:var(--font-head)">Krishna Dua</strong><br>'
        '<small>Software Engineer &middot; Delhi, India &middot; builds every system solo, end to end</small></div></div>'
        % AVATAR_REL
        + sec_head("Professional Overview", "Where software engineering meets real business operations")
        + '<p>I build software that runs actual businesses. At <strong>Golden Tree Garments</strong>, I own the '
        'digital backbone: an enterprise Office ERP with <strong>150+ features</strong> spanning task management, '
        'geotagged attendance, HR workflows, payroll, CRM, billing and inventory &mdash; all in daily production use.</p>'
        '<p>Alongside enterprise work, I design and ship <strong>client products and SaaS systems</strong>: '
        'InsuranceNoww.com, an omnichannel AI inbox for WhatsApp and Meta platforms, a real-time chat application '
        'on Django Channels, and data analytics tools including an Excel AI querying platform.</p>'
        '<p>Currently pursuing an <strong>MBA in Data Analytics at Delhi University (DU SOL)</strong>, combining '
        'software engineering with business and analytical depth.</p>'
        + btn("about.html", "More About Me", "btn-secondary", "fa-solid fa-user") + '</div>'
        '<div class="grid grid-2 reveal-right" style="align-content:start">'
        + stat("150+", "ERP features in production")
        + stat("10+", "Deployed systems & products")
        + stat("1st Prize", "BCA Hackathon winner")
        + stat("2025", "Joined Golden Tree Garments")
        + '</div></div></section>'
    )

    expertise = [
        ("Full-Stack Development", "fa-solid fa-layer-group", "c", "End-to-end web applications: Django backends, REST APIs, React and responsive frontends, deployed and maintained in production.", ["Django", "React", "REST APIs", "WebSockets"]),
        ("Enterprise ERP & SaaS", "fa-solid fa-building", "n", "Business platforms that mirror real operations: multi-portal roles, task and attendance engines, payroll, billing, inventory and financial ledgers.", ["Multi-Portal", "Payroll", "POS", "Inventory"]),
        ("AI Agents & Automation", "fa-solid fa-robot", "g", "Practical AI: WhatsApp and Meta omnichannel agents, lead capture, automated responses, catalog recommendations and TTS voice notifications.", ["AI Agents", "WhatsApp API", "NLP", "TTS"]),
        ("Data Analytics & BI", "fa-solid fa-chart-line", "a", "From raw data to decisions: Power BI sales dashboards, Excel/CSV analytics platforms and plain-English querying workflows.", ["Power BI", "Pandas", "Excel", "Visualization"]),
        ("API Development & Integration", "fa-solid fa-plug", "c", "Payment gateways, messaging APIs, hardware bridges and CRM pipelines — connected cleanly with REST APIs and webhooks.", ["Razorpay", "Meta API", "FCM", "Webhooks"]),
        ("Software Architecture", "fa-solid fa-sitemap", "n", "Multi-layer security, audit logs, database snapshots, background services and scalable Django architecture designed for longevity.", ["WebAuthn", "Biometrics", "Audit Logs", "Snapshots"]),
    ]
    exp_cards = "".join(
        '<article class="card hover reveal" data-d="%d"><div class="card-icon %s"><i class="%s" aria-hidden="true"></i></div>'
        '<h3>%s</h3><p>%s</p><div class="card-tags">%s</div></article>'
        % (i % 6 + 1, color, icon, E(t), E(d), "".join("<span>%s</span>" % E(x) for x in tags))
        for i, (t, icon, color, d, tags) in enumerate(expertise))
    expertise_sec = ('<section class="section section-alt"><div class="container">'
                     + sec_head("Expertise", "Six areas I work in every day", "Each area is backed by real production systems, not tutorials.", True)
                     + '<div class="grid grid-3">' + exp_cards + '</div></div></section>')

    featured = [p for p in PROJECTS if p.get("featured")][:6]
    fcards = "".join('<div class="reveal" data-d="%d">%s</div>' % (i % 3 + 1, project_card(p)) for i, p in enumerate(featured))
    featured_sec = ('<section class="section"><div class="container">'
                    + sec_head("Featured Projects", "Systems currently running real operations",
                               "Every project below is backed by genuine screenshots from production builds.", True)
                    + '<div class="grid grid-3">' + fcards + '</div>'
                    + '<div class="center" style="margin-top:34px">'
                    + btn("projects.html", "View All 12 Projects", "btn-primary", "fa-solid fa-arrow-right")
                    + '</div></div></section>')

    stack = (
        '<section class="section section-alt"><div class="container">'
        + sec_head("Technology Stack", "Tools I use to ship", "The production stack across my enterprise, AI, analytics and mobile work.", True)
        + '<div class="grid grid-4">'
        + "".join('<div class="stack-group reveal" data-d="%d"><h3><i class="%s" aria-hidden="true"></i>%s</h3>'
                  '<div class="tag-list">%s</div></div>'
                  % (i % 4 + 1, E(c["icon"]), E(c["label"]),
                     "".join("<span>%s%s</span>" % (skill_icon("", x.get("si"), c["icon"], 13), E(x["name"]))
                             for x in c["items"]))
                  for i, c in enumerate(SKILLS))
        + '</div><div class="center" style="margin-top:30px">'
        + btn("skills.html", "Open Skills Dashboard", "btn-secondary", "fa-solid fa-layer-group")
        + '</div></div></section>'
    )

    journey = (
        '<section class="section"><div class="container split">'
        '<div class="reveal">' + sec_head("Career Highlights", "A short timeline of consistent shipping")
        + '<div class="timeline">'
        + '<div class="tl-item"><span class="tl-date">2025 – Present</span><h3>Web &amp; Software Developer — Golden Tree Garments</h3>'
        '<p class="tl-org">Delhi, India</p><p>Enterprise Office ERP (150+ features), e-commerce with Razorpay, '
        'WhatsApp/Meta AI automation, SIMCOM 7600 telephony hardware and barcode/thermal printing software.</p></div>'
        + '<div class="tl-item tl-cyan"><span class="tl-date">Jun 2024 – Sep 2024</span><h3>Full Stack Developer Intern — SAITM</h3>'
        '<p class="tl-org">Farukh Nagar, India</p><p>Responsive frontends, Django backend services, PostgreSQL/SQLite '
        'modeling, REST APIs and database query optimization.</p></div>'
        + '<div class="tl-item"><span class="tl-date">2024</span><h3>1st Prize — BCA Hackathon</h3>'
        '<p class="tl-org">Rapid full-stack delivery under strict time constraints</p></div>'
        + '<div class="tl-item tl-cyan"><span class="tl-date">2025</span><h3>BCA Graduated — MBA Started</h3>'
        '<p class="tl-org">MDU (78.5%) &rarr; MBA Data Analytics, DU SOL (pursuing, 7.8 CGPA)</p></div>'
        + '</div>'
        + btn("experience.html", "Full Experience", "btn-secondary", "fa-solid fa-briefcase") + '</div>'
        '<div class="grid grid-2 reveal-right" style="align-content:start">'
        + stat("2", "Organizations worked with")
        + stat("21+", "Public build-in-public posts")
        + stat("8", "System groups in the Multi-Portal platform")
        + stat("24/7", "AI agents running for business messaging")
        + '</div></div></section>'
    )

    cta = (
        '<section class="section section-alt"><div class="container center">'
        '<h2 class="mt-0" style="font-size:var(--fs-h1)">Have an Idea? Let&rsquo;s Build Something Useful.</h2>'
        '<p class="text-muted" style="max-width:640px;margin-inline:auto">Need a custom web app, an Android APK, '
        'an ERP module or an AI agent built? I design and build complete solutions solo &mdash; production-quality, '
        'fast, and at honest, low-cost budgets. Open to engineering roles, freelance projects and long-term '
        'collaborations.</p>'
        '<div class="hero-actions" style="justify-content:center;margin-top:22px">'
        + btn("contact.html", "Contact Me", "btn-primary", "fa-solid fa-envelope")
        + btn("projects.html", "View My Work", "btn-secondary", "fa-solid fa-diagram-project")
        + '</div></div></section>'
    )

    ld = json.dumps({
        "@context": "https://schema.org", "@type": "Person", "name": "Krishna Dua",
        "jobTitle": "Software Engineer | Full-Stack Developer | Data Analyst | AI Automation Engineer",
        "address": {"@type": "PostalAddress", "addressLocality": "Delhi", "addressCountry": "IN"},
        "image": AVATAR_ABS,
        "url": PROFILE["links"]["website"],
        "sameAs": [PROFILE["links"]["linkedin"], PROFILE["links"]["github"]],
        "worksFor": {"@type": "Organization", "name": "Golden Tree Garments"},
        "knowsAbout": ["Python", "Django", "React", "PostgreSQL", "AI Agents", "ERP Systems",
                       "Data Analytics", "Flutter", "Power BI", "WhatsApp Automation"],
        "alumniOf": ["Maharshi Dayanand University", "Delhi University (DU SOL)"]
    })
    extra = '<script type="application/ld+json">' + ld + '</script>'
    body = hero + marquee + overview + expertise_sec + featured_sec + stack + journey + cta
    page("index.html", "Krishna Dua — Software Engineer | Full-Stack Developer | AI & Automation",
         "Portfolio of Krishna Dua — software engineer in Delhi building enterprise ERP systems, AI automation, "
         "data analytics dashboards and scalable web applications.",
         body, "home", three=True, extra_head=extra,
         keywords="Krishna Dua, software engineer Delhi, full stack developer portfolio, django developer India, "
                  "ERP software developer, AI automation engineer, hire developer for project, custom software "
                  "development low cost, data analyst portfolio, whatsapp automation developer")

# ============================================================ about.html
def build_about():
    intro = (
        '<section class="section-tight"><div class="container split">'
        '<div class="reveal">'
        '<h1 style="font-size:var(--fs-h2)">Hi, I&rsquo;m Krishna — I build the software a business actually runs on.</h1>'
        '<p>I&rsquo;m a software engineer and full-stack developer based in Delhi, India. My work sits at the '
        'intersection of <strong>enterprise operations</strong> and <strong>modern software</strong>: ERPs that track '
        'every task and rupee, AI agents that answer customers around the clock, analytics that turn spreadsheets '
        'into decisions, and hardware bridges that make software speak to SIM boards and thermal printers.</p>'
        '<p>What makes my approach different is context: I don&rsquo;t build demos &mdash; I build systems that a real '
        'company depends on daily. The Multi-Portal HR platform I developed processes attendance, performance and '
        'payroll decisions. The WhatsApp AI agent I built logs real leads into PostgreSQL. That production mindset '
        'shapes everything I ship.</p>'
        '<p><strong>Everything here was built solo.</strong> From the database schema to the last UI pixel &mdash; '
        'architecture, backend, frontend, security, integrations, deployment and maintenance are all my own work, '
        'end to end.</p></div>'
        '<div class="reveal-right"><div class="card center about-portrait">'
        '<img class="avatar" src="%s" alt="Krishna Dua — profile photo" width="118" height="118">'
        '<h3 style="margin-bottom:4px">Krishna Dua</h3>'
        '<p style="margin-bottom:14px">Software Engineer &middot; Delhi, India</p>'
        '<div class="tag-list" style="justify-content:center">'
        '<span class="chip"><i class="fa-solid fa-building"></i> Golden Tree Garments</span>'
        '<span class="chip"><i class="fa-solid fa-graduation-cap"></i> MBA Data Analytics</span>'
        '<span class="chip"><i class="fa-solid fa-trophy"></i> Hackathon Winner</span>'
        '</div>'
        '<a class="btn btn-primary btn-sm" style="margin-top:16px" href="%s" target="_blank" rel="noopener">'
        '<i class="fa-brands fa-linkedin" aria-hidden="true"></i> Message me on LinkedIn</a>'
        '</div></div></section>'
        % (AVATAR_REL, PROFILE["links"]["linkedin"])
    )

    journey = (
        '<section class="section section-alt"><div class="container">'
        + sec_head("Professional Journey", "From student builds to production systems")
        + '<div class="timeline">'
        '<div class="tl-item"><span class="tl-date">2023</span><h3>Started building while studying BCA</h3>'
        '<p class="tl-org">Maharshi Dayanand University</p>'
        '<p>First public posts: Python, Django and Flutter projects built alongside coursework — the beginning of a '
        'habit of shipping publicly.</p></div>'
        '<div class="tl-item tl-cyan"><span class="tl-date">2024</span><h3>Internship at SAITM &amp; Hackathon win</h3>'
        '<p class="tl-org">Full Stack Developer Intern &middot; 1st Prize, BCA Hackathon</p>'
        '<p>Responsive frontends, Django services, PostgreSQL/SQLite modeling and REST APIs — plus a rapid full-stack '
        'solution that won 1st prize under strict time constraints.</p></div>'
        '<div class="tl-item"><span class="tl-date">2025</span><h3>BCA graduated &middot; Joined Golden Tree Garments</h3>'
        '<p class="tl-org">Web &amp; Software Developer &middot; Delhi</p>'
        '<p>Took ownership of the company&rsquo;s digital systems: enterprise ERP with 150+ features, e-commerce with '
        'Razorpay, WhatsApp/Meta AI automation, SIMCOM 7600 telephony and barcode software. Started the MBA in Data '
        'Analytics at DU SOL the same year.</p></div>'
        '<div class="tl-item tl-cyan"><span class="tl-date">2025 – 2026</span><h3>AI systems &amp; SaaS products</h3>'
        '<p class="tl-org">Build-in-public series on LinkedIn</p>'
        '<p>Shipped and documented the Multi-Portal HR platform (7-part series), KI Inbox omnichannel AI, Personal '
        'Drive, Enterprise Call CRM, LedgerPro and an AI analytics dashboard — 21+ public posts with real screenshots.</p></div>'
        '</div></div></section>'
    )

    philosophy = (
        '<section class="section"><div class="container">'
        + sec_head("My Engineering Philosophy", "Four principles behind every build")
        + '<div class="grid grid-2">'
        + '<article class="card hover reveal"><div class="card-icon"><i class="fa-solid fa-bullseye"></i></div>'
        '<h3>Useful over impressive</h3><p>A feature earns its place by solving an operational problem. The ERP '
        'attendance module exists because manual registers failed; the AI agent exists because customers message at '
        'midnight. Utility is the metric.</p></article>'
        + '<article class="card hover reveal" data-d="1"><div class="card-icon cyan"><i class="fa-solid fa-shield-halved"></i></div>'
        '<h3>Trust is a feature</h3><p>Multi-layer authentication, WebAuthn fingerprint login, device approvals, audit '
        'logs and E2E-encrypted messaging — security is designed in from the first schema, not patched in later.</p></article>'
        + '<article class="card hover reveal" data-d="2"><div class="card-icon navy"><i class="fa-solid fa-cubes"></i></div>'
        '<h3>Systems, not scripts</h3><p>Every project is structured for longevity: role-based portals, financial '
        'ledgers with enforced balance, snapshot recovery, background workers. Software should survive its author&rsquo;s '
        'vacation.</p></article>'
        + '<article class="card hover reveal" data-d="3"><div class="card-icon green"><i class="fa-solid fa-magnifying-glass-chart"></i></div>'
        '<h3>Measure, then improve</h3><p>Performance scoring, leaderboards, macro financial dashboards and AI '
        'insights all follow one loop: instrument the work, read the data, automate the response. The MBA in Data '
        'Analytics sharpens this loop.</p></article>'
        + '</div></div></section>'
    )

    edu_cards = "".join(
        '<article class="card hover reveal" data-d="%d"><div class="card-icon %s"><i class="fa-solid fa-graduation-cap"></i></div>'
        '<h3>%s</h3><p class="tl-org">%s &middot; %s</p><p><strong>%s</strong></p></article>'
        % (i + 1, "cyan" if i else "", E(e["degree"]), E(e["school"]), E(e["period"]), E(e["grade"]))
        for i, e in enumerate(PROFILE["education"]))
    education = ('<section class="section section-alt"><div class="container">'
                 + sec_head("Education", "Business + technology, deliberately paired")
                 + '<div class="grid grid-2">' + edu_cards + '</div>'
                 '<div class="notice" style="margin-top:20px"><i class="fa-solid fa-circle-info" aria-hidden="true"></i>'
                 '<span>The MBA (Data Analytics focus, 2025–2027) is pursued alongside full-time engineering work — '
                 'coursework in analytics is applied directly to the dashboards and scoring engines I build.</span></div>'
                 '</div></section>')

    interests = (
        '<section class="section"><div class="container grid grid-2">'
        '<div class="reveal">' + sec_head("What I Enjoy Building", "The intersection of operations and intelligence")
        + '<ul class="info-list">'
        '<li><i class="fa-solid fa-robot"></i><span><strong>AI agents that do real work</strong> — routing leads, answering customers, logging every conversation.</span></li>'
        '<li><i class="fa-solid fa-building"></i><span><strong>Multi-portal business systems</strong> — role-aware dashboards where every action is tracked and scored.</span></li>'
        '<li><i class="fa-solid fa-chart-line"></i><span><strong>Analytics that change decisions</strong> — from attendance heatmaps to cash-vs-bank dashboards.</span></li>'
        '<li><i class="fa-solid fa-microchip"></i><span><strong>Software-meets-hardware</strong> — SIMCOM 7600 telephony, thermal printers, barcode engines.</span></li>'
        '</ul></div>'
        '<div class="reveal-right">' + sec_head("Professional Interests", "Where I'm heading — future direction")
        + '<ul class="info-list">'
        '<li><i class="fa-solid fa-brain"></i><span><strong>Applied AI in business operations</strong> — agents that plan, not just reply.</span></li>'
        '<li><i class="fa-solid fa-coins"></i><span><strong>Fintech &amp; financial systems</strong> — ledgers, reconciliation, GST-aware accounting.</span></li>'
        '<li><i class="fa-solid fa-cloud"></i><span><strong>SaaS product engineering</strong> — taking internal systems to multi-tenant products.</span></li>'
        '<li><i class="fa-solid fa-chart-column"></i><span><strong>Data analytics at scale</strong> — the career goal my MBA is aimed at.</span></li>'
        '</ul></div></div></section>'
    )

    approach = (
        '<section class="section section-alt"><div class="container">'
        + sec_head("Personal Working Approach", "How I work with teams and clients", "", True)
        + '<div class="grid grid-3">'
        + ('<article class="card reveal"><div class="card-icon"><i class="fa-solid fa-comments"></i></div><h3>Direct communication</h3><p>I explain trade-offs in plain language, document decisions, and keep stakeholders updated with real screenshots — my LinkedIn build-in-public series is proof of habit.</p></article>')
        + ('<article class="card reveal" data-d="1"><div class="card-icon cyan"><i class="fa-solid fa-list-check"></i></div><h3>Ownership mindset</h3><p>I led development activities, assigned deliverables and managed code reviews — when I take a system, I take its bugs, its uptime and its roadmap too.</p></article>')
        + ('<article class="card reveal" data-d="2"><div class="card-icon green"><i class="fa-solid fa-rocket"></i></div><h3>Ship, then refine</h3><p>I&rsquo;d rather put a working 80% into production behind feature flags than polish a 100% prototype nobody uses — then iterate with real usage data.</p></article>')
        + '</div><div class="center" style="margin-top:30px">'
        + btn("experience.html", "See My Experience", "btn-primary", "fa-solid fa-briefcase") + '</div></div></section>'
    )

    body = intro + journey + philosophy + education + interests + approach
    page("about.html", "About Krishna Dua — Software Engineer & Full-Stack Developer, Delhi",
         "Professional journey, engineering philosophy, education and working approach of Krishna Dua — "
         "software engineer and full-stack developer in Delhi, India.",
         body, "about",
         breadcrumb=[("Home", "index.html"), ("About", None)])

# ============================================================ skills.html
def build_skills():
    fchips = ('<button class="fchip active" data-filter="all" data-scope="skills">All</button>'
              + "".join('<button class="fchip" data-filter="%s" data-scope="skills">%s</button>'
                        % (E(c["key"]), E(c["label"])) for c in SKILLS))
    cards = ""
    for c in SKILLS:
        for x in c["items"]:
            tip = ' data-tip="%s"' % E(x["tip"]) if x.get("tip") else ""
            ico = skill_icon("", x.get("si"), x["icon"], 22)
            cards += ('<div class="skill-item skill-card" data-cats="%s" data-search="%s" tabindex="0"%s>'
                      '<span class="skill-ico %s">%s</span>'
                      '<span><span class="skill-name">%s</span><span class="skill-where">%s</span></span></div>'
                      % (E(c["key"]), E((x["name"] + " " + x.get("where", "") + " " + c["label"]).lower()),
                         tip, E(x.get("color", "")), ico, E(x["name"]), E(x.get("where", ""))))
    head = ('<section class="page-hero"><div class="container">'
            '<h1>Technical Skills</h1>'
            '<p class="lede">A production-tested toolkit: every skill below appears in a real system I&rsquo;ve built, '
            'maintained or delivered. Filter by category or search directly.</p>'
            '<div class="case-meta" style="margin-top:18px">'
            + badge("%d skills across %d categories" % (sum(len(c["items"]) for c in SKILLS), len(SKILLS)), "badge-blue")
            + badge("Verified against production projects", "badge-green")
            + '</div></div></section>')

    body = (head
            + '<section class="section-tight"><div class="container">'
            + '<div class="filter-bar"><div class="filter-chips">' + fchips + '</div>'
            '<div class="search-box"><i class="fa-solid fa-magnifying-glass" aria-hidden="true"></i>'
            '<label for="skill-search" class="visually-hidden">Search skills</label>'
            '<input id="skill-search" type="search" placeholder="Search skills — e.g. Django, WebAuthn, Flutter…" '
            'autocomplete="off"></div></div>'
            '<p class="result-count" id="skill-count" role="status" aria-live="polite"></p>'
            '<div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;margin-top:16px">'
            + cards + '</div>'
            + '<div id="skills-empty" class="empty-state" style="display:none">'
            '<div class="icon"><i class="fa-solid fa-magnifying-glass" aria-hidden="true"></i></div>'
            '<h3>No matching skill</h3><p>Try a different keyword or clear the filter — or contact me directly '
            'about a technology you need.</p></div>'
            + '<div class="notice" style="margin-top:26px"><i class="fa-solid fa-circle-info" aria-hidden="true"></i>'
            '<span>No invented percentages or rating bars — skill depth is demonstrated through the linked project '
            'case studies instead.</span></div>'
            + '</div></section>'
            + '<section class="section"><div class="container center">'
            + sec_head("", "See these skills in real systems", "", True)
            + btn("projects.html", "Browse Projects", "btn-primary", "fa-solid fa-diagram-project") + ' '
            + btn("experience.html", "Work Experience", "btn-secondary", "fa-solid fa-briefcase")
            + '</div></section>')
    page("skills.html", "Technical Skills — Krishna Dua | Python, Django, AI Agents, Power BI",
         "Production-tested technical skills of Krishna Dua: Python, Django, React, PostgreSQL, AI agents, "
         "WhatsApp automation, Power BI, Flutter, WebAuthn and more.",
         body, "skills",
         breadcrumb=[("Home", "index.html"), ("Skills", None)])

# ============================================================ experience.html
def build_experience():
    head = ('<section class="page-hero"><div class="container">'
            '<h1>Professional Experience</h1>'
            '<p class="lede">Two organizations, one thread: software that operates real businesses — from an '
            'internship optimizing Django modules to owning an enterprise ERP with 150+ features.</p>'
            '</div></section>')
    tl = ""
    for i, role in enumerate(EXPERIENCE):
        groups = ""
        for g in role["groups"]:
            groups += ('<div class="exp-block"><h4><i class="%s" aria-hidden="true"></i>%s</h4><ul>%s</ul></div>'
                       % (E(g["icon"]), E(g["title"]),
                          "".join("<li>%s</li>" % E(b) for b in g["bullets"])))
        stack_chips = "".join('<span class="chip">%s</span>' % E(s) for s in role["stack"])
        current = badge("Current role", "badge-green") if role.get("current") else ""
        solo = ('<div class="notice" style="margin:10px 0 4px"><i class="fa-solid fa-user-gear" aria-hidden="true"></i>'
                '<span><strong>Built solo:</strong> every system in this role was designed, coded, secured and '
                'maintained by Krishna alone &mdash; schema to deployment.</span></div>') if role.get("current") else ""
        tl += ('<div class="tl-item %s reveal">'
               '<span class="tl-date">%s</span><h3>%s</h3>'
               '<p class="tl-org">%s &middot; %s %s</p>'
               '<p>%s</p>%s%s'
               '<div class="card-tags" style="margin:6px 0 4px">%s</div></div>'
               % ("tl-cyan" if i == 1 else "", E(role["period"]), E(role["role"] + " — " + role["company"]),
                  E(role["company"]), E(role["location"]), current, E(role["summary"]), solo, groups, stack_chips))
    timeline_sec = ('<section class="section"><div class="container">'
                    '<div class="split" style="align-items:start">'
                    '<div class="reveal">' + sec_head("Career Timeline", "Where I've worked, what I've shipped") + '<div class="timeline">' + tl + '</div></div>'
                    '<div class="reveal-right" style="position:sticky;top:90px">'
                    '<div class="card center" style="text-align:center">'
                    '<img class="avatar avatar-sm" style="margin:0 auto 12px" src="%s" alt="Krishna Dua — profile photo" width="64" height="64">'
                    '<h3>Golden Tree Garments</h3>'
                    '<p class="inline-note">2025 – Present &middot; Delhi, India</p>'
                    '<p>Sole engineer for the digital infrastructure: ERP, e-commerce, AI automation, telephony '
                    'hardware and barcoding software — all built and run single-handedly.</p>'
                    '<div class="tag-list" style="justify-content:center"><span>150+ ERP features</span><span>Production systems</span><span>Team leadership</span></div></div>' % AVATAR_REL
                    + '<div class="card" style="margin-top:14px"><div class="card-icon navy"><i class="fa-solid fa-school"></i></div>'
                    '<h3>SAITM</h3><p class="inline-note">Jun 2024 – Sep 2024 &middot; Farukh Nagar, India</p>'
                    '<p>Full-stack internship: responsive frontends, Django backends, PostgreSQL/SQLite, REST APIs and '
                    'query optimization.</p></div>'
                    + '<div class="notice" style="margin-top:14px"><i class="fa-solid fa-trophy" aria-hidden="true"></i>'
                    '<span><strong>Achievements:</strong> 1st Prize – BCA Hackathon &middot; Technical team leadership '
                    '&middot; Production delivery of a 150+ feature ERP.</span></div>'
                    '</div></div></div></section>')
    cta = ('<section class="section section-alt"><div class="container center">'
           + sec_head("", "Want the detail behind each bullet?", "The project case studies document systems, decisions and screenshots.", True)
           + '<div class="hero-actions" style="justify-content:center">'
           + btn("projects.html", "Project Case Studies", "btn-primary", "fa-solid fa-book-open")
           + btn("assets/documents/Krishna-Dua-Resume.pdf", "Download Resume (PDF)", "btn-secondary", "fa-solid fa-download")
           + '</div></div></section>')
    body = head + timeline_sec + cta
    page("experience.html", "Experience — Krishna Dua | Golden Tree Garments & SAITM",
         "Professional experience of Krishna Dua: Web & Software Developer at Golden Tree Garments (enterprise ERP, "
         "automation, hardware integration) and Full Stack Developer Intern at SAITM.",
         body, "experience",
         breadcrumb=[("Home", "index.html"), ("Experience", None)])

if __name__ == "__main__":
    build_index()
    build_about()
    build_skills()
    build_experience()
    print("part 1 pages done")

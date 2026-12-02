#!/usr/bin/env python3
"""gen_pages2.py — part 2: projects, services, resume, certifications, blog, contact, privacy, clients, details hub."""
import sys, json
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitegen_core import (ROOT, PROFILE, PROJECTS, FILTERS, E, sec_head, btn, badge, stat,
                          project_card, page, shot, contact_line, make_cover,
                          mailto_href, LINKEDIN, GITHUB, AVATAR_REL)

# ============================================================ projects.html
def build_projects():
    for p in PROJECTS:
        if p.get("coverIllustration") and not p["cover"].endswith(".jpg"):
            make_cover(p["slug"], p["title"])

    head = ('<section class="page-hero"><div class="container">'
            '<h1>Project Portfolio</h1>'
            '<p class="lede">12 systems across ERP, AI automation, web applications, analytics and hardware — '
            'each documented with genuine screenshots from real builds. Filter, search, and open any case study.</p>'
            '<div class="case-meta" style="margin-top:18px">'
            + badge("12 documented projects", "badge-blue")
            + badge("55+ real screenshots", "badge-cyan")
            + badge("3 live production sites", "badge-green")
            + '</div>'
            '<p class="lb-hint"><i class="fa-solid fa-expand" aria-hidden="true"></i> '
            'Click any screenshot on this page — or anywhere on the site — to open it full-screen, then browse '
            'with the arrows.</p>'
            '</div></section>')

    fchips = "".join('<button class="fchip%s" data-filter="%s" data-scope="projects">%s</button>'
                     % (" active" if f["key"] == "all" else "", E(f["key"]), E(f["label"])) for f in FILTERS)
    cards = "".join('<div class="project-item" data-cats="%s" data-search="%s">%s</div>'
                    % (E(",".join(p["cats"])),
                       E((p["title"] + " " + p["desc"] + " " + " ".join(p["tech"])).lower()),
                       project_card(p, detail=True))
                    for p in PROJECTS)
    grid_sec = ('<section class="section-tight"><div class="container">'
                '<div class="filter-bar"><div class="filter-chips">' + fchips + '</div>'
                '<div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">'
                '<div class="search-box"><i class="fa-solid fa-magnifying-glass" aria-hidden="true"></i>'
                '<label for="project-search" class="visually-hidden">Search projects</label>'
                '<input id="project-search" type="search" placeholder="Search projects, tech, features…" autocomplete="off"></div>'
                '<span class="result-count" id="project-count" role="status" aria-live="polite"></span></div></div>'
                '<div class="projects-grid" id="projects-grid">' + cards + '</div>'
                '<div id="projects-empty" class="empty-state no-results" style="display:none">'
                '<div class="icon"><i class="fa-solid fa-folder-open" aria-hidden="true"></i></div>'
                '<h3>No projects match your search</h3><p>Try another keyword — or browse a different category '
                'filter above.</p></div>'
                '</div></section>')

    note = ('<section class="section-tight"><div class="container">'
            '<div class="notice"><i class="fa-solid fa-shield-halved" aria-hidden="true"></i>'
            '<span><strong>Honesty note:</strong> covers marked &ldquo;Illustrative&rdquo; are used only where no public '
            'screenshot exists (client confidentiality or UI-only builds). Links to live sites are included '
            'only where they are verified and public.</span></div></div></section>')
    body = head + grid_sec + note
    page("projects.html", "Projects — Krishna Dua | ERP, AI Automation, Analytics & Web Systems",
         "Portfolio of 12 documented projects by Krishna Dua: GoldenTree ERP, Multi-Portal HR platform, KI Inbox AI, "
         "Call CRM, Personal Drive, LedgerPro and more — with real screenshots and case studies.",
         body, "projects",
         breadcrumb=[("Home", "index.html"), ("Projects", None)],
         keywords="Krishna Dua projects, ERP case study django, multi portal HR SaaS, omnichannel AI inbox, "
                  "flutter field CRM, file drive django, ledger accounting software, power BI sales dashboard, "
                  "project portfolio screenshots, software engineer case studies")

# ============================================================ services.html
def build_services():
    def svc_mail(title):
        return btn(mailto_href("Service enquiry: " + title), "Mail Your Query", "btn-ghost btn-sm", "fa-solid fa-envelope")

    head = ('<section class="page-hero"><div class="container">'
            '<h1>Services &amp; Custom Solutions</h1>'
            '<p class="lede">Need something built? I design and develop complete custom solutions solo — web '
            'applications, Android APK apps, ERP systems, AI agents and analytics — production-quality at honest, '
            'low-cost budgets. Pick a service below and mail your query in one click.</p>'
            '<div class="case-meta" style="margin-top:18px">'
            + badge("Custom web & APK builds", "badge-blue")
            + badge("Solo, end-to-end delivery", "badge-cyan")
            + badge("Transparent low-cost scoping", "badge-green")
            + '</div></div></section>')

    services = [
        ("Python & Django Development", "fa-brands fa-python", "c",
         "Robust backend systems in Python/Django — from core platforms to supporting services, built to production standards with clean models and maintainable code.",
         ["Django applications", "Business logic engines", "Background jobs", "Performance tuning"], ["Python", "Django", "ORM"]),
        ("Full-Stack Web Development", "fa-solid fa-layer-group", "",
         "Complete web products: responsive frontends, REST APIs, authentication, databases and deployment — single-handedly or embedded in your team.",
         ["Web applications", "SPAs & dashboards", "Authentication", "Deployment"], ["React", "JavaScript", "Django", "PostgreSQL"]),
        ("Custom Web Application Development", "fa-solid fa-wand-magic-sparkles", "g",
         "Have an idea? I turn it into a working product: scoping, UI design, database design, build, deploy and handover — you get a complete solution, not just code.",
         ["Idea-to-launch builds", "MVP development", "Product features", "Modernization"], ["Django", "React", "PostgreSQL"]),
        ("Custom Android APK Development", "fa-brands fa-android", "g",
         "Native Android APK apps and Flutter apps built to your requirements — including background services, notifications and hardware features. Delivered as an installable APK.",
         ["Flutter apps", "Native Android APKs", "Background services", "TTS & notifications"], ["Flutter", "Kivy", "Android", "Java"]),
        ("ERP & Business Applications", "fa-solid fa-building", "n",
         "Role-based portals and operational modules mirroring real workflows: tasks, attendance, HR, payroll, billing, inventory and reporting — proven by a 150+ feature production ERP.",
         ["Multi-portal ERP", "Payroll engines", "POS & billing", "Inventory systems"], ["Django", "PostgreSQL", "Audit Logs"]),
        ("AI Agent Development", "fa-solid fa-robot", "g",
         "Purpose-built AI agents for business messaging: automated responses, lead qualification, catalog recommendations and escalation — running 24/7.",
         ["Chat agents", "Lead routing", "Response automation", "Usage analytics"], ["AI Agents", "NLP", "PostgreSQL"]),
        ("WhatsApp & Social Automation", "fa-brands fa-whatsapp", "g",
         "Omnichannel automation across WhatsApp, Facebook and Instagram: unified inbox, comment-to-DM workflows, templates, bulk sends and CRM logging.",
         ["Unified inbox", "Comment automation", "Bulk messaging", "Lead capture"], ["WhatsApp API", "Meta Graph API", "React"]),
        ("API Development", "fa-solid fa-plug", "c",
         "REST APIs and third-party integrations that hold up in production: payments, messaging, notifications and hardware bridges.",
         ["REST APIs", "Razorpay payments", "FCM notifications", "Webhooks"], ["Django REST", "Razorpay", "FCM"]),
        ("Data Analytics & Dashboards", "fa-solid fa-chart-line", "a",
         "Turn operational data into decisions: Power BI dashboards, Python analytics platforms, KPI scoring and AI-style plain-English querying.",
         ["Power BI dashboards", "CSV/Excel analytics", "KPI scoring", "Visual reports"], ["Power BI", "Pandas", "Excel"]),
        ("Software Maintenance", "fa-solid fa-screwdriver-wrench", "n",
         "Ongoing care for existing systems: bug fixes, performance work, security hardening, dependency upgrades and feature additions.",
         ["Bug fixing", "Security hardening", "Refactoring", "Documentation"], ["Git", "Monitoring", "Audit"]),
        ("Database-Driven Applications", "fa-solid fa-database", "c",
         "Data models designed for integrity: financial ledgers with enforced balance, audit trails, snapshot recovery and optimized queries.",
         ["Schema design", "Financial ledgers", "Query optimization", "Snapshots"], ["PostgreSQL", "SQLite", "ORM"]),
        ("System Integration", "fa-solid fa-diagram-project", "g",
         "Making systems talk: ERP↔e-commerce sync, hardware (SIMCOM 7600, thermal printers, barcode engines), payment gateways and CRM pipelines.",
         ["ERP integrations", "Hardware bridges", "E-commerce sync", "Barcode/thermal"], ["SIMCOM 7600", "Razorpay", "Barcoding"]),
    ]
    cards = "".join(
        '<article class="card hover reveal" data-d="%d"><div class="card-icon %s"><i class="%s" aria-hidden="true"></i></div>'
        '<h3>%s</h3><p>%s</p><ul class="info-list" style="margin-top:6px">%s</ul>'
        '<div class="card-tags">%s</div>'
        '<div class="svc-actions">%s%s</div></article>'
        % (i % 6 + 1, color, icon, E(t), E(d),
           "".join('<li><i class="fa-solid fa-check" aria-hidden="true"></i><span>%s</span></li>' % E(x) for x in deliverables),
           "".join("<span>%s</span>" % E(x) for x in tech),
           svc_mail(t),
           btn("contact.html", "Use the Form", "btn-secondary btn-sm", "fa-solid fa-paper-plane"))
        for i, (t, icon, color, d, deliverables, tech) in enumerate(services))

    custom_band = (
        '<section class="section-tight"><div class="container"><div class="custom-band">'
        '<h2 style="margin-top:0">Any Custom Solution — One Engineer, End to End</h2>'
        '<p>There is no template for your problem, and that is exactly my favourite kind of work. Describe the '
        'operational pain — inventory that lies, customers nobody answers, data nobody reads — and I design, build, '
        'secure and ship the software that fixes it. Working solo means one person accountable for the whole result '
        'and budgets that stay low because there is no agency overhead.</p>'
        '<div class="hero-actions" style="margin-top:6px">'
        + btn("contact.html", "Describe Your Project", "btn-white", "fa-solid fa-paper-plane")
        + btn(mailto_href("Custom solution enquiry"), "Mail a Query", "btn-secondary", "fa-solid fa-envelope")
        + '</div></div></div></section>')

    faqs = [
        ("Can you build a complete custom web application for me?",
         "Yes — end to end. Every system in this portfolio (ERP platforms, SaaS products, client portals) was "
         "designed, built, secured and deployed by Krishna alone. You get one engineer accountable for the whole "
         "result, from database schema to the final pixel."),
        ("Do you develop custom Android APK apps?",
         "Yes — Flutter, Kivy and native Android APKs, including background services, notifications and hardware "
         "features. The Enterprise Call CRM field terminal and a production TTS notification app were both built "
         "this way and delivered as installable APKs."),
        ("Can you customize or extend an existing web or APK application?",
         "Yes. Feature additions, integrations, performance work, security hardening and refactoring on existing "
         "systems — whether Krishna built them or someone else did."),
        ("How much does a custom project cost?",
         "Every project is scoped individually after a short conversation about your requirements. Working solo "
         "end-to-end keeps overhead near zero, so budgets stay lean and transparent — you pay for engineering, not "
         "agency layers. Ask for a free, no-pressure quote via the form or LinkedIn."),
        ("How do I start a project?",
         "Send your idea through the contact form (it opens your email app pre-addressed) or message on LinkedIn. "
         "You receive a scoped plan with milestones, then weekly progress with real screenshots — the same "
         "build-in-public discipline documented across this portfolio."),
        ("Is my project kept confidential?",
         "Yes. Client work is confidential by default: nothing internal is published, screenshots only with "
         "permission, and public documentation is always your call. See the Client Work page for how this is handled."),
    ]
    faq_html = "".join(
        '<div class="faq-item"><button class="acc-head" type="button" aria-expanded="false">'
        '<span>%s</span><i class="fa-solid fa-chevron-down acc-ico" aria-hidden="true"></i></button>'
        '<div class="acc-body"><p>%s</p></div></div>' % (E(q), E(a)) for q, a in faqs)
    faq_ld = json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]
    })

    body = (head
            + '<section class="section-tight"><div class="container">'
            + sec_head("Service Catalog", "Twelve ways I can help", "Each service is backed by real production work — click through to the case studies to see it.")
            + '<div class="grid grid-2">' + cards + '</div>'
            '<div class="notice" style="margin-top:26px"><i class="fa-solid fa-circle-info" aria-hidden="true"></i>'
            '<span><strong>No invented guarantees:</strong> engagements start with a scoping conversation — a clear '
            'plan, honest estimates and working software. &ldquo;Mail Your Query&rdquo; opens your own email app '
            'pre-addressed; Krishna&rsquo;s address stays private.</span></div>'
            '</div></section>'
            + custom_band
            + '<section class="section"><div class="container-narrow">'
            + sec_head("Frequently Asked Questions", "Before you write that message", "", True)
            + faq_html
            + '<div class="center" style="margin-top:30px">'
            + btn("pricing.html", "See Pricing &amp; Rates", "btn-primary", "fa-solid fa-tags") + ' '
            + btn("clients.html", "See Client Work", "btn-secondary", "fa-solid fa-handshake") + ' '
            + btn("contact.html", "Contact Krishna", "btn-ghost", "fa-solid fa-paper-plane")
            + '</div></div></section>')
    page("services.html", "Custom Software Development Services — Web Apps, Android APKs, ERP & AI | Krishna Dua",
         "Hire Krishna Dua for custom software: web applications, Android APK apps, ERP systems, AI agents, WhatsApp "
         "automation, analytics dashboards and integrations — solo, end-to-end, low-cost. Mail your query in one click.",
         body, "services",
         breadcrumb=[("Home", "index.html"), ("Services", None)],
         keywords="Krishna Dua, custom software development services, hire django developer India, custom web application "
                  "development, android apk app development service, ERP development company Delhi, AI agent development, "
                  "whatsapp automation service, low cost software development, freelance full stack developer",
         extra_head='<script type="application/ld+json">' + faq_ld + '</script>')

# ============================================================ resume.html
def build_resume():
    head = ('<section class="page-hero"><div class="container">'
            '<h1>Resume</h1>'
            '<p class="lede">The complete resume — view it online below or download the original PDF. '
            'The page is print-friendly: use the print button for a paper copy.</p>'
            '<div class="hero-actions" style="margin-top:20px" >'
            + btn("assets/documents/Krishna-Dua-Resume.pdf", "Download PDF", "btn-primary", "fa-solid fa-download")
            + '<button class="btn btn-secondary" id="print-resume" type="button"><i class="fa-solid fa-print" aria-hidden="true"></i> Print / Save as PDF</button>'
            + '</div>'
            '<div class="notice" style="margin-top:16px"><i class="fa-solid fa-shield-halved" aria-hidden="true"></i>'
            '<span><strong>Privacy:</strong> phone number and email address are intentionally hidden on this page. '
            'Reach Krishna via <a href="%s" target="_blank" rel="noopener">LinkedIn</a>, '
            '<a href="%s" target="_blank" rel="noopener">GitHub</a> or the <a href="contact.html">contact form</a>. '
            'The downloadable PDF is the original resume, shared for recruiters.</span></div>'
            '</div></section>' % (LINKEDIN, GITHUB))

    skills_rows = [
        ("Languages & Web", "Python, JavaScript, PHP, Java, SQL, HTML5, CSS3, React.js, Django, REST APIs, WebSockets, Django Channels"),
        ("Databases & Mobile", "PostgreSQL, SQLite, ORM, Financial Ledgers, Audit Logs, Flutter, Kivy, Native Android APKs, Java Swing"),
        ("AI & Automation", "AI Agents, WhatsApp AI Automation, Facebook/Instagram Automation, NLP, TTS, FCM Notifications, SIMCOM 7600"),
        ("Data, BI & Other", "Python Data Analytics, Power BI, Excel Data Processing, WordPress, Razorpay Integration, WebAuthn, Biometrics, Barcode Engine"),
    ]
    sheet = ('<section class="section"><div class="container"><div class="resume-sheet" id="resume">'
             '<div class="r-head">'
             '<img class="avatar avatar-sm" style="margin:0 auto 10px" src="%s" alt="Krishna Dua — profile photo" width="64" height="64">'
             '<h1>KRISHNA DUA</h1>'
             '<p style="margin:0 0 8px;color:var(--muted)">Software Engineer | Full-Stack Developer | Data Analyst | AI Automation Engineer</p>'
             '<div class="r-contact"><span>Delhi, India</span>'
             '<span><a href="%s" target="_blank" rel="noopener">LinkedIn</a></span>'
             '<span><a href="%s" target="_blank" rel="noopener">GitHub</a></span>'
             '<span><a href="contact.html">Contact form</a></span></div></div>'
             % (AVATAR_REL, LINKEDIN, GITHUB)
             + '<h2>Professional Summary</h2>'
             '<p>Software Engineer and Full Stack Developer with hands-on experience building production business software, '
             'ERP platforms, client websites, real-time applications, AI agents, automation systems and data analytics '
             'solutions. Strong in Python, Django, React, REST APIs, PostgreSQL/SQLite, WebSockets, WordPress, Power BI '
             'and application development. Delivered an enterprise Office ERP with <strong>150+ features</strong> across '
             'administration, HR, attendance, tasks, payroll, CRM, billing, inventory, customer management and automation, '
             'along with client and technical products including InsuranceNoww.com, real-time chat, analytics and '
             'omnichannel AI systems. Currently pursuing an MBA in Data Analytics. All systems designed, built and '
             'maintained solo, end to end.</p>'
             '<h2>Education</h2>'
             '<div class="table-wrap"><table class="data"><thead><tr><th>Degree</th><th>Institution</th><th>Status</th><th>Grade</th></tr></thead><tbody>'
             '<tr><td><strong>MBA — Data Analytics</strong></td><td>Delhi University (DU SOL)</td><td>2025 – 2027 (pursuing)</td><td>7.8 CGPA</td></tr>'
             '<tr><td><strong>BCA</strong></td><td>Maharshi Dayanand University (MDU)</td><td>Graduated 2025</td><td>78.5%</td></tr>'
             '</tbody></table></div>'
             '<h2>Technical Skills</h2>'
             + "".join('<h3 class="r-sub">%s</h3><p style="margin:0">%s</p>' % (E(a), E(b)) for a, b in skills_rows)
             + '<h2>Work Experience</h2>'
             '<div class="r-job"><div class="r-job-head"><strong>Web &amp; Software Developer — Golden Tree Garments</strong>'
             '<span class="r-when">Delhi, India | 2025 – Present</span></div><ul>'
             '<li><strong>Enterprise Office ERP (GoldenTreeErp.co.in):</strong> full-stack ERP platform with 150+ features across Admin, Special Staff and Staff portals — tasks, attendance, HR, payroll, CRM, billing, inventory, financial records and operations. Built solo, end to end.</li>'
             '<li><strong>Security &amp; Authentication:</strong> multi-layer authentication, biometric/Face Verification and WebAuthn fingerprint support, session controls, device-based login approval.</li>'
             '<li><strong>HR &amp; Attendance:</strong> geotagged attendance, Wi-Fi/network detection, performance scoring, leaderboards, salary calculations, payslips, advance-pay workflows.</li>'
             '<li><strong>Billing &amp; Finance:</strong> POS and billing workflows (Cash, Card, COD), refunds, prorated sales, bank reconciliation via UTR/Cheque references.</li>'
             '<li><strong>E-Commerce (goldentreefashion.online):</strong> Razorpay integration, inventory fulfillment, coupons, customer dashboard, loyalty rewards, Firebase push notifications.</li>'
             '<li><strong>AI &amp; Social Automation:</strong> WhatsApp AI Agent and Facebook/Instagram omnichannel automation for comments, DMs, lead capture and automated responses.</li>'
             '<li><strong>Telephony &amp; SIMCOM 7600:</strong> hardware board integration for automated calls/SMS via serial commands; Android TTS for real-time notification vocalization.</li>'
             '<li><strong>Barcoding Software:</strong> custom barcode generation and thermal-printing software for warehouse operations.</li>'
             '</ul></div>'
             '<div class="r-job"><div class="r-job-head"><strong>Full Stack Developer Intern — SAITM</strong>'
             '<span class="r-when">Farukh Nagar, India | Jun 2024 – Sep 2024</span></div><ul>'
             '<li>Architected responsive frontend interfaces and scalable Django backend services with PostgreSQL/SQLite models and ORM.</li>'
             '<li>Implemented REST APIs, secure user authentication, and optimized database queries for core application modules.</li>'
             '</ul></div>'
             '<h2>Client &amp; Key Projects</h2><ul>'
             '<li><strong>InsuranceNoww.com</strong> — WordPress insurance portal: online services, policy pipelines, lead acquisition triggers, CRM/dashboard integration.</li>'
             '<li><strong>Advanced Data Analytics / Excel AI</strong> — CSV/Excel cleaning, missing-value handling, visualizations, trend analysis, plain-English querying.</li>'
             '<li><strong>Real-Time Multi-User Chat</strong> — Django Channels &amp; WebSockets: rooms, typing indicators, presence tracking, low-latency delivery.</li>'
             '<li><strong>Omnichannel AI Agent</strong> — WhatsApp/Facebook/Instagram automation with catalog recommendations and instant lead logging to PostgreSQL.</li>'
             '</ul>'
             '<h2>Achievements &amp; Leadership</h2><ul>'
             '<li><strong>1st Prize Winner – BCA Hackathon:</strong> rapid full-stack software solution under strict time constraints.</li>'
             '<li><strong>Technical Team Leadership:</strong> led development activities, assigned deliverables, managed code reviews.</li>'
             '<li><strong>Production Software Delivery:</strong> built and maintained an enterprise ERP with 150+ features for real business operations.</li>'
             '</ul>'
             '</div></div></section>')
    body = head + sheet
    page("resume.html", "Resume — Krishna Dua | Software Engineer (PDF Download)",
         "Resume of Krishna Dua: software engineer and full-stack developer — experience, education, skills, "
         "projects and achievements. Download the PDF or print directly.",
         body, "resume",
         breadcrumb=[("Home", "index.html"), ("Resume", None)])

# ============================================================ pricing.html
def build_pricing():

    head = ('<section class="page-hero"><div class="container">'
            '<h1>Pricing &amp; Project Costing</h1>'
            '<p class="lede">Honest, low-cost rates for custom software — web apps, Android APKs, ERP systems, '
            'AI automation and analytics. The first discussion is always free, every project gets a fixed quote, '
            'and the quote includes <strong>all costs</strong>: design, development, deployment and handover. '
            'No hidden charges, ever.</p>'
            '<div class="case-meta" style="margin-top:18px">'
            + badge("Free first discussion", "badge-green")
            + badge("From $2/hour", "badge-blue")
            + badge("Fixed all-inclusive project quotes", "badge-cyan")
            + '</div></div></section>')

    free_discussion = (
        '<section class="section-tight"><div class="container"><div class="custom-band">'
        '<h2 style="margin-top:0">Start With a Free Discussion — Always</h2>'
        '<p>The first conversation is <strong>free and without obligation</strong>: tell me your idea or problem, '
        'ask anything, and receive a rough scope with an honest estimate. You only pay when you decide to build — '
        'and even then, the plan and milestones are agreed with you first.</p>'
        '<div class="hero-actions" style="margin-top:6px">'
        + btn(LINKEDIN, "Free Chat on LinkedIn", "btn-white", "fa-brands fa-linkedin")
        + btn("contact.html", "Use the Form", "btn-secondary", "fa-solid fa-paper-plane")
        + btn(mailto_href("Free project discussion"), "Mail a Query", "btn-secondary", "fa-solid fa-envelope")
        + '</div></div></div></section>')

    def rate_card(name, price, unit, tone, desc, bullets, foot, popular=False, extra_btn=""):
        pop = '<span class="badge badge-green" style="margin-bottom:8px">Most popular</span><br>' if popular else ""
        return ('<article class="card hover reveal" style="position:relative">'
                '%s<div class="card-icon %s"><i class="fa-solid fa-tag" aria-hidden="true"></i></div>'
                '<h3>%s</h3>'
                '<div class="rate-price">%s<span class="unit">%s</span></div>'
                '<p>%s</p><ul class="info-list">%s</ul>'
                '<div class="card-tags" style="margin:10px 0 4px">%s</div>'
                '<div class="svc-actions">%s%s</div></article>'
                % (pop, tone, name, price, unit, desc,
                   "".join('<li><i class="fa-solid fa-check" aria-hidden="true"></i><span>%s</span></li>' % E(b) for b in bullets),
                   foot, extra_btn,
                   btn("contact.html", "Ask About This", "btn-secondary btn-sm", "fa-solid fa-paper-plane")))

    rates = (
        '<section class="section-tight"><div class="container">'
        + sec_head("Rates", "Simple, honest hourly pricing",
                   "Pick the tier that matches the work. Rates are starting points — the final quote is always confirmed with you before anything begins.", True)
        + '<div class="grid grid-3">'
        + rate_card("Starter — Simple Tasks", "$2", "/ hour", "green",
                    "Routine, well-defined work: the fastest and cheapest tier for small jobs.",
                    ["WordPress edits &amp; small site fixes", "Simple scripts &amp; data cleaning", "Bug fixes &amp; maintenance", "Small UI tweaks"],
                    '<span>Best for: small, clear tasks</span>')
        + rate_card("Standard — Real Development", "$4", "/ hour", "cyan",
                    "Feature-level engineering on web apps, APKs, ERP modules and integrations — production quality at a fraction of agency rates.",
                    ["Full-stack web application features", "ERP modules &amp; business systems", "API integrations &amp; automation", "Android APK feature builds"],
                    '<span>Best for: most projects</span>', popular=True)
        + rate_card("Complex / Consulting", "$5", "/ hour", "navy",
                    "Complex systems, architecture and dedicated technical discussion sessions (the first 30 minutes are always free).",
                    ["AI agents &amp; hardware integration", "Architecture &amp; code review", "Technical discussion &amp; planning", "Urgent / priority timelines"],
                    '<span>Best for: expert guidance &amp; complex builds</span>')
        + '</div>'
        '<div class="notice" style="margin-top:26px"><i class="fa-solid fa-circle-info" aria-hidden="true"></i>'
        '<span><strong>Honest pricing note:</strong> these hourly rates are starting points for typical work — not a '
        'race to the bottom. Simple work is billed at the low tier; genuinely complex engineering bills at the higher '
        'tier because it deserves the care. The rate for <em>your</em> project is always agreed upfront in the free '
        'discussion — and INR billing is available for Indian clients.</span></div>'
        '</div></section>')

    included = (
        '<section class="section"><div class="container split">'
        '<div class="reveal">' + sec_head("All Costs Included", "One quote, everything inside",
                                          "A project quote is a single fixed price that already contains every cost below — the number you agree is the number you pay.") +
        '<ul class="info-list">'
        '<li><i class="fa-solid fa-pen-ruler"></i><span><strong>Design &amp; scoping</strong> — UI design, database design, planning.</span></li>'
        '<li><i class="fa-solid fa-code"></i><span><strong>Development</strong> — every feature in the agreed scope, built solo end to end.</span></li>'
        '<li><i class="fa-solid fa-rocket"></i><span><strong>Deployment</strong> — hosting setup, domain wiring, launch.</span></li>'
        '<li><i class="fa-solid fa-book"></i><span><strong>Documentation &amp; training</strong> — written handover so your team can operate it.</span></li>'
        '<li><i class="fa-solid fa-life-ring"></i><span><strong>Post-launch support window</strong> — fixes for launch issues, agreed with you.</span></li>'
        '</ul>'
        '<div class="notice" style="margin-top:14px"><i class="fa-solid fa-shield-halved" aria-hidden="true"></i>'
        '<span><strong>No hidden charges:</strong> if scope changes, you approve a revised quote <em>before</em> the '
        'extra work happens. Payments are milestone-based — agreed in the free discussion, never charged upfront in '
        'full.</span></div></div>'
        '<div class="grid grid-2 reveal-right" style="align-content:start">'
        + '<div class="card"><div class="card-icon"><i class="fa-solid fa-scale-balanced"></i></div><h3>What affects the price?</h3><p>Scope size, integration complexity (payments, hardware, AI), deadline urgency and the level of post-launch support you need. Simple scope = the $2 tier; complex engineering = the higher tiers.</p></div>'
        + '<div class="card"><div class="card-icon cyan"><i class="fa-solid fa-medal"></i></div><h3>Low cost, not low quality</h3><p>The low rates come from structure, not shortcuts: one solo engineer, zero agency overhead, Delhi-based costs. The engineering standard is the same one documented across 12 production case studies with 55+ real screenshots.</p></div>'
        + '<div class="card"><div class="card-icon green"><i class="fa-solid fa-handshake"></i></div><h3>Custom &amp; long-term rates</h3><p>Long-term retainers, product partnerships and larger builds get customized pricing — often lower than hourly. Describe your plan in the free discussion and receive a tailored quote.</p></div>'
        + '<div class="card"><div class="card-icon navy"><i class="fa-solid fa-coins"></i></div><h3>Currencies &amp; methods</h3><p>USD or INR — your choice. Payment methods are agreed together in the free discussion; Indian clients can pay through standard banking/UPI, international clients through commonly available channels.</p></div>'
        + '</div></div></section>')

    faqs = [
        ("What does the free discussion include?",
         "Up to 30 minutes of free discussion about your idea: what to build, the realistic scope, the technology "
         "choice and a rough cost estimate. No obligation and no payment — you decide after hearing the plan."),
        ("Why are the hourly rates so low?",
         "Because there is no agency between you and the engineer. Krishna designs, builds, deploys and supports "
         "everything solo, with Delhi-based living costs — so $2–$5/hour delivers what agencies charge far more for. "
         "The quality standard is proven by 12 documented production case studies."),
        ("Is $2/hour the rate for everything?",
         "No — $2/hour is the Starter tier for simple, well-defined tasks (fixes, WordPress work, small scripts). "
         "Feature development bills around $4/hour, and complex systems, architecture or consulting at $5/hour. The "
         "tier for your project is confirmed with you before work starts."),
        ("Can I get a fixed price for the whole project?",
         "Yes — and it is the recommended option. After the free discussion you receive one fixed, all-inclusive "
         "project quote: design, development, deployment, documentation and the support window inside. No hidden "
         "charges; scope changes are quoted separately before any extra work."),
        ("How do payments work?",
         "Milestone-based: the project is split into agreed stages (for example design → build → deploy), each paid "
         "when its milestone is delivered and approved. INR or USD, with payment methods agreed together upfront."),
        ("Can the rate be customized for my situation?",
         "Yes — students, startups, NGOs and long-term products can receive customized rates. Explain your situation "
         "in the free discussion; flexible, fair pricing is part of how a solo engineer builds lasting client "
         "relationships."),
    ]
    faq_html = "".join(
        '<div class="faq-item"><button class="acc-head" type="button" aria-expanded="false">'
        '<span>%s</span><i class="fa-solid fa-chevron-down acc-ico" aria-hidden="true"></i></button>'
        '<div class="acc-body"><p>%s</p></div></div>' % (E(q), E(a)) for q, a in faqs)
    faq_ld = json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]
    })

    cta = ('<section class="section section-alt"><div class="container center">'
           '<h2 class="mt-0">Discuss Your Project — Free, Today</h2>'
           '<p class="text-muted" style="max-width:620px;margin-inline:auto">Tell me what you want to build. You get '
           'an honest scope, a fair low-cost quote and weekly screenshot updates while it is built — starting from a '
           'free conversation.</p>'
           '<div class="hero-actions" style="justify-content:center">'
           + btn("contact.html", "Start Free Discussion", "btn-primary", "fa-solid fa-paper-plane")
           + btn("services.html", "See What I Build", "btn-secondary", "fa-solid fa-gears")
           + btn("clients.html", "Client Proof", "btn-ghost", "fa-solid fa-handshake")
           + '</div></div></section>')

    body = (head + free_discussion + rates + included
            + ('<section class="section"><div class="container-narrow">'
               + sec_head("Pricing FAQ", "Straight answers about cost", "", True)
               + faq_html + '</div></section>')
            + cta)
    page("pricing.html", "Pricing — Custom Software Development Rates from $2/hour | Krishna Dua",
         "Honest, low-cost software development rates: free first discussion, from $2/hour for simple tasks, $4–5/hour "
         "for complex builds and consulting, fixed all-inclusive project quotes with no hidden charges.",
         body, "pricing",
         breadcrumb=[("Home", "index.html"), ("Pricing", None)],
         keywords="Krishna Dua, software development rates, hourly rate web developer India, affordable custom software "
                  "pricing, django developer cost per hour, android app development price, ERP development pricing, "
                  "low cost software developer, freelance developer rates, cheap website development India",
         extra_head='<script type="application/ld+json">' + faq_ld + '</script>')

# ============================================================ certifications.html
def build_certifications():
    head = ('<section class="page-hero"><div class="container">'
            '<h1>Certifications</h1>'
            '<p class="lede">A transparent certifications page: nothing invented. Verified achievements are shown '
            'below, and each reserved slot is image-ready for real certificate scans as they are earned.</p></div></section>')
    def slot(n):
        return ('<div class="cert-slot"><div class="cert-thumb">'
                '<span class="cert-thumb-inner">'
                '<i class="fa-solid fa-certificate" aria-hidden="true"></i>'
                '<i class="fa-solid fa-image cert-thumb-img" aria-hidden="true"></i>'
                '</span>'
                '<em class="cert-thumb-label">Certificate image will appear here</em></div>'
                '<strong>Reserved certificate slot %d</strong>'
                '<span>When a real certificate is earned, its <strong>scan image</strong>, title, issuer, date and '
                'credential link will be placed here.</span></div>' % n)
    empty = ('<section class="section-tight"><div class="container">'
             + sec_head("Certificates", "No public certificates to display yet",
                        "When certifications are earned, each will appear here with its image, issuer, date and credential link.")
             + '<div class="grid grid-3">' + slot(1) + slot(2) + slot(3) + '</div>'
             '<div class="notice" style="margin-top:24px"><i class="fa-solid fa-circle-info" aria-hidden="true"></i>'
             '<span><strong>Why an empty state?</strong> This portfolio only shows verifiable credentials. Rather than '
             'listing placeholder courses, this page reserves image-ready space for genuine certificates to be added '
             'over time.</span></div>'
             '</div></section>')
    achievements = ('<section class="section"><div class="container">'
                    + sec_head("Verified Achievements", "Recognition that stands in for certificates today")
                    + '<div class="grid grid-3">'
                    + ('<article class="card hover reveal"><div class="card-icon amber"><i class="fa-solid fa-trophy" aria-hidden="true"></i></div>'
                       '<h3>1st Prize — BCA Hackathon</h3><p>Rapid full-stack software solution developed under strict '
                       'time constraints, judged first place.</p><div class="card-tags"><span>2024</span><span>Full-Stack</span></div></article>')
                    + ('<article class="card hover reveal" data-d="1"><div class="card-icon cyan"><i class="fa-solid fa-people-group" aria-hidden="true"></i></div>'
                       '<h3>Technical Team Leadership</h3><p>Led development activities, assigned deliverables and managed '
                       'code reviews for real production work.</p><div class="card-tags"><span>Golden Tree Garments</span></div></article>')
                    + ('<article class="card hover reveal" data-d="2"><div class="card-icon green"><i class="fa-solid fa-truck-fast" aria-hidden="true"></i></div>'
                       '<h3>Production Software Delivery</h3><p>Built and maintained an enterprise ERP containing 150+ '
                       'features for daily business operations.</p><div class="card-tags"><span>Live since 2025</span></div></article>')
                    + '</div><div class="center" style="margin-top:30px">'
                    + btn("assets/documents/Krishna-Dua-Resume.pdf", "View Resume PDF", "btn-primary", "fa-solid fa-download")
                    + '</div></div></section>')
    body = head + empty + achievements
    page("certifications.html", "Certifications — Krishna Dua",
         "Certifications of Krishna Dua — honest empty state with image-ready reserved slots for future credentials, "
         "plus verified achievements: BCA Hackathon 1st Prize and production ERP delivery.",
         body, "certifications",
         breadcrumb=[("Home", "index.html"), ("Certifications", None)])

# ============================================================ blog.html
def build_blog():
    head = ('<section class="page-hero"><div class="container">'
            '<h1>Articles &amp; Insights</h1>'
            '<p class="lede">Writing space reserved for technical deep-dives on ERP engineering, AI automation and '
            'data analytics. Until the first articles are published, here is exactly what is planned — nothing fabricated.</p>'
            '</div></section>')
    planned = [
        ("Software Engineering", "fa-solid fa-code", "How a 150+ feature ERP stays maintainable: portals, audit logs and schema discipline."),
        ("Python & Django", "fa-brands fa-python", "Geotagged attendance in Django: models, Wi-Fi detection and the edge cases nobody warns you about."),
        ("ERP & SaaS", "fa-solid fa-building", "Designing a double-entry ledger that enforces Debit = Credit at the database level."),
        ("AI & Automation", "fa-solid fa-robot", "From comment to lead: building an omnichannel WhatsApp/Meta AI pipeline."),
        ("Data Analytics", "fa-solid fa-chart-line", "Attendance heatmaps to payroll: analytics that changed real HR decisions."),
        ("Development Tutorials", "fa-solid fa-graduation-cap", "SIMCOM 7600 + serial commands: sending automated SMS from your own software."),
    ]
    cards = "".join(
        '<article class="card blog-card reveal" data-d="%d"><div class="blog-meta">'
        '<span class="badge badge-blue">%s</span><span><i class="fa-regular fa-clock" aria-hidden="true"></i> planned</span></div>'
        '<h3>%s</h3><p>Planned article in the %s series — publish date will be announced with the real, dated post.</p>'
        '<span class="inline-note"><i class="fa-solid fa-pen-nib" aria-hidden="true"></i> Drafting</span></article>'
        % (i % 3 + 1, E(cat), E(title), E(cat))
        for i, (cat, icon, title) in enumerate(planned))
    body = (head
            + '<section class="section-tight"><div class="container">'
            '<div class="filter-bar"><div class="filter-chips">'
            '<button class="fchip active" disabled aria-disabled="true">All upcoming topics</button>'
            '<span class="chip"><i class="fa-solid fa-magnifying-glass"></i> Search will activate when articles are published</span>'
            '</div></div>'
            '<div class="grid grid-3">' + cards + '</div>'
            '<div class="empty-state" style="margin-top:30px">'
            '<div class="icon"><i class="fa-solid fa-pen-nib" aria-hidden="true"></i></div>'
            '<h3>No published articles yet</h3>'
            '<p>This blog will go live with real, dated articles — no fabricated posts in the meantime. '
            'Until then, the build-in-public series on LinkedIn documents real systems with screenshots.</p>'
            '<a class="btn btn-primary" style="margin-top:10px" href="%s" target="_blank" rel="noopener">'
            '<i class="fa-brands fa-linkedin" aria-hidden="true"></i> Read the LinkedIn series instead</a>'
            '</div></div></section>' % PROFILE["links"]["linkedin"])
    page("blog.html", "Blog — Krishna Dua | Articles on ERP, AI & Analytics",
         "Articles and insights by Krishna Dua on software engineering, Python & Django, ERP & SaaS, AI automation "
         "and data analytics. Planned topics listed transparently.",
         body, "blog",
         breadcrumb=[("Home", "index.html"), ("Blog", None)])

# ============================================================ clients.html (NEW)
def build_clients():
    head = ('<section class="page-hero"><div class="container">'
            '<h1>Client &amp; Business Work</h1>'
            '<p class="lede">Real clients, real production systems. Every engagement below runs in daily use — '
            'delivered solo, documented honestly, kept confidential by default.</p>'
            '<div class="case-meta" style="margin-top:18px">'
            + badge("2 active clients", "badge-blue")
            + badge("Live production systems", "badge-green")
            + badge("Confidentiality respected", "badge-navy")
            + '</div></div></section>')

    insurance = (
        '<article class="card hover reveal"><div class="card-icon cyan"><i class="fa-solid fa-file-shield" aria-hidden="true"></i></div>'
        '<h3>InsuranceNoww.com — Insurance Web Portal</h3>'
        '<p class="tl-org">Client project &middot; <a href="https://insurancenoww.com" target="_blank" rel="noopener">insurancenoww.com</a> (live)</p>'
        '<p>Developed and customized a client insurance web portal on WordPress: online service functionality, '
        'policy pipelines, lead acquisition triggers and dynamic CRM/dashboard integration — turning a content '
        'platform into an operational insurance tool.</p>'
        '<div class="card-tags"><span>WordPress</span><span>PHP</span><span>Lead Automation</span><span>CRM Integration</span></div>'
        '<div class="svc-actions">'
        + btn("project-details/insurance-noww.html", "Read Case Study", "btn-secondary btn-sm", "fa-solid fa-book-open")
        + btn("https://insurancenoww.com", "Open Live Site", "btn-ghost btn-sm", "fa-solid fa-arrow-up-right-from-square")
        + '</div></article>')

    goldentree = (
        '<article class="card hover reveal" data-d="1"><div class="card-icon navy"><i class="fa-solid fa-shirt" aria-hidden="true"></i></div>'
        '<h3>Golden Tree Garments — Digital Infrastructure</h3>'
        '<p class="tl-org">Business engagement &middot; Delhi &middot; 2025 – Present</p>'
        '<p>The company&rsquo;s entire digital operation, built and run single-handedly: the enterprise Office ERP '
        'with 150+ features (goldentreeerp.co.in), the Golden Tree Fashion e-commerce store with Razorpay payments '
        '(goldentreefashion.online), WhatsApp/Meta AI automation, SIMCOM 7600 telephony hardware, and barcode/thermal '
        'printing software for the warehouse.</p>'
        '<div class="shot-frame" style="margin:12px 0"><img src="assets/images/projects/fashion/01-fashion-store.jpg" '
        'alt="Golden Tree Fashion live e-commerce store" loading="lazy" data-fade>'
        '<figcaption>goldentreefashion.online — live client e-commerce store, built and maintained by Krishna</figcaption></div>'
        '<div class="card-tags"><span>ERP</span><span>E-commerce</span><span>AI Agents</span><span>Hardware</span><span>Barcoding</span></div>'
        '<div class="svc-actions">'
        + btn("project-details/goldentree-erp.html", "Read Case Study", "btn-secondary btn-sm", "fa-solid fa-book-open")
        + btn("https://goldentreeerp.co.in", "ERP Portal", "btn-ghost btn-sm", "fa-solid fa-arrow-up-right-from-square")
        + btn("https://goldentreefashion.online", "Fashion Store", "btn-ghost btn-sm", "fa-solid fa-arrow-up-right-from-square")
        + '</div></article>')

    process = (
        '<section class="section"><div class="container">'
        + sec_head("How I Work with Clients", "A process built on evidence")
        + '<div class="grid grid-3">'
        + ('<article class="card reveal"><div class="card-icon"><i class="fa-solid fa-comments"></i></div><h3>1 — Scope</h3><p>A short conversation about your operations and pain points. You receive a clear, staged plan with honest, low-cost estimates — no agency layers, no padding.</p></article>')
        + ('<article class="card reveal" data-d="1"><div class="card-icon cyan"><i class="fa-solid fa-camera"></i></div><h3>2 — Build with proof</h3><p>Weekly progress with real screenshots of the working system — the same build-in-public discipline shown across this portfolio. You always see exactly what you are paying for.</p></article>')
        + ('<article class="card reveal" data-d="2"><div class="card-icon green"><i class="fa-solid fa-handshake-angle"></i></div><h3>3 — Deliver &amp; support</h3><p>Deployment, documentation and training for your team, then ongoing maintenance. Your internal data, screens and workflows stay strictly confidential.</p></article>')
        + '</div>'
        '<div class="notice" style="margin-top:26px"><i class="fa-solid fa-shield-halved" aria-hidden="true"></i>'
        '<span><strong>Confidentiality by default:</strong> client internals are never published. Where a client site '
        'blocks automated capture (or content is sensitive), case studies say so plainly instead of inventing '
        'screenshots — see the <a href="project-details/insurance-noww.html">InsuranceNoww case study</a> for an example.</span></div>'
        '</div></section>')

    cta = ('<section class="section section-alt"><div class="container center">'
           '<h2 class="mt-0">Want the same treatment for your business?</h2>'
           '<p class="text-muted" style="max-width:600px;margin-inline:auto">Custom web apps, APKs, ERP modules, '
           'automation or analytics — scoped honestly, built solo, delivered with evidence.</p>'
           '<div class="hero-actions" style="justify-content:center">'
           + btn("contact.html", "Start the Conversation", "btn-primary", "fa-solid fa-paper-plane")
           + btn("services.html", "Browse Services", "btn-secondary", "fa-solid fa-gears")
           + '</div></div></section>')

    body = head + ('<section class="section-tight"><div class="container">'
                   '<div class="grid grid-2">' + insurance + goldentree + '</div></div></section>') + process + cta
    page("clients.html", "Client Work — Krishna Dua | InsuranceNoww.com & Golden Tree Garments",
         "Client and business work by Krishna Dua: InsuranceNoww.com insurance portal and the Golden Tree Garments "
         "digital infrastructure — delivered solo with live production systems.",
         body, "clients",
         breadcrumb=[("Home", "index.html"), ("Client Work", None)])

# ============================================================ contact.html
def build_contact():
    head = ('<section class="page-hero"><div class="container">'
            '<h1>Contact</h1>'
            '<p class="lede">Engineering roles, freelance builds, ERP integrations, AI automation or analytics — '
            'message me on LinkedIn for the fastest reply, or use the enquiry form (it opens your own email app, '
            'pre-addressed and pre-filled).</p></div></section>')
    left = ('<div class="reveal">'
            + '<div style="display:flex;flex-direction:column;gap:12px">'
            + contact_line("fa-brands fa-linkedin-in", "", "LinkedIn — fastest reply", "Message me on LinkedIn", LINKEDIN)
            + contact_line("fa-brands fa-github", "navy", "GitHub", "github.com/krishna-dua", GITHUB)
            + contact_line("fa-solid fa-location-dot", "green", "Location", PROFILE["location"])
            + '</div>'
            '<div class="contact-note-card" style="margin-top:16px">'
            '<strong style="color:var(--navy);font-family:var(--font-head)">Email — private by design</strong>'
            '<p style="margin:6px 0 10px;font-size:.9rem">My email address is not printed on this site to keep spam '
            'out. The enquiry form below composes your message in <strong>your own email app</strong>, pre-addressed '
            'to me — just press send. Nothing is stored by this website.</p>'
            '<div class="svc-actions" style="margin-top:0">'
            + btn(mailto_href("Hello Krishna"), "Open Email App", "btn-secondary btn-sm", "fa-solid fa-envelope")
            + '<button class="btn btn-ghost btn-sm" id="copy-linkedin" type="button">'
            '<i class="fa-brands fa-linkedin" aria-hidden="true"></i> Copy LinkedIn URL</button>'
            '</div></div>'
            '<div class="notice" style="margin-top:14px"><i class="fa-solid fa-shield-halved" aria-hidden="true"></i>'
            '<span><strong>Privacy note:</strong> this website has no message backend and keeps no records. Your '
            'form data never touches this site — it goes straight from your email app to my inbox.</span></div>'
            '</div>')
    form = ('<div class="card reveal-right" style="padding:clamp(20px,3vw,32px)">'
            '<h2 style="font-size:1.3rem">Project Enquiry</h2>'
            '<p class="inline-note mb-0">All fields marked <span class="req">*</span> are required. On submit, your '
            'email app opens with everything pre-filled — press <strong>send</strong> there to deliver it.</p>'
            '<form id="contact-form" novalidate style="margin-top:16px">'
            '<div class="field"><label for="cf-name">Name <span class="req">*</span></label>'
            '<input id="cf-name" name="name" type="text" autocomplete="name" required>'
            '<p class="err-msg" role="alert"></p></div>'
            '<div class="field"><label for="cf-email">Email <span class="req">*</span></label>'
            '<input id="cf-email" name="email" type="email" autocomplete="email" required>'
            '<p class="err-msg" role="alert"></p></div>'
            '<div class="field"><label for="cf-subject">Subject <span class="req">*</span></label>'
            '<select id="cf-subject" name="subject" required>'
            '<option value="">Select a topic…</option>'
            '<option>Full-Stack / Web Development</option>'
            '<option>Custom Android APK App</option>'
            '<option>ERP / Business Application</option>'
            '<option>AI Agent / Automation</option>'
            '<option>Data Analytics / Dashboard</option>'
            '<option>Job Opportunity</option>'
            '<option>Other</option></select>'
            '<p class="err-msg" role="alert"></p></div>'
            '<div class="field"><label for="cf-message">Message <span class="req">*</span></label>'
            '<textarea id="cf-message" name="message" required placeholder="Tell me about the problem you want solved, the timeline and any tech constraints…"></textarea>'
            '<p class="err-msg" role="alert"></p></div>'
            '<button class="btn btn-primary btn-block" id="form-submit" type="submit">'
            '<i class="fa-solid fa-paper-plane" aria-hidden="true"></i> Open Email App With My Message</button>'
            '<p class="form-status" id="form-status" role="status" aria-live="polite"></p>'
            '</form></div>')
    quick = ('<section class="section-tight"><div class="container grid grid-2">'
             '<a class="card hover" style="text-decoration:none" href="resume.html"><div class="card-icon"><i class="fa-solid fa-file-lines"></i></div><h3>View Resume</h3><p>Experience, education and skills — or grab the PDF.</p></a>'
             '<a class="card hover" style="text-decoration:none" href="projects.html"><div class="card-icon cyan"><i class="fa-solid fa-diagram-project"></i></div><h3>Browse Projects</h3><p>12 documented systems with real screenshots.</p></a>'
             '<a class="card hover" style="text-decoration:none" href="clients.html"><div class="card-icon navy"><i class="fa-solid fa-handshake"></i></div><h3>Client Work</h3><p>InsuranceNoww.com and Golden Tree Garments — live in production.</p></a>'
             '<a class="card hover" style="text-decoration:none" href="pricing.html"><div class="card-icon green"><i class="fa-solid fa-tags"></i></div><h3>Pricing &amp; Rates</h3><p>Free first discussion, from $2/hour, fixed all-inclusive project quotes.</p></a>'
             '</div></section>')
    body = head + ('<section class="section-tight"><div class="container contact-grid">' + left + form + '</div></section>') + quick
    page("contact.html", "Contact Krishna Dua — Message on LinkedIn | Software Engineer, Delhi",
         "Contact Krishna Dua for engineering roles, freelance projects and collaborations: custom web apps, Android "
         "APKs, ERP systems, AI automation and analytics. LinkedIn-first, privacy-friendly contact.",
         body, "contact",
         breadcrumb=[("Home", "index.html"), ("Contact", None)])

# ============================================================ privacy.html
def build_privacy():
    body = ('<section class="page-hero"><div class="container">'
            '<h1>Privacy Policy</h1>'
            '<p class="lede">How this portfolio handles (and does not handle) your data — and Krishna&rsquo;s own. '
            'Last updated: December 2026.</p>'
            '</div></section>'
            '<section class="section"><div class="container-narrow legal">'
            '<h2>1. Overview</h2>'
            '<p>This is a static portfolio website. It has no user accounts, no server-side forms, no analytics '
            'tracking and no cookies of its own. Visiting the site does not register you anywhere.</p>'
            '<h2>2. Contact details — private by design</h2>'
            '<p>Phone number and email address are <strong>not published</strong> anywhere on this site. Visible '
            'contact channels are public professional profiles: <a href="%s" target="_blank" rel="noopener">LinkedIn</a> '
            'and <a href="%s" target="_blank" rel="noopener">GitHub</a>. The downloadable resume PDF is the '
            'exception: it is Krishna&rsquo;s original recruitment document, shared intentionally.</p>'
            '<h2>3. Contact form</h2>'
            '<p>The form does not transmit or store data on this website. On submission, it opens your own email '
            'application with your message pre-filled and pre-addressed to Krishna (whose address stays hidden). '
            'The message is then handled by your email provider and read by Krishna only for replying. Nothing you '
            'type is saved by this website.</p>'
            '<h2>4. Third-party services</h2>'
            '<ul>'
            '<li><strong>Fonts &amp; icons:</strong> Google Fonts and Font Awesome are loaded from their CDNs; those '
            'providers may log standard request data under their own policies.</li>'
            '<li><strong>External links:</strong> LinkedIn, GitHub, live product sites and the resume PDF open in a '
            'new tab with <code>rel="noopener noreferrer"</code>.</li></ul>'
            '<h2>5. Client &amp; company data</h2>'
            '<p>No private business information, customer records, credentials or internal company data is published '
            'on this site. All project screenshots come from Krishna&rsquo;s own public build-in-public posts or live '
            'public sites; client-confidential material is excluded and labelled honestly.</p>'
            '<h2>6. Your choices</h2>'
            '<p>You can browse this site with JavaScript disabled (the 3D hero falls back to a static visual). '
            'For any privacy question, reach Krishna via LinkedIn or the contact form.</p>'
            '</div></section>' % (LINKEDIN, GITHUB))
    page("privacy.html", "Privacy Policy — Krishna Dua Portfolio",
         "Privacy policy of the Krishna Dua portfolio website: static site, no tracking, contact details kept "
         "private, mailto-based contact form, third-party services explained.",
         body, "privacy",
         breadcrumb=[("Home", "index.html"), ("Privacy Policy", None)])

# ============================================================ project-details.html hub
def build_details_hub():
    head = ('<section class="page-hero"><div class="container">'
            '<h1>Project Case Studies</h1>'
            '<p class="lede">Twelve research-style deep-dives — abstract, problem, objectives, methodology, '
            'implementation discussion, evidence and conclusion for every major system.</p></div></section>')
    cards = "".join('<div class="reveal" data-d="%d">%s</div>' % (i % 3 + 1, project_card(p, detail=True))
                    for i, p in enumerate(PROJECTS))
    body = head + ('<section class="section-tight"><div class="container">'
                   '<div class="grid grid-3">' + cards + '</div></div></section>')
    page("project-details.html", "Project Case Studies — Krishna Dua",
         "All project case studies by Krishna Dua: architecture, challenges, solutions and real screenshots for "
         "ERP platforms, AI systems, analytics and mobile products.",
         body, "projects",
         breadcrumb=[("Home", "index.html"), ("Projects", "projects.html"), ("Case Studies", None)])

if __name__ == "__main__":
    build_projects()
    build_services()
    build_pricing()
    build_resume()
    build_certifications()
    build_blog()
    build_clients()
    build_contact()
    build_privacy()
    build_details_hub()
    print("part 2 pages done")

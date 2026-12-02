#!/usr/bin/env python3
"""gen_cases.py — 12 case-study pages written in research-paper structure (v2).

Sections per case: Abstract (with keywords) → Introduction → Problem Statement →
Objectives → System Features → Methodology & Architecture → Technology Stack →
Role & Responsibilities → Challenges → Solutions & Implementation →
Results & Evidence → Status & Links → Related Systems → Conclusion & Contact.
"""
import sys, json
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitegen_core import (PROFILE, PROJ_BY_SLUG, E, sec_head, btn, badge,
                          page, shot, make_cover, LINKEDIN, GITHUB)

def shot_grid(slug, names, captions=None):
    caps = captions or [""] * len(names)
    cls = "shot-grid single" if len(names) == 1 else "shot-grid"
    inner = ""
    for i, n in enumerate(names):
        cap = caps[i] if i < len(caps) else ""
        if cap:
            inner += shot(slug, n, cap).replace('src="assets/', 'src="../assets/').replace('href="assets/', 'href="../assets/')
        else:
            inner += ('<figure class="shot-frame"><img src="../assets/images/projects/%s/%s" alt="%s screenshot" loading="lazy" data-fade></figure>'
                      % (slug, n, E(slug.replace("-", " "))))
    return '<div class="%s">%s</div>' % (cls, inner)

LB_HINT = ('<p class="lb-hint evidence-note"><i class="fa-solid fa-expand" aria-hidden="true"></i> '
           'Click any screenshot to open it full-screen — browse the whole set with the arrow keys or swipe.</p>')

def banner_img(src, caption):
    return ('<img src="%s" alt="%s" loading="eager" data-fade>'
            '<figcaption style="padding:10px 14px;font-size:.8rem;color:var(--muted);border-top:1px solid var(--border)">%s</figcaption>'
            % (E(src), E(caption), E(caption)))

def banner_ill(slug, title, caption):
    make_cover(slug, title, "Illustrative cover — no public screenshot")
    return ('<img src="../assets/images/projects/%s/cover.svg" alt="%s" loading="eager" data-fade>'
            '<figcaption style="padding:10px 14px;font-size:.8rem;color:var(--muted);border-top:1px solid var(--border)">%s</figcaption>'
            % (E(slug), E(title + " — illustrative cover"), E(caption)))

def tech_chips(tech):
    return '<div class="card-tags" style="gap:9px">' + "".join('<span>%s</span>' % E(t) for t in tech) + '</div>'

def abstract(text, keywords):
    return ('<div class="abstract-box"><span class="ab-label">Abstract</span>'
            '<p>%s</p></div>'
            '<div class="kw-row"><span class="kw-label">Keywords</span>%s</div>'
            % (text, "".join('<span class="kw">%s</span>' % E(k) for k in keywords)))

def facts_card(p):
    live = ""
    if p.get("live"):
        live = ('<a class="btn btn-primary btn-sm" style="margin-top:4px" href="%s" target="_blank" rel="noopener">'
                '<i class="fa-solid fa-arrow-up-right-from-square" aria-hidden="true"></i> Open Live Site</a>'
                % E(p["live"]))
    return ('<div class="card"><h3 style="font-size:1.05rem">Project Facts</h3>'
            '<ul class="info-list">'
            '<li><i class="fa-solid fa-tag"></i><span>%s</span></li>'
            '<li><i class="fa-solid fa-circle-check"></i><span>%s</span></li>'
            '<li><i class="fa-solid fa-user-gear"></i><span>Designed, built and operated solo by Krishna Dua</span></li>'
            '<li><i class="fa-solid fa-layer-group"></i><span>%s</span></li>'
            '<li><i class="fa-solid fa-image"></i><span>%s</span></li>'
            '</ul>%s</div>'
            % (E(p["cat"]), E(p["status"]), E(", ".join(p["tech"][:6])),
               E("%d screenshot%s in this case study" % (p["screens"], "s" if p["screens"] != 1 else "")), live))

TOC = [("Abstract", "abstract"), ("Introduction", "introduction"), ("Problem Statement", "problem"),
       ("Objectives", "goals"), ("System Features", "features"), ("Methodology & Architecture", "architecture"),
       ("Technology Stack", "tech"), ("Role & Responsibilities", "responsibilities"),
       ("Challenges", "challenges"), ("Solutions & Implementation", "solutions"),
       ("Results & Evidence", "screenshots"), ("Status & Links", "links"),
       ("Related Systems", "related")]

def related_cards(slugs):
    out = ""
    for rs in slugs:
        rp = PROJ_BY_SLUG[rs]
        out += ('<a class="card hover" style="text-decoration:none;color:inherit" href="%s.html">'
                '<span class="badge badge-blue">%s</span><h3 style="margin-top:10px;font-size:1.05rem">%s</h3>'
                '<p>%s…</p><span class="card-link">View case study <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></span></a>'
                % (E(rp["slug"]), E(rp["cat"]), E(rp["title"]), E(rp["desc"][:128])))
    return '<div class="grid grid-2">' + out + '</div>'

def case_page(slug):
    p = PROJ_BY_SLUG[slug]
    C = CASES[slug]
    sections = C["sections"]
    toc = "".join('<li><a href="#%s">%s</a></li>' % (sid, E(t)) for t, sid in TOC)
    secs_html = ""
    for i, (sid, heading, icon, content) in enumerate(sections):
        secs_html += ('<section class="case-section" id="%s"><h2><span class="n">%02d</span>%s '
                      '<i class="%s" aria-hidden="true" style="color:var(--primary)"></i></h2>%s</section>'
                      % (sid, i + 1, E(heading), icon, content))
    st_style = "badge-green" if "production" in p["status"].lower() else ("badge-amber" if "development" in p["status"].lower() else "badge-navy")
    body = (
        '<section class="case-hero"><div class="container">'
        '<h1 style="font-size:var(--fs-h1)">' + E(p["title"]) + '</h1>'
        '<p class="lede">' + C["intro"] + '</p>'
        '<div class="case-meta">' + badge(p["cat"], "badge-blue") + badge(p["status"], st_style)
        + "".join(badge(t, "badge-navy") for t in p["tech"][:4]) + '</div>'
        '<div class="case-banner">' + C["banner"] + '</div>'
        '</div></section>'
        '<section class="section-tight"><div class="container case-layout">'
        '<div>' + secs_html +
        '<section class="case-section" id="links"><h2><span class="n">12</span>Status &amp; Links '
        '<i class="fa-solid fa-link" aria-hidden="true" style="color:var(--primary)"></i></h2>'
        + facts_card(p) + '</section>'
        '<section class="case-section" id="related"><h2><span class="n">13</span>Related Systems '
        '<i class="fa-solid fa-diagram-project" aria-hidden="true" style="color:var(--primary)"></i></h2>'
        + related_cards(C["related"]) + '</section>'
        '<section class="case-section" id="conclusion"><h2><span class="n">14</span>Conclusion &amp; Contact '
        '<i class="fa-solid fa-flag-checkered" aria-hidden="true" style="color:var(--primary)"></i></h2>'
        '<p>' + C["conclusion"] + '</p>'
        '<div class="hero-actions">'
        + btn("../contact.html", "Discuss This System", "btn-primary", "fa-solid fa-envelope")
        + btn(LINKEDIN, "Message on LinkedIn", "btn-secondary", "fa-brands fa-linkedin")
        + btn("../projects.html", "All Case Studies", "btn-ghost", "fa-solid fa-arrow-left")
        + '</div></section></div>'
        '<aside class="case-side" aria-label="Case study navigation">'
        '<nav class="card" style="padding:14px"><strong style="font-size:.85rem;color:var(--muted);padding-left:12px">Contents</strong>'
        '<ul class="case-toc">' + toc + '</ul></nav>'
        '</aside></div></section>')
    page("project-details/%s.html" % slug,
         "%s — Case Study | Krishna Dua" % p["title"],
         "%s — research-style project case study by Krishna Dua: %s" % (p["title"], C["intro"][:130]),
         body, "projects", base="../",
         breadcrumb=[("Home", "../index.html"), ("Projects", "../projects.html"), (p["title"], None)])

CASES = {}

# ============================================================ GOLDENTREE ERP
p = PROJ_BY_SLUG["goldentree-erp"]
CASES["goldentree-erp"] = {
    "intro": "The production ERP behind a real garments business — 150+ features across three role-based portals, "
             "designed, built and operated solo, in daily operation since 2025.",
    "banner": banner_img("../assets/images/projects/goldentree-erp/00-live-site.jpg",
                         "goldentreeerp.co.in — live production site"),
    "conclusion": ("GoldenTree ERP demonstrates that a single engineer can deliver and sustain enterprise-grade "
                   "software when the architecture is disciplined and the requirements come from real operations. "
                   "It remains in daily production use, and every module described here continues to evolve. If "
                   "your business needs an ERP, a portal or an automation layer built with this same care, get in "
                   "touch — the fastest channel is LinkedIn."),
    "sections": [
        ("abstract", "Abstract", "fa-solid fa-file-lines",
         abstract("This case study documents the design, implementation and operation of <strong>GoldenTree ERP</strong>, "
                  "a full-stack enterprise resource planning platform delivered for Golden Tree Garments, a garments "
                  "company in Delhi. The system consolidates 150+ features across three role-based portals (Admin, "
                  "Special Staff, Staff), covering task management, geotagged attendance, HR and payroll, POS billing, "
                  "inventory, CRM, e-commerce, AI-driven messaging automation, telephony hardware integration and "
                  "barcode/thermal-printing operations. Built solo with Django and PostgreSQL, the platform has run in "
                  "daily production since 2025, replacing manual registers and disconnected spreadsheets with auditable "
                  "digital workflows.",
                  ["ERP", "Django", "PostgreSQL", "WebAuthn", "Razorpay", "Automation", "Production systems"])),
        ("introduction", "Introduction & Background", "fa-solid fa-circle-info",
         "<p>Golden Tree Garments operates real warehouses, showrooms and field teams in Delhi. Like many growing "
         "businesses, its operations relied on scattered registers, spreadsheets and verbal coordination — processes "
         "that worked at small scale and collapsed at real scale. The company needed one trustworthy digital backbone "
         "rather than another disconnected tool.</p>"
         "<p>This engagement became the defining project of my role as Web &amp; Software Developer: I joined as the "
         "company&rsquo;s software engineer and gradually became the architect, builder and operator of its entire "
         "digital infrastructure — from the ERP core to the e-commerce storefront, the AI messaging agents and even "
         "the telephony hardware on the office floor.</p>"),
        ("problem", "Problem Statement", "fa-solid fa-triangle-exclamation",
         "<p>Before the ERP, five classes of operational failure recurred:</p>"
         "<ul><li><strong>Unverifiable attendance</strong> — manual registers offered no proof of where or when work happened.</li>"
         "<li><strong>Invisible delays</strong> — task assignment lived in conversations; slippage surfaced only at deadlines.</li>"
         "<li><strong>Payroll disputes</strong> — salaries were compiled from four sources by hand, and errors cost days.</li>"
         "<li><strong>Disconnected commerce</strong> — billing and inventory had no shared state with customer history.</li>"
         "<li><strong>Unanswered customers</strong> — WhatsApp and Instagram messages died outside working hours.</li></ul>"),
        ("goals", "Objectives", "fa-solid fa-bullseye",
         "<ul><li>One system of record for tasks, attendance, money and customers.</li>"
         "<li>Geotagged, evidence-based attendance (location + network detection) instead of trust-based registers.</li>"
         "<li>Payroll computed — never compiled — from verified underlying data, with mandatory reasoning on every adjustment.</li>"
         "<li>Measurable performance: effort scoring and leaderboards that reward real output.</li>"
         "<li>Security worthy of financial data: biometric/WebAuthn login, device approval, audit trails.</li>"
         "<li>Automation that extends the business online: e-commerce, AI messaging agents, telephony and barcoding.</li></ul>"),
        ("features", "System Features", "fa-solid fa-star",
         '<div class="grid grid-2">'
         + '<div class="card"><h3 style="font-size:1rem">Task &amp; Work Management</h3><p style="font-size:.9rem">Assignment, delayed/completed tracking, effort scoring, leaderboards.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">Geotagged Attendance</h3><p style="font-size:.9rem">Location + Wi-Fi/network detection, suspicious-session flagging.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">HR &amp; Payroll</h3><p style="font-size:.9rem">Automated salary, payslips, advance-pay EMIs, bonus/deduction engine.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">Billing &amp; Finance</h3><p style="font-size:.9rem">POS (Cash/Card/COD), refunds, prorated sales, UTR/Cheque bank reconciliation.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">E-Commerce Suite</h3><p style="font-size:.9rem">Golden Tree Fashion store + Landing Hub: Razorpay, coupons, loyalty, FCM push.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">AI &amp; Social Automation</h3><p style="font-size:.9rem">WhatsApp AI Agent, FB/IG omnichannel responses, lead capture to CRM.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">Telephony &amp; Hardware</h3><p style="font-size:.9rem">SIMCOM 7600 automated calls/SMS via serial commands; Android TTS voice alerts.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">Barcoding &amp; Printing</h3><p style="font-size:.9rem">Custom barcode generation and thermal printing for warehouse operations.</p></div>'
         + '</div>'
         '<figure class="shot-frame" style="margin-top:16px"><img src="../assets/images/projects/fashion/01-fashion-store.jpg" alt="Golden Tree Fashion live e-commerce site" loading="lazy" data-fade>'
         '<figcaption>goldentreefashion.online — live e-commerce store connected to the ERP (Razorpay, inventory, loyalty)</figcaption></figure>'),
        ("architecture", "Methodology & Architecture", "fa-solid fa-sitemap",
         "<p>The ERP is a layered Django application with a PostgreSQL core. Development followed an "
         "<em>evidence-first</em> methodology: every module began from the operational failure it had to eliminate, "
         "was validated with the staff who would use it, and shipped behind explicit permissions.</p>"
         "<ul><li><strong>Portal layer:</strong> three role-based portals sharing one authentication core with per-portal navigation and permissions.</li>"
         "<li><strong>Domain services:</strong> task engine, attendance engine (geolocation + network), payroll calculator, billing/POS, inventory and CRM — each with its own models and audit logs.</li>"
         "<li><strong>Integration layer:</strong> Razorpay payments, Firebase push, Meta/WhatsApp messaging APIs, SIMCOM 7600 serial bridge and barcode/thermal print pipeline.</li>"
         "<li><strong>Security layer:</strong> multi-factor login (password + biometric/Face Verification + WebAuthn fingerprint), device-based approval, session controls, financial audit trails.</li>"
         "<li><strong>Frontend:</strong> server-rendered Django templates plus React where real-time UX is needed (automation workspace).</li></ul>"),
        ("tech", "Technology Stack", "fa-solid fa-layer-group",
         tech_chips(["Python", "Django", "PostgreSQL", "React", "REST APIs", "WebAuthn", "Biometrics", "Razorpay",
                     "Firebase FCM", "WhatsApp API", "Meta API", "SIMCOM 7600", "Android TTS", "Barcode Engine", "Thermal Printing"])),
        ("responsibilities", "Role & Responsibilities", "fa-solid fa-user-gear",
         "<p><strong>Sole engineer, end to end.</strong> This system has no second author — every schema, engine, "
         "integration and screen listed here is my own work, and I continue to operate it in production:</p>"
         "<ul><li>Designed the schema and architecture; implemented every portal, engine and integration.</li>"
         "<li>Security: WebAuthn fingerprint support, biometric verification, device-based login approval and account security workflows.</li>"
         "<li>Delivered the e-commerce suite (goldentreefashion.online + Landing Hub) with Razorpay, coupons, loyalty rewards and FCM push.</li>"
         "<li>Built and operate the WhatsApp AI Agent and Meta omnichannel automation for comments, DMs and lead capture.</li>"
         "<li>Integrated SIMCOM 7600 telephony hardware and built the Android TTS notification app.</li>"
         "<li>Engineered barcoding and thermal-printing software for warehouse operations; led development activities, deliverables and code reviews.</li></ul>"),
        ("challenges", "Development Challenges", "fa-solid fa-mountain",
         "<ul><li><strong>Attendance trust:</strong> employees could fake location check-ins; network context and device signals had to be combined without false alarms.</li>"
         "<li><strong>Payroll correctness:</strong> mixing attendance, leaves, bonuses, deductions and advances — an error is a real salary paid wrong.</li>"
         "<li><strong>Bank reconciliation:</strong> matching UTR/Cheque references against gateway and POS records reliably.</li>"
         "<li><strong>Hardware reliability:</strong> serial-command control of a SIMCOM 7600 board must survive messy real-world signals and timing.</li>"
         "<li><strong>Scale of scope:</strong> 150+ features must stay coherent — permission drift is a real risk across three portals.</li></ul>"),
        ("solutions", "Solutions & Implementation", "fa-solid fa-lightbulb",
         "<ul><li><strong>Layered attendance evidence:</strong> geotag + Wi-Fi/network detection + suspicious-session flagging gives admins graded confidence instead of binary trust.</li>"
         "<li><strong>Rule-driven payroll engine:</strong> every bonus/deduction carries mandatory reasoning and feeds a ledger the salary calculator consumes — auditable end to end.</li>"
         "<li><strong>Reference-based reconciliation:</strong> UTR/Cheque matching workflow with explicit states (pending → matched → reconciled).</li>"
         "<li><strong>Hardware bridge hardening:</strong> serial protocol with retries and health checks for SIMCOM 7600; TTS app vocalizes events so the floor hears alerts.</li>"
         "<li><strong>Centralized permission model:</strong> one source of truth for roles and capabilities keeps three portals consistent.</li></ul>"),
        ("screenshots", "Results & Evidence", "fa-solid fa-image",
         "<p><strong>Results.</strong> The platform replaced manual registers across the company: attendance, payroll, "
         "billing and customer messaging now run through auditable digital workflows, and the e-commerce suite "
         "generates real orders processed by the same ERP. The system has remained in continuous production since 2025 "
         "while absorbing new modules — the practical test of the architecture.</p>"
         + LB_HINT +
         '<p class="inline-note">Live production sites captured directly (ERP portal and e-commerce store). For portal UI '
         'screenshots, see the related Multi-Portal case study — the same engineering approach is documented there.</p>'
         + shot_grid("goldentree-erp", ["00-live-site.jpg"], ["goldentreeerp.co.in — live production site"])),
    ],
    "related": ["multiportal-hr", "ledgerpro", "ki-inbox"],
}

# ============================================================ LEDGERPRO
p = PROJ_BY_SLUG["ledgerpro"]
CASES["ledgerpro"] = {
    "intro": "An accounting ERP SaaS built for the Indian market — where a wrong number is not a UI bug, it is a legal problem.",
    "banner": banner_img("../assets/images/projects/ledgerpro/01-ledgerpro-dashboard.jpg",
                         "LedgerPro — real-time cash vs bank dashboard"),
    "conclusion": ("LedgerPro shows how a constraint as simple as “the legs must balance” becomes an architecture "
                   "when it is enforced where the data lives. The multi-firm dashboard, GST-aware parties and audit "
                   "trail make it a credible foundation for production accounting. If you need financial-grade "
                   "software built with this level of rigor, reach out via LinkedIn or the contact form."),
    "sections": [
        ("abstract", "Abstract", "fa-solid fa-file-lines",
         abstract("LedgerPro is a multi-firm accounting platform designed around how Indian businesses actually keep "
                  "books: firm-level governance, cash and bank separation, GST-aware party management, and strict "
                  "double-entry rules. Its defining constraint is structural — an unbalanced journal entry is made "
                  "<em>impossible</em> at the data layer, not merely flagged in the UI. A real-time dashboard surfaces "
                  "live cash and bank positions across firms, as shown in the evidence screenshot.",
                  ["Accounting", "Double-entry", "GST", "Financial ledgers", "Django", "Audit logs"])),
        ("introduction", "Introduction & Background", "fa-solid fa-circle-info",
         "<p>Small Indian firms keep books under real constraints: GST compliance, credit sales to trusted parties, "
         "and cash that lives apart from bank money. Generic accounting tools import Western assumptions and fail "
         "these cases quietly. LedgerPro began as a question: what does accounting software look like when it is "
         "designed for this market first, not adapted to it?</p>"),
        ("problem", "Problem Statement", "fa-solid fa-triangle-exclamation",
         "<p>Generic tools fail small Indian firms in specific ways:</p>"
         "<ul><li>They allow unbalanced entries that quietly corrupt books — discovered months later.</li>"
         "<li>Cash vs bank positions are stale; owners cannot see today&rsquo;s liquidity at a glance.</li>"
         "<li>GSTIN details, credit limits and payment terms live outside the system, so credit risk is invisible.</li>"
         "<li>Multi-firm owners juggle separate books with no unified governance.</li></ul>"),
        ("goals", "Objectives", "fa-solid fa-bullseye",
         "<ul><li>Make an unbalanced journal entry <strong>impossible</strong>, not merely flagged.</li>"
         "<li>Real-time cash vs bank dashboard across every firm.</li>"
         "<li>Party profiles with GSTIN, credit limits and outstanding exposure built into the workflow.</li>"
         "<li>Inventory with GST/HSN/SAC classification ready for compliant invoicing.</li>"
         "<li>Full audit logs — every ledger change is attributable.</li></ul>"),
        ("features", "System Features", "fa-solid fa-star",
         '<ul><li><strong>Multi-firm governance</strong> — switch firms with isolated books and consolidated views.</li>'
         '<li><strong>Real-time cash vs bank dashboard</strong> — live positions per firm.</li>'
         '<li><strong>Double-entry engine</strong> — Debit = Credit enforced by the data layer.</li>'
         '<li><strong>GSTIN party profiles</strong> — tax identity, credit limits and risk exposure in one place.</li>'
         '<li><strong>GST/HSN/SAC inventory</strong> — compliant item classification for invoicing.</li>'
         '<li><strong>Audit logs</strong> — immutable trail of every financial change.</li></ul>'),
        ("architecture", "Methodology & Architecture", "fa-solid fa-sitemap",
         "<p>The architecture follows a financial-first methodology: correctness constraints move downward into the "
         "data layer, and every convenience layer is forbidden from weakening them.</p>"
         "<ul><li><strong>Transaction core:</strong> journal entries as first-class objects; every transaction decomposes into balanced debit/credit legs at the database layer.</li>"
         "<li><strong>Ledger services:</strong> firm-scoped ledgers with running balances derived, never stored loosely.</li>"
         "<li><strong>Party &amp; inventory services:</strong> GSTIN registry, credit-limit engine, GST/HSN/SAC item catalog.</li>"
         "<li><strong>Audit layer:</strong> append-only logs tied to users and timestamps.</li>"
         "<li><strong>Dashboard layer:</strong> aggregation queries powering the live cash/bank cards.</li></ul>"),
        ("tech", "Technology Stack", "fa-solid fa-layer-group", tech_chips(PROJ_BY_SLUG["ledgerpro"]["tech"])),
        ("responsibilities", "Role & Responsibilities", "fa-solid fa-user-gear",
         "<p><strong>Sole engineer.</strong> Product design, schema and engine architecture, Django implementation, "
         "dashboard analytics and the audit/ledger correctness work described above are all single-author work — "
         "built and iterated without a team, which is precisely why the constraint-first design mattered: one "
         "engineer cannot out-review a team, but the database can out-vote any mistake.</p>"),
        ("challenges", "Development Challenges", "fa-solid fa-mountain",
         "<ul><li>Enforcing Debit = Credit structurally — validation code can be bypassed; the constraint must live where data lives.</li>"
         "<li>Keeping dashboards real-time without expensive recomputation on every entry.</li>"
         "<li>Modeling Indian GST practicalities (HSN vs SAC, party credit exposure) without over-engineering.</li></ul>"),
        ("solutions", "Solutions & Implementation", "fa-solid fa-lightbulb",
         "<ul><li><strong>Database-level balancing:</strong> transactions save only when legs sum to zero — the API layer cannot create unbalanced entries even by mistake.</li>"
         "<li><strong>Incremental balance aggregation:</strong> firm balances update through bounded queries instead of full ledger scans, keeping the dashboard live.</li>"
         "<li><strong>Risk-aware parties:</strong> credit limits evaluate against outstanding exposure automatically at entry time.</li></ul>"),
        ("screenshots", "Results & Evidence", "fa-solid fa-image",
         "<p><strong>Results.</strong> The platform produces a live financial picture that earlier tools could not: "
         "the evidence below shows the multi-firm dashboard with cash and bank positions computed from enforced "
         "balanced ledgers. In development toward production release, with the correctness core already stable.</p>"
         + LB_HINT +
         shot_grid("ledgerpro", ["01-ledgerpro-dashboard.jpg"],
                   ["Live multi-firm dashboard: cash ₹45.4K vs bank ₹2.65L positions"])),
    ],
    "related": ["goldentree-erp", "multiportal-hr", "excel-ai"],
}

# ============================================================ MULTIPORTAL HR
p = PROJ_BY_SLUG["multiportal-hr"]
CASES["multiportal-hr"] = {
    "intro": "The flagship build-in-public series — a unified HR &amp; admin SaaS ecosystem documented across seven "
             "LinkedIn posts with 25+ screenshots, built solo end to end.",
    "banner": banner_img("../assets/images/projects/multiportal/05-admin-portal-dashboard.jpg",
                         "Admin Portal — centralized control dashboard"),
    "conclusion": ("The Multi-Portal platform is the clearest demonstration of solo engineering at scale: three "
                   "portals, four engines and a recovery system, delivered publicly with evidence at every step. "
                   "The build-in-public series itself became a deliverable — proof that the discipline used inside "
                   "the code can extend to how work is communicated. To discuss the platform or commission a "
                   "similar one, message me on LinkedIn."),
    "sections": [
        ("abstract", "Abstract", "fa-solid fa-file-lines",
         abstract("This case study documents the Multi-Portal Enterprise Platform, a comprehensive HR &amp; Admin SaaS "
                  "ecosystem unifying enterprise operations across three coordinated portals — Admin, Super User and "
                  "Employee. The system automates attendance with exception handling, measures performance through "
                  "task analytics and effort scoring, computes payroll from verified events, and provides macro "
                  "financial analytics with database snapshot recovery (“DB time travel”). The full build was "
                  "documented publicly in a seven-part LinkedIn series with 25+ genuine screenshots, presented here "
                  "as reproducible evidence.",
                  ["HR SaaS", "Multi-portal", "Attendance", "Performance scoring", "Payroll", "DB snapshots"])),
        ("introduction", "Introduction & Background", "fa-solid fa-circle-info",
         "<p>Enterprises run HR through disconnected tools: one app for attendance, one sheet for tasks, one "
         "register for leaves, one calculator for salary. Each handoff between them loses information, and every "
         "dispute begins in a gap. The Multi-Portal platform began as a personal engineering program: design the "
         "coherent system those tools pretend to be, and document the construction publicly so the result could be "
         "judged — and reused — by anyone.</p>"),
        ("problem", "Problem Statement", "fa-solid fa-triangle-exclamation",
         "<p>The concrete failures the platform set out to eliminate:</p>"
         "<ul><li>Performance reviews have no data behind them — opinions replace evidence.</li>"
         "<li>Payroll disputes come from manual compilation of four different sources.</li>"
         "<li>Management has no single view of spend, productivity or risk.</li>"
         "<li>The employee lifecycle (onboarding → compliance → exit) is untracked.</li>"
         "<li>Automation breaks on real-world exceptions: missed punches, dead internet, emergencies.</li></ul>"),
        ("goals", "Objectives", "fa-solid fa-bullseye",
         "<ul><li>One platform where every operational action is recorded, scored and auditable.</li>"
         "<li>Automated attendance with tamper evidence and exception handling.</li>"
         "<li>Performance measurement that feeds real reward decisions (bonus/deduction engine).</li>"
         "<li>Payroll computed — never compiled — from verified underlying data.</li>"
         "<li>Financial macro-analytics: sales vs expenses vs net revenue at a glance.</li>"
         "<li>A safety net: database snapshots and restore (“DB time travel”).</li></ul>"),
        ("features", "System Features", "fa-solid fa-star",
         '<div class="grid grid-2">'
         + '<div class="card"><h3 style="font-size:1rem">Automated Attendance &amp; Leaves</h3><p style="font-size:.9rem">Manual logging console, heatmap, auditable logs, centralized leave console, exception handling.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">Performance &amp; Appraisal</h3><p style="font-size:.9rem">Task analytics, mood tracker with burnout flags, gamified badges, holistic appraisals.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">Bonus / Deduction Engine</h3><p style="font-size:.9rem">Mandatory reasoning for every financial adjustment; feeds payroll.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">Financial &amp; Payroll</h3><p style="font-size:.9rem">Salary from attendance+leaves+bonuses, 1-click payslips, advance-pay EMIs, MIS reports.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">Macro Analytics &amp; Leaderboards</h3><p style="font-size:.9rem">Sales vs expenses vs net revenue; leaderboards across teams.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">Admin Security Suite</h3><p style="font-size:.9rem">Suspicious-session flagging, lifecycle onboarding with compliance, privileged key management.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">Super User Verification</h3><p style="font-size:.9rem">Automated work verification, real-time lag detection, team achievement %.</p></div>'
         + '<div class="card"><h3 style="font-size:1rem">DB Time Travel</h3><p style="font-size:.9rem">Native snapshot &amp; restore console for full historical recovery.</p></div>'
         + '</div>'),
        ("architecture", "Methodology & Architecture", "fa-solid fa-sitemap",
         "<p>The methodology was <em>event-first</em>: define the atomic operational events (punches, transitions, "
         "adjustments), then build every higher feature as a faithful reading of those events. Portals are views over "
         "the same event core, which keeps three role experiences consistent without duplicating logic.</p>"
         "<ul><li><strong>Portal layer:</strong> three portals sharing unified auth and role model.</li>"
         "<li><strong>Event core:</strong> attendance punches, task transitions, financial adjustments — all events with reasons and timestamps.</li>"
         "<li><strong>Scoring engine:</strong> performance/effort scoring consuming task + attendance events; outputs leaderboards and appraisal inputs.</li>"
         "<li><strong>Payroll engine:</strong> rule-driven compilation from attendance, leaves, bonuses/deductions and advances → payslips + EMI schedules.</li>"
         "<li><strong>Analytics layer:</strong> macro financial dashboards (sales vs expenses vs revenue) and HR analytics.</li>"
         "<li><strong>Recovery layer:</strong> DB snapshot/restore console with scheduled snapshots.</li></ul>"),
        ("tech", "Technology Stack", "fa-solid fa-layer-group", tech_chips(PROJ_BY_SLUG["multiportal-hr"]["tech"])),
        ("responsibilities", "Role & Responsibilities", "fa-solid fa-user-gear",
         "<p><strong>Sole architect and developer across all seven documented phases</strong>: portal design, "
         "event/scoring/payroll engines, security suite, analytics dashboards and the snapshot recovery system. "
         "The public documentation — seven LinkedIn posts with real screenshots — was produced alongside the "
         "engineering as a deliberate accountability practice.</p>"),
        ("challenges", "Development Challenges", "fa-solid fa-mountain",
         "<ul><li>Exceptions are the norm: missed punches, dead internet, sudden emergencies — automation must degrade gracefully, not fail.</li>"
         "<li>Measuring people fairly: effort scoring that reflects reality without surveilling.</li>"
         "<li>Money paths must be reasoned: any bonus/deduction without a documented reason is a future dispute.</li>"
         "<li>Restoring state without destroying current data (time travel must be safe).</li></ul>"),
        ("solutions", "Solutions & Implementation", "fa-solid fa-lightbulb",
         "<ul><li><strong>Exception-first attendance:</strong> manual logging console + auditable corrections so every automation gap has a supervised path.</li>"
         "<li><strong>Transparent scoring:</strong> visible task analytics and mood tracking give context to numbers; burnout flags protect rather than punish.</li>"
         "<li><strong>Reason-locked finance:</strong> the engine refuses bonus/deduction entries without documented reasoning.</li>"
         "<li><strong>Snapshot console:</strong> one-click snapshots with guided restore — “DB time travel” made a product feature.</li></ul>"),
        ("screenshots", "Results & Evidence", "fa-solid fa-image",
         "<p><strong>Results.</strong> The platform reached production-grade completeness across its eight system "
         "groups, with every subsystem evidenced publicly. <strong>All 25 documented screenshots appear below</strong> — "
         "the complete visual record of the seven-part series, from attendance operations to recovery tooling.</p>"
         + LB_HINT +
         '<h3 style="font-size:1rem">Super User Portal — verification &amp; oversight</h3>'
         + shot_grid("multiportal", ["01-superuser-overview.jpg", "02-superuser-expenses.jpg", "03-superuser-tasks.jpg", "04-superuser-verification.jpg"],
                     ["Super User command center", "Expenses module", "Task oversight", "Automated work verification"])
         + '<h3 style="font-size:1rem">Admin Portal — control &amp; security</h3>'
         + shot_grid("multiportal", ["05-admin-portal-dashboard.jpg", "06-admin-security.jpg", "07-admin-onboarding.jpg", "08-admin-keys.jpg", "09-admin-controls.jpg"],
                     ["Admin portal overview", "Security & suspicious sessions", "Employee lifecycle onboarding", "Privileged key management", "Admin controls"])
         + '<h3 style="font-size:1rem">Attendance &amp; Leave module</h3>'
         + shot_grid("multiportal", ["10-attendance-console.jpg", "11-attendance-heatmap.jpg", "12-attendance-logs.jpg", "13-leave-console.jpg", "14-attendance-analytics.jpg", "15-attendance-report.jpg"],
                     ["Manual logging console with audit trail", "Attendance heatmap view", "Auditable attendance logs", "Centralized leave console", "Attendance visual analytics", "Attendance report"])
         + '<h3 style="font-size:1rem">Performance, Payroll &amp; People</h3>'
         + shot_grid("multiportal", ["16-performance-analytics.jpg", "17-mood-tracker.jpg", "18-bonus-engine.jpg", "19-appraisal.jpg", "20-badges.jpg"],
                     ["Performance analytics", "Mood tracker with burnout flags", "Bonus/deduction engine", "Holistic appraisals", "Gamified badges"])
         + '<h3 style="font-size:1rem">Analytics &amp; Recovery</h3>'
         + shot_grid("multiportal", ["21-macro-financials.jpg", "22-leaderboards.jpg", "23-db-snapshots.jpg", "24-revenue-analytics.jpg", "25-final-overview.jpg"],
                     ["Macro financial dashboard", "Sales leaderboards", "DB snapshot / restore console", "Revenue analytics", "Final platform overview"])),
    ],
    "related": ["goldentree-erp", "ledgerpro", "ai-analytics-dashboard"],
}

# ============================================================ ERP ADMIN
p = PROJ_BY_SLUG["erp-admin"]
CASES["erp-admin"] = {
    "intro": "The 2025 two-part series that started my ERP journey — a metrics-driven admin landing page and a "
             "feature-rich user management dashboard, built and released solo.",
    "banner": banner_img("../assets/images/projects/erp-admin/04-admin-dashboard-charts.jpg",
                         "Admin Dashboard & User Management — part 2 of the series"),
    "conclusion": ("As a first ERP series, this project established the habits that carried into every later system: "
                   "design tokens established early, destructive actions made explicit, and every release published "
                   "with evidence. It remains available as a public UI showcase. To discuss an admin platform for "
                   "your organization, use the contact form or LinkedIn."),
    "sections": [
        ("abstract", "Abstract", "fa-solid fa-file-lines",
         abstract("This two-part 2025 series marks the start of my ERP engineering: Part 1, an admin landing page "
                  "with dashboard metrics, role-based access and attendance tracking; Part 2, a feature-rich admin "
                  "dashboard for managing users, staff and students with interactive cards, analytics and toggle "
                  "controls. Built with Django and released publicly, the series established the design language and "
                  "component patterns later reused in the Multi-Portal and GoldenTree ERP systems.",
                  ["Django", "Admin UI", "Role-based access", "Charting", "UI systems"])),
        ("introduction", "Introduction & Background", "fa-solid fa-circle-info",
         "<p>Every enterprise system needs a surface where administration becomes legible: who is who, what is "
         "happening, and what can be changed safely. This series was my first systematic answer to that problem — "
         "deliberately published in two parts so the evolution from landing metrics to full management could be "
         "studied in public.</p>"),
        ("problem", "Problem Statement", "fa-solid fa-triangle-exclamation",
         "<p>Most admin panels are either data dumps or decoration. The goal was a UI that makes administration "
         "legible for admins managing users, staff and students: role visibility, live metrics, and destructive "
         "actions that are safe by design.</p>"),
        ("goals", "Objectives", "fa-solid fa-bullseye",
         "<ul><li>A landing dashboard that communicates system state in seconds.</li>"
         "<li>Role-based access (admin/staff/student) with clean separation.</li>"
         "<li>User management that is genuinely efficient: role distribution, quick actions, theme flexibility.</li>"
         "<li>A dark, modern, responsive interface — the style foundation reused in later enterprise work.</li></ul>"),
        ("features", "System Features", "fa-solid fa-star",
         '<ul><li><strong>Dashboard overview cards</strong> with live metrics and analytics.</li>'
         '<li><strong>Role distribution charts</strong> (admin/staff/student) rendered interactively.</li>'
         '<li><strong>User management tables</strong> with role badges and quick actions.</li>'
         '<li><strong>Toggle controls</strong> for feature switches with confirmation flows for destructive actions.</li>'
         '<li><strong>Dark/light responsive theming</strong> across the whole panel.</li></ul>'),
        ("architecture", "Methodology & Architecture", "fa-solid fa-sitemap",
         "<ul><li>Django views + template engine serving the admin surface.</li>"
         "<li>Charting layer for role/analytics visualizations.</li>"
         "<li>ORM models for users/students/staff with role-based access checks.</li>"
         "<li>Reusable UI component patterns later evolved into the Multi-Portal platform.</li></ul>"),
        ("tech", "Technology Stack", "fa-solid fa-layer-group", tech_chips(PROJ_BY_SLUG["erp-admin"]["tech"])),
        ("responsibilities", "Role & Responsibilities", "fa-solid fa-user-gear",
         "<p><strong>Sole developer</strong>: UI/UX design, Django implementation, charting integration and the "
         "public release of both series parts.</p>"),
        ("challenges", "Development Challenges", "fa-solid fa-mountain",
         "<ul><li>Balancing information density with clarity on the landing metrics.</li>"
         "<li>Making destructive admin actions safe (confirmation + clear consequences).</li>"
         "<li>Consistent theming across dozens of panel views.</li></ul>"),
        ("solutions", "Solutions & Implementation", "fa-solid fa-lightbulb",
         "<ul><li>Metric cards grouped by question (&ldquo;who&rdquo;, &ldquo;what&rdquo;, &ldquo;risk&rdquo;) instead of raw tables.</li>"
         "<li>Explicit confirmation dialogs (visible in the evidence screenshots) for destructive operations.</li>"
         "<li>Design tokens for color/spacing established early — later reused in production ERPs.</li></ul>"),
        ("screenshots", "Results & Evidence", "fa-solid fa-image",
         "<p><strong>Results.</strong> Both parts were released publicly and later became the design substrate for "
         "production systems — the Multi-Portal platform inherits this series&rsquo;s component patterns directly.</p>"
         + LB_HINT +
         shot_grid("erp-admin", ["01-erp-landing-overview.jpg", "02-erp-landing-stats.jpg", "03-erp-landing-modules.jpg"],
                   ["Admin Landing Page — overview", "Landing metrics & stats", "Module navigation"])
         + '<h3 style="font-size:1rem">Part 2 — Admin Dashboard &amp; User Management</h3>'
         + shot_grid("erp-admin", ["04-admin-dashboard-charts.jpg", "05-admin-dashboard-light.jpg", "06-user-management.jpg", "07-role-controls.jpg"],
                     ["Role distribution charts", "Light theme dashboard", "User management table", "Role controls & batch actions"])),
    ],
    "related": ["multiportal-hr", "goldentree-erp", "powerbi-dashboard"],
}

# ============================================================ KI INBOX
p = PROJ_BY_SLUG["ki-inbox"]
CASES["ki-inbox"] = {
    "intro": "One workspace for every customer message — WhatsApp, Facebook and Instagram unified with AI lead "
             "routing and E2E encryption, built solo.",
    "banner": banner_img("../assets/images/projects/ki-inbox/01-ki-inbox-hero.jpg",
                         "KI Inbox — omnichannel workspace"),
    "conclusion": ("KI Inbox demonstrates that omnichannel customer communication can be run by one engineer when "
                   "the identity model, webhook reliability and AI guardrails are designed as first-class problems. "
                   "The system runs in production today, logging real leads into PostgreSQL around the clock. To "
                   "build a communication layer like this for your business, message me on LinkedIn."),
    "sections": [
        ("abstract", "Abstract", "fa-solid fa-file-lines",
         abstract("KI Inbox is an omnichannel customer-communication workspace built with Django and React. It "
                  "unifies 10+ business pages across WhatsApp, Facebook and Instagram into one real-time inbox, adds "
                  "WhatsApp Business API messaging (templates, bulk sends), and applies AI for intent-aware lead "
                  "routing and catalog recommendations. Conversations are normalized into PostgreSQL, secured with "
                  "end-to-end encryption and audited with IP logging. The companion Facebook/Instagram automation "
                  "system provides comment-to-DM keyword workflows and 24/7 smart inbox automation.",
                  ["Omnichannel", "WhatsApp API", "Meta Graph API", "AI routing", "E2E encryption", "React"])),
        ("introduction", "Introduction & Background", "fa-solid fa-circle-info",
         "<p>Customer conversations decide revenue in messaging-first businesses. Yet each platform — Instagram, "
         "Facebook, WhatsApp — keeps its own app, its own history and its own blind spots. KI Inbox was designed to "
         "collapse those silos into one operational surface, with automation that answers when humans cannot and "
         "escalates when machines should not.</p>"),
        ("problem", "Problem Statement", "fa-solid fa-triangle-exclamation",
         "<p>Managing customer messages across Instagram, Facebook and WhatsApp is a logistical nightmare:</p>"
         "<ul><li>Conversations fragment across devices, apps and staff.</li>"
         "<li>Comments with buying intent get lost among notifications.</li>"
         "<li>Leads arrive at midnight — nobody replies, so leads die.</li>"
         "<li>There is no single history of who said what, ever.</li></ul>"),
        ("goals", "Objectives", "fa-solid fa-bullseye",
         "<ul><li>Every message from every platform in one screen, in real time.</li>"
         "<li>AI that answers, recommends catalog items and routes hot leads instantly.</li>"
         "<li>WhatsApp Business messaging: templates, bulk sends, API reliability.</li>"
         "<li>Enterprise trust: E2E encryption and IP logging.</li>"
         "<li>Instant lead logging into PostgreSQL for the CRM pipeline.</li></ul>"),
        ("features", "System Features", "fa-solid fa-star",
         '<ul><li><strong>Unified inbox</strong> for 10+ business pages across Meta + WhatsApp.</li>'
         '<li><strong>Real-time sync</strong> of Messenger/IG DMs and comments via webhooks.</li>'
         '<li><strong>WhatsApp API</strong> — template messages and bulk campaigns.</li>'
         '<li><strong>AI lead routing</strong> — intent detection and instant hand-off.</li>'
         '<li><strong>Catalog recommendations</strong> — AI suggests products inside conversations.</li>'
         '<li><strong>Security</strong> — end-to-end encryption + IP logging of workspace access.</li></ul>'),
        ("architecture", "Methodology & Architecture", "fa-solid fa-sitemap",
         "<p>The design centers on identity and reliability: a normalized customer identity across channels, and "
         "webhook ingestion that assumes platforms will misbehave.</p>"
         "<ul><li><strong>Channel adapters:</strong> Meta webhooks (pages, DMs, comments) + WhatsApp Business API client.</li>"
         "<li><strong>Conversation core:</strong> normalized message store (PostgreSQL) keyed by customer identity across channels.</li>"
         "<li><strong>AI layer:</strong> intent classification, catalog recommendation and routing rules.</li>"
         "<li><strong>Workspace UI:</strong> React real-time frontend over Django REST APIs.</li>"
         "<li><strong>Security layer:</strong> E2E encryption of conversation content + IP audit logs.</li></ul>"),
        ("tech", "Technology Stack", "fa-solid fa-layer-group", tech_chips(PROJ_BY_SLUG["ki-inbox"]["tech"])),
        ("responsibilities", "Role & Responsibilities", "fa-solid fa-user-gear",
         "<p><strong>End-to-end solo build</strong>: channel integration design, Django backend, React workspace, AI "
         "routing logic, encryption and audit implementation — plus the companion Facebook/Instagram automation "
         "system (comment-to-DM keyword workflows and 24/7 smart inbox automation) announced in the same series.</p>"),
        ("challenges", "Development Challenges", "fa-solid fa-mountain",
         "<ul><li>Merging identities: the same human messaging from IG and WhatsApp must become one thread.</li>"
         "<li>Webhook reliability: Meta deliveries can duplicate, arrive out of order, or retry after failures.</li>"
         "<li>AI answers must be safe: wrong catalog recommendations create real customer harm.</li>"
         "<li>Encryption with searchable history is a genuine design tension.</li></ul>"),
        ("solutions", "Solutions & Implementation", "fa-solid fa-lightbulb",
         "<ul><li><strong>Identity resolution:</strong> normalized customer records matched by platform IDs and phone numbers.</li>"
         "<li><strong>Idempotent webhook ingestion</strong> with ordering keys and retry-safe processing.</li>"
         "<li><strong>Guardrailed AI:</strong> catalog-grounded responses with escalation to humans for ambiguous intent.</li>"
         "<li><strong>Field-level encryption</strong> for conversation content plus IP logging for workspace accountability.</li></ul>"),
        ("screenshots", "Results & Evidence", "fa-solid fa-image",
         "<p><strong>Results.</strong> The workspace runs in production, unifying real business pages and feeding "
         "the CRM pipeline with logged leads around the clock.</p>"
         + LB_HINT +
         shot_grid("ki-inbox", ["01-ki-inbox-hero.jpg"], ["KI Inbox omnichannel workspace"])),
    ],
    "related": ["ai-analytics-dashboard", "goldentree-erp", "call-crm"],
}

# ============================================================ AI ANALYTICS DASHBOARD
p = PROJ_BY_SLUG["ai-analytics-dashboard"]
CASES["ai-analytics-dashboard"] = {
    "intro": "From automation to intelligence: a real-time admin analytics layer that watches calls, emails, leads, "
             "agents and backups.",
    "banner": banner_img("../assets/images/projects/ai-analytics/01-ai-dashboard-overview.jpg",
                         "AI-powered admin analytics — real-time overview"),
    "conclusion": ("The dashboard closes the loop that automation opens: events become analytics, analytics become "
                   "insights, and insights hand off to automation and AI decisions. It runs live over the "
                   "communication system today. If you want your operations instrumented the same way, the contact "
                   "form and LinkedIn are both open."),
    "sections": [
        ("abstract", "Abstract", "fa-solid fa-file-lines",
         abstract("This case study documents the AI-Powered Admin Analytics Dashboard, the intelligence layer of a "
                  "production communication/automation system. The dashboard monitors in real time: calls (AI agent "
                  "and Dialpad), emails, lead pipeline health, AI agent usage, SMS dispatch and database backup "
                  "health. It is organized around an explicit maturity pipeline — DATA → ANALYTICS → INSIGHTS → "
                  "AUTOMATION → AI DECISIONS — so each screen states not just what is happening, but where it sits "
                  "on the path from raw events to autonomous action.",
                  ["Analytics", "Monitoring", "AI agents", "Health scoring", "Django", "Real-time"])),
        ("introduction", "Introduction & Background", "fa-solid fa-circle-info",
         "<p>Automation produces a firehose of events — calls, messages, leads, jobs. Left unwatched, that firehose "
         "hides both opportunity and failure. This dashboard was built as the watching layer: one screen that answers "
         "“is the system healthy, and where is attention needed?” with enough drill-down to act immediately.</p>"),
        ("problem", "Problem Statement", "fa-solid fa-triangle-exclamation",
         "<ul><li>Nobody knows if the AI agent is actually performing.</li>"
         "<li>Failures (missed SMS, stale backups) surface only after damage.</li>"
         "<li>Lead pipeline health is invisible until revenue dips.</li>"
         "<li>Infrastructure signals (backup health) and business signals (leads) live in separate tools.</li></ul>"),
        ("goals", "Objectives", "fa-solid fa-bullseye",
         "<ul><li>One live screen answering: is the system healthy, and where is attention needed?</li>"
         "<li>Track AI agent usage and outcomes, not just activity.</li>"
         "<li>Watch infrastructure signals (backup health) alongside business signals (leads).</li>"
         "<li>Move up the maturity curve from automation to AI-assisted decisions.</li></ul>"),
        ("features", "System Features", "fa-solid fa-star",
         '<ul><li>Real-time call monitoring (AI agent + Dialpad).</li>'
         '<li>Email and SMS dispatch tracking.</li>'
         '<li>Lead pipeline health visualization.</li>'
         '<li>AI agent usage analytics.</li>'
         '<li>Database backup health monitoring.</li>'
         '<li>Pipeline view: DATA → ANALYTICS → INSIGHTS → AUTOMATION → AI DECISIONS.</li></ul>'),
        ("architecture", "Methodology & Architecture", "fa-solid fa-sitemap",
         "<p>The methodology is outcome-based: every subsystem defines what “working well” means before any metric "
         "is drawn, so the dashboard measures results rather than motion.</p>"
         "<ul><li><strong>Event collectors:</strong> call, email, SMS and lead events normalized into the analytics store.</li>"
         "<li><strong>Aggregation services:</strong> health scoring per subsystem with thresholds.</li>"
         "<li><strong>Decision layer:</strong> where insights hand off to automation and AI decisions.</li>"
         "<li><strong>UI:</strong> live Django dashboard with drill-downs per subsystem.</li></ul>"),
        ("tech", "Technology Stack", "fa-solid fa-layer-group", tech_chips(PROJ_BY_SLUG["ai-analytics-dashboard"]["tech"])),
        ("responsibilities", "Role & Responsibilities", "fa-solid fa-user-gear",
         "<p><strong>Sole developer</strong>: telemetry design, dashboard engineering, health scoring logic and the "
         "AI decision pipeline architecture.</p>"),
        ("challenges", "Development Challenges", "fa-solid fa-mountain",
         "<ul><li>Distinguishing &ldquo;working&rdquo; from &ldquo;working well&rdquo; for AI agents.</li>"
         "<li>Keeping the dashboard live without hammering production databases.</li>"
         "<li>Signal choice: too many alerts cause fatigue, too few miss failures.</li></ul>"),
        ("solutions", "Solutions & Implementation", "fa-solid fa-lightbulb",
         "<ul><li><strong>Outcome-based metrics:</strong> agent usage measured by resolved outcomes, not message counts.</li>"
         "<li><strong>Bounded aggregation queries</strong> with cached health scores for a live feel at low cost.</li>"
         "<li><strong>Tiered alerting:</strong> informational → warning → critical, each with clear owner actions.</li></ul>"),
        ("screenshots", "Results & Evidence", "fa-solid fa-image",
         "<p><strong>Results.</strong> The dashboard runs live over the production communication system, surfacing "
         "call, email, lead and infrastructure health in one place — with the maturity pipeline made explicit for "
         "operators.</p>"
         + LB_HINT +
         shot_grid("ai-analytics", ["01-ai-dashboard-overview.jpg", "02-ai-pipeline.jpg", "03-ai-monitoring.jpg"],
                   ["Real-time overview", "DATA → ANALYTICS → INSIGHTS → AUTOMATION → AI DECISIONS pipeline", "Subsystem monitoring"])),
    ],
    "related": ["ki-inbox", "multiportal-hr", "excel-ai"],
}

# ============================================================ PERSONAL DRIVE
p = PROJ_BY_SLUG["personal-drive"]
CASES["personal-drive"] = {
    "intro": "A web-based file platform that anticipates disasters: automatic compression, snapshot recovery of "
             "deleted workspaces, PIN vaults and a smart recycle bin — built solo across two versions.",
    "banner": banner_img("../assets/images/projects/personal-drive/03-file-manager.jpg",
                         "Personal Drive — file management workspace"),
    "conclusion": ("Personal Drive's core lesson is anticipatory engineering: the compression pipeline exists because "
                   "size limits fail users, snapshots exist because deletion is regretted. Both versions shipped with "
                   "the safety systems as features, not afterthoughts. For a secure file platform or similar storage "
                   "product, contact me via the form or LinkedIn."),
    "sections": [
        ("abstract", "Abstract", "fa-solid fa-file-lines",
         abstract("Personal Drive is a web-based file management platform designed to anticipate failure rather than "
                  "react to it. Version 1 delivered secure per-project workspaces, in-browser editing, PIN + expiry "
                  "share links, upload screening and a 30-day recycle bin. Version 2 added the anticipatory systems: "
                  "dynamic streaming compression on oversized uploads, snapshot recovery of deleted workspaces, "
                  "PIN-locked vaults and smart trash semantics. Twelve documented screenshots evidence the full "
                  "feature set across both versions.",
                  ["File management", "Streaming compression", "Snapshots", "Share security", "Django"])),
        ("introduction", "Introduction & Background", "fa-solid fa-circle-info",
         "<p>File storage is one of the oldest software categories, yet mainstream tools still fail users in the "
         "same three moments: when an upload is too big, when a deletion is regretted, and when a shared link "
         "escapes its audience. Personal Drive was built to win those three moments by design — version 1 covered "
         "the fundamentals, version 2 attacked the failures head-on.</p>"),
        ("problem", "Problem Statement", "fa-solid fa-triangle-exclamation",
         "<p>Generic file managers share three failure modes:</p>"
         "<ul><li>Uploads fail silently at size limits — the user discovers this after waiting.</li>"
         "<li>Deletion is forever, or recovery is impractical.</li>"
         "<li>&ldquo;Sharing&rdquo; means losing control of a link forever.</li></ul>"),
        ("goals", "Objectives", "fa-solid fa-bullseye",
         "<ul><li>Anticipate needs instead of reacting: compression before failure, snapshots before regret.</li>"
         "<li>Shares with control: PIN protection and expiry — no permanently loose links.</li>"
         "<li>Safety screens: uploads inspected before they enter storage.</li>"
         "<li>Vault-grade privacy for sensitive files, plus a smart 30-day recycle bin.</li></ul>"),
        ("features", "System Features", "fa-solid fa-star",
         '<ul><li><strong>Secure workspaces</strong> per project with scoped access.</li>'
         '<li><strong>In-browser editing</strong> without downloading.</li>'
         '<li><strong>PIN + expiry share links</strong> — controlled, revocable sharing.</li>'
         '<li><strong>Upload screening</strong> — files inspected before storage.</li>'
         '<li><strong>Dynamic compression</strong> on oversized uploads (v2).</li>'
         '<li><strong>Snapshot recovery</strong> of deleted workspaces (v2).</li>'
         '<li><strong>PIN-locked vaults</strong> for sensitive files (v2).</li>'
         '<li><strong>Smart trash</strong> with 30-day recovery windows.</li></ul>'),
        ("architecture", "Methodology & Architecture", "fa-solid fa-sitemap",
         "<p>Version 2 followed a failure-driven method: enumerate the ways file systems hurt users, then make each "
         "failure path a designed, tested feature.</p>"
         "<ul><li><strong>Storage service:</strong> workspace-scoped storage with metadata indexes.</li>"
         "<li><strong>Intake pipeline:</strong> screening → size policy → compression decision → storage.</li>"
         "<li><strong>Snapshot engine:</strong> workspace-level snapshots capturing structure + content state.</li>"
         "<li><strong>Share service:</strong> PIN-gated, expiring link tokens with revocation.</li>"
         "<li><strong>Vault layer:</strong> PIN-protected containers over the storage service.</li></ul>"),
        ("tech", "Technology Stack", "fa-solid fa-layer-group", tech_chips(PROJ_BY_SLUG["personal-drive"]["tech"])),
        ("responsibilities", "Role & Responsibilities", "fa-solid fa-user-gear",
         "<p><strong>Sole engineer across both versions</strong>: product design, Django implementation, compression "
         "and snapshot backends (the two hardest subsystems), share security and the recycle-bin lifecycle.</p>"),
        ("challenges", "Development Challenges", "fa-solid fa-mountain",
         "<ul><li><strong>Compression backend:</strong> compressing large files without exhausting memory or timing out uploads.</li>"
         "<li><strong>Snapshot backend:</strong> capturing consistent workspace state cheaply enough to run automatically.</li>"
         "<li><strong>Share control:</strong> expiring, PIN-gated links that stay secure when forwarded.</li>"
         "<li>Trash semantics users understand: what is recoverable, for how long, and at what cost.</li></ul>"),
        ("solutions", "Solutions & Implementation", "fa-solid fa-lightbulb",
         "<ul><li><strong>Streaming compression:</strong> oversized uploads flow through streaming compression so memory stays bounded regardless of file size.</li>"
         "<li><strong>Workspace snapshots:</strong> structured snapshots taken on destructive operations, enabling one-click workspace recovery.</li>"
         "<li><strong>Capability tokens:</strong> share links are scoped, PIN-gated and expire — forwarding a link does not forward access.</li>"
         "<li><strong>Transparent lifecycle:</strong> trash UI states exactly what happens on each day of the 30-day window.</li></ul>"),
        ("screenshots", "Results & Evidence", "fa-solid fa-image",
         "<p><strong>Results.</strong> Both versions shipped with their safety systems live: compression handles "
         "oversized uploads transparently, deleted workspaces are recoverable from snapshots, and shares remain "
         "under the owner&rsquo;s control.</p>"
         + LB_HINT +
         shot_grid("personal-drive", ["01-launch.jpg", "02-workspaces.jpg", "03-file-manager.jpg", "04-compression.jpg"],
                   ["Launch announcement visual", "Per-project workspaces", "File management workspace", "Dynamic compression flow"])
         + '<h3 style="font-size:1rem">Version 2 — safety systems</h3>'
         + shot_grid("personal-drive", ["05-snapshot-recovery.jpg", "06-share-links.jpg", "07-vault.jpg", "08-trash.jpg"],
                     ["Snapshot recovery of deleted workspaces", "PIN + expiry share links", "PIN-locked vault", "Smart 30-day trash"])),
    ],
    "related": ["call-crm", "ki-inbox", "multiportal-hr"],
}

# ============================================================ CALL CRM
p = PROJ_BY_SLUG["call-crm"]
CASES["call-crm"] = {
    "intro": "Field telemetry and sales tracking: a mobile terminal that pairs by QR, locks with a PIN, reports "
             "network state live and syncs call metrics in the background.",
    "banner": banner_img("../assets/images/projects/call-crm/01-mobile-terminal.jpg",
                         "Enterprise Call CRM — mobile field terminal"),
    "conclusion": ("The Call CRM proves that field software earns trust through honesty: truthful network state, "
                   "reliable deferred sync, and provisioning that cannot go stale. It runs alongside the ERP and "
                   "communication stack in production. For field-team tooling or device telemetry, get in touch via "
                   "LinkedIn or the contact form."),
    "sections": [
        ("abstract", "Abstract", "fa-solid fa-file-lines",
         abstract("The Enterprise Call CRM transforms field telemetry and sales tracking for distributed teams. A "
                  "Flutter mobile terminal pairs to the company system via QR provisioning, enforces PIN lockdown, "
                  "reports live battery and network telemetry (WiFi / Cellular / VoWiFi), and syncs call metrics "
                  "through a background service with retry-safe queues. The web side adds recording playback and "
                  "agent-level analytics. Seven documented screenshots evidence the terminal, telemetry, pairing and "
                  "analytics surfaces.",
                  ["Flutter", "Telemetry", "Background sync", "Device security", "Django", "Analytics"])),
        ("introduction", "Introduction & Background", "fa-solid fa-circle-info",
         "<p>Managing remote sales teams, field executives and distributed telecalling operations means blind spots: "
         "devices vanish offline, call activity goes untracked, and misuse is invisible. The Call CRM was built to "
         "replace anecdote with telemetry — while respecting the realities of field devices (patchy networks, tight "
         "batteries, human error).</p>"),
        ("problem", "Problem Statement", "fa-solid fa-triangle-exclamation",
         "<ul><li>Nobody knows if a field device is even online — calls fail silently.</li>"
         "<li>Call activity is untracked; performance is anecdotal.</li>"
         "<li>Device misuse is invisible without lockdown and pairing controls.</li>"
         "<li>Recordings and metrics live in separate tools.</li></ul>"),
        ("goals", "Objectives", "fa-solid fa-bullseye",
         "<ul><li>Live device truth: battery, network type and connectivity as they change.</li>"
         "<li>Controlled provisioning: QR pairing + PIN lockdown per device.</li>"
         "<li>Background call-metric sync without user effort.</li>"
         "<li>Web analytics that turn call logs into agent performance insight.</li></ul>"),
        ("features", "System Features", "fa-solid fa-star",
         '<ul><li><strong>QR pairing</strong> — device provisioning in one scan.</li>'
         '<li><strong>PIN lockdown</strong> — device-level access control.</li>'
         '<li><strong>Live telemetry</strong> — battery + network (WiFi / Cellular / VoWiFi) status.</li>'
         '<li><strong>Background call-metric sync</strong> — automatic, resilient.</li>'
         '<li><strong>Log manager</strong> with one-tap callback.</li>'
         '<li><strong>Web side</strong> — recording playback and agent analytics.</li></ul>'),
        ("architecture", "Methodology & Architecture", "fa-solid fa-sitemap",
         "<p>The architecture treats connectivity as intermittent by default: everything on the device queues, "
         "everything on the server idempotently accepts.</p>"
         "<ul><li><strong>Mobile terminal (Flutter):</strong> pairing, telemetry listeners, background sync service, log UI.</li>"
         "<li><strong>Sync backbone:</strong> REST APIs with retry-safe background uploads of call metrics.</li>"
         "<li><strong>Device registry:</strong> QR pairing tokens, PIN states and device health records.</li>"
         "<li><strong>Web analytics:</strong> Django dashboard with recording playback and agent-level aggregation.</li></ul>"),
        ("tech", "Technology Stack", "fa-solid fa-layer-group", tech_chips(PROJ_BY_SLUG["call-crm"]["tech"])),
        ("responsibilities", "Role & Responsibilities", "fa-solid fa-user-gear",
         "<p><strong>End-to-end solo build</strong>: Flutter terminal development, Django backend, telemetry "
         "pipeline, pairing/lockdown security and the web analytics interface.</p>"),
        ("challenges", "Development Challenges", "fa-solid fa-mountain",
         "<ul><li>Background sync must survive dead zones: metrics collected offline must upload later without duplicates.</li>"
         "<li>Network state changes constantly — reporting must be truthful without draining the battery.</li>"
         "<li>Pairing security: a QR code that provisioned devices forever would be a disaster.</li></ul>"),
        ("solutions", "Solutions & Implementation", "fa-solid fa-lightbulb",
         "<ul><li><strong>Queue-and-retry sync:</strong> metrics queue locally and upload with idempotency keys when connectivity returns.</li>"
         "<li><strong>Event-driven telemetry:</strong> listeners react to real OS network/battery events instead of aggressive polling.</li>"
         "<li><strong>One-time pairing tokens</strong> bound to device identity; PIN lockdown revocable centrally.</li></ul>"),
        ("screenshots", "Results & Evidence", "fa-solid fa-image",
         "<p><strong>Results.</strong> The terminal and web console run in production together: field devices report "
         "honest state, metrics arrive even from dead zones, and managers read agent performance from one screen.</p>"
         + LB_HINT +
         shot_grid("call-crm", ["01-mobile-terminal.jpg", "02-qr-pairing.jpg", "03-call-telemetry.jpg", "04-network-status.jpg"],
                   ["Mobile field terminal", "QR device pairing", "Call metrics telemetry", "Live network status (WiFi/Cellular/VoWiFi)"])
         + shot_grid("call-crm", ["05-log-manager.jpg", "06-web-analytics.jpg", "07-dialer.jpg"],
                     ["Log manager with one-tap callback", "Web analytics dashboard", "Dialer interface"])),
    ],
    "related": ["ki-inbox", "goldentree-erp", "personal-drive"],
}

# ============================================================ INSURANCE NOWW
p = PROJ_BY_SLUG["insurance-noww"]
CASES["insurance-noww"] = {
    "intro": "A client-delivered insurance web portal on WordPress: online services, policy pipelines, lead "
             "acquisition triggers and dynamic CRM/dashboard integration.",
    "banner": banner_ill("insurance-noww", "InsuranceNoww.com",
                         "Illustrative cover — the live site (insurancenoww.com) is protected by a bot challenge, so no public screenshot is shown"),
    "conclusion": ("InsuranceNoww demonstrates that client value comes from operational fit, not framework choice: "
                   "the WordPress base was kept operable for the client's team while the lead and pipeline logic "
                   "made it genuinely functional. Confidentiality limits this public documentation deliberately — "
                   "the live site tells the rest. To discuss a client portal for your business, message me on "
                   "LinkedIn or use the contact form."),
    "sections": [
        ("abstract", "Abstract", "fa-solid fa-file-lines",
         abstract("InsuranceNoww.com is a client-delivered insurance web portal built on WordPress and customized "
                  "into an operational tool: online service functionality, policy pipelines with visible stages, "
                  "lead acquisition triggers wired to a dynamic CRM/dashboard integration, and a maintainable base "
                  "the client&rsquo;s team operates without developer dependence. The live site runs at "
                  "insurancenoww.com; client confidentiality and an anti-bot challenge mean no internal screenshots "
                  "are published here.",
                  ["WordPress", "PHP", "Lead automation", "CRM integration", "Client delivery"])),
        ("introduction", "Introduction & Background", "fa-solid fa-circle-info",
         "<p>Insurance businesses lose customers in the gaps: enquiries arrive but are not captured; policy stages "
         "live in spreadsheets; follow-ups depend on memory. The client needed a web portal where every visitor "
         "action becomes a tracked lead and every policy moves through visible stages — delivered on a stack their "
         "team could operate.</p>"),
        ("problem", "Problem Statement", "fa-solid fa-triangle-exclamation",
         "<ul><li>Enquiries arrived without structure — leads died in inboxes.</li>"
         "<li>Policy status lived in spreadsheets invisible to the team.</li>"
         "<li>Follow-ups depended on memory rather than triggers.</li>"
         "<li>The client needed autonomy: configuration over code wherever possible.</li></ul>"),
        ("goals", "Objectives", "fa-solid fa-bullseye",
         "<ul><li>Online service functionality that converts visitors into enquiries.</li>"
         "<li>Policy pipelines with visible stages instead of spreadsheets.</li>"
         "<li>Lead acquisition triggers wired to a CRM/dashboard automatically.</li>"
         "<li>A maintainable WordPress base the client&rsquo;s team can operate.</li></ul>"),
        ("features", "System Features", "fa-solid fa-star",
         '<ul><li><strong>Online service flows</strong> — insurance services presented and actioned online.</li>'
         '<li><strong>Policy pipelines</strong> — stage-based tracking of policies.</li>'
         '<li><strong>Lead acquisition triggers</strong> — forms and events captured automatically.</li>'
         '<li><strong>CRM/dashboard integration</strong> — dynamic data flow into the client&rsquo;s system.</li>'
         '<li><strong>WordPress customization</strong> — tailored themes and functionality.</li></ul>'),
        ("architecture", "Methodology & Architecture", "fa-solid fa-sitemap",
         "<ul><li><strong>WordPress core</strong> with custom functionality for service flows.</li>"
         "<li><strong>Form/event layer</strong> producing structured lead events.</li>"
         "<li><strong>Integration layer</strong> forwarding leads into the CRM/dashboard dynamically.</li>"
         "<li><strong>Policy pipeline model</strong> mapping stages to records.</li></ul>"),
        ("tech", "Technology Stack", "fa-solid fa-layer-group", tech_chips(PROJ_BY_SLUG["insurance-noww"]["tech"])),
        ("responsibilities", "Role & Responsibilities", "fa-solid fa-user-gear",
         "<p>Client project delivery: development and customization of the WordPress portal, service configuration, "
         "pipeline and lead-trigger wiring, and CRM/dashboard integration. Details of internal business logic are "
         "respected as client-confidential.</p>"),
        ("challenges", "Development Challenges", "fa-solid fa-mountain",
         "<ul><li>Turning a content platform (WordPress) into an operational insurance tool.</li>"
         "<li>Reliable lead capture: a lost form submission is a lost customer.</li>"
         "<li>Keeping the client team able to operate the portal without developer dependence.</li></ul>"),
        ("solutions", "Solutions & Implementation", "fa-solid fa-lightbulb",
         "<ul><li><strong>Structured lead events</strong> from every enquiry surface, forwarded dynamically to the CRM/dashboard.</li>"
         "<li><strong>Pipeline stages</strong> modeled explicitly so policy status is always visible.</li>"
         "<li><strong>Operable customization:</strong> configuration over code wherever the client needs autonomy.</li></ul>"),
        ("screenshots", "Results & Evidence", "fa-solid fa-image",
         "<p><strong>Results.</strong> The portal runs live at insurancenoww.com. This case study deliberately shows "
         "no fabricated screenshots: the live site is protected by an anti-bot challenge and client content is "
         "confidential — the illustrative cover above is clearly labeled, and the honest choice is documented here "
         "in writing rather than faked. Visit the live site directly:</p>"
         '<a class="btn btn-primary" href="https://insurancenoww.com" target="_blank" rel="noopener">'
         '<i class="fa-solid fa-arrow-up-right-from-square" aria-hidden="true"></i> Open insurancenoww.com</a>'),
    ],
    "related": ["goldentree-erp", "personal-drive", "ki-inbox"],
}

# ============================================================ CHAT APP
p = PROJ_BY_SLUG["chat-app"]
CASES["chat-app"] = {
    "intro": "A full-duplex real-time chat application on Django Channels and WebSockets — rooms, presence, typing "
             "indicators and low-latency delivery.",
    "banner": banner_ill("chat-app", "Real-Time Multi-User Chat",
                         "Illustrative cover — internal application without public screenshots"),
    "conclusion": ("The chat application established the real-time foundations reused across later work — socket "
                   "lifecycle discipline, debounced presence events and room-scoped state. As an internal technical "
                   "build it stays private, documented honestly here. To add real-time features to your product, "
                   "reach out via the contact form."),
    "sections": [
        ("abstract", "Abstract", "fa-solid fa-file-lines",
         abstract("This case study documents a real-time multi-user chat application engineered on Django Channels "
                  "and WebSockets: messaging rooms with dynamic routing, typing indicators, active participant "
                  "presence tracking and low-latency full-duplex delivery. The project&rsquo;s engineering focus was "
                  "state correctness — presence bound to socket lifecycle, debounced typing events, and room-scoped "
                  "consumers — rather than a polling workaround. It is an internal application without public "
                  "deployment, so no screenshots are published.",
                  ["Django Channels", "WebSockets", "ASGI", "Presence", "Real-time"])),
        ("introduction", "Introduction & Background", "fa-solid fa-circle-info",
         "<p>HTTP-based chat hacks (polling) waste requests and feel sluggish. Real-time presence — who is online, "
         "who is typing — needs a persistent duplex channel with clean state management when users join, leave or "
         "lose connection mid-conversation. This project was built to master that layer properly.</p>"),
        ("problem", "Problem Statement", "fa-solid fa-triangle-exclamation",
         "<ul><li>Polling simulates real time at real cost: stale state and server waste.</li>"
         "<li>Presence must be truthful: dead connections must not count as active users.</li>"
         "<li>Typing indicators flicker unless their state is deliberately managed.</li>"
         "<li>Room switching must not drop socket state.</li></ul>"),
        ("goals", "Objectives", "fa-solid fa-bullseye",
         "<ul><li>True full-duplex messaging over WebSockets.</li>"
         "<li>Live presence: active participants visible per room.</li>"
         "<li>Typing indicators that reflect real state, not artifacts.</li>"
         "<li>Dynamic room routing without page reloads.</li>"
         "<li>Low-latency delivery even as participants scale.</li></ul>"),
        ("features", "System Features", "fa-solid fa-star",
         '<ul><li><strong>Messaging rooms</strong> with dynamic routing.</li>'
         '<li><strong>Typing indicators</strong> broadcast to participants.</li>'
         '<li><strong>Presence tracking</strong> — join/leave state per room.</li>'
         '<li><strong>Low-latency delivery</strong> over persistent WebSocket connections.</li>'
         '<li><strong>Django Channels</strong> async consumer architecture.</li></ul>'),
        ("architecture", "Methodology & Architecture", "fa-solid fa-sitemap",
         "<ul><li><strong>ASGI layer:</strong> Django Channels consumers per room.</li>"
         "<li><strong>Channel layer:</strong> group broadcasting for room-scoped events.</li>"
         "<li><strong>State model:</strong> connection-bound presence with cleanup on disconnect.</li>"
         "<li><strong>Frontend:</strong> JavaScript WebSocket client with reconnect logic.</li></ul>"),
        ("tech", "Technology Stack", "fa-solid fa-layer-group", tech_chips(PROJ_BY_SLUG["chat-app"]["tech"])),
        ("responsibilities", "Role & Responsibilities", "fa-solid fa-user-gear",
         "<p><strong>Sole engineer</strong>: consumer design, channel-layer topology, presence/typing state machines "
         "and the client-side WebSocket handling.</p>"),
        ("challenges", "Development Challenges", "fa-solid fa-mountain",
         "<ul><li>Presence accuracy: dead connections must not count as active users.</li>"
         "<li>Typing indicator noise: state must settle quickly without flickering.</li>"
         "<li>Room routing: joining/switching rooms without dropping socket state.</li></ul>"),
        ("solutions", "Solutions & Implementation", "fa-solid fa-lightbulb",
         "<ul><li><strong>Disconnect-driven presence:</strong> presence binds to socket lifecycle with timeout cleanup, so ghost users disappear.</li>"
         "<li><strong>Debounced typing events</strong> with explicit start/stop protocol messages.</li>"
         "<li><strong>URL-routed consumers:</strong> room identity in the socket path keeps state scoped per room.</li></ul>"),
        ("screenshots", "Results & Evidence", "fa-solid fa-image",
         "<p><strong>Results.</strong> The application delivers true full-duplex messaging with truthful presence "
         "and stable typing state. As an internal technical application it has no public deployment — the "
         "illustrative cover above is clearly labeled, and the architecture and behavior are documented honestly in "
         "the sections above rather than illustrated with invented images.</p>"),
    ],
    "related": ["ki-inbox", "personal-drive", "goldentree-erp"],
}

# ============================================================ EXCEL AI
p = PROJ_BY_SLUG["excel-ai"]
CASES["excel-ai"] = {
    "intro": "A data analytics platform on PythonAnywhere: upload Excel/CSV, get instant visual insights — with an "
             "AI-style plain-English querying workflow.",
    "banner": banner_ill("excel-ai", "Excel AI Analytics",
                         "Illustrative cover — launch post was text-only"),
    "conclusion": ("Excel AI Analytics turns the analyst's first hour — open file, clean, visualize, ask — into "
                   "minutes for non-engineers. Its deterministic query mapping keeps AI-style questioning "
                   "trustworthy. The platform is live on PythonAnywhere; to build an analytics tool for your data, "
                   "contact me via LinkedIn or the form."),
    "sections": [
        ("abstract", "Abstract", "fa-solid fa-file-lines",
         abstract("Excel AI Analytics is a data analytics platform launched on PythonAnywhere: users upload Excel or "
                  "CSV files and immediately gain visual insight. The platform performs dataset cleaning and "
                  "missing-value handling as first-class, user-visible steps; generates dataset-aware custom "
                  "visualizations; performs trend analysis; and offers an AI-style plain-English querying workflow "
                  "with deterministic, repeatable results. The launch announcement was text-only, so this study "
                  "publishes an honestly labeled illustrative cover rather than fabricated screenshots.",
                  ["Python", "Pandas", "Data cleaning", "Visualization", "Plain-English querying"])),
        ("introduction", "Introduction & Background", "fa-solid fa-circle-info",
         "<p>Spreadsheet data is everywhere; spreadsheet <em>understanding</em> is not. Business users with real "
         "datasets lack the tooling — and the Python skills — to clean, visualize and question their own data, so "
         "decisions run on eyeballed numbers. This platform exists to close that gap with zero setup.</p>"),
        ("problem", "Problem Statement", "fa-solid fa-triangle-exclamation",
         "<ul><li>Real-world spreadsheets are messy: merged cells, inconsistent types, gaps.</li>"
         "<li>Chart selection must be smart enough to be useful, simple enough to be trusted.</li>"
         "<li>Plain-English querying must produce defensible, deterministic results — not plausible guesses.</li></ul>"),
        ("goals", "Objectives", "fa-solid fa-bullseye",
         "<ul><li>Zero-setup analytics: upload a file, get insight immediately.</li>"
         "<li>Handle messy reality: cleaning and missing-value handling as first-class steps.</li>"
         "<li>Custom visualizations and trend analysis without code.</li>"
         "<li>Plain-English querying — ask the data a question, not a formula.</li></ul>"),
        ("features", "System Features", "fa-solid fa-star",
         '<ul><li><strong>Excel/CSV upload</strong> with instant parsing.</li>'
         '<li><strong>Dataset cleaning</strong> and missing-value handling.</li>'
         '<li><strong>Custom visualizations</strong> generated per dataset.</li>'
         '<li><strong>Trend analysis</strong> over time-series columns.</li>'
         '<li><strong>AI-style plain-English querying</strong> workflow.</li>'
         '<li><strong>Live on PythonAnywhere</strong> — accessible without installation.</li></ul>'),
        ("architecture", "Methodology & Architecture", "fa-solid fa-sitemap",
         "<ul><li><strong>Ingestion service:</strong> Excel/CSV parsing with schema detection.</li>"
         "<li><strong>Cleaning pipeline:</strong> missing-value strategies and normalization steps users can see and adjust.</li>"
         "<li><strong>Visualization engine:</strong> dataset-aware chart selection and rendering.</li>"
         "<li><strong>Query layer:</strong> plain-English questions mapped to structured, deterministic data operations.</li>"
         "<li><strong>Hosting:</strong> PythonAnywhere deployment.</li></ul>"),
        ("tech", "Technology Stack", "fa-solid fa-layer-group", tech_chips(PROJ_BY_SLUG["excel-ai"]["tech"])),
        ("responsibilities", "Role & Responsibilities", "fa-solid fa-user-gear",
         "<p><strong>Sole developer</strong>: product concept, analytics pipeline, visualization engine, querying "
         "workflow and the PythonAnywhere deployment. The public launch roadmap included documentation, dashboard "
         "upgrades, predictive analytics and P&amp;L reports.</p>"),
        ("challenges", "Development Challenges", "fa-solid fa-mountain",
         "<ul><li>Defensive parsing for real-world spreadsheet mess without hiding what was changed.</li>"
         "<li>Chart selection by column types and distributions that users can trust.</li>"
         "<li>Query mapping that keeps AI-style questioning deterministic and repeatable.</li></ul>"),
        ("solutions", "Solutions & Implementation", "fa-solid fa-lightbulb",
         "<ul><li><strong>Defensive parsing</strong> with explicit cleaning steps users can see and adjust.</li>"
         "<li><strong>Rule-based visualization matching</strong> by column types and distributions.</li>"
         "<li><strong>Deterministic query mapping:</strong> plain-English questions resolve to defined operations so results are repeatable.</li></ul>"),
        ("screenshots", "Results & Evidence", "fa-solid fa-image",
         "<p><strong>Results.</strong> The platform runs live on PythonAnywhere. The launch announcement was a "
         "text-only post, so no public screenshots exist — the illustrative cover above is clearly labeled rather "
         "than fabricated. Try it directly:</p>"
         '<a class="btn btn-primary" href="https://krishnaduaprofile.pythonanywhere.com" target="_blank" rel="noopener">'
         '<i class="fa-solid fa-arrow-up-right-from-square" aria-hidden="true"></i> Visit my PythonAnywhere profile site</a>'),
    ],
    "related": ["powerbi-dashboard", "ai-analytics-dashboard", "ledgerpro"],
}

# ============================================================ POWER BI
p = PROJ_BY_SLUG["powerbi-dashboard"]
CASES["powerbi-dashboard"] = {
    "intro": "Interactive sales analytics in Power BI — KPIs, slicers and country breakdowns — preceded by a full "
             "Figma UI design concept.",
    "banner": banner_img("../assets/images/projects/salesdash/01-figma-dashboard-design.jpg",
                         "Sales dashboard UI design concept (Figma)"),
    "conclusion": ("The project's method — design the questions before building the report — is its most reusable "
                   "result: the Figma concept locked navigation and priority, and every Power BI decision followed "
                   "from it. For analytics design and dashboard builds, reach me on LinkedIn or through the form."),
    "sections": [
        ("abstract", "Abstract", "fa-solid fa-file-lines",
         abstract("This case study documents a two-stage sales-analytics project: first, a design concept — an "
                  "interactive sales dashboard UI designed in Figma with navigation checkboxes (Profile / Sales / "
                  "Profit / Analysis), Direct/B2C/B2B insights and customer review cards; then the Power BI "
                  "implementation, “Krishna Sales Interactive Dashboard”, with date filters, category slicers "
                  "(Furniture / Office Supplies / Technology), Sales–Profit–Quantity KPIs, country breakdowns and "
                  "shipment analysis. The design-first methodology is the study's central finding.",
                  ["Power BI", "Figma", "KPI design", "Slicers", "Data modeling"])),
        ("introduction", "Introduction & Background", "fa-solid fa-circle-info",
         "<p>Sales data in spreadsheets answers nothing by itself: which categories drive profit, how regions "
         "compare, where shipments lag. Decision-makers need a dashboard that answers questions in clicks, not "
         "formulas — and the quality of those answers is decided long before the first DAX measure, at the design "
         "stage.</p>"),
        ("problem", "Problem Statement", "fa-solid fa-triangle-exclamation",
         "<ul><li>Reports built feature-first become cluttered and mistrusted.</li>"
         "<li>KPI definitions shift under slicing unless fixed early.</li>"
         "<li>Multiple interacting slicers can produce illegible states.</li></ul>"),
        ("goals", "Objectives", "fa-solid fa-bullseye",
         "<ul><li>Design-first: decide what the dashboard must answer before building it.</li>"
         "<li>KPI clarity: Sales, Profit and Quantity always visible.</li>"
         "<li>Interactivity: date ranges, category slicers (Furniture / Office Supplies / Technology), shipment filters.</li>"
         "<li>Geographic insight: country-level breakdowns.</li></ul>"),
        ("features", "System Features", "fa-solid fa-star",
         '<ul><li><strong>Date filters</strong> for period comparison.</li>'
         '<li><strong>Category slicers</strong> — Furniture / Office Supplies / Technology.</li>'
         '<li><strong>KPI cards</strong> — Sales, Profit, Quantity.</li>'
         '<li><strong>Country breakdowns</strong> for geographic performance.</li>'
         '<li><strong>Shipment filters</strong> — delivery mode analysis.</li>'
         '<li><strong>Figma design concept</strong> — profile/sales/profit/analysis navigation.</li></ul>'),
        ("architecture", "Methodology & Architecture", "fa-solid fa-sitemap",
         "<ul><li><strong>Data model:</strong> orders, categories, geography and shipment dimensions.</li>"
         "<li><strong>Measure layer:</strong> KPI calculations (Sales/Profit/Quantity) with filter context.</li>"
         "<li><strong>Report canvas:</strong> slicer-driven interactive pages per the Figma concept.</li></ul>"),
        ("tech", "Technology Stack", "fa-solid fa-layer-group", tech_chips(PROJ_BY_SLUG["powerbi-dashboard"]["tech"])),
        ("responsibilities", "Role & Responsibilities", "fa-solid fa-user-gear",
         "<p><strong>Sole analyst/designer</strong>: Figma UI concept, data modeling, Power BI report build and "
         "interactivity design.</p>"),
        ("challenges", "Development Challenges", "fa-solid fa-mountain",
         "<ul><li>Keeping the dashboard legible with multiple interacting slicers.</li>"
         "<li>Translating a design concept into Power BI&rsquo;s canvas model faithfully.</li>"
         "<li>Choosing KPI definitions that survive slicing (profit vs margin framing).</li></ul>"),
        ("solutions", "Solutions & Implementation", "fa-solid fa-lightbulb",
         "<ul><li><strong>Design-first workflow:</strong> the Figma concept locked navigation and priority before any DAX was written.</li>"
         "<li><strong>Slicer hierarchy:</strong> date → category → shipment order so filters compose predictably.</li>"
         "<li><strong>Consistent KPI cards</strong> visible on every page state, per the concept&rsquo;s navigation checkboxes.</li></ul>"),
        ("screenshots", "Results & Evidence", "fa-solid fa-image",
         "<p><strong>Results.</strong> The delivered dashboard answers the questions the concept set out to answer, "
         "with the Figma design preserved as evidence of the design-first process.</p>"
         + LB_HINT +
         shot_grid("salesdash", ["01-figma-dashboard-design.jpg"],
                   ["Sales dashboard UI design concept created in Figma — navigation checkboxes, Direct/B2C/B2B insights and review cards"])),
    ],
    "related": ["excel-ai", "erp-admin", "ai-analytics-dashboard"],
}

if __name__ == "__main__":
    for slug in ["goldentree-erp", "ledgerpro", "multiportal-hr", "erp-admin", "ki-inbox",
                 "ai-analytics-dashboard", "personal-drive", "call-crm", "insurance-noww",
                 "chat-app", "excel-ai", "powerbi-dashboard"]:
        case_page(slug)
    print("12 research-style case studies done")

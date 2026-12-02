#!/usr/bin/env python3
"""gen_all.py — regenerate the ENTIRE portfolio from the JSON data in one command.

Usage (from the repository root or anywhere):
    python generator/gen_all.py

Optional: set KD_SITE_ROOT to generate a different copy of the site.
Requires Python 3.8+; Pillow is needed only when a new project cover is generated.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("KD_SITE_ROOT") or os.path.abspath(os.path.join(HERE, ".."))
os.environ.setdefault("KD_SITE_ROOT", REPO)

STEPS = [
    ("part 1 — home, about, skills, experience", "gen_pages.py"),
    ("part 2 — projects, services, pricing, resume, certifications, blog, clients, contact, privacy", "gen_pages2.py"),
    ("case studies — 12 research-style pages", "gen_cases.py"),
    ("SEO — sitemap, robots, README, LICENSE, CONTENT-GUIDE", "gen_seo.py"),
]

def main():
    print("Site root: %s\n" % REPO)
    for label, script in STEPS:
        print("==> %s" % label)
        r = subprocess.run([sys.executable, os.path.join(HERE, script)])
        if r.returncode != 0:
            print("\nFAILED at step: %s (%s)" % (label, script))
            sys.exit(r.returncode)
    print("\nAll done ✅ — open index.html or push to GitHub Pages.")

if __name__ == "__main__":
    main()

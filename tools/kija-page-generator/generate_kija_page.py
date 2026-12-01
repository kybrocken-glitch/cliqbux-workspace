#!/usr/bin/env python3
"""Generate a custom Kija landing page per restaurant.

Usage:
  python3 generate_kija_page.py data.json [more.json ...]
  python3 generate_kija_page.py --batch restaurants.json   (a JSON list)

Each record needs: restaurant, first_name, city, cuisine, score,
lowest_category, failed_checks (list of {title, text}), token.
Output: kija-<slug>-<token>.html in ./examples/ (or --out DIR).
The page books Kiel via BOOKING_URL below.
"""
import json, re, sys, os, secrets

BOOKING_URL = "https://calendly.com/kiel-2/fill-my-classes"
BOOKING_EMBED_URL = BOOKING_URL + "?embed_type=Inline"
HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = open(os.path.join(HERE, "template.html")).read()

def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")

def render(rec):
    fails = "\n        ".join(
        f'<div class="fail"><b>{c["title"]}.</b> {c["text"]}</div>' for c in rec["failed_checks"]
    )
    html = TEMPLATE
    for key, val in {
        "{{RESTAURANT}}": rec["restaurant"],
        "{{FIRST_NAME}}": rec["first_name"],
        "{{CITY}}": rec["city"],
        "{{CUISINE}}": rec["cuisine"],
        "{{SCORE}}": str(rec["score"]),
        "{{LOWEST_CATEGORY}}": rec["lowest_category"],
        "{{FAILED_CHECKS}}": fails,
        "{{BOOKING_URL}}": BOOKING_URL,
        "{{BOOKING_EMBED_URL}}": BOOKING_EMBED_URL,
    }.items():
        html = html.replace(key, val)
    leftover = re.findall(r"\{\{[A-Z_]+\}\}", html)
    if leftover:
        raise ValueError(f"Unfilled placeholders: {leftover}")
    if "—" in html:
        raise ValueError("Em dash found, not allowed")
    return html

def main(argv):
    out = os.path.join(HERE, "examples")
    records = []
    args = [a for a in argv if not a.startswith("--")]
    if "--batch" in argv:
        records = json.load(open(args[0]))
    else:
        for path in args:
            data = json.load(open(path))
            records.extend(data if isinstance(data, list) else [data])
    for rec in records:
        rec.setdefault("token", secrets.token_urlsafe(9))
        path = os.path.join(out, f'kija-{slug(rec["restaurant"])}-{rec["token"]}.html')
        open(path, "w").write(render(rec))
        print(path)

if __name__ == "__main__":
    main(sys.argv[1:])

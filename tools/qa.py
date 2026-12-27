# QA: link integrity, SEO carry-over, dash policy, kept-content spot checks.
import io, os, re, json, glob

SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site")
pages = glob.glob(os.path.join(SITE, "**", "index.html"), recursive=True) + [os.path.join(SITE, "404.html")]
errors, notes = [], []

VERBATIM = {os.path.join(SITE, "record", "index.html"),
            os.path.join(SITE, "record", "longfin-statement", "index.html")}

for p in pages:
    html = io.open(p, encoding="utf-8").read()
    rel = os.path.relpath(p, SITE)
    # internal links and images resolve
    for m in re.findall(r'(?:href|src)="(/[^"]*)"', html):
        path = m.split("#")[0].split("?")[0]
        if not path or path == "/":
            continue
        fs = os.path.join(SITE, *path.strip("/").split("/"))
        ok = os.path.isfile(fs) or os.path.isfile(os.path.join(fs, "index.html"))
        if not ok:
            errors.append(f"{rel}: broken internal ref {m}")
    # dash policy (text content only, entities included), skip verbatim pages
    if p not in VERBATIM:
        body = re.sub(r"<script.*?</script>", "", html, flags=re.S)
        for pat in ["\u2014", "\u2013", "&mdash;", "&ndash;", " - "]:
            for hit in re.findall(r".{30}" + re.escape(pat) + r".{30}", body):
                errors.append(f"{rel}: dash '{pat}' ...{hit.strip()}...")
    # required head bits
    for tag in ['name="description"', 'rel="canonical"', 'application/ld+json', 'name="keywords"']:
        if tag not in html:
            errors.append(f"{rel}: missing {tag}")
    # json-ld parses
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S):
        try:
            json.loads(m)
        except Exception as e:
            errors.append(f"{rel}: JSON-LD invalid: {e}")

# canonicals on the mirror pages
rec = io.open(os.path.join(SITE, "record", "index.html"), encoding="utf-8").read()
lf = io.open(os.path.join(SITE, "record", "longfin-statement", "index.html"), encoding="utf-8").read()
assert 'href="https://andyaltahawi.com/record/"' in rec, "record canonical wrong"
assert 'href="https://andyaltahawi.com/record/longfin-statement/"' in lf, "longfin canonical wrong"

# all 15 gallery photos appear on /gallery/, portrait on /about/
gal = io.open(os.path.join(SITE, "gallery", "index.html"), encoding="utf-8").read()
imgs = sorted(os.listdir(os.path.join(SITE, "img", "gallery")))
for f in imgs:
    if f not in gal:
        errors.append(f"gallery page missing {f}")
about = io.open(os.path.join(SITE, "about", "index.html"), encoding="utf-8").read()
if "andy-altahawi-portrait.jpg" not in about:
    errors.append("about page missing portrait")

# kept facts spot checks across the site
alltext = " ".join(io.open(p, encoding="utf-8").read() for p in pages)
for fact in ["1988", "1994 to 1998", "CRD #46684", "University of Szeged", "Cairo University Law School",
             "Hardwick", "info@directlylisted.com", "wa.me/19495292500", "S7-2026-20", "4-913",
             "S7-2026-25", "S7-2026-27", "brokercheck.finra.org/firm/summary/46684",
             "Important message:", "issuer-driven", "issuer-directed",
             "google22e8f855b2546f59"]:
    where = alltext if fact != "google22e8f855b2546f59" else str(os.listdir(SITE))
    if fact not in where:
        errors.append(f"kept fact missing: {fact}")

# sitemap.xml lists all 12 URLs; robots points at it
sm = io.open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
for u in ["", "about/", "global-co-counsel/", "for-law-firms/", "direct-exchange-listings/",
          "regulation-a-offerings/", "record/", "record/longfin-statement/", "sec-comments/",
          "gallery/", "sitemap/", "contact/"]:
    if f"<loc>https://andyaltahawilaw.com/{u}</loc>" not in sm:
        errors.append(f"sitemap.xml missing /{u}")
rb = io.open(os.path.join(SITE, "robots.txt"), encoding="utf-8").read()
assert "Sitemap: https://andyaltahawilaw.com/sitemap.xml" in rb

print(f"pages checked: {len(pages)}")
if errors:
    print("PROBLEMS:")
    for e in errors:
        print(" -", e)
else:
    print("QA clean: links, SEO heads, canonicals, gallery, kept facts, sitemap, dash policy")

# Builds the inner pages of andyaltahawilaw.com from content/*.html.
# The home page (site/index.html) is hand-written and not touched here.
import io, json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
CONTENT = os.path.join(ROOT, "content")
DOMAIN = "https://andyaltahawilaw.com"
YEAR = datetime.date.today().year

KEYWORDS = [k for k in io.open(os.path.join(ROOT, "tools", "keywords.txt"), encoding="utf-8").read().splitlines() if k and k != "ABSPATH"]
KEYWORDS += ["issuer-driven offerings", "issuer-directed offerings", "issuer-driven Regulation A+ offering"]
KW = ", ".join(KEYWORDS)

WA = "https://wa.me/19495292500?text=Hello%20Mr.%20Altahawi%2C%20I%20would%20like%20to%20discuss%20a%20cross-border%20matter."

LOGO = '<svg width="44" height="44" viewBox="0 0 44 44" aria-hidden="true"><rect width="44" height="44" style="fill:var(--color-ink)"/><rect x="3.5" y="3.5" width="37" height="37" style="fill:none;stroke:var(--color-gold)" stroke-width="1"/><text x="22" y="26" text-anchor="middle" font-size="17" style="font-family:var(--font-display);fill:var(--color-paper)">A</text><text x="22" y="37" text-anchor="middle" font-size="10" style="font-family:var(--font-display);fill:var(--color-accent)">&sect;</text></svg>'

def nav(slug):
    links = [
        ("/global-co-counsel/", "The practice"),
        ("/for-law-firms/", "For law firms"),
        ("/direct-exchange-listings/", "Direct listings"),
        ("/regulation-a-offerings/", "Offerings"),
        ("/about/", "About"),
        ("/record/", "Record"),
    ]
    out = []
    for href, label in links:
        cur = ' aria-current="page"' if href.strip("/") == slug else ""
        out.append(f'\t\t\t<a href="{href}"{cur}>{label}</a>')
    menu = [
        ("/global-co-counsel/", "The co-counsel practice"), ("/for-law-firms/", "For law firms"),
        ("/direct-exchange-listings/", "Direct listings"), ("/regulation-a-offerings/", "Offerings"),
        ("/about/", "About"), ("/record/", "Record"), ("/sec-comments/", "SEC comments"),
        ("/gallery/", "Gallery"), ("/contact/", "Contact"),
    ]
    menu_html = "\n".join(f'\t\t\t\t<a href="{h}">{l}</a>' for h, l in menu)
    return f'''<nav class="site-nav" aria-label="Main">
\t<div class="container">
\t\t<a class="brand" href="/" aria-label="Andy Altahawi Law, home">
\t\t\t{LOGO}
\t\t\t<span class="brand-name">Andy Altahawi<small>Global co-counsel law practice</small></span>
\t\t</a>
\t\t<div class="nav-links">
{chr(10).join(out)}
\t\t</div>
\t\t<a class="nav-contact" href="mailto:info@directlylisted.com">info@directlylisted.com</a>
\t\t<details class="nav-menu">
\t\t\t<summary aria-label="All pages">Menu</summary>
\t\t\t<div class="nav-menu-panel">
{menu_html}
\t\t\t</div>
\t\t</details>
\t</div>
</nav>'''

FOOTER = f'''<footer class="site-footer">
\t<div class="container">
\t\t<div class="footer-grid">
\t\t\t<p class="footer-statement">Admitted counsel in every seat, one coordinated team.</p>
\t\t\t<div class="footer-cols">
\t\t\t\t<div>
\t\t\t\t\t<h3>Practice</h3>
\t\t\t\t\t<ul>
\t\t\t\t\t\t<li><a href="/global-co-counsel/">Global co-counsel practice</a></li>
\t\t\t\t\t\t<li><a href="/for-law-firms/">For law firms</a></li>
\t\t\t\t\t\t<li><a href="/direct-exchange-listings/">Direct exchange listings</a></li>
\t\t\t\t\t\t<li><a href="/regulation-a-offerings/">Regulation A+ &amp; offerings</a></li>
\t\t\t\t\t</ul>
\t\t\t\t</div>
\t\t\t\t<div>
\t\t\t\t\t<h3>Counsel</h3>
\t\t\t\t\t<ul>
\t\t\t\t\t\t<li><a href="/about/">About</a></li>
\t\t\t\t\t\t<li><a href="/record/">Record &amp; regulatory history</a></li>
\t\t\t\t\t\t<li><a href="/sec-comments/">Public SEC comments</a></li>
\t\t\t\t\t\t<li><a href="/gallery/">Gallery</a></li>
\t\t\t\t\t\t<li><a href="/sitemap/">Sitemap</a></li>
\t\t\t\t\t</ul>
\t\t\t\t</div>
\t\t\t\t<div>
\t\t\t\t\t<h3>Contact</h3>
\t\t\t\t\t<ul>
\t\t\t\t\t\t<li><a href="/contact/">Contact the practice</a></li>
\t\t\t\t\t\t<li><a href="mailto:info@directlylisted.com">info@directlylisted.com</a></li>
\t\t\t\t\t\t<li><a href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949-529-2500</a></li>
\t\t\t\t\t\t<li><a href="https://www.directlylisted.com">directlylisted.com</a></li>
\t\t\t\t\t\t<li><a href="https://andyaltahawi.com">andyaltahawi.com</a></li>
\t\t\t\t\t</ul>
\t\t\t\t</div>
\t\t\t</div>
\t\t</div>
\t\t<p class="footer-about">The global co-counsel law practice of Andy Altahawi, an international attorney admitted to the bar in 1988, co-counseling with U.S.-admitted, European, and other cross-border attorneys on capital markets and legal matters, alongside listing advisory for direct exchange listings on NASDAQ and NYSE.</p>
\t\t<p class="footer-disclaimer"><strong>Important message:</strong> Andy Altahawi is an international non-U.S. attorney and capital markets consultant. Neither he nor Adamson Brothers Corp. is a registered broker-dealer, investment adviser or funding portal. Matters requiring U.S. legal advice or legal opinions are handled by U.S.-admitted counsel. Nothing on this website constitutes legal, investment, or tax advice, an offer to sell securities, or a solicitation of an offer to buy securities. Visitors should consult their own qualified advisors before acting on any information presented here.</p>
\t\t<div class="footer-copy">
\t\t\t<ul class="facts"><li>&copy; {YEAR} Andy Altahawi</li><li>Adamson Brothers Corp.</li><li>All rights reserved</li></ul>
\t\t\t<ul class="facts"><li><a href="/gallery/">Gallery</a></li><li><a href="/sitemap/">Sitemap</a></li><li><a href="/record/">Regulatory history</a></li></ul>
\t\t</div>
\t</div>
</footer>

<div class="float-actions">
\t<a class="float-btn" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp +1 949-529-2500" title="WhatsApp +1 949-529-2500">
\t\t<svg viewBox="0 0 32 32" width="28" height="28" fill="currentColor" aria-hidden="true"><path d="M16.004 3.2c-7.06 0-12.8 5.74-12.8 12.8 0 2.26.59 4.46 1.71 6.4L3.2 28.8l6.58-1.67a12.74 12.74 0 0 0 6.22 1.6h.01c7.06 0 12.79-5.74 12.79-12.8 0-3.42-1.33-6.63-3.75-9.05a12.72 12.72 0 0 0-9.05-3.68zm0 23.36h-.01a10.6 10.6 0 0 1-5.4-1.48l-.39-.23-4.02 1.02 1.07-3.92-.25-.4a10.55 10.55 0 0 1-1.63-5.65c0-5.86 4.77-10.63 10.64-10.63 2.84 0 5.51 1.11 7.52 3.12a10.57 10.57 0 0 1 3.11 7.52c0 5.87-4.77 10.65-10.64 10.65zm5.83-7.97c-.32-.16-1.89-.93-2.18-1.04-.29-.11-.5-.16-.72.16-.21.32-.82 1.04-1.01 1.25-.19.21-.37.24-.69.08-.32-.16-1.35-.5-2.57-1.59-.95-.85-1.59-1.9-1.78-2.22-.19-.32-.02-.49.14-.65.14-.14.32-.37.48-.56.16-.19.21-.32.32-.53.11-.21.05-.4-.03-.56-.08-.16-.72-1.73-.98-2.37-.26-.62-.52-.54-.72-.55l-.61-.01c-.21 0-.56.08-.85.4-.29.32-1.12 1.09-1.12 2.66 0 1.57 1.14 3.08 1.3 3.29.16.21 2.25 3.44 5.45 4.82.76.33 1.36.53 1.82.67.77.24 1.46.21 2.01.13.61-.09 1.89-.77 2.16-1.52.27-.75.27-1.38.19-1.52-.08-.13-.29-.21-.61-.37z"/></svg>
\t</a>
</div>'''

JSONLD = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "WebSite", "@id": f"{DOMAIN}/#website", "url": f"{DOMAIN}/",
         "name": "Andy Altahawi | Global Co-Counsel Law Practice", "keywords": KW},
        {"@type": "Person", "@id": "https://andyaltahawi.com/#andy-altahawi", "name": "Andy Altahawi",
         "jobTitle": "International Attorney (non-U.S.), Global Co-Counsel, Listing Advisor",
         "worksFor": {"@type": "Organization", "name": "Adamson Brothers Corp.",
                      "address": {"@type": "PostalAddress", "streetAddress": "1621 Central Avenue", "addressLocality": "Cheyenne", "addressRegion": "WY", "postalCode": "82001", "addressCountry": "US"}},
         "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Cairo University Law School"},
                      {"@type": "CollegeOrUniversity", "name": "University of Szeged"}],
         "knowsAbout": ["cross-border legal practice", "co-counsel with U.S.-admitted attorneys",
                        "co-counsel with European law firms", "cross-border corporate structuring",
                        "international commercial arbitration", "NASDAQ direct listing", "NYSE direct listing",
                        "Direct exchange listing", "Regulation A+ offerings", "Issuer-driven offerings",
                        "Mini-IPO", "Going public without an IPO", "Regulation D", "Regulation S",
                        "S-1 registration", "foreign issuer U.S. listings"],
         "url": f"{DOMAIN}/about/", "sameAs": ["https://www.linkedin.com/company/directly-listed"]},
        {"@type": "LegalService", "@id": f"{DOMAIN}/#service",
         "name": "Andy Altahawi | Global Co-Counsel Law Practice & Capital Markets Advisory",
         "description": "Global co-counsel law practice of an international non-U.S. attorney: coordinated co-counsel with U.S.-admitted, European, and other cross-border attorneys on capital markets and legal matters, alongside listing advisory for NASDAQ and NYSE direct exchange listings.",
         "url": f"{DOMAIN}/", "email": "info@directlylisted.com", "telephone": "+1-949-529-2500",
         "founder": {"@id": "https://andyaltahawi.com/#andy-altahawi"},
         "areaServed": [{"@type": "Country", "name": "United States"}, {"@type": "Country", "name": "United Kingdom"},
                        "Europe", "Middle East", "North Africa", "Asia-Pacific", "Worldwide"],
         "serviceType": ["Global Co-Counsel Practice", "Co-Counsel with U.S.-Admitted Attorneys",
                         "Co-Counsel to Law Firms", "Cross-Border Capital Markets",
                         "International Commercial Arbitration", "Cross-Border Corporate Structuring",
                         "Direct NASDAQ Listings", "Direct NYSE Listings", "Issuer-Driven Regulation A+ Offerings",
                         "Regulation A+ (Mini-IPO) Offerings", "Issuer-Directed Offerings",
                         "S-1 Registration Support", "Listing Readiness Assessment"]},
    ],
}
JSONLD_TAG = '<script type="application/ld+json">' + json.dumps(JSONLD, ensure_ascii=False) + "</script>"

def head(title, desc, canonical, url):
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{KW}">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Yeseva+One&family=Archivo:wght@400;500;600&family=Archivo+Narrow:wght@600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Andy Altahawi | Global Co-Counsel Law Practice">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
{JSONLD_TAG}'''

def page(slug, title, desc, h1, facts, lead, body, canonical=None, aside=None, wide=False, scripts=""):
    url = f"{DOMAIN}/{slug}/" if slug else f"{DOMAIN}/"
    canonical = canonical or url
    facts_html = ""
    if facts:
        facts_html = '\n\t\t<ul class="facts">' + "".join(f"<li>{f}</li>" for f in facts) + "</ul>"
    lead_html = f'\n\t\t<p class="lead">{lead}</p>' if lead else ""
    if aside:
        body_html = f'''<div class="container entry-grid">
\t<div class="entry">
{body}
\t</div>
\t<aside class="entry-aside">
{aside}
\t</aside>
</div>'''
    elif wide:
        body_html = f'<div class="container">\n{body}\n</div>'
    else:
        body_html = f'<div class="container"><div class="entry" style="max-width:52rem">\n{body}\n</div></div>'
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
{head(title, desc, canonical, url)}
</head>
<body>

{nav(slug)}

<header class="page-head">
\t<div class="container">{facts_html}
\t\t<h1>{h1}</h1>{lead_html}
\t</div>
</header>

<main class="page-body">
{body_html}
</main>

{FOOTER}
{scripts}
</body>
</html>
'''
    out_dir = os.path.join(SITE, *slug.split("/"))
    os.makedirs(out_dir, exist_ok=True)
    io.open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8", newline="\n").write(doc)
    print("built", slug or "(home)")

def content_of(name):
    return io.open(os.path.join(CONTENT, name), encoding="utf-8").read().strip()

def photo(src, alt, w, h, caption=None):
    cap = f"\n\t<figcaption>{caption}</figcaption>" if caption else ""
    return f'<figure class="photo">\n\t<img src="{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy">{cap}\n</figure>'

GALLERY = [
    ("andy-altahawi-nyse-opening-bell.jpg", 1400, 933, "Andy Altahawi, NYSE opening bell", "Andy Altahawi at the New York Stock Exchange opening bell, the moment every listing engagement works toward."),
    ("andy-altahawi-boardroom-portrait.jpg", 933, 1400, "Andy Altahawi, boardroom portrait", "Andy Altahawi in the boardroom. Four decades across international law and the U.S. capital markets."),
    ("andy-altahawi-conference-room.jpg", 933, 1400, "Andy Altahawi, in conference", "Andy Altahawi leading a listing-readiness session: exchange qualification, governance, and timeline, planned deal by deal."),
    ("andy-altahawi-wall-street.jpg", 1290, 1400, "Andy Altahawi, Wall Street", "Andy Altahawi on Wall Street outside the New York Stock Exchange, where his U.S. capital markets career began in 1994."),
    ("andy-altahawi-nasdaq-marketsite.jpg", 1290, 1400, "Andy Altahawi, NASDAQ MarketSite", "Andy Altahawi at the NASDAQ MarketSite in Times Square, the destination for many issuer clients of the practice."),
    ("andy-altahawi-nyse-office.jpg", 1290, 1400, "Andy Altahawi, above the Exchange", "Andy Altahawi in conference overlooking the New York Stock Exchange facade on Broad Street."),
    ("andy-altahawi-exchange-wall.jpg", 933, 1400, "Andy Altahawi, welcoming issuers", "Andy Altahawi in the NASDAQ boardroom above Times Square, welcoming founders exploring the path to a U.S. listing."),
    ("andy-altahawi-nasdaq-office.jpg", 1160, 1400, "Andy Altahawi, at work above Times Square", "Andy Altahawi working above the NASDAQ MarketSite: filings, listing applications, and issuer files in motion."),
    ("andy-altahawi-executive-desk.jpg", 933, 1400, "Andy Altahawi, Manhattan evening", "Andy Altahawi at his desk against the Manhattan skyline, the working end of a practice that spans time zones."),
    ("andy-altahawi-dubai-nasdaq.jpg", 933, 1400, "Andy Altahawi, cross-border desk, Dubai", "Andy Altahawi at the Dubai desk, structuring international companies for NASDAQ and NYSE listings in co-counsel with admitted attorneys in every jurisdiction."),
    ("andy-altahawi-dubai-office.jpg", 933, 1400, "Andy Altahawi, Dubai office", "Andy Altahawi in Dubai, with the Burj Khalifa behind him. Cross-border issuers are a particular focus of the practice."),
    ("andy-altahawi-dubai-cafe.jpg", 933, 1400, "Andy Altahawi, Downtown Dubai", "Andy Altahawi in Downtown Dubai, between meetings with Gulf-region issuers."),
    ("andy-altahawi-wall-street-walk.jpg", 933, 1400, "Andy Altahawi, on Wall Street", "Andy Altahawi on Wall Street, a few steps from the Exchange."),
    ("andy-altahawi-central-park.jpg", 1290, 1400, "Andy Altahawi, Central Park", "Andy Altahawi in Central Park, against the Midtown skyline."),
    ("andy-altahawi-central-park-autumn.jpg", 933, 1400, "Andy Altahawi, autumn in the park", "Andy Altahawi walking Central Park in autumn. New York, home base of the practice."),
]

def build_inner_pages():
    page("about",
         "About Andy Altahawi | International Attorney and Capital Markets Advisor",
         "About Andy Altahawi: international attorney (Cairo University Law School 1986, bar admission 1988), Ph.D. in Finance (University of Szeged), SVP of Investment Banking at Prudential Securities (1994 to 1998), founder of Adamson Brothers (SEC/FINRA broker-dealer, CRD #46684, 1998 to 2007). Global co-counsel with U.S.-admitted attorneys.",
         "About Andy Altahawi",
         ["International attorney", "Admitted to the bar 1988", "Global co-counsel", "Capital markets"],
         None, content_of("about.html"),
         aside=photo("/img/andy-altahawi-portrait.jpg", "Andy Altahawi, international attorney and capital markets advisor, in his New York office", 1106, 1200, "Andy Altahawi, New York")
               + '\n<div class="well"><h3>The record, published</h3><p>The professional and regulatory record, from the primary sources, is published in one place.</p><p><a href="/record/">Record &amp; regulatory history</a></p></div>')

    page("global-co-counsel",
         "The Global Co-Counsel Practice | Andy Altahawi",
         "The global co-counsel practice of Andy Altahawi: one counsel coordinating cross-border matters alongside U.S.-admitted, European, Middle Eastern, and Asian attorneys. Capital markets, corporate structuring, international arbitration, and governance across every jurisdiction a transaction touches.",
         "The global co-counsel practice",
         ["One matter", "Several legal systems", "Admitted counsel in every seat"],
         None, content_of("global-co-counsel.html"),
         aside=photo("/img/gallery/andy-altahawi-dubai-nasdaq.jpg", "Andy Altahawi at the Dubai desk, structuring international companies for U.S. listings", 933, 1400, "The cross-border desk, Dubai")
               + '\n<div class="well"><h3>For law firms</h3><p>Co-counsel engagements are conflicts-checked, discreet, and scoped in writing.</p><p><a href="/for-law-firms/">How firm engagements work</a></p></div>')

    page("for-law-firms",
         "For Law Firms: Co-Counsel Engagements | Andy Altahawi",
         "Co-counsel engagements for U.S., European, and international law firms: U.S. listing strategy inside foreign mandates, MENA corporate and arbitration matters, cross-border structuring, and capital markets perspective. Conflicts-checked, discreet, scoped in writing.",
         "For law firms: co-counsel engagements",
         ["U.S., European &amp; international firms", "Discrete, conflict-checked engagements"],
         None, content_of("for-law-firms.html"),
         aside=photo("/img/gallery/andy-altahawi-conference-room.jpg", "Andy Altahawi leading a listing-readiness session", 933, 1400, "A listing-readiness session")
               + '\n<div class="well"><h3>Open a conflicts check</h3><p>Describe the matter&rsquo;s jurisdictions and posture. Conflicts are checked before any substance is discussed.</p><p><a href="mailto:info@directlylisted.com">info@directlylisted.com</a></p></div>')

    page("direct-exchange-listings",
         "Direct Exchange Listings: NASDAQ &amp; NYSE | Andy Altahawi",
         "Direct exchange listings on NASDAQ and NYSE: going public without an IPO. Market-set pricing, no lock-up, no underwriting discount. NASDAQ and NYSE direct listing requirements, uplistings from OTC markets, and the cross-border structuring behind an international issuer's U.S. listing.",
         "Direct exchange listings: NASDAQ &amp; NYSE",
         ["Going public without an IPO"],
         None, content_of("direct-exchange-listings.html"),
         aside=photo("/img/gallery/andy-altahawi-nasdaq-marketsite.jpg", "Andy Altahawi at the NASDAQ MarketSite in Times Square", 1290, 1400, "The NASDAQ MarketSite, Times Square")
               + '\n<div class="well"><h3>Pair a raise with the listing</h3><p>Where new capital is part of the plan, the listing pairs with an issuer-driven Regulation A+ or S-1 offering.</p><p><a href="/regulation-a-offerings/">Regulation A+ &amp; offerings</a></p></div>')

    page("regulation-a-offerings",
         "Regulation A+ &amp; Cross-Border Offerings | Andy Altahawi",
         "Issuer-driven Regulation A+ Tier 2 offerings up to $75 million, the JOBS Act mini-IPO. Testing the waters, Form 1-A, SEC qualification, and pairing an issuer-directed public raise with a NASDAQ or NYSE listing. Plus S-1, Reg D 506(b)/506(c), and Reg S offshore tracks for cross-border issuers.",
         "Regulation A+ &amp; cross-border offerings",
         ["The JOBS Act &ldquo;mini-IPO&rdquo;", "Issuer-driven offerings", "The offering toolkit"],
         None, content_of("regulation-a-offerings.html"),
         aside=photo("/img/gallery/andy-altahawi-exchange-wall.jpg", "Andy Altahawi in the NASDAQ boardroom above Times Square", 933, 1400, "The NASDAQ boardroom, Times Square")
               + '\n<div class="well"><h3>Candid limits, first</h3><p>The first conversation in every engagement is whether this path fits. The answer is sometimes no.</p><p><a href="/contact/">Discuss an offering plan</a></p></div>')

    page("record",
         "Record and Regulatory History | Andy Altahawi",
         "Record and Regulatory History of Andy Altahawi: the four-decade career record with primary sources, maintained on his official website andyaltahawi.com.",
         "Record and Regulatory History",
         None, None, content_of("record.html"),
         canonical="https://andyaltahawi.com/record/")

    page("record/longfin-statement",
         "The Longfin Matter — Statement | Andy Altahawi",
         "Mr. Altahawi's statement concerning the Longfin matter is published on his official website, andyaltahawi.com.",
         "The Longfin Matter — Statement",
         None, None, content_of("longfin-statement.html"),
         canonical="https://andyaltahawi.com/record/longfin-statement/")

    page("sec-comments",
         "Andy Altahawi Public SEC Comments on Certain Regulations in the Public Discourse",
         "Andy Altahawi's public comment letters to the U.S. Securities and Exchange Commission: Regulation NMS trade-through rule (S7-2026-20), the 24-hour trading roundtable (4-913), electronic delivery (S7-2026-25), and Regulation Crypto Assets (S7-2026-27), with links to each letter (PDF) in the SEC's public files.",
         "Public SEC comments on regulations in the public discourse",
         ["Public comment letters", "U.S. Securities and Exchange Commission"],
         None, content_of("sec-comments.html"))

    figs = "\n".join(
        f'''\t<figure class="photo">
\t\t<img src="/img/gallery/{f}" alt="{alt}" width="{w}" height="{h}" loading="lazy">
\t\t<figcaption><h3>{alt}</h3>{desc}</figcaption>
\t</figure>''' for f, w, h, alt, desc in GALLERY)
    page("gallery",
         "Gallery | Andy Altahawi",
         "Photo gallery of Andy Altahawi, international attorney and capital markets advisor: at the NYSE and NASDAQ, on Wall Street, in Dubai, and across the jurisdictions the global co-counsel practice serves.",
         "Gallery",
         None,
         "Photographs of Andy Altahawi: in New York, at the exchanges, and across the jurisdictions the practice serves.",
         f'<div class="gallery-grid">\n{figs}\n</div>', wide=True)

    entries = [
        ("/", "Home", "The practice at a glance"),
        ("/global-co-counsel/", "The global co-counsel practice", "The flagship page"),
        ("/for-law-firms/", "For law firms", "Co-counsel engagements"),
        ("/direct-exchange-listings/", "Direct exchange listings", "NASDAQ &amp; NYSE"),
        ("/regulation-a-offerings/", "Regulation A+ &amp; offerings", "Issuer-driven offerings"),
        ("/about/", "About Andy Altahawi", "The biography"),
        ("/record/", "Record &amp; regulatory history", "Primary sources"),
        ("/record/longfin-statement/", "The Longfin matter: statement", "Published at andyaltahawi.com"),
        ("/sec-comments/", "Public SEC comments", "Comment letters, as PDFs"),
        ("/gallery/", "Gallery", "15 photographs"),
        ("/contact/", "Contact", "Confidential, without obligation"),
        ("/sitemap/", "Sitemap", "This page"),
    ]
    items = "\n".join(
        f'\t<li{" class=" + chr(34) + "sub" + chr(34) if href == "/record/longfin-statement/" else ""}><a href="{href}">{label}<small>{note}</small></a></li>'
        for href, label, note in entries)
    page("sitemap",
         "Sitemap | Andy Altahawi",
         "Sitemap of andyaltahawilaw.com: every page of the global co-counsel law practice of Andy Altahawi, in one place.",
         "Sitemap",
         None,
         "Every page on andyaltahawilaw.com, in one place.",
         f'<ul class="sitemap-list">\n{items}\n</ul>', wide=True)

    contact_body = f'''<div class="contact-grid">
\t<div class="contact-form">
\t\t<h2 class="visually-hidden">Send a message</h2>
\t\t<form id="contact-form" method="post" action="#">
\t\t\t<div class="row">
\t\t\t\t<div>
\t\t\t\t\t<label for="aa-first">First name *<input id="aa-first" type="text" name="first" required autocomplete="given-name"></label>
\t\t\t\t</div>
\t\t\t\t<div>
\t\t\t\t\t<label for="aa-last">Last name<input id="aa-last" type="text" name="last" autocomplete="family-name"></label>
\t\t\t\t</div>
\t\t\t</div>
\t\t\t<div class="row">
\t\t\t\t<div>
\t\t\t\t\t<label for="aa-email">Email *<input id="aa-email" type="email" name="email" required autocomplete="email"></label>
\t\t\t\t</div>
\t\t\t\t<div>
\t\t\t\t\t<label for="aa-phone">Phone / WhatsApp<input id="aa-phone" type="tel" name="phone" autocomplete="tel"></label>
\t\t\t\t</div>
\t\t\t</div>
\t\t\t<label for="aa-message">How can we help? *<textarea id="aa-message" name="message" required></textarea></label>
\t\t\t<button type="submit" class="btn">Send the message</button>
\t\t\t<p class="form-note">Sending opens your email app with the message addressed to info@directlylisted.com. Nothing is stored on this site.</p>
\t\t</form>
\t</div>
\t<aside class="contact-aside">
\t\t<div class="well">
\t\t\t<h3>Direct lines</h3>
\t\t\t<p>Email: <a href="mailto:info@directlylisted.com">info@directlylisted.com</a><br>
\t\t\tWhatsApp: <a href="{WA}" target="_blank" rel="noopener">+1 949-529-2500</a></p>
\t\t</div>
\t\t<div class="well">
\t\t\t<h3>For companies</h3>
\t\t\t<p>A sentence or two about your company, its jurisdictions, whether financials are audited, and the objective (a U.S. listing, a cross-border issuer-driven offering, or a structuring question). That is enough for a first conversation.</p>
\t\t</div>
\t\t<div class="well">
\t\t\t<h3>For law firms</h3>
\t\t\t<p>Co-counsel inquiries are welcome: describe the matter&rsquo;s jurisdictions and posture, and where the cross-border or U.S. capital markets piece sits. Conflicts are checked before any substance is discussed.</p>
\t\t</div>
\t</aside>
</div>'''
    page("contact",
         "Contact | Andy Altahawi",
         "Contact Andy Altahawi for confidential consultations on cross-border legal matters, NASDAQ and NYSE direct listings, and issuer-driven Regulation A+ offerings. Law firm co-counsel inquiries welcome. Email info@directlylisted.com or WhatsApp +1 949-529-2500.",
         "Contact",
         ["Confidential", "Without obligation"],
         "Consultations on cross-border legal matters, direct exchange listings, and issuer-driven Regulation A+ offerings are confidential and without obligation. Law firm co-counsel inquiries are welcome and begin with a conflicts check.",
         contact_body, wide=True,
         scripts='<script src="/js/main.js" defer></script>')

def build_404():
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
{head("Page not found | Andy Altahawi", "The page you are looking for does not exist on andyaltahawilaw.com.", DOMAIN + "/404.html", DOMAIN + "/404.html")}
<meta name="robots" content="noindex">
</head>
<body>

{nav("")}

<main class="notfound">
\t<div class="container">
\t\t<h1>Page not found</h1>
\t\t<p class="lead" style="margin:24px auto 0">The address may have changed. Every page is listed on the <a href="/sitemap/">sitemap</a>.</p>
\t</div>
</main>

{FOOTER}
</body>
</html>
'''
    io.open(os.path.join(SITE, "404.html"), "w", encoding="utf-8", newline="\n").write(doc)
    print("built 404")

def build_seo_files():
    today = datetime.date.today().isoformat()
    urls = ["", "global-co-counsel/", "for-law-firms/", "direct-exchange-listings/",
            "regulation-a-offerings/", "about/", "record/", "record/longfin-statement/",
            "sec-comments/", "gallery/", "sitemap/", "contact/"]
    entries = "\n".join(
        f"\t<url><loc>{DOMAIN}/{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)
    sm = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}\n</urlset>\n'
    io.open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(sm)
    io.open(os.path.join(SITE, "wp-sitemap.xml"), "w", encoding="utf-8", newline="\n").write(sm)
    io.open(os.path.join(SITE, "robots.txt"), "w", encoding="utf-8", newline="\n").write(
        f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    print("built sitemap.xml, wp-sitemap.xml, robots.txt")

def patch_home():
    p = os.path.join(SITE, "index.html")
    html = io.open(p, encoding="utf-8").read()
    html = html.replace("<!--KEYWORDS-->", f'<meta name="keywords" content="{KW}">')
    html = html.replace("<!--JSONLD-->", JSONLD_TAG)
    html = html.replace("<!--FOOTER-->", FOOTER)
    io.open(p, "w", encoding="utf-8", newline="\n").write(html)
    print("patched home (keywords, json-ld, footer)")

if __name__ == "__main__":
    build_inner_pages()
    build_404()
    build_seo_files()
    patch_home()

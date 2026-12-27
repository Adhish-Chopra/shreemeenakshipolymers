"""Static site generator for Shree Meenakshi Polymers. Run: python build.py"""
import json, os, html
from data import COMPANY as C, CATEGORIES, PRODUCTS, INDUSTRIES, GALLERY, FAQ

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")
# Public address of the site. Change to "https://shreemeenakshipolymer.com" once the domain points here.
BASE = os.environ.get("SITE_BASE", "https://shreemeenakshipolymers.com").rstrip("/")
TODAY = "2026-12-13"
STUDIO = {"rods", "sheets", "absrings", "tmt", "pulley", "hydra", "wirerope", "uhmwpe", "gear", "conveyor", "sleeve",
          "wearpad", "mos2comp", "oilon", "bartan", "pa6tube", "delrin", "pprods", "hdpe"}
SMALL = {"ptfe", "hylam", "pvdf", "cutting", "plastic", "rollers", "metallic", "coaltub", "oilwell", "ss", "alu", "mscs", "packaging", "phenolic"}
CAT = {c[0]: c for c in CATEGORIES}
BY = {p["slug"]: p for p in PRODUCTS}
e = html.escape
SHORT = {"tmt-slipper-pads-coupler-pads": "TMT slipper pads", "plastic-moulded-parts-abs": "ABS rings", "cast-nylon-hs-blue": "HS Blue nylon",
         "railway-locomotive-wagon-parts": "Locomotive & wagon parts", "nylon-crane-pulleys": "Crane pulleys",
         "nylon-bearing-pads-pulleys-wheels": "Trolley wheels", "conveyor-rollers": "Conveyor rollers", "coal-tub-blocks": "Coal tub blocks",
         "hdpe-pipes-rods": "HDPE pipes", "packaging-machine-components": "Bottling parts", "conveyor-pulleys-gear-strips-chain-links": "Chain links & worms",
         "uhmwpe-wear-strips-guides": "UHMWPE guides", "tube-settler-media-pvc-edge-protector": "Tube settler media", "mbbr-bio-media": "MBBR media",
         "nylon-gears-sprockets": "Nylon spur gears", "ss-machine-parts": "SS parts", "aluminium-machine-parts": "Aluminium parts",
         "ms-cs-machine-parts": "MS / CS parts", "oil-well-non-metallic-spares": "GSM / NSM tubes", "ptfe-teflon-rods-sheets": "PTFE",
         "pvdf-sheets-pipes-rods": "PVDF", "polypropylene-pp-rods": "PP rods & sheets"}
import hashlib
VER = hashlib.md5(open(os.path.join(OUT, "assets", "site.css"), "rb").read() + open(os.path.join(OUT, "assets", "site.js"), "rb").read()).hexdigest()[:8]
HERO_VER = hashlib.md5(open(os.path.join(OUT, "assets", "img", "hero.webp"), "rb").read()).hexdigest()[:8]
IMG_VER = hashlib.md5(b"".join(open(os.path.join(OUT, "assets", f), "rb").read() for f in ("img/rods.webp", "img/sheets.webp", "img/pa6tube.webp", "og.jpg"))).hexdigest()[:8]
PAGES = []  # (path, priority)

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ICON = {
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
    "cast": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 4h16v6H4zM6 10v10h12V10M10 14h4"/></svg>',
    "mould": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="3"/><path d="M12 1v4M12 19v4M4.2 4.2l2.9 2.9M16.9 16.9l2.9 2.9M1 12h4M19 12h4M4.2 19.8l2.9-2.9M16.9 7.1l2.9-2.9"/></svg>',
    "cnc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/></svg>',
    "qa": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
}
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 0 1 2.2 12C2.2 6.6 6.6 2.2 12 2.2c2.6 0 5.1 1 6.9 2.9a9.7 9.7 0 0 1 2.9 6.9c0 5.4-4.4 9.8-9.8 9.8zm8.4-18.2A11.8 11.8 0 0 0 12 0C5.4 0 .1 5.3.1 11.9c0 2.1.6 4.1 1.6 5.9L0 24l6.3-1.7c1.7.9 3.7 1.4 5.7 1.4 6.6 0 11.9-5.3 11.9-11.9 0-3.2-1.2-6.2-3.5-8.4z"/></svg>'

ORG_ID = BASE + "/#organization"


def org_ld():
    return {
        "@context": "https://schema.org",
        "@type": ["Organization", "LocalBusiness"],
        "@id": ORG_ID,
        "name": C["name"],
        "alternateName": ["SMP", "Castlon", "Shree Meenakshi Polymer"],
        "url": BASE + "/",
        "logo": BASE + "/assets/logo.png",
        "image": BASE + "/assets/og.jpg?v=" + IMG_VER,
        "description": "Manufacturer of Castlon cast nylon rods, sheets, tubes and engineering plastic components, Delrin, PTFE, HDPE, PP and precision metal parts. RDSO approved. Ghaziabad, Uttar Pradesh, India.",
        "telephone": C["phones"][0],
        "email": C["email"],
        "address": {"@type": "PostalAddress", "streetAddress": C["street"], "addressLocality": C["city"],
                    "addressRegion": C["region"], "postalCode": C["postcode"], "addressCountry": C["country"]},
        "geo": {"@type": "GeoCoordinates", "latitude": C["lat"], "longitude": C["lng"]},
        "hasMap": C["maps"],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                       "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                                       "opens": "09:00", "closes": "18:00"}],
        "contactPoint": [{"@type": "ContactPoint", "telephone": p, "contactType": "sales", "areaServed": "IN",
                          "availableLanguage": ["English", "Hindi"]} for p in C["phones"]],
        "brand": {"@type": "Brand", "name": "Castlon"},
        "areaServed": [{"@type": "Country", "name": "India"}],
        "knowsAbout": ["Cast nylon", "Engineering plastics", "Delrin POM", "PTFE", "UHMWPE", "CNC machining"],
        "priceRange": "₹₹",
    }


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + "/" + u}
                                for i, (n, u) in enumerate(items)]}


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def img_tag(key, alt, p, size="sm", eager=False, cls=""):
    if not key:
        return None
    kind = "studio" if key in STUDIO else ("small" if key in SMALL else "")
    c = " ".join(x for x in [kind, cls] if x)
    src = f"{p}assets/img/{key}{'-sm' if size == 'sm' else ''}.webp?v={IMG_VER}"
    return (f'<img src="{src}" alt="{e(alt)}" class="{c}" width="640" height="480" '
            f'{"fetchpriority=high" if eager else "loading=lazy"} decoding="async">')


def placeholder(p):
    return f'<div class="ph"><div><b>{e(p.get("ph", "RDSO"))}</b><span>{e(p.get("ph_sub", "Approved supplier"))}</span></div></div>'


def head(title, desc, path, p, ld=(), og_img=None, kw=None):
    url = BASE + "/" + path
    og = og_img or BASE + "/assets/og.jpg?v=" + IMG_VER
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{f'<meta name="keywords" content="{e(kw)}">' if kw else ''}
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en-in" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0B0E14">
<meta name="geo.region" content="IN-UP"><meta name="geo.placename" content="Ghaziabad"><meta name="geo.position" content="{C['lat']};{C['lng']}"><meta name="ICBM" content="{C['lat']}, {C['lng']}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{C['name']}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{og}"><meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{og}">
<link rel="icon" href="{p}assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="manifest" href="{p}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/site.css?v={VER}">
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def brand(p):
    return (f'<a class="brand" href="{p}" aria-label="{C["name"]} home"><span class="brand-logo">'
            f'<img src="{p}assets/logo.png" alt="SMP Castlon Engg. Plastic logo" width="250" height="83"></span>'
            f'<span class="brand-name">Shree Meenakshi<br>Polymers</span></a>')


def header(p, active):
    cols = ""
    for cid, cname, _ in CATEGORIES:
        items = [x for x in PRODUCTS if x["cat"] == cid]
        links = "".join(f'<a href="{p}products/{x["slug"]}/">{e(x["name"])}</a>' for x in items[:8])
        more = f'<a href="{p}products/#{cid}" style="color:var(--muted)">+ {len(items) - 8} more</a>' if len(items) > 8 else ""
        cols += f'<div><h4>{e(cname)}</h4>{links}{more}</div>'
    nav = [("", "Home"), ("about/", "About"), ("industries/", "Industries"), ("gallery/", "Gallery"), ("contact/", "Contact")]
    cur = lambda k: ' aria-current="page"' if active == k else ""
    return f"""<div class="topbar"><div class="wrap"><div class="tb-l"><span><span class="dot"></span>{C['hours']}</span><a href="tel:{C['phones'][0].replace('-', '')}">{C['phones'][0]}</a></div><div class="tb-r"><a href="mailto:{C['email']}">{C['email']}</a><a href="{C['maps']}" target="_blank" rel="noopener">Ghaziabad, Uttar Pradesh</a></div></div></div>
<header class="hdr"><div class="wrap">
{brand(p)}
<nav class="nav" aria-label="Main">
<a href="{p}"{cur('')}>Home</a>
<a href="{p}about/"{cur('about/')}>About</a>
<div class="has-mega"><button aria-expanded="false" aria-haspopup="true"{' aria-current="page"' if active == 'products/' else ''}>Products <svg class="chev" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="m2 4 4 4 4-4"/></svg></button>
<div class="mega">{cols}<div class="all"><span>{len(PRODUCTS)} product lines · cast, moulded, fabricated and machined in-house</span><a class="link" href="{p}products/">View all products {ARROW}</a></div></div></div>
<a href="{p}industries/"{cur('industries/')}>Industries</a>
<a href="{p}gallery/"{cur('gallery/')}>Gallery</a>
<a href="{p}contact/"{cur('contact/')}>Contact</a>
</nav>
<div class="hdr-cta"><a class="btn btn-line" href="tel:{C['phones'][0].replace('-', '')}">Call us</a><a class="btn btn-ink" href="{p}contact/">Request a quote {ARROW}</a>
<button class="burger" data-drawer aria-label="Open menu" aria-expanded="false"><span></span></button></div>
</div></header>
<div class="drawer" aria-label="Mobile menu"><div class="drawer-top">{brand(p).replace('class="brand"', 'class="brand" style="color:var(--paper)"')}<button class="close" data-drawer aria-label="Close menu">×</button></div>
<nav>{''.join(f'<a href="{p}{u}">{n}</a>' for u, n in nav[:2])}<a href="{p}products/">Products</a>{''.join(f'<a href="{p}{u}">{n}</a>' for u, n in nav[2:])}</nav>
<div class="d-contact"><a href="tel:{C['phones'][0].replace('-', '')}">{C['phones'][0]}</a><a href="tel:{C['phones'][1].replace('-', '')}">{C['phones'][1]}</a><a href="mailto:{C['email']}">{C['email']}</a><span>{C['hours']}</span><a class="btn btn-red" style="margin-top:16px;justify-content:center" href="{p}contact/">Request a quote</a></div></div>
<main id="main">
"""


def footer(p):
    cat_links = "".join(f'<li><a href="{p}products/#{c[0]}">{e(c[1])}</a></li>' for c in CATEGORIES)
    pop = ["cast-nylon-rod-sheet-tube", "cast-nylon-oilon", "tmt-slipper-pads-coupler-pads", "nylon-crane-pulleys", "delrin-pom-rods", "uhmwpe-wear-strips-guides"]
    pop_links = "".join(f'<li><a href="{p}products/{s}/">{e(BY[s]["name"])}</a></li>' for s in pop)
    return f"""</main>
<footer class="ftr"><div class="wrap">
<div class="ftr-big">Built to outlast <span class="s">metal.</span></div>
<div class="ftr-grid">
<div>{brand(p)}<p style="margin-top:20px;max-width:36ch">Manufacturer of Castlon cast nylon sheets, rods, tubes and plates, engineering plastics and precision metal parts. RDSO approved. Serving industry across India and export markets.</p></div>
<div><h4>Products</h4><ul>{cat_links}</ul></div>
<div><h4>Popular</h4><ul>{pop_links}</ul></div>
<div><h4>Contact</h4><ul>
<li><a href="tel:{C['phones'][0].replace('-', '')}">{C['phones'][0]}</a></li><li><a href="tel:{C['phones'][1].replace('-', '')}">{C['phones'][1]}</a></li>
<li><a href="mailto:{C['email']}">{C['email']}</a></li>
<li><a href="{C['maps']}" target="_blank" rel="noopener">{C['street']}, {C['city']}, {C['region']} {C['postcode']}</a></li>
<li>{C['hours']}</li></ul></div>
</div>
<div class="ftr-bottom"><span>© <span data-year>2026</span> {C['name']}. All rights reserved.</span><span><a href="{p}about/">About</a> · <a href="{p}products/">Products</a> · <a href="{p}industries/">Industries</a> · <a href="{p}gallery/">Gallery</a> · <a href="{p}contact/">Contact</a> · <a href="{p}sitemap.xml">Sitemap</a></span></div>
</div></footer>
<a class="wa" href="https://wa.me/{C['whatsapp']}?text={'Hello%20Shree%20Meenakshi%20Polymers%2C%20I%20would%20like%20a%20quote.'}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{WA_SVG}</a>
<script src="{p}assets/site.js?v={VER}" defer></script>
</body></html>
"""


def write(path, content, priority=0.6):
    full = os.path.join(OUT, path) if path.endswith(".html") else os.path.join(OUT, path, "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    PAGES.append((path, priority))


def pcard(x, p):
    im = img_tag(x["img"], x["name"], p)
    media = f'<div class="img">{im}</div>' if im else f'<div class="img ph"><div><b>RDSO</b><span>Approved supplier</span></div></div>'
    return (f'<a class="pcard rv" data-cat="{x["cat"]}" href="{p}products/{x["slug"]}/">{media}<div class="body">'
            f'<span class="cat-l">{e(CAT[x["cat"]][1])}</span><h3>{e(x["name"])}</h3><p>{e(x["short"])}</p></div></a>')


def cta_band(p, title="Have a drawing or a sample?<br><span class='s'>We'll engineer it.</span>"):
    return f"""<section class="sec-sm"><div class="wrap"><div class="cta-band rv">
<div><span class="eyebrow inv" style="color:var(--muted-inv)">Request a quote</span><h2 class="h2" style="margin-top:18px">{title}</h2>
<p class="lead" style="color:var(--muted-inv);margin-top:18px">Share your drawing, size or application. Our engineers recommend the right grade and send a quote fast.</p></div>
<div class="acts"><a class="btn btn-red" href="{p}contact/">Send an enquiry {ARROW}</a>
<a class="btn btn-line" style="border-color:var(--line-inv);color:var(--paper)" href="https://wa.me/{C['whatsapp']}" target="_blank" rel="noopener">WhatsApp {C['phones'][0]} {ARROW}</a>
<a class="btn btn-line" style="border-color:var(--line-inv);color:var(--paper)" href="mailto:{C['email']}">{C['email']} {ARROW}</a></div>
</div></div></section>"""


def faq_html(items):
    return '<div class="faq">' + "".join(f'<details class="rv"><summary>{e(q)}<i aria-hidden="true"></i></summary><p>{e(a)}</p></details>' for q, a in items) + '</div>'


# ---------------- HOME ----------------
def home():
    p = ""
    cats_html = ""
    cat_img = {"cast-nylon": "rods", "components": "pulley", "engineering-plastics": "delrin", "metal-parts": "metallic", "specialty": "tubesettler"}
    for cid, cname, cdesc in CATEGORIES:
        n = sum(1 for x in PRODUCTS if x["cat"] == cid)
        cats_html += f"""<a class="cat rv" href="products/#{cid}"><div class="img">{img_tag(cat_img[cid], cname, p, size='big' if cid in ('cast-nylon', 'components') else 'sm')}</div>
<span class="arrow">{ARROW}</span><div class="body"><span class="count">{n:02d} PRODUCT LINES</span><h3>{e(cname)}</h3><p>{e(cdesc)}</p></div></a>"""
    grades = [
        ("PA6 Natural", "var(--natural)", "Cast nylon 6", "The all-round grade: tough, wear-resistant and easy to machine.", ["Rods · sheets · tubes", "Gears, pulleys, pads"]),
        ("Oilon Green", "var(--oilon)", "Oil-filled cast nylon", "Liquid lubricant built in. Over 5× the bearing life of natural cast nylon and 25× phosphor bronze.", ["Bushes & sleeves", "Slide bearings"]),
        ("MoS₂ Black", "var(--mos2)", "Solid-lubricated · GSM / NSM", "Molybdenum disulphide filled for hotter running and severe abrasion.", ["Crane pulleys", "Heavy wear pads"]),
        ("HS Blue", "var(--hsblue)", "Heat-stabilised · MC901 type", "Holds mechanical properties at higher temperatures with low machining distortion.", ["Hot-running parts", "Precision components"]),
    ]
    grades_html = "".join(f"""<div class="grade rv"><div class="swatch" style="background:{c}"></div><span class="tag">{t.replace("₂","2")}</span><h3>{n}</h3><p>{d}</p><ul>{''.join(f'<li>{u}</li>' for u in us)}</ul></div>""" for n, c, t, d, us in grades)
    feat = ["cast-nylon-rod-sheet-tube", "cast-nylon-oilon", "tmt-slipper-pads-coupler-pads", "nylon-crane-pulleys",
            "nylon-gears-sprockets", "plastic-moulded-parts-abs", "delrin-pom-rods", "railway-locomotive-wagon-parts"]
    feat_html = "".join(pcard(BY[s], p) for s in feat)
    inds_html = ""
    for i, (n, d, links) in enumerate(INDUSTRIES):
        ls = "".join(f'<a href="products/{s}/">{e(SHORT.get(s, BY[s]["name"]))}</a>' for s in links)
        inds_html += f'<div class="ind rv"><span class="n">{i + 1:02d}</span><div><h3>{e(n)}</h3><p>{e(d)}</p><div class="links">{ls}</div></div></div>'
    caps = [("cast", "Casting", "Castlon cast nylon rods, plates and tubes up to 300 mm widths, with lengths as per customer requirement."),
            ("mould", "Moulding & fabrication", "Tailor-made components and machinery parts moulded and fabricated in many grades of engineering plastics."),
            ("cnc", "CNC & VMC tool room", "A state-of-the-art tool room producing SS, MS, aluminium and brass parts to customer drawing and specification."),
            ("qa", "Quality assurance", "Dedicated quality auditors check every product against set standards until final delivery.")]
    caps_html = "".join(f'<div class="cap-card rv"><div class="ico">{ICON[i]}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in caps)
    steps = [("Drawing", "Share a drawing, sample or application brief."), ("Grade", "We recommend the right material and grade."),
             ("Cast / mould", "Stock shapes cast or moulded in-house."), ("Machine", "Finished on CNC / VMC to tolerance."),
             ("Inspect", "Quality auditors check every part."), ("Dispatch", "Bulk orders delivered on schedule.")]
    steps_html = "".join(f'<div class="step rv"><div class="dot">{i + 1:02d}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(steps))
    marq = "".join(f'<figure>{img_tag(k, c, p)}<figcaption>{e(c)}</figcaption></figure>' for k, c in GALLERY[:12])
    body = f"""
<section class="hero"><div class="wrap">
<div class="hero-grid">
<div>
<span class="eyebrow rv">Castlon cast nylon · Made in Ghaziabad, India</span>
<h1 class="display rv">Engineering plastics, cast for India's <span class="s">toughest</span> industries.</h1>
<p class="lead rv">Shree Meenakshi Polymers manufactures Castlon cast nylon rods, sheets, tubes and plates, Delrin, PTFE, HDPE and PP, and machines them into gears, pulleys, pads and bushes that outlast metal. RDSO approved.</p>
<div class="ctas rv"><a class="btn btn-ink" href="contact/">Request a quote {ARROW}</a><a class="btn btn-line" href="products/">Explore {len(PRODUCTS)} product lines</a></div>
</div>
<div class="hero-visual rv" aria-label="Castlon cast nylon rods, tubes and sheets">
<img src="assets/img/hero.webp?v={HERO_VER}" width="1400" height="1290" alt="Castlon cast nylon rods, tubes and sheets in PA6 Natural, Oilon Green, MoS2 Black and MC901 Blue" fetchpriority="high">
<span class="spec s1"><i style="background:var(--natural)"></i>PA6 NATURAL</span>
<span class="spec s2"><i style="background:var(--oilon)"></i>OILON GREEN</span>
<span class="spec s3"><i style="background:var(--mos2)"></i>MoS2 BLACK</span>
<span class="spec s4"><i style="background:var(--hsblue)"></i>MC901 BLUE</span>
</div>
</div>
<div class="trust rv">
<div><b>RDSO approved</b><span>Supplier to DLW, DMW &amp; Indian Railways</span></div>
<div><b>Castlon brand</b><span>Our own cast nylon range</span></div>
<div><b>Up to 300 mm</b><span>Rod &amp; plate widths</span></div>
<div><b>In-house tool room</b><span>CNC &amp; VMC machining</span></div>
<div><b>Domestic &amp; export</b><span>Reputed customer credentials</span></div>
</div>
</div></section>

<section class="sec inv"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">By the numbers</span><h2 class="h2">Performance you can <span class="s">measure.</span></h2></div>
<p class="lead">Over {C['years']} years of design and engineering for industrial applications, and materials that replace metal with lighter, longer-lasting parts.</p></div>
<div class="stats">
<div class="stat rv"><div class="num"><span data-count="14">14</span><sup>+</sup></div><p>Years manufacturing engineering-plastic products</p></div>
<div class="stat rv"><div class="num"><span data-count="300">300</span><sup>mm</sup></div><p>Maximum cast rod and plate widths, lengths to order</p></div>
<div class="stat rv"><div class="num"><span data-count="25">25</span><sup>×</sup></div><p>Bearing life of Oilon vs phosphor bronze (5× vs natural cast nylon)</p></div>
<div class="stat rv"><div class="num"><span data-count="{len(PRODUCTS)}">{len(PRODUCTS)}</span><sup>+</sup></div><p>Product lines across plastics, rubber and metal</p></div>
</div></div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">What we make</span><h2 class="h2">One partner. Plastic <span class="s">and</span> metal.</h2></div>
<p class="lead">From stock shapes to finished assemblies, every category is cast, moulded, fabricated or machined under one roof.</p></div>
<div class="cats">{cats_html}</div>
</div></section>

<section class="sec" style="background:var(--paper-2)"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">The Castlon range</span><h2 class="h2">Four grades. Every <span class="s">duty.</span></h2></div>
<p class="lead">Choose the cast nylon grade by load, speed, temperature and lubrication. Not sure? Our engineers will specify it for you.</p></div>
<div class="grades">{grades_html}</div>
<div style="margin-top:32px"><a class="link" href="products/#cast-nylon">See all Castlon cast nylon products {ARROW}</a></div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Featured products</span><h2 class="h2">Trusted on the <span class="s">shop floor.</span></h2></div>
<a class="btn btn-line" href="products/">All products {ARROW}</a></div>
<div class="pgrid">{feat_html}</div>
</div></section>

<section class="sec inv"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Industries we serve</span><h2 class="h2">Where our parts <span class="s">work.</span></h2></div>
<p class="lead">Energy saving, abrasion resistant, high impact strength, low friction, water repellent and lighter than metal. That is why heavy industry specifies Castlon.</p></div>
<div class="inds">{inds_html}</div>
</div></section>

<section class="sec inv cap"><div class="cap-bg" style="background-image:url(assets/img/workshop.webp)"></div><div class="wrap">
<span class="eyebrow">Capabilities</span>
<h2 class="h2" style="margin-top:18px;max-width:16ch">From raw polymer to <span class="s">finished part.</span></h2>
<p class="lead" style="margin-top:20px">A complete in-house chain: casting, moulding, fabrication and a CNC / VMC tool room for metal parts, so you get one accountable supplier.</p>
<div class="cap-grid">{caps_html}</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">How we work</span><h2 class="h2">Drawing to dispatch, <span class="s">done right.</span></h2></div></div>
<div class="steps">{steps_html}</div>
</div></section>

<section class="sec-sm" style="padding-top:0"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Gallery</span><h2 class="h2">Made by <span class="s">Castlon.</span></h2></div><a class="btn btn-line" href="gallery/">Full gallery {ARROW}</a></div></div>
<div class="marquee"><div class="marquee-track">{marq}{marq.replace('<figure>', '<figure aria-hidden="true">')}</div></div>
</section>

<section class="sec"><div class="wrap split">
<div><span class="eyebrow">FAQ</span><h2 class="h2" style="margin-top:18px">Questions buyers <span class="s">ask.</span></h2><p class="lead" style="margin-top:20px">Can't find your answer? Call <span class="nw">{C['phones'][0]}</span> or send us your drawing.</p><a class="btn btn-ink" style="margin-top:28px" href="contact/">Ask an engineer {ARROW}</a></div>
{faq_html(FAQ)}
</div></section>
{cta_band(p)}
"""
    title = "Cast Nylon Rod, Sheet & Tube Manufacturer in India | Castlon | Shree Meenakshi Polymers"
    desc = "Shree Meenakshi Polymers, Ghaziabad. RDSO-approved manufacturer of Castlon cast nylon rods, sheets, tubes, Oilon & MoS2 nylon, Delrin, PTFE, UHMWPE, nylon gears, pulleys, TMT slipper pads and CNC metal parts."
    website = {"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": C["name"], "publisher": {"@id": ORG_ID}, "inLanguage": "en-IN"}
    write("", head(title, desc, "", p, [org_ld(), website, faq_ld(FAQ)],
                   kw="cast nylon rod manufacturer, cast nylon sheet, nylon slipper pad, oilon nylon, MOS2 nylon, Delrin rod, UHMWPE wear strip, engineering plastics Ghaziabad")
          + header(p, "") + body + footer(p), 1.0)


# ---------------- PRODUCTS INDEX ----------------
def products_index():
    p = "../"
    filters = '<button data-f="all" aria-pressed="true">All ({})</button>'.format(len(PRODUCTS)) + "".join(
        f'<button data-f="{c[0]}" aria-pressed="false">{e(c[1])} ({sum(1 for x in PRODUCTS if x["cat"] == c[0])})</button>' for c in CATEGORIES)
    grid = "".join(pcard(x, p) for x in PRODUCTS)
    cat_sections = "".join(f'<div id="{c[0]}" style="scroll-margin-top:120px"></div>' for c in CATEGORIES)
    item_list = {"@context": "https://schema.org", "@type": "ItemList", "name": "Products | Shree Meenakshi Polymers",
                 "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{BASE}/products/{x['slug']}/", "name": x["name"]} for i, x in enumerate(PRODUCTS)]}
    body = f"""<section class="phero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{p}">Home</a><span aria-hidden="true">/</span><span>Products</span></nav>
<span class="eyebrow">{len(PRODUCTS)} product lines</span>
<h1>Engineering plastics &amp; precision parts, <span class="s">made in-house.</span></h1>
<p class="lead">Castlon cast nylon, engineering plastics, moulded components, precision metal parts and water-treatment media. Everything can be supplied as stock shapes or machined to your drawing.</p>
</div></section>
<section class="sec-sm"><div class="wrap">{cat_sections}
<div class="filters" role="toolbar" aria-label="Filter products">{filters}</div>
<div class="pgrid" data-filterable>{grid}</div>
</div></section>
{cta_band(p, "Can't find your part?<br><span class='s'>We make it to drawing.</span>")}"""
    title = "Products: Cast Nylon, Delrin, PTFE, UHMWPE, Nylon Gears & Pulleys | Shree Meenakshi Polymers"
    desc = f"Browse {len(PRODUCTS)} product lines: Castlon cast nylon rods, sheets & tubes, Oilon, MoS2, HS Blue, nylon gears, crane pulleys, TMT slipper pads, Delrin, PTFE, HDPE, PP, PVDF and CNC metal parts."
    write("products/", head(title, desc, "products/", p, [crumbs_ld([("Home", ""), ("Products", "products/")]), item_list])
          + header(p, "products/") + body + footer(p), 0.9)


# ---------------- PRODUCT DETAIL ----------------
def product_pages():
    p = "../../"
    for x in PRODUCTS:
        cname = CAT[x["cat"]][1]
        im = img_tag(x["img"], f'{x["name"]} by {C["name"]}', p, size="big", eager=True)
        media = im or '<div class="ph" style="width:100%;height:100%"><div><b style="font-size:56px">RDSO</b><span>Approved · Lucknow</span><p style="color:var(--muted-inv);margin-top:14px;font-size:15px">Supplied to DLW, DMW &amp; Indian Railways</p></div></div>'
        related = [y for y in PRODUCTS if y["cat"] == x["cat"] and y["slug"] != x["slug"]][:4]
        if len(related) < 4:
            related += [y for y in PRODUCTS if y["cat"] != x["cat"]][:4 - len(related)]
        quote_url = f'{p}contact/?product={html.escape(x["name"], quote=True).replace(" ", "%20")}'
        wa_txt = f'Hello, I would like a quote for {x["name"]}.'.replace(" ", "%20").replace("&", "%26")
        body = f"""<div class="wrap">
<nav class="crumbs" style="margin-top:36px" aria-label="Breadcrumb"><a href="{p}">Home</a><span aria-hidden="true">/</span><a href="{p}products/">Products</a><span aria-hidden="true">/</span><a href="{p}products/#{x['cat']}">{e(cname)}</a><span aria-hidden="true">/</span><span>{e(x['name'])}</span></nav>
<article class="pd">
<div class="pd-media"><div class="pd-img">{media}</div>
<div class="pd-meta"><div><span>Brand</span><b>Castlon · SMP</b></div><div><span>Made in</span><b>Ghaziabad, India</b></div><div><span>Category</span><b>{e(cname)}</b></div><div><span>Supply</span><b>Stock &amp; to drawing</b></div></div></div>
<div>
<span class="eyebrow">{e(cname)}</span>
<h1>{e(x['name'])}</h1>
<p class="short">{e(x['short'])}</p>
<div class="desc">{''.join(f'<p>{e(d)}</p>' for d in x['desc'])}</div>
<div class="pd-ctas"><a class="btn btn-ink" href="{quote_url}">Request a quote {ARROW}</a><a class="btn btn-line" href="https://wa.me/{C['whatsapp']}?text={wa_txt}" target="_blank" rel="noopener">WhatsApp us</a></div>
<div class="pd-block"><h2>Available forms</h2><div class="chips">{''.join(f'<span>{e(f)}</span>' for f in x['forms'])}</div></div>
<div class="pd-block"><h2>Key benefits</h2><ul class="checks">{''.join(f'<li>{e(b)}</li>' for b in x['benefits'])}</ul></div>
<div class="pd-block"><h2>Typical applications</h2><ul class="checks">{''.join(f'<li>{e(a)}</li>' for a in x['apps'])}</ul></div>
<div class="quote-box"><div><b style="font-size:19px">Need a custom size or grade?</b><p>Call <span class="nw">{C['phones'][0]}</span> · <span class="nw">{C['hours']}</span></p></div><a class="btn btn-paper" href="tel:{C['phones'][0].replace('-', '')}">Call now {ARROW}</a></div>
</div>
</article></div>
<section class="sec-sm" style="background:var(--paper-2)"><div class="wrap">
<div class="sec-head" style="margin-bottom:36px"><div><span class="eyebrow">Related products</span><h2 class="h2" style="font-size:clamp(28px,3.4vw,44px)">You may also need</h2></div><a class="btn btn-line" href="{p}products/">All products {ARROW}</a></div>
<div class="pgrid">{''.join(pcard(y, p) for y in related)}</div></div></section>
{cta_band(p)}"""
        title = f"{x['name']} Manufacturer in India | Shree Meenakshi Polymers"
        if len(title) > 70:
            title = f"{x['name']} | Shree Meenakshi Polymers"
        desc = f"{x['short']} {x['desc'][0]}"[:158].rsplit(" ", 1)[0] + "…"
        img_url = f"{BASE}/assets/img/{x['img']}.webp?v={IMG_VER}" if x["img"] else BASE + "/assets/og.jpg?v=" + IMG_VER
        prod_ld = {"@context": "https://schema.org", "@type": "Product", "name": x["name"], "description": " ".join(x["desc"]),
                   "image": img_url, "category": cname, "brand": {"@type": "Brand", "name": "Castlon"},
                   "manufacturer": {"@id": ORG_ID, "@type": "Organization", "name": C["name"]},
                   "url": f"{BASE}/products/{x['slug']}/", "countryOfOrigin": "IN"}
        path = f"products/{x['slug']}/"
        write(path, head(title, desc, path, p, [prod_ld, crumbs_ld([("Home", ""), ("Products", "products/"), (x["name"], path)])], og_img=img_url, kw=x["kw"])
              + header(p, "products/") + body + footer(p), 0.8)


# ---------------- ABOUT ----------------
def about():
    p = "../"
    usps = ["Ethical policies", "Long years of experience in our domain", "Continuous improvement through regular feedback",
            "World-class products", "Full compliance with international quality standards", "The most comprehensive range of products", "Client satisfaction"]
    body = f"""<section class="phero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{p}">Home</a><span aria-hidden="true">/</span><span>About</span></nav>
<span class="eyebrow">About Shree Meenakshi Polymers</span>
<h1>{C['years']} years engineering plastics that <span class="s">replace metal.</span></h1>
<p class="lead">A leading manufacturer of engineering-plastic products, with proven competency in design and engineering for industrial applications and machinery parts, and reputed customer credentials in domestic and export markets.</p>
</div></section>
<section class="sec"><div class="wrap split">
<div class="prose rv">
<p>Shree Meenakshi Polymers is a leading manufacturer of <b>Castlon</b> brand cast nylon sheets, rods, tubes and plates, custom cast PA6, and Delrin (POM), PP and HDPE rods and plates up to 300 mm widths, with lengths as per customer requirement. We also produce phenolic plates and rods, PU rods and plates, Teflon rods and plates, and every type of tailor-made component, machinery and industrial part, moulded and fabricated in many grades of engineering plastics.</p>
<p>Beyond plastics, SMP runs a state-of-the-art tool room where metal parts in SS, MS, aluminium and brass are manufactured for automobiles and packaging machines to customer drawings and specifications.</p>
<p>Our products are widely recognised for energy saving, excellent abrasion resistance, high impact strength, low coefficient of friction, water repellence, excellent dielectric strength, a smooth hard surface, and for being lighter than the metals they replace.</p>
<p>Shree Meenakshi Polymers is approved by <b>RDSO, Lucknow</b> and has supplied DLW, DMW and Indian Railways.</p>
</div>
<div class="rv"><div class="pd-img" style="aspect-ratio:4/3">{img_tag('mos2comp', 'Castlon machine components', p, size='big')}</div>
<div class="pd-meta"><div><span>Brand</span><b>Castlon</b></div><div><span>Approval</span><b>RDSO, Lucknow</b></div><div><span>Facility</span><b>UPSIDC, Ghaziabad</b></div><div><span>Markets</span><b>India &amp; export</b></div></div></div>
</div></section>
<section class="sec inv"><div class="wrap">
<div class="split">
<div class="rv"><span class="eyebrow">Our workforce</span><h2 class="h2" style="margin-top:18px">People who <span class="s">build it right.</span></h2></div>
<div class="prose rv" style="color:var(--muted-inv)"><p style="color:var(--muted-inv)">We are backed by well-qualified, experienced professionals who work around the clock to produce high-quality products. Every team member is employed after their abilities are tested in their field, and they work in close harmony at every stage of production.</p>
<p style="color:var(--muted-inv)">Our team stays coordinated with clients to understand their specifications and deliver exactly what is required. They research the market to stay on top of the latest trends, and we train them in the latest technological advancements.</p></div>
</div>
<div class="split" style="margin-top:96px">
<div class="rv"><span class="eyebrow">Quality assurance</span><h2 class="h2" style="margin-top:18px">Quality, <span class="s">audited.</span></h2></div>
<div class="prose rv"><p style="color:var(--muted-inv)">As a quality-centric organisation, all our efforts go into offering superior-grade products at cost-effective prices. Every step from start to finish of production is organised and planned.</p>
<p style="color:var(--muted-inv)">We follow an international-standard working methodology so the entire product range meets set quality standards, and a team of quality auditors checks every product until its final delivery.</p></div>
</div></div></section>
<section class="sec"><div class="wrap split">
<div class="rv"><span class="eyebrow">Engineering plastic components</span><h2 class="h2" style="margin-top:18px">Built to your <span class="s">exact requirement.</span></h2>
<p class="lead" style="margin-top:20px">Our engineering-plastic components are made from the best-grade material, tested on multiple quality parameters before dispatch, and customised after understanding each client's exact need. Excellent durability, high tensile strength and dimensional accuracy make us a preferred destination for industrial buyers.</p></div>
<div class="rv"><span class="eyebrow">Our USP</span><ul class="usp" style="margin-top:22px">{''.join(f'<li><span>{i + 1:02d}</span>{u}</li>' for i, u in enumerate(usps))}</ul></div>
</div></section>
{cta_band(p)}"""
    title = "About Us | Castlon Cast Nylon Manufacturer, Ghaziabad | Shree Meenakshi Polymers"
    desc = f"Shree Meenakshi Polymers: {C['years']} years manufacturing Castlon cast nylon and engineering-plastic components, with an in-house CNC/VMC tool room. RDSO approved, supplying India and export markets."
    write("about/", head(title, desc, "about/", p, [org_ld(), crumbs_ld([("Home", ""), ("About", "about/")])]) + header(p, "about/") + body + footer(p), 0.8)


# ---------------- INDUSTRIES ----------------
def industries():
    p = "../"
    blocks = ""
    for i, (n, d, links) in enumerate(INDUSTRIES):
        cards = "".join(pcard(BY[s], p) for s in links)
        blocks += f"""<section class="sec-sm" style="border-top:1px solid var(--line)"><div class="wrap">
<div class="sec-head" style="margin-bottom:32px"><div><span class="eyebrow">{i + 1:02d} · Industry</span><h2 class="h2" style="font-size:clamp(30px,3.6vw,46px)">{e(n)}</h2></div><p class="lead">{e(d)}</p></div>
<div class="pgrid">{cards}</div></div></section>"""
    body = f"""<section class="phero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{p}">Home</a><span aria-hidden="true">/</span><span>Industries</span></nav>
<span class="eyebrow">Industries we serve</span>
<h1>Parts for the industries that <span class="s">build India.</span></h1>
<p class="lead">Steel and TMT rolling mills, railways, cranes, mining, packaging, water treatment, textile, automobile, oil &amp; gas and chemical process: Castlon parts are engineered for each duty.</p>
</div></section>
{blocks}
{cta_band(p)}"""
    title = "Industries: Steel, Railways, Cranes, Mining, Packaging & Water Treatment | Shree Meenakshi Polymers"
    desc = "Engineering-plastic and metal parts for TMT rolling mills, Indian Railways (RDSO approved), cranes, mining, bottling & packaging, water treatment, textile, automobile and chemical industries."
    write("industries/", head(title, desc, "industries/", p, [crumbs_ld([("Home", ""), ("Industries", "industries/")])]) + header(p, "industries/") + body + footer(p), 0.8)


# ---------------- GALLERY ----------------
def gallery():
    p = "../"
    figs = "".join(f'<figure class="rv"><img src="{p}assets/img/{k}-sm.webp?v={IMG_VER}" data-full="{p}assets/img/{k}.webp?v={IMG_VER}" alt="{e(c)}" loading="lazy" width="640" height="480"><figcaption>{e(c)}</figcaption></figure>' for k, c in GALLERY)
    body = f"""<section class="phero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{p}">Home</a><span aria-hidden="true">/</span><span>Gallery</span></nav>
<span class="eyebrow">Gallery</span>
<h1>Every product, <span class="s">quality tested.</span></h1>
<p class="lead">Every product we offer goes through a series of quality tests. Browse a selection of Castlon engineering-plastic components.</p>
</div></section>
<section class="sec-sm"><div class="wrap"><div class="gal">{figs}</div></div></section>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer"><button aria-label="Close">×</button><div><img alt=""><p></p></div></div>
{cta_band(p)}"""
    title = "Gallery | Castlon Cast Nylon Products | Shree Meenakshi Polymers"
    desc = "Photos of Castlon cast nylon rods, sheets, pulleys, gears, TMT slipper pads, ABS rings, Oilon pipes, UHMWPE pulleys, tube settler and MBBR media by Shree Meenakshi Polymers."
    write("gallery/", head(title, desc, "gallery/", p, [crumbs_ld([("Home", ""), ("Gallery", "gallery/")])]) + header(p, "gallery/") + body + footer(p), 0.6)


# ---------------- CONTACT ----------------
def contact():
    p = "../"
    opts = "".join(f'<option value="{e(x["name"])}">{e(x["name"])}</option>' for x in PRODUCTS)
    tel = lambda n: n.replace("-", "")
    body = f"""<section class="phero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{p}">Home</a><span aria-hidden="true">/</span><span>Contact</span></nav>
<span class="eyebrow">Contact &amp; enquiry</span>
<h1>Let's talk about your <span class="s">next part.</span></h1>
<p class="lead">Send a drawing, a size or just the application. Our team replies during working hours, {C['hours']}.</p>
</div></section>
<section class="sec-sm"><div class="wrap">
<div class="contact-grid">
<div class="cinfo">
<a href="tel:{tel(C['phones'][0])}"><span class="ico">{ICON['phone']}</span><div><span>Call sales</span><b>{C['phones'][0]}</b></div></a>
<a href="tel:{tel(C['phones'][1])}"><span class="ico">{ICON['phone']}</span><div><span>Call</span><b>{C['phones'][1]}</b></div></a>
<a href="mailto:{C['email']}"><span class="ico">{ICON['mail']}</span><div><span>Email</span><b>{C['email']}</b></div></a>
<a href="{C['maps']}" target="_blank" rel="noopener"><span class="ico">{ICON['pin']}</span><div><span>Works &amp; office</span><b>{C['street']}, {C['city']}, {C['region']} {C['postcode']}</b></div></a>
<div class="ci"><span class="ico">{ICON['clock']}</span><div><span>Working hours</span><b>{C['hours']}</b></div></div>
</div>
<form class="form" id="enquiry" data-wa="{C['whatsapp']}" data-mail="{C['email']}" onsubmit="return false" novalidate>
<h2>Request a quote</h2><p>Fill in what you know and we'll take it from there. Your enquiry opens in WhatsApp or your email app, ready to send.</p>
<div class="fgrid">
<div class="field"><label for="f-name">Name *</label><input id="f-name" name="name" autocomplete="name" required></div>
<div class="field"><label for="f-company">Company</label><input id="f-company" name="company" autocomplete="organization"></div>
<div class="field"><label for="f-phone">Phone *</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
<div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
<div class="field"><label for="f-city">City</label><input id="f-city" name="city" autocomplete="address-level2"></div>
<div class="field"><label for="f-product">Product</label><select id="f-product" name="product"><option value="">Select a product</option>{opts}<option value="Custom part to drawing">Custom part to drawing</option></select></div>
<div class="field full"><label for="f-qty">Size, grade &amp; quantity</label><input id="f-qty" name="qty" placeholder="e.g. Oilon rod Ø100 × 1000 mm, 20 nos"></div>
<div class="field full"><label for="f-msg">Message</label><textarea id="f-msg" name="message" placeholder="Tell us about the application, drawing or sample"></textarea></div>
</div>
<div class="acts"><button type="button" class="btn btn-ink" data-send="wa">Send on WhatsApp {ARROW}</button><button type="button" class="btn btn-line" data-send="mail">Send by email</button></div>
<p class="err">Please add your name and phone number.</p>
<p class="note">We use your details only to reply to this enquiry.</p>
</form>
</div>
<div class="map"><iframe title="Map to Shree Meenakshi Polymers, Ghaziabad" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={C['lat']},{C['lng']}&z=15&output=embed"></iframe></div>
</div></section>"""
    title = "Contact | Request a Quote | Shree Meenakshi Polymers, Ghaziabad"
    desc = f"Contact Shree Meenakshi Polymers, UPSIDC Loni Road, Mohan Nagar, Ghaziabad. Call {C['phones'][0]} / {C['phones'][1]} or email {C['email']} for cast nylon and engineering-plastic quotes."
    write("contact/", head(title, desc, "contact/", p, [org_ld(), crumbs_ld([("Home", ""), ("Contact", "contact/")])]) + header(p, "contact/") + body + footer(p), 0.9)


# ---------------- REDIRECTS FROM OLD WORDPRESS URLS ----------------
def redirects():
    m = {"about-us-2": "about/", "our-products-2": "products/", "enquiry": "contact/", "contact-us": "contact/"}
    for x in PRODUCTS:
        if x["old"]:
            m[x["old"]] = f"products/{x['slug']}/"
    for old, new in m.items():
        d = old.count("/") + 1
        rel = "../" * d + new
        page = f"""<!DOCTYPE html><html lang="en-IN"><head><meta charset="utf-8"><title>Moved</title>
<link rel="canonical" href="{BASE}/{new}"><meta name="robots" content="noindex, follow"><meta http-equiv="refresh" content="0; url={rel}">
</head><body><p>This page has moved to <a href="{rel}">{BASE}/{new}</a>.</p></body></html>"""
        full = os.path.join(OUT, old, "index.html")
        os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w", encoding="utf-8").write(page)


def extras():
    p = ""
    body = f"""<section class="phero" style="min-height:50vh"><div class="wrap">
<span class="eyebrow">Error 404</span><h1>This page has <span class="s">moved on.</span></h1>
<p class="lead">The page you're looking for isn't here. Try our product range or get in touch.</p>
<div class="ctas" style="display:flex;gap:12px;margin-top:32px;flex-wrap:wrap"><a class="btn btn-ink" href="/shreemeenakshipolymers/products/">View products {ARROW}</a><a class="btn btn-line" href="/shreemeenakshipolymers/contact/">Contact us</a></div>
</div></section>"""
    # 404 is served from any depth, so use absolute asset paths
    ab = "/shreemeenakshipolymers/" if "github.io" in BASE else "/"
    page = head("Page not found | Shree Meenakshi Polymers", "Page not found.", "404.html", ab) + header(ab, "x") + body.replace("/shreemeenakshipolymers/", ab) + footer(ab)
    page = page.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(page)

    urls = "".join(f"<url><loc>{BASE}/{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for u, pr in PAGES)
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    if "github.io" not in BASE:
        open(os.path.join(OUT, "CNAME"), "w", encoding="utf-8").write(BASE.split("//")[1] + "\n")
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    open(os.path.join(OUT, "site.webmanifest"), "w", encoding="utf-8").write(json.dumps({
        "name": C["name"], "short_name": "SMP", "start_url": "./", "display": "standalone",
        "background_color": "#F4F2ED", "theme_color": "#0B0E14",
        "icons": [{"src": "assets/icon-512.png", "sizes": "512x512", "type": "image/png"}]}))


if __name__ == "__main__":
    home(); products_index(); product_pages(); about(); industries(); gallery(); contact(); redirects(); extras()
    print(f"Built {len(PAGES)} pages to {OUT} (base {BASE})")

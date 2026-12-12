# Shree Meenakshi Polymers — website

Static, SEO-optimised site for Shree Meenakshi Polymers (Castlon cast nylon), Ghaziabad.

- `data.py` — all company, product, industry, gallery and FAQ content (edit this to change text)
- `images.py` — turns source photos in `assets/raw/` into optimised WebP files in `docs/assets/img/`
- `build.py` — generates every page, sitemap, robots.txt and structured data into `docs/`
- `docs/` — the published site (GitHub Pages serves this folder)

## Update the site
```
python build.py
git add -A && git commit -m "Update site" && git push
```

## Moving to the real domain
Set the base URL, rebuild, add a CNAME and point DNS at GitHub Pages:
```
SITE_BASE=https://shreemeenakshipolymer.com python build.py
echo shreemeenakshipolymer.com > docs/CNAME
```
Old WordPress URLs (e.g. `/cast-nylon-rod-sheet-tube/`, `/contact-us/`) already redirect to the new pages.

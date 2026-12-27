# Shree Meenakshi Polymers: website

Static, SEO-optimised site for Shree Meenakshi Polymers (Castlon cast nylon), Ghaziabad.

- `data.py`: all company, product, industry, gallery and FAQ content (edit this to change text)
- `images.py`: turns source photos in `assets/raw/` into optimised WebP files in `docs/assets/img/`
- `build.py`: generates every page, sitemap, robots.txt and structured data into `docs/`
- `docs/`: the published site (GitHub Pages serves this folder)

## Update the site
```
python build.py
git add -A && git commit -m "Update site" && git push
```

## Domain
The site is built for https://shreemeenakshipolymers.com (`BASE` in `build.py`, which also writes `docs/CNAME`).
DNS at GoDaddy: four A records on `@` to GitHub Pages (185.199.108.153, .109.153, .110.153, .111.153) and `www` CNAME to `adhish-chopra.github.io`.
Old WordPress URLs (e.g. `/cast-nylon-rod-sheet-tube/`, `/contact-us/`) redirect to the new pages.

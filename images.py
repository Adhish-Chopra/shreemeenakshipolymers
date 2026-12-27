"""Turn the raw images from the old site into optimised, consistently framed WebP files."""
import os
from PIL import Image, ImageOps, ImageDraw, ImageFont
import hero_image

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(ROOT, "assets", "raw")
OUT = os.path.join(ROOT, "docs", "assets", "img")

# key: (file, mode, crop_top)  mode "studio" = white background product shot, "photo" = real photo
MAP = {
    "rods": ("Castlon-Rods-PA6-Natural-Oilon-Green-MOS2-Black.jpg", "studio", 0),
    "sheets": ("Castlon-Sheet-Polyamide-6-Netural-Oilon-Green-MC901-Blue-MOS2-Black.jpg", "studio", 0),
    "absrings": ("Castlon-Steel-Plant-ABS-Rings.jpg", "studio", 0),
    "tmt": ("Castlon-TMT-Rolling-Mills-Nylon-Slipper-Pads.jpg", "studio", 0),
    "pulley": ("Castlon-Metalone-Crane-Pulley.jpg", "studio", 0),
    "hydra": ("Castlon-Hydra-Crane-MOS2-Black-Pulley.jpg", "studio", 0),
    "wirerope": ("Castlon-MOS2-Wire-Rope-Pulley.jpg", "studio", 0),
    "uhmwpe": ("Castlon-UHMWPE-POM-Wire-Pulley.jpg", "studio", 0),
    "gear": ("Castlon-Polyamide-6-Gear-Pulley-MOS2-Roller.jpg", "studio", 0),
    "conveyor": ("Castlon-Converyor-PA6-Nylon-Pulley-Roller.jpg", "studio", 0),
    "sleeve": ("Castlon-Polyamide-6-Sleeve-Rush.jpg", "studio", 0),
    "wearpad": ("Castlon-PA6-Wear-Pad-machine-Wheel.jpg", "studio", 0),
    "mos2comp": ("Castlon-Cast-Nylon-MOS2-Black-and-Lubron-Oilon-Gold-Green-Machine-Components.jpg", "studio", 0.14),
    "oilon": ("Castlon-Oilon-Green-And-MOSBlack-Hollow-Pipe.jpg", "studio", 0),
    "bartan": ("Castlon-Bartan-Fibre-Mould-and-Dye.jpg", "studio", 0),
    "pa6tube": ("Castlon-Polyamide-6-Natural-Tube.jpg", "studio", 0),
    "delrin": ("pronew-1.jpg", "studio", 0.17),
    "pprods": ("Castlon-Extruded-Polypropylene-PP-and-Nylon-Rods.jpg", "studio", 0),
    "hdpe": ("Castlon-High-Density-Strips.jpg", "studio", 0),
    "tubesettler": ("Tube-Settler-Media-PVC-PP.jpg", "photo", 0),
    "edge": ("Tube-Settler-Media-PVC-PP-for-WTP.jpg", "photo", 0),
    "mbbr": ("MBBR-Media-Black-Virgin-for-WTP.jpg", "photo", 0),
    "oilwell": ("image032.png", "photo", 0),
    "coaltub": ("image033.png", "photo", 0),
    "packaging": ("image030-1.png", "photo", 0),
    "ptfe": ("teflon.jpg", "photo", 0),
    "hylam": ("image011.png", "photo", 0),
    "pvdf": ("image013.png", "photo", 0),
    "phenolic": ("moly-components-image.jpg", "photo", 0),
    "mscs": ("image026-1.png", "photo", 0),
    "alu": ("image027-1.png", "photo", 0),
    "ss": ("image031.png", "photo", 0),
    "metallic": ("image028-1.png", "photo", 0),
    "rollers": ("image029.png", "photo", 0),
    "cutting": ("image022.png", "photo", 0),
    "plastic": ("Plastic_mounted.jpg", "photo", 0),
    "workshop": ("blue-factory-flame-1474993.jpg", "photo", 0),
}


def frame_studio(im, crop_top):
    w, h = im.size
    if crop_top:
        im = im.crop((0, int(h * crop_top), w, h))
    g = ImageOps.grayscale(im).point(lambda p: 255 if p < 232 else 0)
    box = g.getbbox() or (0, 0, *im.size)
    im = im.crop(box)
    w, h = im.size
    # place on a 4:3 white canvas with generous breathing room
    cw = max(w / 0.78, h / 0.78 * 4 / 3)
    ch = cw * 3 / 4
    canvas = Image.new("RGB", (int(cw), int(ch)), "white")
    canvas.paste(im, (int((cw - w) / 2), int((ch - h) / 2)))
    return canvas


def frame_photo(im):
    w, h = im.size
    target = 4 / 3
    if w / h > target:
        nw = int(h * target)
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w / target)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, (fn, mode, crop) in MAP.items():
        im = Image.fromarray(hero_image.recolour(fn)) if fn in hero_image.RECOLOUR else Image.open(os.path.join(RAW, fn)).convert("RGB")
        im = frame_studio(im, crop) if mode == "studio" else frame_photo(im)
        big = im.copy()
        big.thumbnail((1400, 1050), Image.LANCZOS)
        big.save(os.path.join(OUT, f"{key}.webp"), "WEBP", quality=80, method=6)
        sm = im.copy()
        sm.thumbnail((640, 480), Image.LANCZOS)
        sm.save(os.path.join(OUT, f"{key}-sm.webp"), "WEBP", quality=78, method=6)
        print(key, big.size)

    hero_image.main()
    # Social share image 1200x630
    og = Image.new("RGB", (1200, 630), (12, 15, 22))
    prod = Image.open(os.path.join(OUT, "hero.webp")).convert("RGB")
    prod.thumbnail((620, 560))
    panel = Image.new("RGB", (640, 630), (255, 255, 255))
    panel.paste(prod, ((640 - prod.size[0]) // 2, (630 - prod.size[1]) // 2))
    og.paste(panel, (560, 0))
    d = ImageDraw.Draw(og)
    try:
        f1 = ImageFont.truetype("arialbd.ttf", 56)
        f2 = ImageFont.truetype("arial.ttf", 26)
    except OSError:
        f1 = f2 = ImageFont.load_default()
    lg = Image.open(os.path.join(RAW, "logo.webp")).convert("RGBA")
    lg = lg.crop(lg.getbbox())
    plate = Image.new("RGBA", (lg.size[0] + 40, lg.size[1] + 28), (255, 255, 255, 255))
    plate.alpha_composite(lg, (20, 14))
    og.paste(plate.convert("RGB"), (60, 40))
    d.text((60, 175), "Shree Meenakshi\nPolymers", font=f1, fill=(245, 243, 238), spacing=8)
    d.text((60, 335), "Castlon cast nylon &\nengineering plastics,\nmade in Ghaziabad, India.", font=f2, fill=(180, 186, 196), spacing=10)
    d.text((60, 505), "RDSO approved\nRods · Sheets · Tubes · Parts", font=f2, fill=(130, 138, 150))
    og.save(os.path.join(ROOT, "docs", "assets", "og.jpg"), quality=85)


def logo_assets():
    """Original SMP logo: trimmed full logo, plus gear mark for favicons and app icons."""
    a = os.path.join(ROOT, "docs", "assets")
    lg = Image.open(os.path.join(RAW, "logo.webp")).convert("RGBA")
    lg = lg.crop(lg.getbbox())
    lg.save(os.path.join(a, "logo.png"), optimize=True)
    w, h = lg.size
    # the gear occupies the left square of the logo; find where the "S" starts via empty columns
    alpha = lg.split()[3]
    col = [alpha.crop((x, 0, x + 1, h)).getextrema()[1] for x in range(w)]
    gx = next((x for x in range(int(h * 0.8), w) if col[x] < 20), h)
    gear = lg.crop((0, 0, gx, h))
    gear = gear.crop(gear.getbbox())
    gw, gh = gear.size
    s = max(gw, gh)
    for size, name, bg in [(64, "favicon.png", None), (180, "apple-touch-icon.png", (255, 255, 255, 255)), (512, "icon-512.png", (255, 255, 255, 255))]:
        pad = int(size * (0.04 if bg is None else 0.14))
        canvas = Image.new("RGBA", (size, size), bg or (0, 0, 0, 0))
        g = gear.resize((int(gw * (size - 2 * pad) / s), int(gh * (size - 2 * pad) / s)), Image.LANCZOS)
        canvas.alpha_composite(g, ((size - g.size[0]) // 2, (size - g.size[1]) // 2))
        canvas.save(os.path.join(a, name), optimize=True)
    print("logo", lg.size, "gear", gear.size)


if __name__ == "__main__":
    main()
    logo_assets()

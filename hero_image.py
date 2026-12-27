"""Home hero picture: rods, tubes and sheets cut from the studio photos, in the four final grade colours."""
import os
import cv2
import numpy as np
from scipy import ndimage as ndi

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(ROOT, "assets", "raw")
OUT = os.path.join(ROOT, "docs", "assets", "img")
RODS = "Castlon-Rods-PA6-Natural-Oilon-Green-MOS2-Black.jpg"
TUBE_N = "Castlon-Polyamide-6-Natural-Tube.jpg"
SHEETS = "Castlon-Sheet-Polyamide-6-Netural-Oilon-Green-MC901-Blue-MOS2-Black.jpg"
TUBES = "Castlon-Oilon-Green-And-MOSBlack-Hollow-Pipe.jpg"
COL = {"cream": "#E7C5A1", "green": "#7D8A3C", "black": "#23252A", "blue": "#2163AB"}
W, H = 1400, 1290


def rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


def cut(fn, x, y, colour, contrast=1.0, cap=None, lift=0.0, shade=0.0, pos=False, clean=False):
    """Cut the object under point (x, y) of the 2000px photo and set it to a grade colour, keeping real light and texture."""
    im = cv2.cvtColor(cv2.imread(os.path.join(RAW, fn)), cv2.COLOR_BGR2RGB)
    m = ndi.binary_opening(im.min(2) < 226, iterations=3)
    lab, _ = ndi.label(m)
    m = ndi.binary_fill_holes(lab == lab[y, x])
    ys, xs = np.where(m)
    p = 8
    sl = np.s_[ys.min() - p:ys.max() + p, xs.min() - p:xs.max() + p]
    im, m = im[sl].astype(float), m[sl]
    # smooth the jagged original cut-out, then pull it in slightly to drop the white fringe
    sig = 14 if fn == TUBE_N else 5  # this photo has a rougher outline
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), sig)
    a = np.clip((a - 0.62) / (0.8 / sig), 0, 1)
    lum = im @ [0.299, 0.587, 0.114]
    ref = np.median(lum[ndi.binary_erosion(m, iterations=12)])
    k = lift + (1 - lift) * (lum / ref) ** contrast
    if cap:
        # reinforce the roundness of the body below the end face (cap = end-face half height / width)
        hh, ww = m.shape
        yy, xx = np.mgrid[:hh, :ww].astype(float)
        l = np.array([np.argmax(r) if r.any() else 0 for r in m], float)
        r = np.array([ww - 1 - np.argmax(q[::-1]) if q.any() else ww - 1 for q in m], float)
        mid = int(cap * ww) + p
        l[:mid], r[:mid] = l[mid], r[mid]
        l, r = ndi.gaussian_filter1d(l, 20), ndi.gaussian_filter1d(r, 20)
        u = np.clip((xx - l[:, None]) / (r - l)[:, None] * 2 - 1, -1, 1)
        edge = p + cap * ww * (1 + np.sqrt(1 - u ** 2))
        body = np.clip((yy - edge) / 5 + 0.5, 0, 1)
        s = 1 - shade * np.where(u > -0.25, np.abs(u + 0.25) / 1.25, np.abs(u + 0.25) / 0.75 * 0.75) ** 2
        if clean:
            # drop the photo's blotchy light: flat exact colour, a slightly lighter rim and a smooth bore
            top = np.zeros_like(m)
            top[:int(edge.max())] = True
            lb, _ = ndi.label(ndi.binary_opening((lum / ref < 0.62) & top & ndi.binary_erosion(m, iterations=14), iterations=4))
            sizes = np.bincount(lb.ravel())
            sizes[0] = 0
            by, bx = np.where(lb == sizes.argmax())
            cy, cx, ry, rx = (by.min() + by.max()) / 2, (bx.min() + bx.max()) / 2, np.ptp(by) / 2 + 3, np.ptp(bx) / 2 + 3
            q = np.sqrt(((yy - cy) / ry) ** 2 + ((xx - cx) / rx) ** 2)
            bore = np.clip((1 - q) * rx / 3 + 0.5, 0, 1)
            depth = 0.42 + 0.30 * np.clip((yy - cy) / ry * 0.5 + 0.5, 0, 1)
            k = (1 - body) * 1.12 + body
            k = k * (1 - bore) + depth * bore
            body = body * (1 - bore)
        k = k * (1 - body + body * s)
    out = rgb(COL[colour]) * np.minimum(k, 1)[..., None]
    hi = np.clip(k - 1, 0, 0.6)[..., None]
    out = out + (255 - out) * hi * 0.35
    o = np.dstack([np.clip(out, 0, 255), a * 255]).astype(np.float32)
    return (o, sl, m) if pos else o


# Range photos whose natural / blue pieces must show the final grade colours: (x, y, colour, contrast, cap, lift, shade)
RECOLOUR = {
    RODS: [(1270, 800, "cream", 1, .15, 0, .28), (1530, 800, "cream", 1, .145, 0, .30), (1740, 850, "blue", 1, .13, 0, .22)],
    SHEETS: [(650, 610, "cream", 1), (300, 880, "blue", 1)],
    TUBE_N: [(740, 900, "cream", 1, .33, 0, .22), (1190, 900, "cream", 1, .30, 0, .22)],
}


def recolour(fn):
    """Return the full studio photo with its natural and blue pieces set to the final colours."""
    im = cv2.cvtColor(cv2.imread(os.path.join(RAW, fn)), cv2.COLOR_BGR2RGB).astype(np.float32)
    for x, y, *k in RECOLOUR[fn]:
        o, sl, m = cut(fn, x, y, *k, pos=True)
        im[sl][ndi.binary_dilation(m, iterations=7)] = 255
        a = o[..., 3:] / 255
        im[sl] = im[sl] * (1 - a) + o[..., :3] * a
    return np.clip(im, 0, 255).astype(np.uint8)


def scale(o, h=None, w=None):
    s = h / o.shape[0] if h else w / o.shape[1]
    pm = o.copy()
    pm[..., :3] *= pm[..., 3:] / 255
    pm = cv2.resize(pm, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    a = np.maximum(pm[..., 3:], 1e-3)
    pm[..., :3] = np.clip(pm[..., :3] * 255 / a, 0, 255)
    return np.clip(pm, 0, 255)


def upright(o):
    """Shear a leaning cylinder so its axis is vertical, then trim to its outline."""
    a = o[..., 3] > 128
    hh, ww = a.shape
    ys = np.arange(int(hh * .25), int(hh * .85))
    mid = [np.where(a[y])[0][[0, -1]].mean() for y in ys]
    g = np.polyfit(ys, mid, 1)[0]
    pad = int(abs(g) * hh) + 4
    pm = np.pad(o, ((0, 0), (pad, pad), (0, 0)))
    pm[..., :3] *= pm[..., 3:] / 255
    pm = cv2.warpAffine(pm, np.float32([[1, -g, g * hh / 2], [0, 1, 0]]), (pm.shape[1], hh), flags=cv2.INTER_LINEAR)
    pm[..., :3] = np.clip(pm[..., :3] * 255 / np.maximum(pm[..., 3:], 1e-3), 0, 255)
    xs = np.where((pm[..., 3] > 20).any(0))[0]
    return pm[:, xs[0]:xs[-1] + 1]


def fit(o, w, h):
    pm = o.copy()
    pm[..., :3] *= pm[..., 3:] / 255
    pm = cv2.resize(pm, (w, h), interpolation=cv2.INTER_AREA)
    pm[..., :3] = pm[..., :3] * 255 / np.maximum(pm[..., 3:], 1e-3)
    return np.clip(pm, 0, 255)


def untaper(o, t):
    """Ease the studio lens taper: widen each row progressively towards the foot."""
    h, w = o.shape[:2]
    pm = o.copy()
    pm[..., :3] *= pm[..., 3:] / 255
    yy, xx = np.mgrid[:h, :w].astype(np.float32)
    pm = cv2.remap(pm, (xx - w / 2) / (1 + t * yy / h) + w / 2, yy, cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    pm[..., :3] = np.clip(pm[..., :3] * 255 / np.maximum(pm[..., 3:], 1e-3), 0, 255)
    return pm


def place(cv, o, x, base, flat=False):
    h, w = o.shape[:2]
    y = base - h
    a = np.zeros((H, W), np.float32)
    a[y:y + h, x:x + w] = o[..., 3] / 255
    # soft contact shadow on the floor
    sh = np.zeros((H, W), np.float32)
    if flat:
        sh[y + int(h * .25):y + h, x:x + w] = o[int(h * .25):, :, 3] / 255
        sh = np.roll(sh, 12, 0)
        s1, k1 = 14, .26
    else:
        cv2.ellipse(sh, (x + w // 2 + 8, base - int(w * .16)), (int(w * .54), int(w * .22)), 0, 0, 360, 1, -1)
        s1, k1 = 16, .24
    sh = cv2.GaussianBlur(sh, (0, 0), s1) * k1
    cv *= (1 - sh)[..., None]
    lay = np.zeros((H, W, 3), np.float32)
    lay[y:y + h, x:x + w] = o[..., :3]
    cv[:] = cv * (1 - a[..., None]) + lay * a[..., None]


def main():
    cv = np.full((H, W, 3), 255, np.float32)
    # Mirror-symmetric group: tubes in the centre, rods stepping down on both sides, sheets in front.
    # Rods and sheets run in the site's grade order: natural, green, black, blue.
    c = W // 2
    rods = [((1530, 800, "cream", 1, .145, 0, .30), 580, -650), ((810, 900, "green", 1, .15, 0, .28), 650, -525),
            ((210, 800, "black", .9, .16, 0, .12), 650, 417), ((1740, 850, "blue", 1, .13, 0, .22), 580, 542)]
    for (x, y, *k), h, dx in rods:
        place(cv, fit(upright(cut(RODS, x, y, *k)), 108, h), c + dx, 845)
    for col, k, w, h, dx, flip in [("black", (1, .33, 0, .30), 236, 690, -392, False), ("green", (1, .33, 0, .30), 236, 690, 156, True),
                                   ("cream", (1, .33, 0, .22), 264, 760, -132, False)]:
        o = untaper(upright(cut(TUBES, 380, 900, col, *k, clean=True)), .17)
        place(cv, fit(o[:, ::-1] if flip else o, w, h), c + dx, 857)
    for col, k, dx, base, flip in [("green", (.8, None, .15), -368, 1100, False), ("black", (.9,), 6, 1100, True),
                                   ("cream", (.7, None, .4), -660, 1175, False), ("blue", (1,), 298, 1175, True)]:
        o = cut(SHEETS, 300, 880, col, *k)
        place(cv, fit(o[:, ::-1] if flip else o, 362, 172), c + dx, base, flat=True)
    img = cv2.cvtColor(np.clip(cv, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR)
    cv2.imwrite(os.path.join(OUT, "hero.webp"), img, [cv2.IMWRITE_WEBP_QUALITY, 86])
    return img


if __name__ == "__main__":
    main()

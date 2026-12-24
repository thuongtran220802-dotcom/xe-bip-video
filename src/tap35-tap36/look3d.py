"""3D-look upgrade: clay/pillow shading for every sprite, soft contact shadows,
depth (haze + blur) for far layers, glossy extruded titles, warm grade + vignette."""
import math
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage

LIGHT = np.array([-0.55, -0.75, 0.75]); LIGHT = LIGHT / np.linalg.norm(LIGHT)
HALF = LIGHT + np.array([0, 0, 1.0]); HALF = HALF / np.linalg.norm(HALF)


def shade3d(im, R=None, amb=0.62, dif=0.5, spec=0.55, shin=28, ao=0.25):
    """Give an RGBA cartoon sprite an inflated, lit, clay-like volume.
    Each region between dark outlines becomes its own rounded pillow."""
    P = 4
    a = np.pad(np.asarray(im.convert('RGBA')).astype(np.float32), ((P, P), (P, P), (0, 0)), mode='edge')
    rgb, al = a[..., :3], a[..., 3] / 255.0
    if al.max() == 0: return im
    h_, w_ = al.shape
    if R is None: R = max(6.0, min(28.0, 0.07 * min(h_, w_)))
    lum = rgb @ np.array([0.3, 0.59, 0.11], np.float32)
    inside = al > 0.5
    region = inside & (lum > 78)                      # outline pixels split regions
    d_reg = ndimage.distance_transform_edt(region)
    d_all = ndimage.distance_transform_edt(inside)
    # dome profile per region + global body rounding
    p1 = np.clip(d_reg / (R * 0.55), 0, 1); h1 = np.sqrt(1 - (1 - p1) ** 2) * R * 0.45
    p2 = np.clip(d_all / (R * 1.6), 0, 1); h2 = np.sqrt(1 - (1 - p2) ** 2) * R * 1.4
    hgt = ndimage.gaussian_filter(h1 + h2, 1.2 + R / 25)
    gy, gx = np.gradient(hgt)
    n = np.dstack([-gx, -gy, np.ones_like(hgt)])
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    ndl = np.clip(n @ LIGHT, 0, 1)
    ndh = np.clip(n @ HALF, 0, 1)
    shade = amb + dif * ndl
    occ = 1 - ao * np.clip(n[..., 1] * 1.6, 0, 1)   # darker toward bottom rims (smooth)
    s = (ndh ** shin) * spec * region
    out = rgb * (shade * occ)[..., None] + 255 * s[..., None]
    # cool bounce light on lower edge
    bounce = np.clip(n[..., 1], 0, 1) ** 3 * 0.22 * region
    out += np.array([120, 160, 255], np.float32) * bounce[..., None]
    out = np.clip(out, 0, 255)
    res = np.dstack([out, a[..., 3]]).astype(np.uint8)[P:-P, P:-P]
    return Image.fromarray(res, 'RGBA')


_shadow = {}
def contact_shadow(L):
    L = int(L)
    if L not in _shadow:
        w, h = int(L * 1.05) + 80, 90
        im = Image.new('L', (w, h), 0)
        ImageDraw.Draw(im).ellipse([40, 30, w - 40, 60], fill=120)
        im = im.filter(ImageFilter.GaussianBlur(12))
        sh = Image.new('RGBA', (w, h), (25, 20, 45, 0)); sh.putalpha(im)
        _shadow[L] = sh
    return _shadow[L]


def extrude_text(im, depth=None):
    """Stack darker copies under a text image for a chunky 3D title."""
    if depth is None: depth = max(4, im.height // 14)
    a = im.getchannel('A')
    dark = Image.new('RGBA', im.size, (60, 30, 90, 255)); dark.putalpha(a)
    out = Image.new('RGBA', (im.width + depth + 4, im.height + depth + 10), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 110)); sh.putalpha(a.point(lambda v: v * 110 // 255))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), (depth + 2, depth + 8))
    for k in range(depth, 0, -1):
        out.alpha_composite(dark, (k, k))
    out.alpha_composite(im, (0, 0))
    # glossy top highlight
    g = Image.new('L', im.size, 0); gd = ImageDraw.Draw(g)
    gd.rectangle([0, 0, im.width, int(im.height * 0.42)], fill=70)
    g = Image.fromarray((np.asarray(g, np.float32) * np.asarray(a, np.float32) / 255).astype(np.uint8))
    hi = Image.new('RGBA', im.size, (255, 255, 255, 0)); hi.putalpha(g)
    out.alpha_composite(hi, (0, 0))
    return out


_vig = None
def grade(frame):
    """warm grade + soft vignette (cheap, numpy)."""
    global _vig
    W, H = frame.size
    if _vig is None or _vig.shape[:2] != (H, W):
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((x - W / 2) / (W * 0.62)) ** 2 + ((y - H / 2) / (H * 0.62)) ** 2)
        v = 1 - 0.28 * np.clip(r - 0.55, 0, 1) ** 1.5
        _vig = (v[..., None] * np.array([1.03, 1.0, 0.96], np.float32)).astype(np.float32)
    a = np.asarray(frame, np.float32) * _vig
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB')


def haze(im, amt, col=(190, 220, 255), blur=0):
    """atmospheric depth for a far RGBA layer."""
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    a = im.getchannel('A')
    ov = Image.new('RGBA', im.size, col + (0,))
    rgb = Image.blend(im.convert('RGB'), Image.new('RGB', im.size, col), amt)
    rgb.putalpha(a)
    return rgb


def install(art):
    """Patch the art module in place (call at the end of art.py)."""
    Veh = art.Veh
    _init = Veh.__init__

    def __init__(s, kind):
        _init(s, kind)
        for k in list(s.spr):
            s.spr[k] = shade3d(s.spr[k])
    Veh.__init__ = __init__

    _draw = Veh.draw

    def draw(s, frame, x, ground=art.GROUND, blink=0, light=0, left=False, dist=0.0, bob=0.0, sx=1.0, scale=1.0):
        sh = contact_shadow(s.L * scale * abs(sx))
        lift = max(0.0, -bob) if bob < 0 else 0.0
        if lift < 200:
            cx = x + s.L * scale / 2
            frame.paste(sh, (int(cx - sh.width / 2), int(ground - 45)), sh)
        _draw(s, frame, x, ground, blink, light, left, dist, bob, sx, scale)
    Veh.draw = draw

    _wf = art.wheel_frames

    def wheel_frames(r):
        if r in art._wheel and getattr(art._wheel[r], '_3d', False): return art._wheel[r]
        fr = _wf(r)

        class L3(list): _3d = True
        out = L3(shade3d(f, R=max(5, r * 0.35), spec=0.7) for f in fr)
        art._wheel[r] = out
        return out
    art.wheel_frames = wheel_frames

    _bg = art.make_bg

    def make_bg():
        B = _bg()
        sky = B['sky']
        # sun glow
        glow = Image.new('L', sky.size, 0)
        ImageDraw.Draw(glow).ellipse([1440, -260, 2080, 380], fill=150)
        glow = glow.filter(ImageFilter.GaussianBlur(90))
        sky = Image.composite(Image.new('RGB', sky.size, (255, 244, 200)), sky, glow)
        # road: subtle vertical gradient for depth
        arr = np.asarray(sky, np.float32).copy()
        g = np.linspace(0.82, 1.08, 1010 - 798)[:, None, None]
        arr[798:1010] *= g
        B['sky'] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        B['clouds'] = shade3d(B['clouds'], R=26, amb=0.8, dif=0.3, spec=0.15)
        B['hills'] = haze(shade3d(B['hills'], R=60, amb=0.7, dif=0.45, spec=0.05), 0.28, blur=2)
        B['trees'] = haze(shade3d(B['trees'], R=16), 0.1, blur=0.6)
        return B
    art.make_bg = make_bg

    _lm = art.landmark
    art.landmark = lambda label, roof: shade3d(_lm(label, roof), R=18)

    _ti = art.text_img

    def text_img(s, sz, fill=(255, 255, 255), stroke=(45, 35, 60), sw=None):
        key = ('3d', s, sz, fill, stroke, sw)
        if key in art._txt: return art._txt[key]
        im = _ti(s, sz, fill, stroke, sw)
        if sz >= 70 and stroke:
            im = extrude_text(im)
        art._txt[key] = im
        return im
    art.text_img = text_img

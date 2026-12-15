"""Vertical (9:16) short-video engine for Xe Bíp: 3D-shaded cartoon look, ~2.5 min, voice + music.

An episode module (see ep_example.py) defines characters (BUILDERS + Veh), then calls
shortlib.run(EP) with a dict:
  out, title1, title2, subtitle, hook ('ĐỐ BÉ: AI ĐÂY?'), badge ('TẬP 17'), cover_sub,
  friends: 4 dicts {kind, name, short, tag, rgb, l1, hello, act, items[3], sound, fl, bye, q, a}
  item(name) -> RGBA image (~160px) used for counting,  pitch {kind: float}
Commands: python3 ep.py preview t1 t2 ... | scenes | audio | final
"""
import os, sys, math, random, io, wave, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import art
from art import Cv, Veh, BUILDERS, text_img, star_pts, OL, ORANGE, font
import render as R
from render import paste_scaled, back_out, clamp, ease_out, ease_in_out

VW, VH, FPS = 1080, 1920, 30
GY = 1470            # wheel-bottom line
R.W, R.H = VW, VH    # render helpers (bubbles, confetti, wave_text…) use these
EP = {}

# ---------------- 3D look ----------------
def shade3d(im):
    arr = np.asarray(im).astype(np.float32)
    A = arr[..., 3] / 255.0
    h, w = A.shape
    if h < 4 or w < 4: return im
    y = np.linspace(0, 1, h)[:, None]
    f = 1.20 - 0.50 * y ** 1.2
    r = max(3, int(min(w, h) * 0.06))
    blur = np.asarray(im.getchannel('A').filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
    edge = np.clip((A - blur) * 2.4, 0, 1)
    f = f * (1 - 0.30 * edge)
    sh = np.zeros_like(A); sh[5:] = A[:-5]
    rim = np.clip(A - sh, 0, 1)
    rim = np.asarray(Image.fromarray((rim * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255
    yy, xx = np.mgrid[0:h, 0:w]
    spec = np.exp(-(((xx - 0.34 * w) / (0.30 * w)) ** 2 + ((yy - 0.22 * h) / (0.16 * h)) ** 2))
    rgb = arr[..., :3] * f[..., None] + 255 * (0.20 * spec + 0.45 * rim)[..., None] * A[..., None]
    out = np.dstack([np.clip(rgb, 0, 255), arr[..., 3]]).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


_done = set()
def make3d(v):
    if v.kind in _done: return
    for k in list(v.spr): v.spr[k] = shade3d(v.spr[k])
    for (_, _, r) in v.wheels:
        if ('w', r) not in _done:
            art._wheel[r] = [shade3d(fr) for fr in art.wheel_frames(r)]
            _done.add(('w', r))
    _done.add(v.kind)


_shadow = {}
def shadow(w):
    w = int(w)
    if w not in _shadow:
        im = Image.new('RGBA', (w + 80, 120), (0, 0, 0, 0))
        ImageDraw.Draw(im).ellipse([40, 40, w + 40, 80], fill=(20, 20, 40, 120))
        _shadow[w] = im.filter(ImageFilter.GaussianBlur(14))
    return _shadow[w]


def vscale(v, maxw=700, maxs=1.0):
    return min(maxs, maxw / v.L)


def draw_veh(frame, kind, cx, t=0, sc=None, left=False, dist=0.0, bob=0.0, blink=None):
    v = R.VEH[kind]; make3d(v)
    s = sc or vscale(v)
    w = v.L * s
    sd = shadow(w * 0.92)
    frame.paste(sd, (int(cx - sd.width / 2), int(GY - 60)), sd)
    v.draw(frame, cx - w / 2, ground=GY, blink=R.blink(t) if blink is None else blink, left=left, dist=dist, bob=bob, scale=s)


# ---------------- background ----------------
BGV = {}
def _noise_strip(w, h, base, var, seed):
    rnd = np.random.default_rng(seed)
    n = rnd.normal(0, var, (h // 2, w // 2)).astype(np.float32)
    n = np.asarray(Image.fromarray(np.clip(n + 128, 0, 255).astype(np.uint8)).resize((w, h)).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) - 128
    arr = np.array(base, np.float32)[None, None, :] + n[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def build_bg():
    sky = Image.new('RGB', (VW, VH))
    a = np.linspace(0, 1, 1300)[:, None]
    top = np.array([60, 135, 225]); hor = np.array([205, 232, 255])
    col = top + (hor - top) * a ** 0.8
    arr = np.repeat(col[:, None, :], VW, 1)
    yy, xx = np.mgrid[0:1300, 0:VW]
    glow = np.exp(-(((xx - 860) / 330) ** 2 + ((yy - 260) / 330) ** 2))
    arr = arr + glow[..., None] * np.array([70, 55, 0])
    sun = np.exp(-(((xx - 860) / 85) ** 2 + ((yy - 260) / 85) ** 2) ** 2)
    arr = arr * (1 - sun[..., None]) + sun[..., None] * np.array([255, 245, 200])
    sky.paste(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)), (0, 0))
    # clouds (soft, shaded)
    c = Image.new('RGBA', (2160, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    rnd = random.Random(4)
    for i in range(6):
        x = 120 + i * 360 + rnd.randint(-40, 40); y = rnd.randint(120, 380)
        for (dx, dy, r) in [(0, 0, 70), (60, -30, 85), (130, 0, 66), (60, 22, 62)]:
            d.ellipse([x + dx - r * 1.2, y + dy - r, x + dx + r * 1.2, y + dy + r], fill=(235, 240, 250, 255))
        for (dx, dy, r) in [(0, -8, 60), (60, -38, 74), (130, -8, 56)]:
            d.ellipse([x + dx - r * 1.1, y + dy - r, x + dx + r * 1.1, y + dy + r * 0.8], fill=(255, 255, 255, 255))
    clouds = c.filter(ImageFilter.GaussianBlur(5))
    hz = (190, 220, 245)
    def haze(strip, k, b):
        s = strip.filter(ImageFilter.GaussianBlur(b))
        rgb = Image.blend(s.convert('RGB'), Image.new('RGB', s.size, hz), k)
        rgb.putalpha(s.getchannel('A')); return rgb
    hills = haze(R.BG['hills'], 0.32, 2.5)
    trees = shade3d(haze(R.BG['trees'], 0.08, 0.8))
    road = _noise_strip(2160, 330, (88, 88, 98), 9, 1)
    rd = ImageDraw.Draw(road)
    rd.rectangle([0, 0, 2160, 18], fill=(200, 196, 190)); rd.rectangle([0, 18, 2160, 26], fill=(150, 146, 140))
    rd.rectangle([0, 304, 2160, 314], fill=(225, 225, 225))
    for x in range(0, 2160, 270):
        rd.rounded_rectangle([x, 196, x + 150, 212], 6, fill=(240, 240, 235))
    road = Image.fromarray((np.asarray(road).astype(np.float32) * np.linspace(0.85, 1.05, 330)[:, None, None]).clip(0, 255).astype(np.uint8))
    grass = _noise_strip(2160, VH - 1500, (95, 175, 80), 14, 2)
    gd = ImageDraw.Draw(grass); rnd = random.Random(9)
    for k in range(90):
        fx = rnd.randint(0, 2160); fy = rnd.randint(20, VH - 1500 - 10)
        colf = rnd.choice([(255, 90, 120), (255, 220, 60), (255, 255, 255), (180, 120, 255)])
        for a_ in range(5):
            aa = math.radians(a_ * 72)
            gd.ellipse([fx + 7 * math.cos(aa) - 5, fy + 7 * math.sin(aa) - 5, fx + 7 * math.cos(aa) + 5, fy + 7 * math.sin(aa) + 5], fill=colf)
        gd.ellipse([fx - 4, fy - 4, fx + 4, fy + 4], fill=(255, 200, 40))
    BGV.update(sky=sky, clouds=clouds, hills=hills, trees=trees, road=road, grass=grass)
    town = art.make_bg()
    BGV.update(hills1=haze(town['hills'], 0.32, 2.5), trees1=shade3d(haze(town['trees'], 0.08, 0.8)), fg=build_fg())


def build_fg():
    """foreground strip on the grass: bushes, flower beds, lamp posts, benches, small trees"""
    c = Cv(2600, 330, 2); rnd = random.Random(21)
    x = 40
    while x < 2450:
        k = rnd.randint(0, 4)
        if k == 0:
            g = rnd.choice([(60, 150, 70), (80, 170, 75), (50, 135, 80)])
            for (dx, dy, r) in [(0, 0, 70), (70, -30, 85), (150, 0, 70)]:
                c.el(x + dx + 70, 250 + dy, r * 1.1, r, g, OL, 4)
            for j in range(6):
                c.el(x + 30 + rnd.randint(0, 200), 200 + rnd.randint(0, 80), 10, 10, rnd.choice([(255, 90, 120), (255, 220, 60), (255, 255, 255)]), None)
            x += 330
        elif k == 1:
            c.rr(x + 30, 40, x + 46, 330, 6, (70, 75, 90), OL, 3)
            c.rr(x + 10, 20, x + 66, 50, 12, (70, 75, 90), OL, 3)
            c.el(x + 38, 62, 20, 16, (255, 240, 170), OL, 3)
            x += 200
        elif k == 2:
            c.rr(x, 200, x + 220, 225, 6, (190, 120, 70), OL, 4)
            c.rr(x, 150, x + 220, 175, 6, (190, 120, 70), OL, 4)
            for xx in (x + 20, x + 190): c.rr(xx, 225, xx + 14, 300, 4, (90, 90, 100), OL, 3)
            x += 300
        elif k == 3:
            c.rr(x + 60, 140, x + 84, 330, 8, (140, 95, 60), OL, 4)
            g = rnd.choice([(70, 165, 70), (95, 185, 85)])
            for (dx, dy, r) in [(72, 80, 80), (30, 130, 55), (115, 130, 55)]:
                c.el(x + dx, dy, r, r, g, OL, 4)
            x += 230
        else:
            c.rr(x, 250, x + 240, 330, 30, (150, 100, 60), OL, 4)
            for j in range(7):
                c.el(x + 25 + j * 32, 240 - (j % 2) * 12, 18, 18, rnd.choice([(255, 90, 120), (255, 220, 60), (180, 120, 255), (255, 150, 60)]), OL, 3)
                c.ln([(x + 25 + j * 32, 258), (x + 25 + j * 32, 280)], (70, 150, 60), 5)
            x += 320
    return shade3d(c.img())


_person = {}
def person(k, ph):
    key = (k % 6, ph)
    if key not in _person:
        rnd = random.Random(k)
        skin = [(255, 214, 170), (240, 190, 140), (255, 225, 190)][k % 3]
        hair = [(60, 40, 30), (30, 25, 25), (120, 70, 30)][k % 3]
        shirt = [(240, 80, 90), (70, 160, 240), (90, 190, 90), (255, 190, 50), (190, 110, 220), (255, 140, 60)][k % 6]
        c = Cv(80, 170, 2)
        sw = 10 if ph else -10
        c.ln([(40, 110), (40 + sw, 165)], (60, 70, 110), 12); c.ln([(40, 110), (40 - sw, 165)], (60, 70, 110), 12)
        c.rr(22, 52, 58, 118, 14, shirt, OL, 3)
        c.ln([(26, 62), (16 - sw * 0.5, 104)], skin, 9); c.ln([(54, 62), (64 + sw * 0.5, 104)], skin, 9)
        c.el(40, 32, 20, 22, skin, OL, 3)
        c.pie(40, 28, 20, 180, 360, hair)
        if k % 2: c.el(40, 8, 26, 8, shirt, OL, 2)
        _person[key] = shade3d(c.img())
    return _person[key]


TRAFFIC = ['bus', 'delivery', 'ice', 'garbage', 'dump', 'amb']


def life(f, off, t):
    """background traffic, pedestrians, birds"""
    for k in range(4):
        kind = TRAFFIC[k % len(TRAFFIC)] if k % 2 == 0 else TRAFFIC[(k + 3) % len(TRAFFIC)]
        v = R.VEH[kind]; make3d(v)
        s = 0.36; w = v.L * s
        left = k % 2 == 1
        sp = 170 + 40 * k
        span = VW + w + 900
        x = ((k * 760 + t * sp) % span) - w - 300
        if left: x = VW - x - w
        x -= (off * 0.75) % 1 * 0
        if -w < x < VW:
            v.draw(f, x, ground=1300 + (0 if left else 0), left=left, dist=t * sp * (1 if not left else -1), scale=s)
    for k in range(5):
        sp = 45 + 12 * k
        span = VW + 300
        x = ((k * 431 - off * 0.5 + t * sp * (1 if k % 2 else -1)) % span) - 120
        p = person(k, int(t * 4 + k) % 2)
        f.paste(p, (int(x), 1212 - p.height), p)
    hb = _cache.get('hab')
    if hb is None:
        c = Cv(200, 280, 2)
        c.el(100, 90, 85, 90, (240, 80, 90), OL, 4)
        for dx in (-45, 0, 45): c.el(100 + dx * 0.9, 90, 18, 88, (255, 210, 60) if dx == 0 else (255, 255, 255), None)
        c.el(100, 90, 85, 90, None, OL, 4)
        c.ln([(40, 140), (78, 225)], OL, 3); c.ln([(160, 140), (122, 225)], OL, 3)
        c.rr(75, 222, 125, 265, 6, (170, 110, 60), OL, 3)
        hb = _cache['hab'] = shade3d(c.img())
    hx = ((t * 18 + 200) % (VW + 300)) - 150
    f.paste(hb, (int(hx), int(800 + 25 * math.sin(t * 0.6))), hb)
    d = ImageDraw.Draw(f)
    for k in range(4):
        bx = ((k * 300 + t * (60 + 10 * k)) % (VW + 300)) - 150
        by = 300 + 70 * k + 15 * math.sin(t * 1.5 + k)
        fl = 14 * math.sin(t * 9 + k)
        d.line([(bx - 22, by - fl), (bx, by), (bx + 22, by - fl)], fill=(50, 50, 70), width=5)


def scroll(frame, strip, off, y):
    sw = strip.width; x = -int(off % sw)
    m = strip if strip.mode == 'RGBA' else None
    frame.paste(strip, (x, y), m)
    if x + sw < VW: frame.paste(strip, (x + sw, y), m)


def world(off, t, theme=0):
    if 'sky' not in BGV: build_bg()
    f = BGV['sky'].copy()
    hk, tk = ('hills', 'trees') if theme == 0 else ('hills1', 'trees1')
    scroll(f, BGV['clouds'], off * 0.04 + t * 10, 80)
    scroll(f, BGV[hk], off * 0.18, 1180 - BGV[hk].height)
    scroll(f, BGV[tk], off * 0.5, 1210 - BGV[tk].height)
    scroll(f, BGV['road'], off, 1190)
    scroll(f, BGV['grass'], off * 1.1, 1500)
    life(f, off, t)
    scroll(f, BGV['fg'], off * 1.25, 1560)
    return f


def vignette(frame):
    if 'vig' not in BGV:
        yy, xx = np.mgrid[0:VH:4, 0:VW:4]
        v = ((xx - VW / 2) / (VW * 0.75)) ** 2 + ((yy - VH / 2) / (VH * 0.75)) ** 2
        m = np.clip(v - 0.35, 0, 1) * 110
        BGV['vig'] = Image.fromarray(m.astype(np.uint8)).resize((VW, VH), Image.BILINEAR)
    frame.paste((15, 15, 35), (0, 0), BGV['vig'])
    return frame


# ---------------- text helpers ----------------
def caption(frame, s, tl, dur, y=260, sz=74, col=(255, 255, 255)):
    lines = R.wrap(s, sz, 980)
    a = clamp(tl / 0.25) * clamp((dur - tl) / 0.25)
    if a <= 0: return
    for k, l in enumerate(lines):
        im = text_img(l, sz, col, OL, max(6, sz // 10))
        if im.width > 1010: im = im.resize((1010, int(im.height * 1010 / im.width)), Image.LANCZOS)
        paste_scaled(frame, im, VW / 2, y + k * sz * 1.18, back_out(tl / 0.3) if tl < 0.3 else 1)


def fit_text(s, sz, col, maxw, sw=None):
    t = text_img(s, sz, col, OL, sw)
    if t.width > maxw: t = t.resize((maxw, int(t.height * maxw / t.width)), Image.LANCZOS)
    return t


def pic(kind, mw, mh):
    v = R.VEH[kind]; make3d(v)
    im = v.compose(); im = im.crop(im.getbbox())
    s = min(mw / im.width, mh / im.height)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)


def snd(frame, s, x, y, tl, col=(255, 215, 60)):
    if tl < 0 or tl > 2.2: return
    paste_scaled(frame, text_img(s, 96, col, OL, 10), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


# ---------------- timeline ----------------
INTRO, SEG, OUTRO = 9.0, 35.0, 14.0


def scenes():
    return [('intro', INTRO, None)] + [('seg', SEG, i) for i in range(len(EP['friends']))] + [('outro', OUTRO, None)]


def total():
    return sum(d for _, d, _ in scenes())


def starts():
    s, out = 0.0, []
    for sc in scenes(): out.append(s); s += sc[1]
    return out


# ---------------- scenes ----------------
_cache = {}
def silhouette(kind):
    key = ('sil', kind)
    if key not in _cache:
        im = pic(kind, 760, 520)
        a = im.getchannel('A')
        s = Image.new('RGBA', im.size, (30, 25, 60, 255)); s.putalpha(a)
        _cache[key] = s
    return _cache[key]


def scene_intro(t):
    F = EP['friends']
    if t < 3.0:
        sb = R.sunburst_col(1.5).rotate(t * 30, resample=Image.BILINEAR)
        S = sb.width
        frame = sb.crop(((S - VW) // 2, (S - VH) // 2, (S - VW) // 2 + VW, (S - VH) // 2 + VH))
        paste_scaled(frame, text_img('BÉ ƠI!', 200, (255, 215, 60), OL, 18), VW / 2, 300,
                     back_out(t / 0.35) * (1 + 0.05 * math.sin(t * 9)))
        if t > 0.6:
            paste_scaled(frame, fit_text(EP['hook'], 110, (255, 255, 255), 1000, 11), VW / 2, 520, back_out((t - 0.6) / 0.35))
        k = 0 if t < 1.5 else 1
        sil = silhouette(F[k]['kind'])
        wob = 1 + 0.05 * math.sin(t * 12)
        paste_scaled(frame, sil, VW / 2, 1050, back_out(((t - 1.5 * k) if k else t) / 0.35) * wob)
        paste_scaled(frame, text_img('?', 260, (255, 255, 255), OL, 18), VW / 2 + 330, 850, 1 + 0.15 * math.sin(t * 10))
        if t < 0.2: frame = Image.blend(Image.new('RGB', (VW, VH), (255, 255, 255)), frame, t / 0.2)
        return vignette(frame)
    frame = world(t * 200, t)
    sb = R.sunburst_col(t).rotate(t * 25, resample=Image.BILINEAR)
    S = sb.width
    top = sb.crop(((S - VW) // 2, (S - VH) // 2, (S - VW) // 2 + VW, (S - VH) // 2 + VH))
    a = 1 - clamp((t - 7.6) / 0.8)
    if a > 0:
        mask = Image.new('L', (VW, VH), int(255 * a)); ImageDraw.Draw(mask).rectangle([0, 1190, VW, VH], fill=0)
        frame.paste(top, (0, 0), mask)
        R.rainbow(frame, t, 3.0, cx=VW / 2, cy=1190)
        R.balloons(frame, t, 3.1)
        R.confetti(frame, t)
        R.wave_text(frame, EP['title1'], 150, ORANGE, 330, t, 3.1, sw=16)
        R.wave_text(frame, EP['title2'], 120, (255, 255, 255), 520, t, 3.5, amp=16, sw=13)
        if t > 4.6:
            paste_scaled(frame, fit_text(EP['subtitle'], 64, (255, 255, 255), 1000, 8), VW / 2, 680, back_out((t - 4.6) / 0.35))
    lift = 500 * (1 - back_out((t - 3.6) / 0.7)) if t < 4.3 else 0
    hop = -abs(math.sin((t - 4.3) * 5)) * 24 if t > 4.3 else 0
    if t >= 3.6:
        draw_veh(frame, 'car', VW / 2, t, sc=1.15, dist=t * 200, bob=lift + hop)
    if 6.2 <= t < 8.9:
        R.draw_bubble(frame, 'Bíp bíp! Đi cùng tớ nhé!', VW / 2, GY - 290, t - 6.2, 2.7)
    if 3.0 <= t < 3.3:
        frame = Image.blend(frame, Image.new('RGB', (VW, VH), (255, 255, 255)), 1 - (t - 3.0) / 0.3)
    return vignette(frame)


def quiz_panel(fi, reveal):
    key = ('qz', fi, reveal)
    if key in _cache: return _cache[key]
    F = EP['friends']; f = F[fi]
    rnd = random.Random(70 + fi)
    others = [o for o in F if o['kind'] != f['kind']]
    opts = rnd.sample(others, 2) + [f]; rnd.shuffle(opts)
    PW, PH = 1000, 1000
    c = Cv(PW, PH, 2)
    c.rr(8, 8, PW - 8, PH - 8, 50, (255, 248, 228), OL, 7)
    im = c.img()
    pos = [(260, 470), (740, 470), (500, 800)]
    d = ImageDraw.Draw(im)
    for (cx, cy), o in zip(pos, opts):
        good = reveal and o is f
        if good: d.ellipse([cx - 235, cy - 165, cx + 235, cy + 165], fill=(255, 215, 60), outline=OL, width=5)
        d.ellipse([cx - 215, cy - 145, cx + 215, cy + 145], fill=(255, 255, 255), outline=OL, width=6)
        p = EP['icon'](o) if 'icon' in EP else pic(o['kind'], 380, 230)
        im.paste(p, (int(cx - p.width / 2), int(cy - p.height / 2)), p)
        if reveal and o is not f:
            v = Image.new('RGBA', (440, 300), (0, 0, 0, 0))
            ImageDraw.Draw(v).ellipse([2, 2, 438, 298], fill=(255, 248, 228, 190))
            im.alpha_composite(v, (int(cx - 220), int(cy - 150)))
    top = 'ĐÚNG RỒI!' if reveal else f['qtop']
    mid = (f['name'] + '!') if reveal else f['qmid']
    t1 = fit_text(top, 72, (255, 215, 60) if reveal else (255, 255, 255), 900, 8)
    im.alpha_composite(t1, (PW // 2 - t1.width // 2, 50))
    t2 = fit_text(mid, 110, f['rgb'] if reveal else ORANGE, 920, 11)
    im.alpha_composite(t2, (PW // 2 - t2.width // 2, 150))
    res = (im, [pos[k] for k, o in enumerate(opts) if o is f][0])
    _cache[key] = res
    return res


def scene_seg(fi, t):
    f = EP['friends'][fi]
    V = 260.0
    def vf(tt):
        if tt < 3.5: return V * 0.6
        if tt < 6: return V * (1 - ease_in_out((tt - 3.5) / 2.5))
        if tt < 22: return 0.0
        return V * ease_in_out((tt - 22) / 2)
    key = ('off', fi)
    if key not in _cache: _cache[key] = R.offsets(vf, SEG)
    off = _cache[key]; o = off[min(int(round(t * FPS)), len(off) - 1)]
    frame = world(o + fi * 3000, t, fi % 2)
    # Bíp
    if t < 6:
        bx = VW / 2 if t < 3.5 else VW / 2 - 900 * ease_in_out((t - 3.5) / 2.2)
        draw_veh(frame, 'car', bx, t, sc=1.15, dist=o, bob=math.sin(t * 14) * 2.5)
        if 0.3 <= t < 3.4: R.draw_bubble(frame, f['l1'], bx, GY - 290, t - 0.3, 3.1)
    # friend
    v = R.VEH[f['kind']]; s = vscale(v)
    if 3.5 <= t:
        if t < 6: fx = VW / 2 + 1100 * (1 - ease_out((t - 3.5) / 2.5))
        elif t < 22.5: fx = VW / 2
        else: fx = VW / 2 + 260 * (t - 22.5) ** 2
        if fx - v.L * s / 2 < VW + 50:
            moving = t < 6 or t >= 22.5
            draw_veh(frame, f['kind'], fx, t + 1.3, sc=s, left=t < 10, dist=o, bob=math.sin(t * 14) * 2.5 if moving else 0)
        fb = GY - v.Hh * s - 20
        for (a, b, txt) in [(6.2, 9.8, f['hello']), (16.4, 20.0, f['fl']), (20.2, 22.6, f['bye'])]:
            if a <= t < b: R.draw_bubble(frame, txt, fx, fb, t - a, b - a)
    # action
    if 10 <= t < 22:
        ta = t - 10
        caption(frame, f['act'], ta, 6.2, y=230)
        for k in range(3):
            tk = 1.4 + 1.1 * k
            if ta < tk: continue
            p = back_out((ta - tk) / 0.5) * clamp((11.5 - ta) / 0.4)
            if p <= 0: continue
            x = 220 + k * 320; y = 720 + 10 * math.sin(ta * 4 + k)
            paste_scaled(frame, EP['item'](f['items'][k]), x, y, 1.5 * p)
            paste_scaled(frame, text_img(str(k + 1), 110, (255, 215, 60), OL, 10), x, y - 170, p)
        snd(frame, f['sound'], VW / 2, 560, ta - 5.3)
        if ta > 5.6: R.stars_burst(frame, VW / 2, 760, ta - 5.6)
        if 'fx' in EP: EP['fx'](frame, f, ta)
    # quiz
    if t >= 24:
        tl = t - 24
        a = clamp(tl / 0.3)
        frame = R.dim(frame, 0.45 * a) if hasattr(R, 'dim') else frame
        reveal = tl >= 6.3
        panel, (ax, ay) = quiz_panel(fi, reveal)
        sc = back_out(tl / 0.35) if tl < 0.35 else 1
        paste_scaled(frame, panel, VW / 2, 860, sc)
        if 2.3 <= tl < 6.3:
            n = max(1, 3 - int((tl - 2.3) / 1.3)); ph = ((tl - 2.3) % 1.3) / 1.3
            paste_scaled(frame, text_img(str(n), 220, (255, 215, 60), OL, 16), VW / 2, 1500, 1.3 - 0.3 * ease_out(ph * 3))
        if reveal:
            R.stars_burst(frame, VW / 2 - 500 + ax, 860 - 500 + ay, tl - 6.3)
    return vignette(frame)


def scene_outro(t):
    F = EP['friends']
    frame = world(t * 60, t)
    if t < 8:
        frame = R.dim(frame, 0.3 * clamp(t / 0.4))
        caption(frame, 'HÔM NAY BÉ ĐÃ GẶP!', t, 8, y=200, sz=86, col=(255, 215, 60))
        for k, f in enumerate(F):
            r_, c_ = divmod(k, 2)
            cx = 280 + c_ * 520; cy = 650 + r_ * 480
            ck = 1.2 + 1.5 * k
            if t < ck - 0.3: continue
            sc = back_out((t - ck + 0.3) / 0.4)
            jump = -40 * math.sin(math.pi * (t - ck) / 0.6) if ck <= t < ck + 0.6 else 0
            im = _cache.get(('g', k))
            if im is None: im = pic(f['kind'], 460, 260); _cache[('g', k)] = im
            paste_scaled(frame, im, cx, cy + jump, sc, 'bottom')
            paste_scaled(frame, fit_text(f['tag'], 54, f['rgb'], 500, 6), cx, cy + 50, sc)
    else:
        tl = t - 8
        bob = -abs(math.sin(tl * 3)) * 18
        draw_veh(frame, 'car', VW / 2, t, sc=1.2, bob=bob)
        caption(frame, 'TẠM BIỆT!', tl, 6, y=330, sz=150, col=(255, 215, 60))
        paste_scaled(frame, fit_text('THEO DÕI ĐỂ XEM TẬP SAU NHÉ!', 70, (255, 255, 255), 1000, 8), VW / 2, 560, back_out((tl - 0.4) / 0.35) if tl > 0.4 else 0.01)
        if tl < 5.8: R.draw_bubble(frame, 'Hẹn gặp lại bé nhé! Bíp bíp!', VW / 2, GY - 300 + bob, tl, 5.8)
        R.confetti(frame, tl, n=40, seed=3)
    return vignette(frame)


def render_frame(si, t):
    kind, dur, arg = scenes()[si]
    if kind == 'intro': return scene_intro(t)
    if kind == 'seg': return scene_seg(arg, t)
    return scene_outro(t)


def render_scene(si):
    od = EP['out'] + '/scenes'; os.makedirs(od, exist_ok=True)
    kind, dur, arg = scenes()[si]
    n = int(round(dur * FPS)); tmp = f'{od}/s{si:02d}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-threads', '2', tmp],
                         stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(render_frame(si, i / FPS).convert('RGB').tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, f'{od}/s{si:02d}.mp4')


# ---------------- cover ----------------
def make_cover(path):
    F = EP['friends']
    sb = R.sunburst_col(0).rotate(8, resample=Image.BILINEAR); S = sb.width
    img = sb.crop(((S - VW) // 2, (S - VH) // 2, (S - VW) // 2 + VW, (S - VH) // 2 + VH)).convert('RGBA')
    R.rainbow(img, 10, 0, cx=VW / 2, cy=1350)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 1350, VW, VH], fill=(90, 90, 104)); d.rectangle([0, 1340, VW, 1352], fill=(230, 230, 230))
    t1 = fit_text(EP['title1'], 170, ORANGE, 1000, 18); img.alpha_composite(t1, (VW // 2 - t1.width // 2, 150))
    t2 = fit_text(EP['title2'], 130, (255, 255, 255), 1000, 14); img.alpha_composite(t2, (VW // 2 - t2.width // 2, 360))
    t3 = fit_text(EP['cover_sub'], 64, (255, 255, 255), 1000, 8); img.alpha_composite(t3, (VW // 2 - t3.width // 2, 560))
    a = pic(F[0]['kind'], 470, 330); img.alpha_composite(a, (20, 1060 - a.height))
    b = pic(F[1]['kind'], 470, 330); img.alpha_composite(b, (VW - 20 - b.width, 1060 - b.height))
    bip = pic('car', 760, 460); img.alpha_composite(bip, (VW // 2 - bip.width // 2, 1560 - bip.height))
    c = Cv(380, 380, 2); c.poly(star_pts(190, 190, 185, n=12, inner=0.82), (230, 40, 60), OL, 7)
    bd = c.img(); tb = text_img(EP['badge'], 84, (255, 255, 255), OL, 10)
    bd.alpha_composite(tb, ((380 - tb.width) // 2, (380 - tb.height) // 2))
    bd = bd.rotate(-12, resample=Image.BICUBIC, expand=True).resize((300, 300))
    img.alpha_composite(bd, (VW - 310, 640))
    vignette(img)
    img.convert('RGB').save(path)


# ---------------- voice script ----------------
def voice_lines():
    F = EP['friends']; L = []
    st = starts()
    for si, (kind, dur, arg) in enumerate(scenes()):
        S = st[si]
        if kind == 'intro':
            loc = [(0.2, 'N', 'Bé ơi! ' + EP['hook_voice']), (3.2, 'N', EP['title_voice']), (6.2, 'B', 'Bíp bíp! Đi cùng tớ nhé!')]
        elif kind == 'seg':
            f = F[arg]
            loc = [(0.3, 'B', f['l1']), (6.2, f['kind'], f['hello']), (10.2, 'N', f['act']),
                   (16.4, f['kind'], f['fl']), (20.2, f['kind'], f['bye']), (24.2, 'N', f['q']),
                   (26.3, 'N', 'Ba!'), (27.6, 'N', 'Hai!'), (28.9, 'N', 'Một!'), (30.4, 'N', f['a'])]
        else:
            loc = [(0.2, 'N', 'Hôm nay bé đã gặp:')]
            for k, f in enumerate(F): loc.append((1.3 + 1.5 * k, 'N', f['short'][0].upper() + f['short'][1:] + '!'))
            loc += [(8.2, 'B', 'Hẹn gặp lại bé nhé! Nhớ theo dõi để xem tập sau! Bíp bíp!')]
        for (t, r, s) in loc: L.append((S + t, r, s))
    L.sort(); return L


# ---------------- audio ----------------
SR = 44100
def _tone(f, dur, kind='sine', d=None, a=0.005):
    n = int(dur * SR); t = np.arange(n) / SR
    if kind == 'marimba': s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t / 0.05)
    elif kind == 'tri': s = 2 / np.pi * np.arcsin(np.sin(2 * np.pi * f * t))
    elif kind == 'bell': s = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.15)
    else: s = np.sin(2 * np.pi * f * t)
    e = np.minimum(1, t / a)
    if d: e = e * np.exp(-t / d)
    rel = min(n, int(0.02 * SR)); e[-rel:] *= np.linspace(1, 0, rel)
    return (s * e).astype(np.float32)


def _midi(m): return 440 * 2 ** ((m - 69) / 12)


def music_sfx(T):
    N = int(T * SR); mus = np.zeros(N, np.float32); sfx = np.zeros(N, np.float32)
    rng = np.random.default_rng(1)
    def add(buf, t, sig, g):
        i = int(t * SR)
        if i >= len(buf): return
        j = min(len(buf), i + len(sig)); buf[i:j] += sig[:j - i] * g
    def nz(dur, d):
        n = int(dur * SR); return (rng.standard_normal(n) * np.exp(-np.arange(n) / SR / d)).astype(np.float32)
    BPM = 116; beat = 60 / BPM; bar = 4 * beat
    progs = [[0, 5, 7, 0], [9, 5, 7, 0]]
    ch = {0: [60, 64, 67], 5: [65, 69, 72], 7: [67, 71, 74], 9: [69, 72, 76]}
    scale = [60, 62, 64, 67, 69, 72, 74, 76]
    r = random.Random(EP.get('seed', 5))
    mel = [[(k, r.choice(scale)) for k in range(8) if not (k % 2 and r.random() < 0.3)] for _ in range(4)]
    t = 0.0; b = 0
    while t < T - 1:
        root = progs[(b // 4) % 2][b % 4]
        for k in (0, 2): add(mus, t + k * beat, _tone(_midi(36 + root), beat * 1.6, 'tri', d=0.5), 0.22)
        for k in (1, 3):
            for m in ch[root]: add(mus, t + k * beat, _tone(_midi(m), 0.25, d=0.12), 0.05)
        for k in range(4):
            n = int(0.15 * SR); tt = np.arange(n) / SR
            kick = (np.sin(2 * np.pi * (110 * np.exp(-tt * 25) + 45) * tt) * np.exp(-tt * 18)).astype(np.float32)
            if k in (0, 2): add(mus, t + k * beat, kick, 0.35)
            else: add(mus, t + k * beat, nz(0.12, 0.04), 0.06)
            add(mus, t + (k + 0.5) * beat, nz(0.04, 0.008), 0.03)
        for (k, m) in mel[b % 4]: add(mus, t + k * beat / 2, _tone(_midi(m + 12), beat * 0.6, 'marimba', d=0.18), 0.12)
        t += bar; b += 1
    fo = int((T - 2.5) * SR); mus[fo:] *= np.linspace(1, 0, N - fo) ** 2
    def pop(t0, g=0.25):
        n = int(0.09 * SR); tt = np.arange(n) / SR
        add(sfx, t0, (np.sin(2 * np.pi * (300 + 1800 * tt / 0.09) * tt) * np.exp(-tt * 40)).astype(np.float32), g)
    def tada(t0, g=0.25):
        for k, m in enumerate([72, 76, 79, 84]): add(sfx, t0 + k * 0.09, _tone(_midi(m), 0.6 if k == 3 else 0.2, 'bell', d=0.3), g)
    def tick(t0): add(sfx, t0, _tone(1200, 0.06, d=0.015), 0.3)
    def whoosh(t0):
        n = int(0.7 * SR); add(sfx, t0, nz(0.7, 0.5) * np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.4, 0.3)
    st = starts()
    for si, (kind, dur, arg) in enumerate(scenes()):
        S = st[si]
        if kind == 'intro':
            pop(S + 0.15, 0.35); pop(S + 0.65); pop(S + 1.5); whoosh(S + 2.8); tada(S + 3.05); pop(S + 4.3, 0.35)
        elif kind == 'seg':
            whoosh(S + 3.6); pop(S + 6.2)
            for k in range(3): pop(S + 11.4 + 1.1 * k); add(sfx, S + 11.5 + 1.1 * k, _tone(_midi(79 + 2 * k), 0.8, 'bell', d=0.3), 0.18)
            tada(S + 15.6); whoosh(S + 22.4); pop(S + 24.1)
            for k in range(3): tick(S + 26.3 + 1.3 * k)
            tada(S + 30.3, 0.3)
        else:
            tada(S + 0.2)
            for k in range(4): pop(S + 1.2 + 1.5 * k)
            tada(S + 8.1)
    mix = mus * 0.55 + sfx
    mix = mix / (np.max(np.abs(mix)) + 1e-6) * 0.6
    return mix


def make_audio():
    from piper import PiperVoice
    from piper.config import SynthesisConfig
    V = PiperVoice.load(os.environ.get('VI_MODEL', '/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx'))
    PITCH = {'N': 1.0, 'B': 1.22}; PITCH.update(EP.get('pitch', {}))
    T = total(); N = int(T * SR)
    L = voice_lines(); voice = np.zeros(N, np.float32); squeezed = []
    for i, (t, r, s) in enumerate(L):
        win = (L[i + 1][0] if i + 1 < len(L) else T - 1.0) - t - 0.15
        buf = io.BytesIO()
        with wave.open(buf, 'wb') as w:
            V.synthesize_wav(s, w, syn_config=SynthesisConfig(length_scale=0.95 if r == 'B' else 1.0))
        p = PITCH.get(r, 1.0); sr0 = V.config.sample_rate
        af = f'asetrate={int(sr0 * p)},aresample={SR},atempo={1 / p:.4f}' if p != 1.0 else f'aresample={SR}'
        sig = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'wav', '-i', '-', '-af', af, '-ac', '1', '-f', 'f32le', '-'],
                                           input=buf.getvalue(), capture_output=True, check=True).stdout, np.float32)
        d0 = len(sig) / SR
        if d0 > win > 0.3:
            fct = min(1.45, d0 / win)
            sig = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af',
                                                f'atempo={fct:.4f}', '-f', 'f32le', '-'], input=sig.tobytes(), capture_output=True,
                                               check=True).stdout, np.float32)[:int(win * SR)].copy()
            squeezed.append((round(t, 1), s, round(d0, 2), round(win, 2)))
        sig = sig / (np.max(np.abs(sig)) + 1e-6) * 0.9
        a = int(t * SR); b = min(N, a + len(sig)); voice[a:b] += sig[:b - a]
    bg = music_sfx(T)[:N]
    env = np.convolve(np.abs(voice), np.ones(int(0.25 * SR)) / int(0.25 * SR), mode='same')
    env = np.clip(env / (env.max() * 0.25 + 1e-6), 0, 1)
    mix = bg * (1 - 0.6 * env) * 0.85 + voice * 0.95
    mix = mix / (np.max(np.abs(mix)) + 1e-6) * 0.92
    pcm = (np.clip(np.stack([mix, mix], 1), -1, 1) * 32767).astype(np.int16)
    with wave.open(EP['out'] + '/audio_voice.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print('lines', len(L), 'squeezed', len(squeezed))
    for q in squeezed: print(q)


def finalize():
    o = EP['out']; n = len(scenes()); T = total()
    make_cover(o + '/cover.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', o + '/cover.png', '-t', '1.5', '-r', '30', '-c:v', 'libx264',
                    '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', o + '/scenes/cover.mp4'], check=True)
    with open(o + '/list.txt', 'w') as fh:
        for i in range(n): fh.write(f"file 'scenes/s{i:02d}.mp4'\n")
        fh.write("file 'scenes/cover.mp4'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', o + '/list.txt', '-c', 'copy', o + '/video_noaudio.mp4'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', o + '/video_noaudio.mp4', '-i', o + '/audio_voice.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-af', f'afade=t=out:st={T - 1.5}:d=1.5,apad=whole_dur={T + 1.5}', '-c:a', 'aac', '-b:a', '192k',
                    '-movflags', '+faststart', '-t', str(T + 1.5), o + '/final.mp4'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', o + '/final.mp4', '-vf', 'scale=720:1280', '-c:v', 'libx264', '-preset', 'veryfast',
                    '-crf', '24', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', o + '/final720.mp4'], check=True)
    print('FINAL', T + 1.5, 'thumbnailOffset_ms', int((T + 0.75) * 1000))


def script_md():
    names = {'N': 'Người dẫn', 'B': 'Bíp'}
    for f in EP['friends']: names[f['kind']] = f['short'][0].upper() + f['short'][1:]
    rows = ['| Thời gian | Vai | Lời thoại |', '| --- | --- | --- |']
    for (t, r, s) in voice_lines():
        rows.append('| %d:%04.1f | %s | %s |' % (int(t // 60), t % 60, names.get(r, r), s))
    T = total()
    rows.append('| %d:%04.1f | — | Ảnh bìa 1,5 giây, nhạc tắt dần |' % (int(T // 60), T % 60))
    return '\n'.join(rows)


def run(cfg):
    EP.update(cfg)
    for f in EP['friends']:
        f.setdefault('qtop', 'AI ' + 'ĐÂY?'); f.setdefault('qmid', f['tag'] + '?')
    os.makedirs(EP['out'], exist_ok=True)
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd == 'preview':
        for spec in sys.argv[2:]:
            si, t = spec.split('@'); render_frame(int(si), float(t)).convert('RGB').save(f"{EP['out']}/prev_{si}_{t}.png")
    elif cmd == 'scenes':
        for si in map(int, sys.argv[2:]): render_scene(si); print('done', si, flush=True)
    elif cmd == 'nscenes': print(len(scenes()))
    elif cmd == 'audio': make_audio()
    elif cmd == 'final': finalize()
    elif cmd == 'script': print(script_md())
    elif cmd == 'cover': make_cover(EP['out'] + '/cover.png')

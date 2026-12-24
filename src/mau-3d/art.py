import math, random
from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H, FPS = 1920, 1080, 30
FD = '/home/claude/fontdl/package/'
F_XB = FD + '800ExtraBold/Baloo2_800ExtraBold.ttf'
OL = (45, 35, 60)
GLASS = (195, 232, 255)

RED = (232, 52, 60); YELLOW = (255, 202, 40); BLUE = (40, 112, 225)
GREEN = (70, 185, 80); WHITE = (252, 252, 252); PINK = (255, 125, 185)
PURPLE = (150, 85, 205); BROWN = (150, 98, 55); ORANGE = (255, 140, 30)
GROUND = 965  # wheel bottom y on screen

_fonts = {}
def font(sz):
    if sz not in _fonts:
        _fonts[sz] = ImageFont.truetype(F_XB, sz)
    return _fonts[sz]

_txt = {}
def text_img(s, sz, fill=(255, 255, 255), stroke=(45, 35, 60), sw=None):
    key = (s, sz, fill, stroke, sw)
    if key in _txt:
        return _txt[key]
    f = font(sz)
    if sw is None:
        sw = max(2, sz // 9) if stroke else 0
    bb = f.getbbox(s, stroke_width=sw)
    im = Image.new('RGBA', (bb[2] - bb[0] + 4, bb[3] - bb[1] + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((2 - bb[0], 2 - bb[1]), s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)
    _txt[key] = im
    return im


class Cv:
    def __init__(s, w, h, ss=3):
        s.w, s.h, s.ss = w, h, ss
        s.im = Image.new('RGBA', (int(w * ss), int(h * ss)), (0, 0, 0, 0))
        s.d = ImageDraw.Draw(s.im)

    def _p(s, v):
        return v * s.ss

    def rr(s, x0, y0, x1, y1, r, fill, ol=OL, w=5):
        k = s.ss
        s.d.rounded_rectangle([x0 * k, y0 * k, x1 * k, y1 * k], radius=r * k, fill=fill,
                              outline=ol if ol else None, width=int(w * k) if ol else 0)

    def el(s, cx, cy, rx, ry, fill, ol=OL, w=5):
        k = s.ss
        s.d.ellipse([(cx - rx) * k, (cy - ry) * k, (cx + rx) * k, (cy + ry) * k], fill=fill,
                    outline=ol if ol else None, width=int(w * k) if ol else 0)

    def poly(s, pts, fill, ol=OL, w=5):
        k = s.ss
        s.d.polygon([(x * k, y * k) for x, y in pts], fill=fill,
                    outline=ol if ol else None, width=int(w * k) if ol else 0)

    def ln(s, pts, fill=OL, w=5):
        k = s.ss
        s.d.line([(x * k, y * k) for x, y in pts], fill=fill, width=int(w * k), joint='curve')

    def arc(s, cx, cy, r, a0, a1, fill=OL, w=5):
        k = s.ss
        s.d.arc([(cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k], a0, a1, fill=fill, width=int(w * k))

    def pie(s, cx, cy, r, a0, a1, fill):
        k = s.ss
        s.d.pieslice([(cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k], a0, a1, fill=fill)

    def img(s):
        return s.im.resize((s.w, s.h), Image.LANCZOS)


def star_pts(cx, cy, r, n=5, inner=0.45, rot=-90):
    pts = []
    for i in range(n * 2):
        a = math.radians(rot + i * 180 / n)
        rr = r if i % 2 == 0 else r * inner
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def eyes(c, pts, r, blink):
    for (x, y) in pts:
        if blink:
            c.arc(x, y - r * 0.3, r * 0.9, 30, 150, OL, 5)
        else:
            c.el(x, y, r, r * 1.15, (255, 255, 255), OL, 4)
            c.el(x + r * 0.3, y + r * 0.12, r * 0.56, r * 0.62, (35, 30, 45), None)
            c.el(x + r * 0.48, y - r * 0.18, r * 0.2, r * 0.2, (255, 255, 255), None)


def smile(c, x, y, r):
    c.arc(x, y - r * 0.6, r, 25, 155, OL, 5)


def wells(c, xs, y, r):
    for x in xs:
        c.pie(x, y, r + 9, 180, 360, (70, 60, 80))


def lightbar(c, x0, y0, x1, y1, light):
    mid = (x0 + x1) / 2
    rc = (255, 60, 60) if light == 1 else (170, 50, 60)
    bc = (80, 160, 255) if light == 2 else (40, 70, 150)
    if light == 1:
        c.el(x0 + (mid - x0) / 2, (y0 + y1) / 2, 38, 26, (255, 120, 120, 255), None)
    if light == 2:
        c.el(mid + (x1 - mid) / 2, (y0 + y1) / 2, 38, 26, (140, 190, 255, 255), None)
    c.rr(x0, y0, mid, y1, 7, rc, OL, 4)
    c.rr(mid, y0, x1, y1, 7, bc, OL, 4)


def shade(col, f):
    return tuple(max(0, min(255, int(v * f))) for v in col[:3])


# ---------------- vehicles ----------------
# each builder: (L, Hh, wheels[(x,y,r)], draw(c, blink, light))

def v_car(col=ORANGE):
    def d(c, blink, light):
        c.rr(72, 22, 272, 112, 46, col)
        c.rr(100, 40, 252, 100, 22, GLASS, OL, 4)
        c.rr(8, 92, 352, 182, 34, col)
        wells(c, (85, 275), 172, 38)
        c.ln([(178, 104), (178, 170)], shade(col, 0.7), 4)
        c.rr(150, 122, 172, 130, 4, shade(col, 0.7), None)
        c.el(342, 122, 10, 13, (255, 245, 160), OL, 3)
        c.el(18, 118, 8, 11, (255, 90, 80), OL, 3)
        eyes(c, [(188, 70), (228, 70)], 17, blink)
        smile(c, 318, 156, 15)
    return 360, 210, [(85, 172, 38), (275, 172, 38)], d


def v_fire():
    def d(c, blink, light):
        c.rr(10, 105, 470, 205, 14, RED)
        c.rr(455, 45, 632, 205, 30, RED)
        c.rr(10, 158, 632, 172, 0, (255, 255, 255), None)
        c.rr(484, 64, 612, 132, 18, GLASS, OL, 4)
        c.rr(60, 92, 80, 110, 3, (170, 170, 185), OL, 3)
        c.rr(395, 92, 415, 110, 3, (170, 170, 185), OL, 3)
        c.rr(28, 76, 445, 96, 6, (215, 215, 225), OL, 4)
        for x in range(52, 430, 30):
            c.ln([(x, 79), (x, 93)], OL, 3)
        c.el(150, 132, 24, 24, (255, 215, 60), OL, 4)
        c.el(150, 132, 9, 9, (200, 150, 40), OL, 3)
        c.rr(270, 112, 380, 150, 6, shade(RED, 0.8), OL, 3)
        wells(c, (110, 250, 540), 222, 38)
        c.rr(608, 186, 642, 204, 6, (205, 205, 215), OL, 3)
        c.el(624, 150, 9, 11, (255, 245, 160), OL, 3)
        lightbar(c, 500, 26, 590, 46, light)
        eyes(c, [(532, 94), (572, 94)], 17, blink)
        smile(c, 552, 124, 11)
    return 645, 260, [(110, 222, 38), (250, 222, 38), (540, 222, 38)], d


def v_bus():
    def d(c, blink, light):
        c.rr(10, 40, 650, 245, 40, YELLOW)
        c.rr(10, 176, 650, 190, 0, (55, 50, 65), None)
        for i in range(4):
            x = 38 + i * 106
            c.rr(x, 66, x + 86, 140, 14, GLASS, OL, 4)
        c.rr(456, 68, 508, 232, 10, GLASS, OL, 4)
        c.ln([(482, 70), (482, 230)], OL, 3)
        c.rr(524, 60, 632, 150, 18, GLASS, OL, 4)
        wells(c, (130, 545), 260, 40)
        c.el(640, 212, 9, 12, (255, 245, 160), OL, 3)
        c.rr(610, 225, 655, 242, 6, (205, 205, 215), OL, 3)
        eyes(c, [(560, 96), (600, 96)], 17, blink)
        smile(c, 580, 130, 11)
    return 660, 300, [(130, 260, 40), (545, 260, 40)], d


def v_police():
    def d(c, blink, light):
        lightbar(c, 175, 8, 255, 30, light)
        c.rr(95, 26, 330, 115, 46, BLUE)
        c.rr(120, 44, 312, 104, 22, GLASS, OL, 4)
        c.rr(10, 95, 420, 190, 32, BLUE)
        c.rr(138, 112, 308, 176, 12, WHITE, OL, 4)
        c.poly(star_pts(223, 144, 24), (255, 205, 40), OL, 3)
        wells(c, (95, 335), 182, 38)
        c.el(410, 126, 10, 13, (255, 245, 160), OL, 3)
        c.el(18, 122, 8, 11, (255, 90, 80), OL, 3)
        eyes(c, [(250, 72), (290, 72)], 17, blink)
        smile(c, 385, 162, 14)
    return 430, 220, [(95, 182, 38), (335, 182, 38)], d


def v_garbage():
    gd = (40, 140, 60)
    def d(c, blink, light):
        c.rr(10, 40, 452, 212, 18, gd)
        for x in range(60, 430, 60):
            c.ln([(x, 56), (x, 196)], shade(gd, 0.75), 5)
        c.el(230, 126, 42, 42, (255, 255, 255), OL, 4)
        c.poly([(230, 98), (255, 140), (205, 140)], GREEN, OL, 3)
        c.rr(440, 72, 612, 212, 28, GREEN)
        c.rr(466, 90, 592, 150, 16, GLASS, OL, 4)
        wells(c, (100, 220, 525), 242, 38)
        c.el(605, 175, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(512, 116), (552, 116)], 16, blink)
        smile(c, 532, 144, 10)
    return 620, 280, [(100, 242, 38), (220, 242, 38), (525, 242, 38)], d


def v_amb():
    def d(c, blink, light):
        lightbar(c, 220, 24, 300, 46, light)
        c.rr(10, 44, 490, 205, 36, WHITE)
        c.rr(10, 150, 490, 166, 0, RED, None)
        c.rr(180, 72, 212, 136, 4, RED, None)
        c.rr(164, 88, 228, 120, 4, RED, None)
        c.rr(38, 66, 118, 120, 12, GLASS, OL, 4)
        c.rr(378, 64, 470, 136, 18, GLASS, OL, 4)
        wells(c, (105, 395), 222, 38)
        c.el(485, 182, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(408, 96), (444, 96)], 15, blink)
        smile(c, 426, 126, 10)
    return 500, 260, [(105, 222, 38), (395, 222, 38)], d


def v_ice():
    def d(c, blink, light):
        c.poly([(220, 64), (280, 64), (250, 122)], (230, 175, 105), OL, 4)
        c.el(234, 54, 22, 20, (255, 245, 210), OL, 4)
        c.el(266, 54, 22, 20, (255, 160, 200), OL, 4)
        c.el(250, 32, 20, 18, (150, 95, 60), OL, 4)
        c.rr(10, 114, 490, 275, 36, PINK)
        c.rr(118, 140, 302, 198, 8, (255, 245, 230), OL, 4)
        for i in range(6):
            x = 112 + i * 33
            c.poly([(x, 126), (x + 33, 126), (x + 33, 146), (x + 16, 156), (x, 146)],
                   (255, 255, 255) if i % 2 else (255, 80, 140), OL, 3)
        c.el(210, 230, 30, 22, (255, 255, 255), OL, 3)
        c.el(210, 230, 11, 11, (255, 125, 185), None)
        c.rr(378, 134, 470, 206, 18, GLASS, OL, 4)
        wells(c, (105, 395), 292, 38)
        c.el(485, 252, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(408, 166), (444, 166)], 15, blink)
        smile(c, 426, 196, 10)
    return 500, 330, [(105, 292, 38), (395, 292, 38)], d


def v_delivery():
    pl = (185, 130, 235)
    def d(c, blink, light):
        c.rr(10, 30, 442, 212, 14, PURPLE)
        c.rr(168, 78, 284, 168, 6, (210, 155, 95), OL, 4)
        c.rr(216, 78, 236, 168, 0, (240, 205, 140), None)
        c.ln([(168, 78), (284, 78)], OL, 4)
        c.rr(430, 82, 612, 212, 28, pl)
        c.rr(458, 98, 592, 150, 16, GLASS, OL, 4)
        wells(c, (110, 230, 525), 242, 38)
        c.el(605, 178, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(505, 120), (545, 120)], 15, blink)
        smile(c, 525, 145, 9)
    return 620, 280, [(110, 242, 38), (230, 242, 38), (525, 242, 38)], d


def v_dump():
    bd = (115, 75, 45)
    def d(c, blink, light):
        c.el(228, 78, 190, 44, (240, 200, 110), OL, 4)
        c.poly([(15, 72), (442, 72), (420, 218), (45, 218)], bd, OL, 5)
        for x in (110, 200, 290, 370):
            c.ln([(x, 82), (x, 208)], shade(bd, 0.75), 5)
        c.rr(432, 86, 612, 222, 28, BROWN)
        c.rr(458, 102, 592, 154, 16, GLASS, OL, 4)
        wells(c, (100, 230, 530), 252, 38)
        c.el(605, 186, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(505, 124), (545, 124)], 15, blink)
        smile(c, 525, 148, 9)
    return 620, 290, [(100, 252, 38), (230, 252, 38), (530, 252, 38)], d


BUILDERS = dict(car=v_car, fire=v_fire, bus=v_bus, police=v_police, garbage=v_garbage,
                amb=v_amb, ice=v_ice, delivery=v_delivery, dump=v_dump)
EMERGENCY = {'fire', 'police', 'amb'}

_wheel = {}
def wheel_frames(r):
    if r in _wheel:
        return _wheel[r]
    s = r + 4
    c = Cv(2 * s, 2 * s, 3)
    c.el(s, s, r, r, (50, 45, 60), OL, 4)
    c.el(s, s, r * 0.58, r * 0.58, (215, 215, 228), OL, 4)
    for i in range(5):
        a = math.radians(i * 72)
        c.el(s + r * 0.36 * math.cos(a), s + r * 0.36 * math.sin(a), r * 0.09, r * 0.09, (120, 120, 140), None)
    c.el(s, s, r * 0.15, r * 0.15, (255, 200, 40), OL, 3)
    base = c.img()
    frames = [base.rotate(-i * 3, resample=Image.BICUBIC) for i in range(24)]
    _wheel[r] = frames
    return frames


class Veh:
    def __init__(s, kind):
        s.kind = kind
        L, Hh, wh, d = BUILDERS[kind]()
        s.L, s.Hh, s.wheels = L, Hh, wh
        s.spr = {}
        lights = (0, 1, 2) if kind in EMERGENCY else (0,)
        for blink in (0, 1):
            for lt in lights:
                c = Cv(L, Hh, 3)
                d(c, blink, lt)
                im = c.img()
                s.spr[(blink, lt, 0)] = im
                s.spr[(blink, lt, 1)] = ImageOps.mirror(im)
        for (_, _, r) in wh:
            wheel_frames(r)

    def compose(s, blink=0, light=0, left=False, ang=0.0):
        """full RGBA image of vehicle incl wheels"""
        im = s.spr[(blink, light if (light and s.kind in EMERGENCY) else 0, int(left))].copy()
        for (wx, wy, r) in s.wheels:
            fr = wheel_frames(r)
            a = ang if not left else -ang
            idx = int((math.degrees(a) % 72) / 3) % 24
            wi = fr[idx]
            x = (s.L - wx) if left else wx
            im.alpha_composite(wi, (int(x - wi.width / 2), int(wy - wi.height / 2)))
        return im

    def draw(s, frame, x, ground=GROUND, blink=0, light=0, left=False, dist=0.0, bob=0.0, sx=1.0, scale=1.0):
        ang = dist / (s.wheels[0][2] if s.wheels else 40)
        if sx == 1.0 and scale == 1.0:
            im = s.spr[(blink, light if (light and s.kind in EMERGENCY) else 0, int(left))]
            top = int(ground - s.Hh + bob)
            frame.paste(im, (int(x), top), im)
            for (wx, wy, r) in s.wheels:
                fr = wheel_frames(r)
                a = ang if not left else -ang
                idx = int((math.degrees(a) % 72) / 3) % 24
                wi = fr[idx]
                px = (s.L - wx) if left else wx
                frame.paste(wi, (int(x + px - wi.width / 2), int(ground - s.Hh + wy - wi.height / 2)), wi)
            return
        im = s.compose(blink, light, left, ang)
        nw = max(2, int(s.L * scale * abs(sx)))
        nh = max(2, int(s.Hh * scale))
        im = im.resize((nw, nh), Image.BILINEAR)
        cx = x + s.L * scale / 2
        frame.paste(im, (int(cx - nw / 2), int(ground - nh + bob)), im)


# ---------------- background ----------------
def make_bg():
    rnd = random.Random(7)
    sky = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(sky)
    for y in range(H):
        t = y / 780
        c = (int(110 + 120 * t), int(195 + 45 * t), int(255 - 10 * t)) if y < 780 else (0, 0, 0)
        d.line([(0, y), (W, y)], fill=c)
    # sun
    c = Cv(360, 360, 2)
    for i in range(12):
        a = math.radians(i * 30)
        c.poly([(180 + 95 * math.cos(a - 0.12), 180 + 95 * math.sin(a - 0.12)),
                (180 + 165 * math.cos(a), 180 + 165 * math.sin(a)),
                (180 + 95 * math.cos(a + 0.12), 180 + 95 * math.sin(a + 0.12))], (255, 220, 80), None)
    c.el(180, 180, 100, 100, (255, 215, 60), (240, 170, 40), 6)
    sun = c.img()
    sky.paste(sun, (1560, -60), sun)
    # sidewalk, road, grass
    d.rectangle([0, 770, W, 795], fill=(205, 200, 195))
    d.rectangle([0, 790, W, 798], fill=(160, 155, 150))
    d.rectangle([0, 798, W, 1010], fill=(95, 95, 110))
    d.rectangle([0, 1010, W, 1020], fill=(230, 230, 230))
    d.rectangle([0, 1020, W, H], fill=(120, 200, 90))

    SW = 3840
    # clouds
    c = Cv(SW, 360, 2)
    for i in range(7):
        x = 150 + i * 540 + rnd.randint(-80, 80); y = rnd.randint(70, 250)
        for (dx, dy, r) in [(0, 0, 60), (55, -25, 70), (115, 0, 58), (55, 20, 55)]:
            c.el(x + dx, y + dy, r * 1.15, r, (255, 255, 255), None)
    clouds = c.img()
    # hills
    c = Cv(SW, 420, 2)
    for i in range(9):
        x = i * 480 + rnd.randint(-60, 60)
        c.el(x, 420, 420, 260 + rnd.randint(-60, 40), (125, 205, 110) if i % 2 else (105, 190, 100), None)
    hills = c.img()
    # trees & houses
    c = Cv(SW, 360, 2)
    x = 40
    i = 0
    while x < SW - 200:
        if i % 4 == 2:
            hc = rnd.choice([(255, 170, 150), (170, 210, 255), (255, 225, 150), (200, 170, 240)])
            c.rr(x, 200, x + 170, 360, 6, hc, OL, 4)
            c.poly([(x - 15, 205), (x + 85, 120), (x + 185, 205)], (215, 85, 70), OL, 4)
            c.rr(x + 25, 235, x + 70, 280, 6, GLASS, OL, 3)
            c.rr(x + 100, 270, x + 145, 360, 6, (150, 100, 70), OL, 3)
            x += 230
        else:
            g = rnd.choice([(60, 160, 70), (80, 180, 80), (50, 145, 90)])
            h = rnd.randint(0, 50)
            c.rr(x + 40, 230 - h // 2, x + 62, 360, 6, (140, 95, 60), OL, 4)
            for (dx, dy, r) in [(51, 170 - h, 62), (15, 210 - h, 45), (88, 210 - h, 45)]:
                c.el(x + dx, dy, r, r, g, OL, 4)
            x += 150 + rnd.randint(0, 60)
        i += 1
    trees = c.img()
    # road dashes + grass flowers (scroll 1.0)
    c = Cv(SW, 160, 2)
    for x in range(0, SW, 240):
        c.rr(x, 2, x + 130, 16, 6, (255, 255, 255), None)
    for k in range(60):
        fx = rnd.randint(0, SW); fy = rnd.randint(95, 150)
        col = rnd.choice([(255, 90, 120), (255, 220, 60), (255, 255, 255), (180, 120, 255)])
        for a in range(5):
            aa = math.radians(a * 72)
            c.el(fx + 7 * math.cos(aa), fy + 7 * math.sin(aa), 5, 5, col, None)
        c.el(fx, fy, 4, 4, (255, 200, 40), None)
    for k in range(120):
        fx = rnd.randint(0, SW)
        c.ln([(fx, 158), (fx + 4, 140)], (80, 160, 60), 3)
    road = c.img()
    return dict(sky=sky, clouds=clouds, hills=hills, trees=trees, road=road)


def scroll(frame, strip, off, y):
    sw = strip.width
    x = -int(off % sw)
    frame.paste(strip, (x, y), strip)
    if x + sw < W:
        frame.paste(strip, (x + sw, y), strip)


def landmark(label, roof):
    c = Cv(560, 420, 2)
    c.rr(20, 150, 540, 420, 10, (255, 245, 225), OL, 5)
    c.poly([(0, 160), (280, 40), (560, 160)], roof, OL, 5)
    for i in range(3):
        c.rr(60 + i * 160, 270, 140 + i * 160, 340, 8, GLASS, OL, 4)
    c.rr(225, 340, 335, 420, 8, shade(roof, 0.8), OL, 4)
    c.rr(60, 175, 500, 250, 14, roof, OL, 5)
    im = c.img()
    t = text_img(label, 50, (255, 255, 255), OL, 5)
    if t.width > 420:
        t = t.resize((420, int(t.height * 420 / t.width)), Image.LANCZOS)
    im.paste(t, (280 - t.width // 2, 212 - t.height // 2), t)
    return im


import sys as _sys, look3d as _l3
_l3.install(_sys.modules[__name__])

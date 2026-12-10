import sys, os, math, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
from PIL import Image, ImageDraw

BG = make_bg()
VEH = {k: Veh(k) for k in BUILDERS}

FRIENDS = [
    dict(kind='fire', name='XE CỨU HỎA', short='xe cứu hỏa', color='ĐỎ', rgb=RED, land='TRẠM CỨU HỎA', roof=RED,
         l0='Bíp bíp! Đi chơi nào!', l1='Ơ, ai đằng kia nhỉ?', act='Xe cứu hỏa phun nước dập lửa. Xì xì xì!',
         fl='Lửa tắt rồi! Mọi người an toàn rồi!', bye='Tớ đi làm đây! Hẹn gặp lại nhé!'),
    dict(kind='bus', name='XE BUÝT', short='xe buýt', color='VÀNG', rgb=YELLOW, land='TRƯỜNG HỌC', roof=(240, 150, 40),
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai đang đợi ở trường học thế nhỉ?', act='Xe buýt chở các bạn nhỏ đi học!',
         fl='Các bạn ngồi ngay ngắn nhé. Mình đến trường thôi!', bye='Tớ đi đây! Hẹn gặp lại nhé!'),
    dict(kind='police', name='XE CẢNH SÁT', short='xe cảnh sát', color='XANH DƯƠNG', rgb=BLUE, land='ĐỒN CẢNH SÁT', roof=BLUE,
         l0='Bíp bíp! Đường đẹp quá!', l1='Ơ, đèn nhấp nháy kia là ai vậy?', act='Xe cảnh sát giữ an toàn cho mọi người. Ò e ò e!',
         fl='Nhớ dừng lại khi đèn đỏ nhé!', bye='Tớ đi tuần tra đây! Hẹn gặp lại!'),
    dict(kind='garbage', name='XE RÁC', short='xe rác', color='XANH LÁ', rgb=GREEN, land='CÔNG VIÊN', roof=(60, 150, 70),
         l0='Bíp bíp! Đến công viên rồi!', l1='Ai đang dọn dẹp ở đó nhỉ?', act='Xe rác giữ cho đường phố sạch sẽ!',
         fl='Các bạn nhớ bỏ rác đúng chỗ nhé!', bye='Tớ đi dọn tiếp đây! Hẹn gặp lại!'),
    dict(kind='amb', name='XE CỨU THƯƠNG', short='xe cứu thương', color='TRẮNG', rgb=WHITE, land='BỆNH VIỆN', roof=(230, 70, 80),
         l0='Bíp bíp! Mình đi tiếp thôi!', l1='Ơ, ai đứng trước bệnh viện kia?', act='Xe cứu thương chở người bệnh đến bệnh viện. Ò e!',
         fl='Nghe tiếng tớ, các xe nhớ nhường đường nhé!', bye='Tớ đi giúp người bệnh đây! Hẹn gặp lại!'),
    dict(kind='ice', name='XE KEM', short='xe kem', color='HỒNG', rgb=PINK, land='TIỆM KEM', roof=(255, 110, 170),
         l0='Bíp bíp! Trời nóng quá!', l1='Ơ, nhạc vui vui ở đâu thế?', act='Xe kem bán kem mát lạnh. Ngon quá!',
         fl='Ai muốn ăn kem nào? Ngon lắm đó!', bye='Tớ đi bán kem đây! Hẹn gặp lại!'),
    dict(kind='delivery', name='XE TẢI', short='xe tải', color='TÍM', rgb=PURPLE, land='KHO HÀNG', roof=PURPLE,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai chở nhiều thùng hàng thế kia?', act='Xe tải chở hàng đi khắp nơi!',
         fl='Hàng đã xếp xong. Giao hàng thôi!', bye='Tớ đi giao hàng đây! Hẹn gặp lại!'),
    dict(kind='dump', name='XE BEN', short='xe ben', color='NÂU', rgb=BROWN, land='CÔNG TRƯỜNG', roof=(240, 160, 40),
         l0='Bíp bíp! Đây là công trường!', l1='Ai to khỏe thế kia nhỉ?', act='Xe ben chở cát để xây nhà!',
         fl='Đổ cát xong rồi! Xây nhà thôi!', bye='Tớ đi chở cát tiếp đây! Hẹn gặp lại!'),
]
BIP = dict(kind='car', name='XE CON BÍP', color='CAM', rgb=ORANGE)
COLOR_OPTS = [('ĐỎ', RED), ('VÀNG', YELLOW), ('XANH DƯƠNG', BLUE), ('XANH LÁ', GREEN), ('TRẮNG', WHITE),
              ('HỒNG', PINK), ('TÍM', PURPLE), ('NÂU', BROWN), ('CAM', ORANGE)]

SEG = 51.0  # 57s timeline with 18-24 (colour card) cut out
SCENES = [('intro', 30.0, None)]
for i in range(4): SCENES.append(('seg', SEG, i))
SCENES.append(('review', 20.0, 0))
for i in range(4, 8): SCENES.append(('seg', SEG, i))
SCENES.append(('review', 20.0, 1))
SCENES.append(('final', 70.0, None))
STARTS = []
_s = 0.0
for sc in SCENES:
    STARTS.append(_s); _s += sc[1]
TOTAL = _s

# ---------------- helpers ----------------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in_out(x): x = clamp(x); return x * x * (3 - 2 * x)
def back_out(x):
    x = clamp(x); c = 1.9
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def blink(t): return 1 if (t % 3.7) < 0.13 else 0


def wrap(s, sz, maxw):
    f = font(sz)
    words = s.split(' ')
    lines, cur = [], ''
    for w_ in words:
        tst = (cur + ' ' + w_).strip()
        if f.getlength(tst) <= maxw or not cur:
            cur = tst
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines


_bub = {}
def bubble_img(s):
    if s in _bub: return _bub[s]
    sz = 54
    lines = wrap(s, sz, 600)
    ims = [text_img(l, sz, OL, None, 0) for l in lines]
    tw = max(i.width for i in ims); th = sum(i.height for i in ims) + 6 * (len(ims) - 1)
    bw, bh = tw + 70, th + 50
    c = Cv(bw + 10, bh + 50, 2)
    c.rr(5, 5, bw + 5, bh + 5, 34, (255, 255, 255), OL, 5)
    c.poly([(bw / 2 - 22, bh + 1), (bw / 2 + 22, bh + 1), (bw / 2, bh + 40)], (255, 255, 255), None)
    c.ln([(bw / 2 - 22, bh + 5), (bw / 2, bh + 42), (bw / 2 + 22, bh + 5)], OL, 5)
    im = c.img()
    y = 5 + 25
    for i in ims:
        im.paste(i, (int(5 + (bw - i.width) / 2), int(y)), i); y += i.height + 6
    _bub[s] = im
    return im


def paste_scaled(frame, im, cx, cy, sc, anchor='center'):
    if sc <= 0.02: return
    if abs(sc - 1) > 0.01:
        im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if anchor == 'center':
        x, y = cx - im.width / 2, cy - im.height / 2
    else:  # bottom center
        x, y = cx - im.width / 2, cy - im.height
    frame.paste(im, (int(x), int(y)), im)


def draw_bubble(frame, s, cx, bottom, tl, dur):
    im = bubble_img(s)
    sc = back_out(tl / 0.25) if tl < 0.25 else (1 - ease_in_out((tl - (dur - 0.2)) / 0.2) if tl > dur - 0.2 else 1)
    cx = clamp(cx, im.width / 2 + 15, W - im.width / 2 - 15)
    paste_scaled(frame, im, cx, bottom, sc, 'bottom')


def caption(frame, s, tl, dur, y=95, sz=74, col=(255, 255, 255)):
    lines = wrap(s, sz, 1700)
    a = clamp(tl / 0.25) * clamp((dur - tl) / 0.25)
    for k, l in enumerate(lines):
        im = text_img(l, sz, col)
        dy = (1 - ease_out(tl / 0.35)) * -30
        if a < 1:
            im = im.copy(); al = im.getchannel('A').point(lambda v: int(v * a)); im.putalpha(al)
        frame.paste(im, (int(W / 2 - im.width / 2), int(y + k * (sz + 14) + dy)), im)


def dim(frame, a):
    ov = Image.new('RGB', (W, H), (20, 20, 50))
    return Image.blend(frame, ov, a)


def world(off, t, lm=None, lmx=0):
    f = BG['sky'].copy()
    scroll(f, BG['clouds'], off * 0.05 + t * 12, 40)
    scroll(f, BG['hills'], off * 0.2, 370)
    scroll(f, BG['trees'], off * 0.55, 430)
    if lm is not None and -600 < lmx < W:
        f.paste(lm, (int(lmx), 790 - lm.height), lm)
    scroll(f, BG['road'], off, 893)
    return f


def offsets(vfun, dur):
    n = int(round(dur * FPS)) + 2
    off = [0.0]
    for i in range(n):
        off.append(off[-1] + vfun(i / FPS) / FPS)
    return off


# ---------------- cached panels ----------------
_cache = {}
def color_card(name, color, rgb):
    key = ('cc', name)
    if key in _cache: return _cache[key]
    c = Cv(920, 600, 2)
    c.rr(10, 10, 910, 590, 50, (255, 248, 228), OL, 7)
    c.el(460, 270, 150, 150, rgb, OL, 7)
    c.el(410, 220, 35, 25, (255, 255, 255, 255) if rgb != WHITE else (230, 240, 255), None)
    im = c.img()
    t1 = text_img(name, 70, OL, None, 0)
    im.paste(t1, (460 - t1.width // 2, 40), t1)
    t2 = text_img('MÀU ' + color, 110, rgb, OL, 10)
    im.paste(t2, (460 - t2.width // 2, 440), t2)
    _cache[key] = im
    return im


def quiz_panels(fi):
    key = ('qz', fi)
    if key in _cache: return _cache[key]
    f = FRIENDS[fi]
    rnd = random.Random(100 + fi)
    others = [o for o in COLOR_OPTS if o[0] != f['color'] and o[0] != 'CAM']
    opts = rnd.sample(others, 2) + [(f['color'], f['rgb'])]
    rnd.shuffle(opts)
    PW, PH = 1400, 760
    def base(reveal):
        c = Cv(PW, PH, 2)
        c.rr(10, 10, PW - 10, PH - 10, 50, (255, 248, 228), OL, 7)
        for k, (cn, rgb) in enumerate(opts):
            cx = 250 + k * 450
            if reveal and cn == f['color']:
                c.el(cx, 520, 130, 130, (255, 215, 60), OL, 5)
            c.el(cx, 520, 105, 105, rgb, OL, 6)
        im = c.img()
        for k, (cn, rgb) in enumerate(opts):
            cx = 250 + k * 450
            t = text_img(cn, 54, OL, None, 0)
            im.paste(t, (cx - t.width // 2, 650), t)
            if reveal and cn != f['color']:
                v = Image.new('RGBA', (240, 240), (0, 0, 0, 0))
                ImageDraw.Draw(v).ellipse([4, 4, 236, 236], fill=(255, 248, 228, 190))
                im.alpha_composite(v, (cx - 120, 400))
                tv = Image.new('RGBA', (300, 80), (0, 0, 0, 0))
                ImageDraw.Draw(tv).rectangle([0, 0, 300, 80], fill=(255, 248, 228, 170))
                im.alpha_composite(tv, (cx - 150, 640))
        v = VEH[f['kind']].compose()
        sc = min(420 / v.width, 200 / v.height)
        v = v.resize((int(v.width * sc), int(v.height * sc)), Image.LANCZOS)
        im.paste(v, (PW // 2 - v.width // 2, 370 - v.height), v)
        q = ('ĐÚNG RỒI! MÀU ' + f['color'] + '!') if reveal else (f['name'] + ' MÀU GÌ?')
        t = text_img(q, 78, (255, 255, 255) if not reveal else (255, 215, 60), OL, 9)
        if t.width > PW - 80:
            t = t.resize((PW - 80, int(t.height * (PW - 80) / t.width)), Image.LANCZOS)
        im.paste(t, (PW // 2 - t.width // 2, 40), t)
        return im
    res = (base(False), base(True), opts)
    _cache[key] = res
    return res


def review_card(fr):
    key = ('rc', fr['name'])
    if key in _cache: return _cache[key]
    c = Cv(820, 380, 2)
    c.rr(8, 8, 812, 372, 40, (255, 250, 235), OL, 6)
    c.el(110, 290, 50, 50, fr['rgb'], OL, 5)
    im = c.img()
    v = VEH[fr['kind']].compose()
    sc = min(560 / v.width, 210 / v.height)
    v = v.resize((int(v.width * sc), int(v.height * sc)), Image.LANCZOS)
    im.paste(v, (410 - v.width // 2, 235 - v.height), v)
    t1 = text_img(fr['name'], 52, OL, None, 0)
    im.paste(t1, (190, 252), t1)
    t2 = text_img('MÀU ' + fr['color'], 52, fr['rgb'], OL, 6)
    im.paste(t2, (190, 300), t2)
    _cache[key] = im
    return im


def stars_burst(frame, cx, cy, t, n=10, r0=120, r1=260, col=(255, 215, 60)):
    d = ImageDraw.Draw(frame)
    p = clamp(t / 1.2)
    for k in range(n):
        a = k * 2 * math.pi / n + t * 0.8
        r = r0 + (r1 - r0) * ease_out(p)
        s = 34 * (1 - p * 0.4)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        d.polygon(star_pts(x, y, s), fill=col, outline=OL)


# ---------------- action props ----------------
def flame(d, x, y, s, t):
    if s <= 0.03: return
    for k, (dx, hh, col) in enumerate([(-28, 1.0, (255, 120, 30)), (22, 0.85, (255, 120, 30)), (0, 1.25, (255, 80, 30)),
                                       (-6, 0.7, (255, 220, 70))]):
        h = 120 * hh * s * (1 + 0.12 * math.sin(t * 17 + k * 2))
        w = 40 * s
        d.polygon([(x + dx * s - w, y), (x + dx * s + w, y), (x + dx * s + 6 * math.sin(t * 11 + k), y - h)], fill=col)


def kid(d, x, y, k, sc=1.0):
    skin = [(255, 214, 170), (240, 190, 140), (200, 150, 110), (255, 225, 190)][k % 4]
    hair = [(60, 40, 30), (30, 25, 25), (120, 70, 30), (40, 30, 20)][k % 4]
    r = 24 * sc
    d.ellipse([x - r, y - r, x + r, y + r], fill=skin, outline=OL, width=3)
    d.chord([x - r, y - r - 2, x + r, y + r * 0.2], 180, 360, fill=hair)
    d.ellipse([x - 9, y - 1, x - 3, y + 6], fill=OL); d.ellipse([x + 5, y - 1, x + 11, y + 6], fill=OL)
    d.arc([x - 8, y + 2, x + 10, y + 15], 20, 160, fill=OL, width=3)


def action(frame, kind, ta, fx):
    """ta: seconds since action start (0..12). friend faces right at fx."""
    d = ImageDraw.Draw(frame)
    v = VEH[kind]
    top = GROUND - v.Hh
    if kind == 'fire':
        s = 1.0 if ta < 3 else max(0.0, 1 - (ta - 3) / 6)
        flame(d, 1760, GROUND - 5, s, ta)
        if 1 < ta < 9.5:
            x0, y0 = fx + 448, top + 84
            x1, y1 = 1760, GROUND - 60
            for k in range(30):
                p = (ta * 1.3 + k / 30) % 1
                x = x0 + (x1 - x0) * p
                y = y0 + (y1 - y0) * p - 260 * 4 * p * (1 - p)
                r = 8 + 4 * math.sin(k)
                d.ellipse([x - r, y - r, x + r, y + r], fill=(90, 170, 255), outline=(40, 100, 200))
        if ta > 7:
            for k in range(6):
                p = ((ta - 7) * 0.4 + k / 6) % 1
                r = 20 + 40 * p
                g = int(200 + 40 * p)
                d.ellipse([1760 - r + 20 * math.sin(k + ta), GROUND - 80 - 260 * p - r,
                           1760 + r + 20 * math.sin(k + ta), GROUND - 80 - 260 * p + r], fill=(g, g, g))
    elif kind == 'bus':
        for i in range(4):
            tk = 1 + 1.5 * i
            if ta > tk:
                bx = fx + 38 + i * 106 + 43
                by = top + 116 - 10 * max(0, math.sin((ta - tk) * 6)) * clamp(1 - (ta - tk) / 1.5)
                kid(d, bx, by, i)
    elif kind == 'police':
        # traffic light
        x = 1760
        d.rectangle([x - 10, GROUND - 330, x + 10, GROUND], fill=(90, 90, 100), outline=OL, width=3)
        d.rounded_rectangle([x - 55, GROUND - 520, x + 55, GROUND - 320], 20, fill=(60, 60, 70), outline=OL, width=4)
        ph = int(ta / 3) % 3
        for k, col in enumerate([(255, 60, 60), (255, 210, 50), (60, 210, 90)]):
            on = (k == ph)
            cc = col if on else tuple(int(c * 0.3) for c in col)
            d.ellipse([x - 35, GROUND - 505 + k * 62, x + 35, GROUND - 435 + k * 62], fill=cc, outline=OL, width=3)
    elif kind == 'garbage':
        for k in range(4):
            tk = 1 + 2.2 * k
            sx, sy = 1700 + k * 55, GROUND - 25
            ex, ey = fx + 230, top + 60
            if ta < tk:
                p = None; x, y = sx, sy
            elif ta < tk + 1.3:
                p = (ta - tk) / 1.3
                x = sx + (ex - sx) * p; y = sy + (ey - sy) * p - 300 * 4 * p * (1 - p)
            else:
                continue
            d.ellipse([x - 28, y - 26, x + 28, y + 26], fill=(50, 90, 60), outline=OL, width=3)
            d.polygon([(x - 10, y - 24), (x + 10, y - 24), (x, y - 40)], fill=(50, 90, 60), outline=OL)
    elif kind == 'amb':
        for k in range(5):
            p = ((ta * 0.35) + k / 5) % 1
            x = fx + 190 + 60 * math.sin(k * 2 + ta)
            y = top + 40 - 300 * p
            s = 22
            col = (255, 90, 110)
            d.rectangle([x - s / 3, y - s, x + s / 3, y + s], fill=col)
            d.rectangle([x - s, y - s / 3, x + s, y + s / 3], fill=col)
    elif kind == 'ice':
        for k in range(8):
            tk = 0.5 + k * 1.2
            if ta < tk or ta > tk + 3: continue
            p = (ta - tk) / 3
            x = fx + 210 + (k % 2 * 2 - 1) * 180 * p + 30 * math.sin(p * 6)
            y = top + 140 - 340 * ease_out(p)
            d.polygon([(x - 18, y), (x + 18, y), (x, y + 44)], fill=(230, 175, 105), outline=OL)
            col = [(255, 160, 200), (255, 245, 210), (150, 95, 60), (170, 230, 170)][k % 4]
            d.ellipse([x - 22, y - 34, x + 22, y + 6], fill=col, outline=OL, width=3)
    elif kind == 'delivery':
        for k in range(4):
            tk = 1 + 2 * k
            if ta < tk: continue
            p = clamp((ta - tk) / 0.6)
            yb = GROUND - k * 82
            y = -100 + (yb + 100) * (p * p)
            x = 1700 + (12 if k % 2 else -8)
            d.rectangle([x - 55, y - 80, x + 55, y], fill=(210, 155, 95), outline=OL, width=4)
            d.rectangle([x - 10, y - 80, x + 10, y], fill=(240, 205, 140))
    elif kind == 'dump':
        g = clamp((ta - 1) / 8)
        px = fx - 70
        if g > 0:
            d.pieslice([px - 170 * g, GROUND - 90 * g, px + 170 * g, GROUND + 90 * g], 180, 360,
                       fill=(240, 200, 110), outline=OL, width=3)
        if 1 < ta < 9:
            rnd = random.Random(int(ta * 30))
            for k in range(40):
                p = rnd.random()
                x = fx + 30 - 80 * p + rnd.uniform(-15, 15)
                y = GROUND - 95 + (75 * p * p) + rnd.uniform(-8, 8) - 0
                d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(225, 180, 95))


# ---------------- scenes ----------------
def scene_seg(fi, t, cache):
    f = FRIENDS[fi]
    if t >= 18: t += 6  # skip the colour card at first meeting
    V = 230.0
    def vf(tt):
        if tt < 6: return V
        if tt < 8.5: return V * (1 - ease_in_out((tt - 6) / 2.5))
        if tt < 42: return 0.0
        if tt < 44: return V * ease_in_out((tt - 42) / 2)
        return V
    if 'off' not in cache:
        cache['off'] = offsets(vf, 57.0)
        cache['lm'] = landmark(f['land'], f['roof'])
    off = cache['off']
    i = min(int(round(t * FPS)), len(off) - 1)
    o = off[i]
    o9 = off[int(9 * FPS)]
    lmx = 1230 - 0.55 * (o - o9)
    frame = world(o, t, cache['lm'], lmx)
    bip = VEH['car']; fv = VEH[f['kind']]
    BX, FX = 330, 930
    moving = vf(t) > 5
    bip.draw(frame, BX, blink=blink(t), dist=o, bob=(math.sin(t * 14) * 2.5 if moving else 0))
    # friend
    light = (int(t * 4) % 2 + 1) if (f['kind'] in EMERGENCY and 26 <= t < 45) else 0
    fx = None; left = True; sx = 1.0
    if 6 <= t < 9.5:
        fx = 2120 + (FX - 2120) * ease_out((t - 6) / 3.5); left = True
        fdist = o + (2120 - fx)
    elif 9.5 <= t < 24:
        fx = FX; left = True; fdist = o9 + 2120 - FX
    elif 24 <= t < 26:
        fx = FX; c_ = math.cos(math.pi * (t - 24) / 2); left = c_ > 0; sx = max(0.04, abs(c_))
        fdist = o9 + 2120 - FX
    elif 26 <= t < 42:
        fx = FX; left = False; fdist = o9 + 2120 - FX
    elif t >= 42:
        fx = FX + 300 * (t - 42) ** 2; left = False; fdist = o + (fx - FX)
    if fx is not None and fx < W + 50:
        fv.draw(frame, fx, blink=blink(t + 1.3), light=light, left=left, dist=fdist, sx=sx,
                bob=(math.sin(t * 14) * 2.5 if (6 <= t < 9.5 or t >= 42) else 0))
    if 26 <= t < 38:
        action(frame, f['kind'], t - 26, FX)
    # bubbles
    bcx = BX + bip.L / 2; bbot = GROUND - bip.Hh - 18
    fcx = (fx + fv.L / 2) if fx is not None else 0; fbot = GROUND - fv.Hh - 18
    for (a, b, who, s) in [(0.3, 2.8, 'B', f['l0']), (3, 5.8, 'B', f['l1']), (10, 12.8, 'B', 'Chào bạn!'),
                           (13, 17.8, 'F', 'Chào Bíp! Tớ là ' + f['short'] + '!'), (32, 37.8, 'F', f['fl']),
                           (38, 41.8, 'F', f['bye']), (42, 44.8, 'B', 'Tạm biệt ' + f['short'] + '!')]:
        if a <= t < b:
            if who == 'B': draw_bubble(frame, s, bcx, bbot, t - a, b - a)
            else: draw_bubble(frame, s, fcx, fbot, t - a, b - a)
    if 26 <= t < 31.8:
        caption(frame, f['act'], t - 26, 5.8)
    if 45 <= t:
        tl = t - 45
        a = clamp(tl / 0.3) * clamp((12 - tl) / 0.3)
        frame = dim(frame, 0.4 * a)
        q, ans, opts = quiz_panels(fi)
        sc = back_out(tl / 0.35) if tl < 0.35 else (1 - ease_in_out((tl - 11.7) / 0.3) if tl > 11.7 else 1)
        panel = ans if tl >= 7 else q
        paste_scaled(frame, panel, W / 2, H / 2 + 10, sc)
        if 3 <= tl < 7:
            n = 3 - int((tl - 3) / 1.34)
            n = max(1, n)
            ph = ((tl - 3) % 1.34) / 1.34
            im = text_img(str(n), 170, (255, 215, 60), OL, 14)
            paste_scaled(frame, im, W / 2 + 560, H / 2 - 250, 1.3 - 0.3 * ease_out(ph * 3))
        if 7 <= tl < 11.7:
            k = [o_[0] for o_ in opts].index(f['color'])
            cx = W / 2 - 700 + 250 + k * 450
            stars_burst(frame, cx, H / 2 + 10 - 380 + 520, tl - 7)
    return frame



_sun = {}
def sunburst():
    if 'im' not in _sun:
        S = 2300
        im = Image.new('RGB', (S, S), (255, 196, 40))
        d = ImageDraw.Draw(im)
        for k in range(24):
            a0 = math.radians(k * 15); a1 = math.radians(k * 15 + 7.5)
            d.polygon([(S / 2, S / 2), (S / 2 + S * math.cos(a0), S / 2 + S * math.sin(a0)),
                       (S / 2 + S * math.cos(a1), S / 2 + S * math.sin(a1))], fill=(255, 150, 40))
        _sun['im'] = im
    return _sun['im']


def confetti(frame, t, n=60, seed=5):
    d = ImageDraw.Draw(frame)
    rnd = random.Random(seed)
    for k in range(n):
        x0 = rnd.uniform(0, W); sp = rnd.uniform(150, 320); ph = rnd.uniform(0, 12)
        y = (ph * 90 + t * sp) % (H + 100) - 50
        xx = x0 + 35 * math.sin(t * 2.3 + k)
        col = rnd.choice([RED, YELLOW, BLUE, GREEN, PINK, PURPLE, ORANGE, WHITE])
        d.polygon(star_pts(xx, y, rnd.uniform(12, 22), rot=t * 120 + k * 25), fill=col, outline=OL)


def intro_teaser(t):
    frame = world(t * 1800, t)
    for k, fr in enumerate(FRIENDS):
        v = VEH[fr['kind']]
        tk = 0.3 + 0.45 * k
        x = -v.L + 3200 * (t - tk)
        if -v.L < x < W:
            lt = (int(t * 8) % 2 + 1) if fr['kind'] in EMERGENCY else 0
            v.draw(frame, x, light=lt, dist=x * 2, bob=math.sin(t * 30 + k) * 3)
            d = ImageDraw.Draw(frame)
            for j in range(4):
                yy = GROUND - v.Hh * (0.2 + 0.2 * j)
                d.line([(x - 260 + 40 * j, yy), (x - 40, yy)], fill=(255, 255, 255), width=6)
    if t > 0.15:
        im = text_img('BÉ ƠI!', 190, (255, 215, 60), OL, 18)
        sc = back_out((t - 0.15) / 0.35) * (1 + 0.04 * math.sin(t * 9))
        paste_scaled(frame, im, W / 2, 170, sc)
    if t > 1.1:
        im = text_img('8 BẠN XE ĐANG CHỜ BÉ!', 104, (255, 255, 255), OL, 11)
        paste_scaled(frame, im, W / 2, 360, back_out((t - 1.1) / 0.35))
    if t < 0.35:
        frame = Image.blend(Image.new('RGB', (W, H), (255, 255, 255)), frame, t / 0.35)
    return frame


_WCH = {}
def wave_text(frame, s, sz, col, cy, t, t0, amp=20, sw=None):
    """title whose letters drop in one by one and then bob like a wave"""
    f = font(sz); sw_ = sw if sw is not None else max(2, sz // 9)
    full = f.getbbox(s, stroke_width=sw_)
    hh = full[3] - full[1] + 8
    chars = []
    for ch in s:
        if ch == ' ':
            chars.append(None); continue
        key = ('wch', ch, sz, col, sw_)
        if key not in _WCH:
            bb = f.getbbox(ch, stroke_width=sw_)
            im = Image.new('RGBA', (bb[2] - bb[0] + 4, hh), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((2 - bb[0], 4 - full[1]), ch, font=f, fill=col, stroke_width=sw_, stroke_fill=OL)
            _WCH[key] = im
        chars.append(_WCH[key])
    sp = int(sz * 0.28)
    widths = [c.width - 6 if c is not None else sp for c in chars]
    x = W / 2 - sum(widths) / 2
    for i, c in enumerate(chars):
        if c is not None:
            ti = t - t0 - i * 0.05
            if ti > 0:
                drop = -500 * (1 - back_out(ti / 0.45)) if ti < 0.45 else 0
                y = cy + drop + amp * math.sin(t * 5.5 - i * 0.55)
                sc = 1 + 0.08 * max(0, math.sin(t * 5.5 - i * 0.55))
                paste_scaled(frame, c, x + c.width / 2, y, sc)
        x += widths[i]


def balloons(frame, t, t0, n=12, seed=9):
    d = ImageDraw.Draw(frame)
    rnd = random.Random(seed)
    for k in range(n):
        x0 = rnd.uniform(60, W - 60); sp = rnd.uniform(160, 260); delay = rnd.uniform(0, 1.2)
        col = rnd.choice([RED, YELLOW, BLUE, GREEN, PINK, PURPLE, ORANGE])
        tt = t - t0 - delay
        if tt < 0: continue
        y = H + 120 - sp * tt
        if y < -200: continue
        x = x0 + 30 * math.sin(tt * 2 + k)
        r = rnd.uniform(38, 55)
        d.line([(x, y + r * 1.2), (x + 10 * math.sin(tt * 3 + k), y + r * 1.2 + 90)], fill=(90, 80, 100), width=3)
        d.polygon([(x - 8, y + r * 1.15 + 10), (x + 8, y + r * 1.15 + 10), (x, y + r * 1.15 - 2)], fill=col)
        d.ellipse([x - r, y - r * 1.2, x + r, y + r * 1.2], fill=col, outline=OL, width=4)
        d.ellipse([x - r * 0.5, y - r * 0.85, x - r * 0.15, y - r * 0.35], fill=(255, 255, 255))


def rainbow(frame, t, t0, cx=W / 2, cy=790):
    p = back_out((t - t0) / 0.6) if t > t0 else 0
    if p <= 0.02: return
    d = ImageDraw.Draw(frame)
    cols = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
    R = 760 * p
    for i, c in enumerate(cols):
        r = R - i * 46 * p
        if r <= 0: break
        d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=c, width=int(46 * p) + 1)


_sb_cols = [((255, 196, 40), (255, 150, 40)), ((120, 205, 255), (70, 160, 245)), ((255, 160, 200), (255, 110, 170)),
            ((150, 225, 120), (90, 190, 90))]
def sunburst_col(t):
    key = int(t * 0.7) % len(_sb_cols)
    if key not in _sun:
        S = 2300
        c1, c2 = _sb_cols[key]
        im = Image.new('RGB', (S, S), c1)
        d = ImageDraw.Draw(im)
        for k in range(24):
            a0 = math.radians(k * 15); a1 = math.radians(k * 15 + 7.5)
            d.polygon([(S / 2, S / 2), (S / 2 + S * math.cos(a0), S / 2 + S * math.sin(a0)),
                       (S / 2 + S * math.cos(a1), S / 2 + S * math.sin(a1))], fill=c2)
        _sun[key] = im
    return _sun[key]


def intro_title(t, base, cache):
    sb = sunburst_col(t).rotate(t * 25, resample=Image.BILINEAR)
    S = sb.width
    frame = sb.crop(((S - W) // 2, (S - H) // 2, (S - W) // 2 + W, (S - H) // 2 + H))
    rainbow(frame, t, 4.4)
    frame.paste(base.crop((0, 770, W, H)), (0, 770))
    balloons(frame, t, 4.4)
    confetti(frame, t)
    shake = 0
    if 4.5 <= t < 5.4:
        shake = 22 * math.exp(-(t - 4.5) * 6) * math.sin((t - 4.5) * 70)
    wave_text(frame, 'XE BÍP NHỎ', 190, ORANGE, 230 + shake, t, 4.35, sw=18)
    wave_text(frame, 'ĐI PHIÊU LƯU', 160, (255, 255, 255), 455 + shake * 0.6, t, 4.75, amp=16, sw=16)
    if t > 6.2:
        im = text_img('Học màu sắc và các loại xe', 70, (255, 255, 255), OL, 8)
        paste_scaled(frame, im, W / 2, 610, back_out((t - 6.2) / 0.35))
    if t > 8.5:
        frame = Image.blend(frame, base, clamp((t - 8.5) / 0.5))
    return frame


def scene_intro(t, cache):
    def vf(tt):
        return 0 if tt < 27 else 230 * ease_in_out((tt - 27) / 2)
    if 'off' not in cache: cache['off'] = offsets(vf, 30)
    o = cache['off'][min(int(round(t * FPS)), len(cache['off']) - 1)]
    bip = VEH['car']
    x = 780 if t < 27 else 780 + 300 * (t - 27) ** 2
    if t < 4.3:
        frame = intro_teaser(t)
    else:
        frame = world(o, t)
        if t < 9:
            frame = intro_title(t, frame, cache)
    if t >= 5.4:
        lift = 420 * (1 - back_out((t - 5.4) / 0.7)) if t < 6.1 else 0
        hop = -abs(math.sin((t - 6.1) * 5)) * 22 * clamp((8.5 - t) / 1) if 6.1 <= t < 8.5 else 0
        bip.draw(frame, x, blink=blink(t), dist=x + o, bob=lift + hop + (math.sin(t * 14) * 2.5 if t > 27 else 0))
    bcx = x + bip.L / 2; bbot = GROUND - bip.Hh - 18
    for (a, b, s) in [(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là Bíp, xe con màu cam!'),
                      (22, 26.8, 'Hôm nay tớ đi tìm bạn mới. Các bạn đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')]:
        if a <= t < b: draw_bubble(frame, s, bcx, bbot, t - a, b - a)
    if 17 <= t < 22:
        tl = t - 17
        a = clamp(tl / 0.3) * clamp((5 - tl) / 0.3)
        frame = dim(frame, 0.4 * a)
        sc = back_out(tl / 0.35) if tl < 0.35 else (1 - ease_in_out((tl - 4.7) / 0.3) if tl > 4.7 else 1)
        paste_scaled(frame, color_card('XE CON BÍP', 'CAM', ORANGE), W / 2, H / 2, sc)
    if 4.3 <= t < 4.6:
        frame = Image.blend(frame, Image.new('RGB', (W, H), (255, 255, 255)), 1 - (t - 4.3) / 0.3)
    return frame


def scene_review(ri, t, cache):
    frame = world(5000 * (ri + 1), t)
    frame = dim(frame, 0.25)
    caption(frame, 'ÔN BÀI NÀO!', t, 20, y=40, sz=100, col=(255, 215, 60))
    pos = [(80, 190), (1020, 190), (80, 640), (1020, 640)]
    for k in range(4):
        fr = FRIENDS[ri * 4 + k]
        tk = 2 + 4 * k
        if t < tk: continue
        tl = t - tk
        sc = back_out(tl / 0.4)
        if t > 19.7: sc *= clamp((20 - t) / 0.3)
        hi = 1.0 + (0.04 * math.sin(tl * 8) if tl < 3.8 else 0)
        im = review_card(fr)
        paste_scaled(frame, im, pos[k][0] + 410, pos[k][1] + 190, sc * hi)
    return frame


def scene_final(t, cache):
    def vf(tt): return 0
    frame = world(9000 + t * 60, t)
    allv = [BIP] + FRIENDS
    if t < 42:
        if t < 3.5:
            caption(frame, 'CÁC BẠN XE ĐI DIỄU HÀNH!', t, 3.5, y=80, sz=90, col=(255, 215, 60))
        for k, fr in enumerate(allv):
            tk = 3 + 4.5 * k
            v = VEH[fr['kind']]
            x = W / 2 - v.L / 2 + 520 * (t - (tk + 2.25))
            if -v.L - 50 < x < W + 50:
                lt = (int(t * 4) % 2 + 1) if fr['kind'] in EMERGENCY else 0
                v.draw(frame, x, blink=blink(t + k), light=lt, dist=x, bob=math.sin(t * 14 + k) * 2.5)
            if tk <= t < tk + 4.5:
                tl = t - tk
                a = clamp(tl / 0.25) * clamp((4.5 - tl) / 0.25)
                t1 = text_img(fr['name'], 84, (255, 255, 255))
                t2 = text_img('MÀU ' + fr['color'], 110, fr['rgb'], OL, 11)
                for im, y in ((t1, 150), (t2, 260)):
                    if a < 1:
                        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda vv: int(vv * a)))
                    frame.paste(im, (int(W / 2 - im.width / 2), y), im)
    elif t < 57:
        tl = t - 42
        frame = dim(frame, 0.3 * clamp(tl / 0.4))
        caption(frame, 'TẤT CẢ CÁC BẠN XE!', tl, 15, y=30, sz=90, col=(255, 215, 60))
        for k, fr in enumerate(allv):
            r, c = divmod(k, 3)
            cx = 340 + c * 620; by = 380 + r * 300
            v = VEH[fr['kind']]
            im = cache.get(('g', k))
            if im is None:
                im = v.compose(); s = min(470 / im.width, 190 / im.height)
                im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS); cache[('g', k)] = im
            ck = 4 + 1.1 * k
            jump = 0
            if ck <= tl < ck + 0.6:
                jump = -40 * math.sin(math.pi * (tl - ck) / 0.6)
            sc = back_out((tl - 0.1 * k) / 0.4)
            paste_scaled(frame, im, cx, by + jump, sc, 'bottom')
            lab = text_img('MÀU ' + fr['color'], 46, fr['rgb'], OL, 6)
            paste_scaled(frame, lab, cx, by + 40, sc)
            if tl >= ck:
                n = text_img(str(k + 1), 70, (255, 215, 60), OL, 8)
                paste_scaled(frame, n, cx - 230, by - 150, back_out((tl - ck) / 0.3))
    else:
        tl = t - 57
        bip = VEH['car']
        x = W / 2 - bip.L / 2
        bob = -abs(math.sin(tl * 3)) * 18
        bip.draw(frame, x, blink=blink(t), dist=0, bob=bob)
        caption(frame, 'TẠM BIỆT!', tl, 13, y=90, sz=150, col=(255, 215, 60))
        for (a, b, s) in [(0, 4.8, 'Cảm ơn các bạn đã đi cùng tớ hôm nay!'), (5, 9.8, 'Hẹn gặp lại các bạn nhé! Bíp bíp!')]:
            if a <= tl < b: draw_bubble(frame, s, W / 2, GROUND - bip.Hh - 18 + bob, tl - a, b - a)
        d = ImageDraw.Draw(frame)
        rnd = random.Random(3)
        for k in range(40):
            x0 = rnd.uniform(0, W); sp = rnd.uniform(80, 200); ph = rnd.uniform(0, 10)
            y = (ph * 100 + tl * sp) % (H + 100) - 50
            xx = x0 + 30 * math.sin(tl * 2 + k)
            col = rnd.choice([RED, YELLOW, BLUE, GREEN, PINK, PURPLE, ORANGE])
            d.polygon(star_pts(xx, y, 16, rot=tl * 90 + k * 20), fill=col)
        if tl > 10:
            frame = Image.blend(frame, Image.new('RGB', (W, H)), clamp((tl - 10) / 3))
    return frame


def render_frame(si, t, cache):
    kind, dur, arg = SCENES[si]
    if kind == 'intro': return scene_intro(t, cache)
    if kind == 'seg': return scene_seg(arg, t, cache)
    if kind == 'review': return scene_review(arg, t, cache)
    return scene_final(t, cache)


def render_scene(si, outdir='scenes'):
    os.makedirs(outdir, exist_ok=True)
    kind, dur, arg = SCENES[si]
    n = int(round(dur * FPS))
    out = f'{outdir}/s{si:02d}.mp4'
    tmp = f'{outdir}/s{si:02d}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                          '-pix_fmt', 'yuv420p', '-threads', '2', tmp], stdin=subprocess.PIPE)
    cache = {}
    for i in range(n):
        fr = render_frame(si, i / FPS, cache)
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, out)
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        for spec in sys.argv[2:]:
            si, t = spec.split('@'); si = int(si); t = float(t)
            render_frame(si, t, {}).save(f'/home/claude/prev_{si}_{t}.png')
    elif sys.argv[1] == 'scenes':
        for si in map(int, sys.argv[2:]):
            render_scene(si)
            print('done', si, flush=True)

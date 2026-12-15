"""Tập 18: Bé học thời tiết cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

CHEEK = (255, 150, 170); MOUTH = (200, 60, 80); DROP = (90, 170, 250)
RB = [(235, 60, 60), (255, 150, 40), (255, 215, 50), (80, 190, 80), (60, 150, 235), (70, 80, 190), (150, 90, 210)]


def cheeks(c, y=250):
    c.el(118, y, 24, 13, CHEEK, None); c.el(282, y, 24, 13, CHEEK, None)


def cloud_body(c, col, y0=0, ol=OL):
    pts = [(200, 210 + y0, 150, 110), (110, 230 + y0, 95, 80), (290, 230 + y0, 95, 80), (150, 150 + y0, 80, 75), (250, 140 + y0, 90, 85)]
    for (x, y, rx, ry) in pts:
        c.el(x, y, rx, ry, col, ol, 6)
    for (x, y, rx, ry) in pts:
        c.el(x, y, rx - 5, ry - 5, col, None)


def bolt_pts(x, y, s):
    return [(x, y), (x + 40 * s, y), (x + 15 * s, y + 55 * s), (x + 45 * s, y + 55 * s), (x - 20 * s, y + 140 * s),
            (x + 2 * s, y + 75 * s), (x - 25 * s, y + 75 * s)]


def flake(c, x, y, r, col=(255, 255, 255), w=6):
    for a in range(3):
        ra = math.radians(a * 60)
        c.ln([(x - r * math.cos(ra), y - r * math.sin(ra)), (x + r * math.cos(ra), y + r * math.sin(ra))], col, w)
    c.el(x, y, r * 0.25, r * 0.25, col, None)


def face(c, y, blink, er=22, mr=40):
    eyes(c, [(160, y), (240, y)], er, blink)
    c.arc(200, y + 30, mr, 25, 155, OL, 7)


def draw_char(c, k, blink=0):
    if k == 'nang':
        for i in range(12):
            a = math.radians(i * 30)
            c.poly([(200 + 140 * math.cos(a - 0.15), 200 + 140 * math.sin(a - 0.15)),
                    (200 + 195 * math.cos(a), 200 + 195 * math.sin(a)),
                    (200 + 140 * math.cos(a + 0.15), 200 + 140 * math.sin(a + 0.15))], (255, 180, 40), OL, 4)
        c.el(200, 200, 145, 145, (255, 215, 60), OL, 6)
        cheeks(c, 240); face(c, 185, blink)
    elif k == 'mua':
        cloud_body(c, (150, 170, 205), -30)
        for (x, y) in [(110, 330), (170, 360), (230, 335), (290, 365)]:
            c.poly([(x, y - 30), (x + 14, y), (x - 14, y)], DROP, None)
            c.el(x, y + 4, 14, 14, DROP, OL, 3)
        eyes(c, [(160, 185), (240, 185)], 20, blink)
        c.arc(200, 205, 30, 25, 155, OL, 6)
    elif k == 'gio':
        for (y, l) in [(120, 300), (200, 340), (280, 260)]:
            c.ln([(30, y), (30 + l, y)], (120, 200, 235), 26)
            c.arc(30 + l, y - 40, 40, 270, 90 + 360, (120, 200, 235), 26) if False else c.arc(30 + l, y - 38, 38, -90, 150, (120, 200, 235), 24)
        c.el(200, 210, 110, 100, (170, 225, 250), OL, 6)
        cheeks(c, 240)
        eyes(c, [(165, 195), (235, 195)], 18, blink)
        c.el(205, 248, 18, 14, MOUTH, OL, 4)
        c.el(260, 70, 26, 16, (90, 180, 80), OL, 4)
    elif k == 'may':
        cloud_body(c, (255, 255, 255))
        cheeks(c, 250); face(c, 210, blink)
    elif k == 'cauvong':
        for i, col in enumerate(RB):
            c.arc(200, 300, 190 - i * 18, 180, 360, col, 18)
        for x in (40, 360):
            cloud_body_small(c, x, 300)
        c.el(200, 255, 70, 60, (255, 240, 200), OL, 5)
        cheeks_small(c)
        eyes(c, [(178, 245), (222, 245)], 13, blink)
        c.arc(200, 262, 20, 25, 155, OL, 5)
    elif k == 'sam':
        cloud_body(c, (100, 100, 135), -40)
        c.poly(bolt_pts(195, 250, 1.0), (255, 215, 50), OL, 5)
        eyes(c, [(160, 175), (240, 175)], 20, blink)
        c.el(200, 222, 20, 16, MOUTH, OL, 4)
    elif k == 'tuyet':
        c.el(200, 300, 120, 95, (255, 255, 255), OL, 6)
        c.el(200, 150, 85, 80, (255, 255, 255), OL, 6)
        c.rr(120, 205, 280, 235, 12, (230, 60, 70), OL, 4)
        c.rr(225, 225, 255, 300, 8, (230, 60, 70), OL, 4)
        c.poly([(140, 90), (200, 0), (260, 90)], (60, 140, 230), OL, 5)
        c.el(200, 0, 18, 18, (255, 255, 255), OL, 4)
        eyes(c, [(170, 140), (230, 140)], 15, blink)
        c.poly([(200, 160), (250, 172), (200, 180)], (255, 140, 40), OL, 3)
        c.arc(200, 172, 26, 30, 150, OL, 5)
        for y in (280, 330):
            c.el(200, y, 9, 9, OL, None)
    elif k == 'suong':
        for (y, a) in [(110, 0), (200, 1), (290, 0)]:
            c.rr(20 + 40 * a, y - 30, 380 - 40 * (1 - a), y + 30, 30, (225, 230, 240), None)
        c.el(200, 200, 130, 115, (235, 238, 245), OL, 6)
        for (y, a) in [(150, 1), (260, 0)]:
            c.rr(40 + 30 * a, y - 14, 360 - 30 * a, y + 14, 14, (215, 220, 232), None)
        cheeks(c, 235)
        eyes(c, [(160, 195), (240, 195)], 18, blink)
        c.arc(200, 222, 26, 25, 155, OL, 6)


def cloud_body_small(c, x, y):
    for (dx, dy, r) in [(-30, 0, 30), (0, -18, 34), (30, 0, 30)]:
        c.el(x + dx, y + dy, r, r, (255, 255, 255), OL, 4)
    for (dx, dy, r) in [(-30, 0, 30), (0, -18, 34), (30, 0, 30)]:
        c.el(x + dx, y + dy, r - 4, r - 4, (255, 255, 255), None)


def cheeks_small(c):
    c.el(165, 270, 12, 7, CHEEK, None); c.el(235, 270, 12, 7, CHEEK, None)


def make_char(k):
    def builder():
        def d(c, blink, light):
            draw_char(c, k, blink)
        return 400, 400, [], d
    return builder


def F(kind, name, short, wx, tag, rgb, land, roof, pitch, l0, l1, act, fl, bye):
    return dict(kind=kind, name=name, short=short, wx=wx, tag=tag, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l1, act=act, fl=fl, bye=bye)


FRIENDS = [
    F('nang', 'BẠN NẮNG', 'bạn Nắng', 'trời nắng', 'NẮNG', (240, 160, 20), 'BÃI CỎ', (255, 190, 40), 1.12,
      'Bíp bíp! Trời sáng quá!', 'Ơ, ai tròn tròn sáng chói kia nhỉ?',
      'Trời nắng, bé đội mũ và uống nước nhé! Một ngụm, hai ngụm, ba ngụm!',
      'Tớ làm cho cây xanh lớn nhanh đó!', 'Nhớ đội mũ nhé! Hẹn gặp lại!'),
    F('may', 'BẠN MÂY', 'bạn Mây', 'trời nhiều mây', 'MÂY', (110, 160, 220), 'ĐỒI XANH', (120, 180, 240), 1.16,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai trắng bông bồng bềnh kia nhỉ?',
      'Mây trắng bồng bềnh trôi trên trời: một đám mây, hai đám mây, ba đám mây!',
      'Tớ trôi chầm chậm trên bầu trời xanh!', 'Tạm biệt! Hẹn gặp lại!'),
    F('gio', 'BẠN GIÓ', 'bạn Gió', 'trời có gió', 'GIÓ', (60, 170, 220), 'CÁNH ĐỒNG', (90, 190, 230), 1.06,
      'Bíp bíp! Ồ, mát quá!', 'Ơ, ai thổi vù vù kia nhỉ?',
      'Gió thổi vù vù! Lá bay, chong chóng quay, diều bay lên thật cao!',
      'Vù vù! Tớ giúp diều bay lên cao đó!', 'Vù vù! Tạm biệt! Hẹn gặp lại!'),
    F('mua', 'BẠN MƯA', 'bạn Mưa', 'trời mưa', 'MƯA', (60, 120, 210), 'NHÀ CỦA BÉ', (80, 140, 230), 0.96,
      'Bíp bíp! Trời tối dần rồi!', 'Ơ, ai đang làm rơi giọt nước kia?',
      'Trời mưa, tí tách tí tách! Bé mặc áo mưa, che ô và đi ủng nhé!',
      'Tớ tưới nước cho cây và hoa đó!', 'Tí tách! Tạm biệt! Hẹn gặp lại!'),
    F('sam', 'BẠN SẤM CHỚP', 'bạn Sấm Chớp', 'trời có sấm chớp', 'SẤM CHỚP', (90, 90, 150), 'NHÀ VĂN HÓA', (110, 110, 160), 0.84,
      'Bíp bíp! Ơ, mây đen kìa!', 'Ai có tia chớp vàng kia nhỉ?',
      'Đùng đoàng! Khi có sấm chớp, bé vào trong nhà ngồi cho an toàn nhé!',
      'Khi có tớ, các bạn ở trong nhà nhé!', 'Đùng đoàng! Tạm biệt! Hẹn gặp lại!'),
    F('cauvong', 'BẠN CẦU VỒNG', 'bạn Cầu Vồng', 'mưa tạnh, có cầu vồng', 'CẦU VỒNG', (220, 80, 150), 'VƯỜN HOA', (240, 120, 170), 1.2,
      'Bíp bíp! Mưa tạnh rồi!', 'Ơ, ai nhiều màu sắc thế kia?',
      'Mưa tạnh, nắng lên, cầu vồng xuất hiện: đỏ, cam, vàng, lục, lam, chàm, tím!',
      'Tớ có bảy màu, đẹp không nào?', 'Tạm biệt! Hẹn gặp lại!'),
    F('suong', 'BẠN SƯƠNG MÙ', 'bạn Sương Mù', 'trời có sương mù', 'SƯƠNG MÙ', (120, 130, 160), 'CHÂN NÚI', (150, 160, 190), 1.0,
      'Bíp bíp! Sáng sớm mát quá!', 'Ơ, ai trắng mờ mờ kia nhỉ?',
      'Sương mù trắng mờ, nhìn không rõ. Xe bật đèn và đi thật chậm nhé!',
      'Có tớ, các bạn xe nhớ bật đèn nhé!', 'Tạm biệt! Hẹn gặp lại!'),
    F('tuyet', 'BẠN TUYẾT', 'bạn Tuyết', 'trời có tuyết', 'TUYẾT', (60, 140, 230), 'XỨ LẠNH', (120, 180, 240), 1.1,
      'Bíp bíp! Ôi, lạnh quá!', 'Ơ, ai trắng tinh đội mũ xanh kia?',
      'Ở xứ lạnh, tuyết rơi trắng xóa. Bé mặc áo ấm, quàng khăn, đội mũ len nhé!',
      'Mình cùng nặn người tuyết nhé!', 'Tạm biệt! Hẹn gặp lại!'),
]


def cap(s): return s[0].upper() + s[1:]


for f in FRIENDS:
    f['job'] = f['wx']
    BUILDERS[f['kind']] = make_char(f['kind'])
    R.VEH[f['kind']] = Veh(f['kind'])

_mini = {}
def mini(k, sz=200):
    key = (k, sz)
    if key not in _mini:
        c = Cv(400, 400, 2); draw_char(c, k)
        im = c.img(); im = im.crop(im.getbbox())
        _mini[key] = C.fit_img(im, sz, sz)
    return _mini[key]


_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'hat':
        c.el(80, 110, 70, 22, (255, 205, 60), OL, 5)
        c.pie(80, 108, 44, 180, 360, (255, 205, 60))
        c.arc(80, 108, 44, 180, 360, OL, 5)
        c.rr(38, 94, 122, 106, 4, (240, 70, 80), None)
    elif name == 'bottle':
        c.rr(50, 40, 110, 150, 16, (150, 210, 255), OL, 5)
        c.rr(62, 15, 98, 42, 6, (60, 140, 230), OL, 4)
        c.rr(56, 90, 104, 144, 12, (90, 170, 250), None)
    elif name == 'cloud':
        cloud_body_small(c, 80, 90)
    elif name == 'leaf':
        c.el(80, 80, 50, 26, (100, 190, 80), OL, 4); c.ln([(35, 80), (125, 80)], (60, 140, 60), 3)
    elif name == 'kite':
        c.poly([(80, 10), (130, 60), (80, 120), (30, 60)], (240, 70, 90), OL, 5)
        c.ln([(80, 10), (80, 120)], OL, 3); c.ln([(30, 60), (130, 60)], OL, 3)
        c.ln([(80, 120), (70, 135), (90, 145), (75, 160)], OL, 3)
    elif name == 'pinwheel':
        for a in range(4):
            ra = math.radians(a * 90)
            col = [RED, YELLOW, BLUE, GREEN][a]
            c.poly([(80, 70), (80 + 50 * math.cos(ra), 70 + 50 * math.sin(ra)),
                    (80 + 50 * math.cos(ra + 0.9), 70 + 50 * math.sin(ra + 0.9))], col, OL, 3)
        c.el(80, 70, 7, 7, OL, None)
    elif name == 'drop':
        c.poly([(80, 50), (96, 90), (64, 90)], DROP, None)
        c.el(80, 96, 18, 18, DROP, OL, 3)
    elif name == 'umbrella':
        c.pie(80, 80, 66, 180, 360, (240, 70, 90))
        c.arc(80, 80, 66, 180, 360, OL, 5); c.ln([(14, 80), (146, 80)], OL, 4)
        c.ln([(80, 80), (80, 140)], OL, 6); c.arc(70, 140, 10, 0, 180, OL, 6)
    elif name == 'raincoat':
        c.poly([(80, 20), (130, 140), (30, 140)], (255, 210, 50), OL, 5)
        c.el(80, 40, 26, 24, (255, 210, 50), OL, 5)
        c.el(80, 46, 14, 14, (255, 214, 170), OL, 3)
    elif name == 'boot':
        c.rr(50, 20, 95, 120, 10, (240, 70, 90), OL, 5)
        c.rr(50, 100, 135, 140, 14, (240, 70, 90), OL, 5)
    elif name == 'house':
        c.rr(30, 70, 130, 150, 6, (255, 225, 160), OL, 5)
        c.poly([(15, 75), (80, 15), (145, 75)], (220, 80, 70), OL, 5)
        c.rr(65, 105, 95, 150, 4, (150, 100, 70), OL, 3)
    elif name == 'bolt':
        c.poly(bolt_pts(85, 10, 1.0), (255, 215, 50), OL, 5)
    elif name == 'flower':
        c.ln([(80, 150), (80, 80)], (80, 170, 70), 7)
        for a in range(6):
            ra = math.radians(a * 60)
            c.el(80 + 20 * math.cos(ra), 70 + 20 * math.sin(ra), 14, 14, (255, 130, 180), OL, 3)
        c.el(80, 70, 12, 12, (255, 215, 60), OL, 3)
    elif name == 'flake':
        flake(c, 80, 80, 50, (255, 255, 255), 9); flake(c, 80, 80, 50, (150, 200, 250), 4)
    elif name == 'scarf':
        c.rr(20, 50, 140, 85, 16, (230, 60, 70), OL, 5)
        c.rr(95, 70, 125, 150, 10, (230, 60, 70), OL, 5)
    elif name == 'beanie':
        c.pie(80, 110, 60, 180, 360, (60, 140, 230)); c.arc(80, 110, 60, 180, 360, OL, 5)
        c.rr(15, 100, 145, 130, 12, (255, 255, 255), OL, 5)
        c.el(80, 45, 16, 16, (255, 255, 255), OL, 4)
    elif name == 'coat':
        c.rr(35, 30, 125, 150, 18, (255, 140, 40), OL, 5)
        c.ln([(80, 30), (80, 150)], OL, 4)
        for y in (60, 90, 120): c.el(92, y, 5, 5, OL, None)
    elif name == 'snowman':
        c.el(80, 115, 40, 36, (255, 255, 255), OL, 5); c.el(80, 60, 28, 26, (255, 255, 255), OL, 5)
        eyes(c, [(70, 55), (90, 55)], 5, 0); c.poly([(80, 64), (100, 68), (80, 72)], (255, 140, 40), None)
    im = c.img(); _items[name] = im
    return im


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255)):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, text_img(s, 84, col, OL, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def count_items(frame, ta, names, x0=1300, y=400, until=6.0, nums=True):
    for k in range(len(names)):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((until - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 200; yy = y + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(names[k]), x, yy, p * 1.25)
        if nums:
            paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, yy - 130, p)


def overlay(frame, col, a):
    if a <= 0: return frame
    ov = Image.new('RGB', (W, H), col)
    frame.paste(Image.blend(frame, ov, a))


FBY = {f['kind']: f for f in FRIENDS}


def rain(frame, ta, n=40, seed=3, x0=0, x1=W):
    d = ImageDraw.Draw(frame)
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(x0, x1); sp = rnd.uniform(700, 1000); ph = rnd.uniform(0, 3)
        y = (ph * 400 + ta * sp) % (H + 100) - 60
        d.line([(x, y), (x - 10, y + 36)], fill=(120, 180, 255), width=5)


def snow(frame, ta, n=50, seed=4):
    d = ImageDraw.Draw(frame)
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(0, W); sp = rnd.uniform(80, 160); ph = rnd.uniform(0, 12)
        y = (ph * 90 + ta * sp) % (H + 60) - 30
        xx = x + 30 * math.sin(ta * 1.5 + k)
        r = rnd.uniform(6, 12)
        d.ellipse([xx - r, y - r, xx + r, y + r], fill=(255, 255, 255), outline=(170, 200, 240), width=2)


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    top = GROUND - 400
    cx = fx + 200
    if kind == 'nang':
        count_items(frame, ta, ['bottle', 'bottle', 'bottle'], until=6.0)
        if ta < 6:
            paste_scaled(frame, item('hat'), 330 + 180, 720, 1.3 * back_out(ta / 0.5))
        R.stars_burst(frame, cx, top + 200, ta % 3, n=8, r0=150, r1=260, col=(255, 235, 120))
        snd_text(frame, 'ĐỘI MŨ, UỐNG NƯỚC!', 1500, 260, ta, 0.4, (255, 215, 60))
        snd_text(frame, 'NẮNG ẤM QUÁ!', 1550, 380, ta, 6.5, (255, 255, 255))
        return True
    if kind == 'may':
        count_items(frame, ta, ['cloud', 'cloud', 'cloud'], until=6.0)
        for k in range(3):
            x = (1300 + k * 300 + ta * 40) % (W + 200) - 100
            if ta > 6: paste_scaled(frame, item('cloud'), x, 250 + 60 * k, 1.4)
        snd_text(frame, 'BỒNG BỀNH…', 1550, 260, ta, 6.5, (255, 255, 255))
        return True
    if kind == 'gio':
        d = ImageDraw.Draw(frame)
        for k in range(6):
            p = ((ta * 0.6) + k / 6) % 1
            x = 300 + 1700 * p; y = 300 + 80 * k + 30 * math.sin(ta * 3 + k)
            d.line([(x - 160, y), (x, y)], fill=(255, 255, 255), width=8)
            paste_scaled(frame, item('leaf'), x + 30, y + 30 * math.sin(ta * 5 + k), 0.6)
        if ta > 2:
            pw = item('pinwheel').rotate(-ta * 400, resample=Image.BICUBIC)
            paste_scaled(frame, pw, 1450, 560, 1.4 * back_out((ta - 2) / 0.5))
        if ta > 3.5:
            p = clamp((ta - 3.5) / 3)
            paste_scaled(frame, item('kite'), 1700 + 40 * math.sin(ta * 2), 700 - 450 * ease_out(p), 1.4)
        snd_text(frame, 'VÙ VÙ!', cx, top - 30, ta, 0.6, (255, 255, 255))
        snd_text(frame, 'DIỀU BAY CAO!', 1550, 250, ta, 6.5, (255, 215, 60))
        return True
    if kind == 'mua':
        overlay(frame, (60, 70, 110), 0.35 * clamp(ta / 0.8) * clamp((12 - ta) / 0.5))
        rain(frame, ta)
        count_items(frame, ta, ['raincoat', 'umbrella', 'boot'], until=11.5, nums=False)
        snd_text(frame, 'TÍ TÁCH!', cx, top - 40, ta, 0.4, (180, 220, 255))
        snd_text(frame, 'TÍ TÁCH!', cx, top - 40, ta, 6.5, (180, 220, 255))
        return True
    if kind == 'sam':
        fl = 1 if (ta % 3.0) < 0.15 else 0
        overlay(frame, (40, 40, 80), 0.4 * clamp(ta / 0.8) * clamp((12 - ta) / 0.5))
        if fl: overlay(frame, (255, 255, 240), 0.5)
        if fl or ((ta % 3.0) < 0.4):
            paste_scaled(frame, item('bolt'), 1450, 330, 2.2)
        if ta > 4:
            paste_scaled(frame, item('house'), 1650, 650, 2.2 * back_out((ta - 4) / 0.5))
            R.stars_burst(frame, 1650, 650, ta - 4, col=(255, 235, 120))
        snd_text(frame, 'ĐÙNG ĐOÀNG!', 1500, 240, ta, 0.2, (255, 215, 60))
        snd_text(frame, 'VÀO NHÀ NHÉ!', 1650, 400, ta, 4.2, (255, 255, 255))
        return True
    if kind == 'cauvong':
        d = ImageDraw.Draw(frame)
        p = clamp(ta / 6)
        for i, col in enumerate(RB):
            if p * 7 > i:
                r = 300 - i * 26
                d.arc([1610 - r, 900 - r, 1610 + r, 900 + r], 180, 360, fill=col, width=26)
        for k in range(7):
            tk = 0.4 + 0.8 * k
            if ta > tk:
                paste_scaled(frame, text_img(['ĐỎ', 'CAM', 'VÀNG', 'LỤC', 'LAM', 'CHÀM', 'TÍM'][k], 52, RB[k], OL, 7),
                             1080 + 140 * k, 230, back_out((ta - tk) / 0.4) * clamp((6.8 - ta) / 0.4))
        if ta > 6.5:
            for k in range(4):
                paste_scaled(frame, item('flower'), 1250 + 160 * k, 1078, 0.8 * back_out((ta - 6.5 - 0.3 * k) / 0.5), 'bottom')
        snd_text(frame, 'ĐẸP QUÁ!', 1500, 300, ta, 7.0, (255, 255, 255))
        return True
    if kind == 'suong':
        a = 0.55 * clamp(ta / 1.0) * clamp((12 - ta) / 0.5)
        overlay(frame, (230, 234, 242), a)
        if ta > 3.5:
            d = ImageDraw.Draw(frame, 'RGBA')
            bx = 330 + 360
            d.polygon([(bx, 880), (bx + 700, 780), (bx + 700, 1000)], fill=(255, 245, 160, 120))
            R.VEH['car'].draw(frame, 330, blink=0)
        snd_text(frame, 'BẬT ĐÈN!', 900, 640, ta, 3.6, (255, 215, 60))
        snd_text(frame, 'ĐI THẬT CHẬM!', 1500, 300, ta, 6.5, (255, 255, 255))
        return True
    if kind == 'tuyet':
        overlay(frame, (200, 225, 255), 0.25 * clamp(ta / 0.8) * clamp((12 - ta) / 0.5))
        snow(frame, ta)
        count_items(frame, ta, ['coat', 'scarf', 'beanie'], until=6.0, nums=False)
        if ta > 6.2:
            paste_scaled(frame, item('snowman'), 1600, 1078, 2.2 * back_out((ta - 6.2) / 0.5), 'bottom')
        snd_text(frame, 'LẠNH QUÁ!', cx, top - 40, ta, 0.4, (200, 230, 255))
        snd_text(frame, 'NẶN NGƯỜI TUYẾT!', 1500, 300, ta, 6.6, (255, 255, 255))
        return True
    return False


def quiz_icon(o):
    return mini(o['kind'], 200)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'ĐÂU LÀ', f['name'] + '?', ORANGE


def quiz_voice(f):
    return ('Đố các bạn: đâu là ' + f['short'] + '?',
            'Đúng rồi! Đây là ' + f['short'] + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=False, quiz_voice=quiz_voice,
    teaser='TẬP 18: BÉ HỌC THỜI TIẾT!', title1='BÉ HỌC', title2='THỜI TIẾT',
    subtitle='Cùng xe Bíp: nắng, mưa, gió, mây và cầu vồng',
    preview_title='HÔM NAY HỌC THỜI TIẾT!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay mình học về thời tiết. Đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Tám người bạn thời tiết đang chờ bé đó!'),
                 (4.6, 'N', 'Bé học thời tiết!'), (5.9, 'N', 'Cùng xe Bíp: nắng, mưa, gió, mây và cầu vồng!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay mình gặp bạn Nắng, bạn Mưa, bạn Gió và nhiều bạn nữa!'),
                 (22, 'B', 'Hôm nay mình học về thời tiết. Đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ': ' + f['wx'] + '!',
    parade_title='CÁC BẠN THỜI TIẾT DIỄU HÀNH!', parade_voice='Các bạn thời tiết cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ': ' + f['wx'] + '!',
    grid_title='TẤT CẢ CÁC BẠN THỜI TIẾT!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/B18',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('BÉ HỌC THỜI TIẾT', 'Nắng • Mưa • Gió • Mây • Cầu vồng', 'TẬP 18', ['nang', 'mua', 'cauvong'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

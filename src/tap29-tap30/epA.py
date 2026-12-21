"""Tập 29: Xe Bíp nhỏ ngày mưa – gặp các bạn xe giúp mọi người khi trời mưa, rồi cầu vồng xuất hiện."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

WATER = (110, 190, 245); BOWL = (250, 250, 245); SOUP = (250, 225, 160)
UMB = [(235, 60, 70), (255, 200, 40), (60, 150, 230), (90, 190, 90), (240, 110, 180)]
RB = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]


def headlight(c, x, y):
    c.el(x, y, 8, 11, (255, 245, 160), OL, 3)


def cabin(c, x0, y0, x1, y1, col, blink):
    c.rr(x0, y0, x1, y1, 28, col)
    c.rr(x0 + 22, y0 + 16, x1 - 16, y0 + 70, 16, GLASS, OL, 4)
    c.rr(x0, y0, x1, y1, 28, None, OL, 5)
    cx = (x0 + x1) / 2 + 10
    eyes(c, [(cx - 22, y0 + 43), (cx + 20, y0 + 43)], 15, blink)
    smile(c, cx, y0 + 92, 11)
    headlight(c, x1 - 6, y0 + 105)


def front(c, x0, y0, x1, col, blink, bottom):
    c.rr(x0, y0 + 80, x1 + 40, bottom, 18, col, OL, 5)
    cabin(c, x0, y0, x1, bottom, col, blink)
    headlight(c, x1 + 34, bottom - 40)


def umbrella(c, x, y, s=1.0, col=RED, handle=True):
    r = 70 * s
    c.pie(x, y, r, 180, 360, col)
    c.arc(x, y, r, 180, 360, OL, max(3, int(5 * s)))
    c.ln([(x - r, y), (x + r, y)], OL, max(3, int(4 * s)))
    c.el(x, y - r - 6 * s, 7 * s, 7 * s, OL, None)
    if handle:
        c.ln([(x, y), (x, y + 70 * s)], OL, max(3, int(7 * s)))
        c.arc(x - 14 * s, y + 70 * s, 14 * s, 0, 180, OL, max(3, int(7 * s)))


def boot(c, x, y, s=1.0, col=(255, 200, 40)):
    c.poly([(x - 30 * s, y - 80 * s), (x + 20 * s, y - 80 * s), (x + 20 * s, y - 10 * s), (x + 55 * s, y - 5 * s),
            (x + 60 * s, y + 20 * s), (x - 30 * s, y + 20 * s)], col, OL, max(3, int(5 * s)))
    c.rr(x - 34 * s, y - 92 * s, x + 24 * s, y - 72 * s, 6 * s, shade(col, 0.85), OL, max(3, int(4 * s)))
    c.ln([(x - 30 * s, y + 12 * s), (x + 58 * s, y + 12 * s)], OL, max(3, int(4 * s)))


def drop(c, x, y, s=1.0, col=WATER):
    c.poly([(x, y - 45 * s), (x - 26 * s, y), (x + 26 * s, y)], col, None)
    c.el(x, y + 8 * s, 28 * s, 28 * s, col, None)
    c.arc(x, y + 8 * s, 28 * s, -40, 220, OL, max(3, int(4 * s)))
    c.ln([(x - 22 * s, y - 6 * s), (x, y - 45 * s), (x + 22 * s, y - 6 * s)], OL, max(3, int(4 * s)))
    c.el(x - 9 * s, y + 4 * s, 6 * s, 9 * s, (255, 255, 255), None)


def bowl(c, x, y, s=1.0):
    for k in range(3):
        xx = x - 25 * s + k * 25 * s
        c.arc(xx + 8 * s, y - 50 * s, 14 * s, 100, 260, (200, 200, 210), max(3, int(4 * s)))
    c.pie(x, y - 10 * s, 60 * s, 0, 180, BOWL)
    c.arc(x, y - 10 * s, 60 * s, 0, 180, OL, max(3, int(5 * s)))
    c.el(x, y - 10 * s, 60 * s, 14 * s, SOUP, OL, max(3, int(4 * s)))
    c.ln([(x - 60 * s, y - 10 * s), (x + 60 * s, y - 10 * s)], OL, 1)
    c.rr(x - 50 * s, y + 16 * s, x + 50 * s, y + 24 * s, 3, (90, 160, 230), None)


def branch(c, x, y, s=1.0):
    c.ln([(x - 60 * s, y + 30 * s), (x + 60 * s, y - 30 * s)], (130, 85, 50), max(4, int(14 * s)))
    c.ln([(x, y), (x + 20 * s, y + 35 * s)], (130, 85, 50), max(3, int(9 * s)))
    for (dx, dy) in [(-40, 0), (35, -45), (65, -20), (25, 40), (-10, -30)]:
        c.el(x + dx * s, y + dy * s, 22 * s, 15 * s, (90, 180, 80), OL, max(2, int(3 * s)))


# ---------------- characters ----------------
def v_umb():           # xe chở ô
    col = (240, 90, 120)
    def d(c, blink, light):
        for k, cc in enumerate(UMB):
            umbrella(c, 70 + k * 105, 140 - (k % 2) * 30, 0.75, cc, handle=True)
        c.rr(10, 190, 560, 320, 14, col, OL, 6)
        c.rr(10, 190, 560, 214, 2, shade(col, 1.2), None)
        c.rr(10, 190, 560, 320, 14, None, OL, 6)
        umbrella(c, 285, 290, 0.6, (255, 255, 255), handle=False)
        c.ln([(560, 300), (575, 300)], OL, 8)
        front(c, 575, 140, 735, col, blink, 345)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_pump():          # xe hút nước
    col = (60, 120, 200)
    def d(c, blink, light):
        c.rr(10, 110, 545, 300, 90, (220, 225, 235), OL, 6)
        c.rr(40, 140, 515, 165, 12, (245, 248, 255), None)
        c.rr(10, 110, 545, 300, 90, None, OL, 6)
        drop(c, 280, 205, 1.1)
        # hose to the ground
        c.ln([(30, 220), (0, 260), (-10, 330)], OL, 22); c.ln([(30, 220), (0, 260), (-10, 330)], (60, 60, 70), 13)
        c.rr(10, 300, 560, 322, 6, (80, 80, 95), OL, 4)
        c.ln([(545, 300), (575, 300)], OL, 8)
        front(c, 575, 140, 735, col, blink, 345)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_tow():           # xe cứu hộ
    col = (255, 170, 30)
    def d(c, blink, light):
        c.rr(395, 78, 405, 222, 3, (90, 90, 105), OL, 3)
        c.rr(330, 40, 400, 80, 12, (255, 80, 60) if light == 1 else (200, 60, 50), OL, 4)
        c.rr(400, 40, 470, 80, 12, (255, 200, 60) if light == 2 else (200, 150, 50), OL, 4)
        c.rr(10, 220, 560, 320, 10, col, OL, 6)
        for k in range(6):
            c.poly([(30 + k * 90, 222), (70 + k * 90, 222), (40 + k * 90, 318), (0 + k * 90, 318)], (50, 45, 60), None)
        c.rr(10, 220, 560, 320, 10, None, OL, 6)
        # boom + hook
        c.ln([(420, 220), (120, 70)], OL, 26); c.ln([(420, 220), (120, 70)], (240, 240, 240), 16)
        c.ln([(120, 70), (100, 180)], OL, 5)
        c.arc(100, 200, 22, 300, 180 + 360, OL, 8)
        c.el(420, 220, 18, 18, (120, 120, 130), OL, 4)
        front(c, 575, 140, 735, col, blink, 345)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_boots():         # xe chở ủng
    col = (120, 200, 90)
    def d(c, blink, light):
        cols = [(255, 200, 40), (235, 60, 70), (60, 150, 230), (240, 110, 180)]
        for k in range(4):
            boot(c, 80 + k * 120, 170, 0.85, cols[k])
        c.rr(10, 190, 560, 320, 14, col, OL, 6)
        c.rr(10, 190, 560, 214, 2, shade(col, 1.2), None)
        c.rr(10, 190, 560, 320, 14, None, OL, 6)
        boot(c, 270, 280, 0.55, (255, 255, 255))
        c.ln([(560, 300), (575, 300)], OL, 8)
        front(c, 575, 140, 735, col, blink, 345)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_tree():          # xe cắt cành (xe thang có giỏ)
    col = (80, 160, 90)
    def d(c, blink, light):
        c.rr(10, 200, 560, 320, 14, col, OL, 6)
        for k in range(5):
            c.rr(40 + k * 100, 230, 110 + k * 100, 290, 8, shade(col, 1.25), OL, 3)
        c.ln([(470, 200), (180, 40)], OL, 24); c.ln([(470, 200), (180, 40)], (230, 230, 230), 14)
        c.el(470, 200, 18, 18, (120, 120, 130), OL, 4)
        c.rr(90, 0, 200, 60, 8, (255, 200, 40), OL, 5)
        branch(c, 60, 140, 0.7)
        front(c, 575, 140, 735, col, blink, 345)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_amphi():         # xe lội nước (xe lưỡng cư)
    col = (60, 180, 190)
    def d(c, blink, light):
        c.poly([(10, 180), (640, 180), (610, 330), (40, 330)], col, OL, 6)
        c.rr(20, 270, 630, 292, 2, (255, 255, 255), None)
        c.poly([(10, 180), (640, 180), (610, 330), (40, 330)], None, OL, 6)
        # cabin roof with windows
        c.rr(90, 60, 520, 185, 30, (255, 255, 255), OL, 6)
        for k in range(3):
            c.rr(120 + k * 95, 85, 195 + k * 95, 140, 14, GLASS, OL, 4)
        eyes(c, [(430, 110), (480, 110)], 16, blink)
        smile(c, 455, 165, 13)
        # life ring
        c.el(560, 230, 38, 38, (240, 80, 60), OL, 5); c.el(560, 230, 17, 17, col, OL, 4)
        for a in (45, 135, 225, 315):
            ang = math.radians(a)
            c.ln([(560 + 18 * math.cos(ang), 230 + 18 * math.sin(ang)), (560 + 37 * math.cos(ang), 230 + 37 * math.sin(ang))], (255, 255, 255), 9)
        headlight(c, 632, 205)
        # little propeller
        c.poly([(0, 300), (-30, 280), (-30, 320)], (200, 200, 210), OL, 4)
    return 660, 385, [(140, 355, 32), (500, 355, 32)], d


def v_soup():          # xe cháo nóng
    col = (240, 120, 60)
    def d(c, blink, light):
        c.rr(10, 90, 560, 320, 26, (255, 245, 225), OL, 6)
        c.rr(10, 90, 560, 140, 2, col, None)
        for k in range(7):
            c.pie(45 + k * 78, 140, 39, 0, 180, col if k % 2 == 0 else (255, 255, 255))
        c.rr(10, 90, 560, 320, 26, None, OL, 6)
        bowl(c, 280, 250, 1.1)
        # steam pot on roof
        c.rr(200, 20, 360, 90, 14, (200, 200, 210), OL, 5)
        c.rr(185, 15, 375, 32, 8, (170, 170, 180), OL, 4)
        for k in range(3):
            c.arc(230 + k * 50, 6, 10, 110, 250, (235, 235, 245), 5)
        front(c, 575, 140, 735, col, blink, 345)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_rainbow():       # xe cầu vồng (xe sơn)
    col = (255, 255, 255)
    def d(c, blink, light):
        for i, cc in enumerate(RB):
            c.arc(285, 205, 195 - i * 22, 180, 360, cc, 24)
        c.rr(10, 180, 560, 320, 26, col, OL, 6)
        for i, cc in enumerate(RB):
            c.rr(30 + i * 87, 210, 100 + i * 87, 290, 20, cc, OL, 4)
        c.rr(10, 180, 560, 320, 26, None, OL, 6)
        # paint brush up front
        c.ln([(560, 180), (620, 60)], OL, 14); c.ln([(560, 180), (620, 60)], (215, 170, 110), 8)
        c.rr(600, 20, 650, 70, 10, PURPLE, OL, 4)
        front(c, 575, 140, 735, (255, 205, 50), blink, 345)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


B = dict(umb=v_umb, pump=v_pump, tow=v_tow, boots=v_boots, tree=v_tree, amphi=v_amphi, soup=v_soup, rbtruck=v_rainbow)
EMERGENCY.add('tow')
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)


def F(kind, name, short, job, tag, rgb, land, roof, pitch, l0, l1, act, fl, bye):
    return dict(kind=kind, name=name, short=short, job=job, tag=tag, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l1, act=act, fl=fl, bye=bye)


FRIENDS = [
    F('umb', 'XE CHỞ Ô', 'xe chở ô', 'mang ô che mưa cho mọi người', 'CHỞ Ô CHE MƯA', (235, 75, 110),
      'BẾN XE BUÝT', (235, 90, 120), 1.08,
      'Bíp bíp! Ôi, trời mưa rồi!', 'Ai chở nhiều chiếc ô xinh kia nhỉ?',
      'Xe chở ô mang ô cho mọi người: một chiếc ô, hai chiếc ô, ba chiếc ô!',
      'Trời mưa, bé nhớ che ô hoặc mặc áo mưa nhé!', 'Che ô cho khỏi ướt! Hẹn gặp lại!'),
    F('pump', 'XE HÚT NƯỚC', 'xe hút nước', 'hút nước chỗ đường ngập', 'HÚT NƯỚC NGẬP', (50, 120, 210),
      'ĐƯỜNG NGẬP NƯỚC', (60, 120, 200), 0.9,
      'Bíp bíp! Ồ, đường ngập nước!', 'Ai có cái vòi to và bồn nước kia?',
      'Xe hút nước hút sạch chỗ nước ngập: một giọt, hai giọt, ba giọt nước!',
      'Bé không lội nước, không chơi gần cống nhé!', 'Ọc ọc! Khô rồi! Hẹn gặp lại!'),
    F('tow', 'XE CỨU HỘ', 'xe cứu hộ', 'kéo xe bị hỏng', 'KÉO XE BỊ HỎNG', (240, 150, 20),
      'TRẠM CỨU HỘ', (255, 170, 40), 0.86,
      'Bíp bíp! Đi chậm thôi, đường trơn!', 'Ai có cái móc kéo và đèn nháy kia?',
      'Xe cứu hộ kéo xe bị hỏng về sửa: một vòng, hai vòng, ba vòng dây!',
      'Trời mưa đường trơn, mọi người đi thật chậm nhé!', 'Đã kéo xong! Hẹn gặp lại!'),
    F('boots', 'XE CHỞ ỦNG', 'xe chở ủng', 'mang ủng đi mưa cho bé', 'MANG ỦNG CHO BÉ', (90, 170, 70),
      'TRƯỜNG MẦM NON', (120, 200, 90), 1.14,
      'Bíp bíp! Đến trường mầm non rồi!', 'Ai chở những đôi ủng nhiều màu kia?',
      'Xe chở ủng mang ủng cho các bạn nhỏ: một đôi, hai đôi, ba đôi ủng!',
      'Về nhà, bé cởi ủng ướt và lau chân cho khô nhé!', 'Đi ủng là không ướt chân! Hẹn gặp lại!'),
    F('tree', 'XE CẮT CÀNH', 'xe cắt cành', 'dọn cành cây gãy', 'DỌN CÀNH CÂY GÃY', (70, 150, 80),
      'CÔNG VIÊN', (80, 160, 90), 0.94,
      'Bíp bíp! Ồ, gió thổi mạnh quá!', 'Ai có cái giỏ cao cao kia nhỉ?',
      'Xe cắt cành dọn cành cây gãy trên đường: một cành, hai cành, ba cành cây!',
      'Có sấm chớp, bé vào nhà, không đứng dưới gốc cây nhé!', 'Đường sạch rồi! Hẹn gặp lại!'),
    F('amphi', 'XE LỘI NƯỚC', 'xe lội nước', 'chở mọi người qua chỗ nước sâu', 'LỘI QUA NƯỚC SÂU', (40, 165, 175),
      'BÊN BỜ SÔNG', (60, 180, 190), 1.02,
      'Bíp bíp! Ôi, nước sâu quá!', 'Ai vừa chạy trên đường vừa bơi dưới nước kia?',
      'Xe lội nước chở mọi người qua chỗ nước sâu: một bạn, hai bạn, ba bạn!',
      'Bé không bao giờ tự đi ra chỗ nước sâu nhé!', 'Bì bõm, bì bõm! Hẹn gặp lại!'),
    F('soup', 'XE CHÁO NÓNG', 'xe cháo nóng', 'mang cháo nóng sưởi ấm mọi người', 'MANG CHÁO NÓNG', (230, 100, 50),
      'KHU PHỐ', (240, 120, 60), 1.1,
      'Bíp bíp! Brừ, lạnh quá!', 'Ơ, mùi gì thơm thơm thế nhỉ?',
      'Xe cháo nóng mang cháo cho mọi người: một bát, hai bát, ba bát cháo!',
      'Cháo nóng, bé thổi phù phù rồi mới ăn nhé!', 'Ấm bụng rồi! Hẹn gặp lại!'),
    F('rbtruck', 'XE CẦU VỒNG', 'xe cầu vồng', 'vẽ cầu vồng sau cơn mưa', 'VẼ CẦU VỒNG', (150, 85, 205),
      'NGỌN ĐỒI', (150, 90, 210), 1.18,
      'Bíp bíp! A, mưa tạnh rồi! Ông mặt trời ló ra!', 'Ai có những dải màu cầu vồng kia nhỉ?',
      'Xe cầu vồng vẽ cầu vồng sau cơn mưa: đỏ, cam, vàng!',
      'Sau cơn mưa, trời lại sáng! Bé nhìn lên trời xem nhé!', 'Cầu vồng đẹp quá! Hẹn gặp lại!'),
]

# ---------------- rain / rainbow world ----------------
STATE = {'si': 0}
_grey = {}


def world2(off, t, lm=None, lmx=0):
    kind, _, arg = R.SCENES[STATE['si']]
    rain = kind == 'seg' and arg < 7
    sunny_rb = (kind == 'seg' and arg == 7) or kind in ('review', 'final')
    f = R.BG['sky'].copy()
    if rain:
        if 'g' not in _grey: _grey['g'] = Image.new('RGB', f.size, (120, 130, 150))
        f = Image.blend(f, _grey['g'], 0.5)
    if sunny_rb:
        R.rainbow(f, 10, 0, cx=W / 2 + 300, cy=760)
    R.scroll(f, R.BG['clouds'], off * 0.05 + t * 12, 40)
    R.scroll(f, R.BG['hills'], off * 0.2, 370)
    R.scroll(f, R.BG['trees'], off * 0.55, 430)
    if lm is not None and -600 < lmx < W:
        f.paste(lm, (int(lmx), 790 - lm.height), lm)
    R.scroll(f, R.BG['road'], off, 893)
    if rain:
        d = ImageDraw.Draw(f)
        rnd = random.Random(11)
        for k in range(110):
            x0 = rnd.uniform(0, W + 300); sp = rnd.uniform(900, 1300); ph = rnd.uniform(0, 3)
            y = (ph * 400 + t * sp) % (H + 80) - 60
            x = (x0 - (t * sp) * 0.25) % (W + 300) - 150
            d.line([(x, y), (x - 10, y + 42)], fill=(215, 230, 250), width=4)
        # puddle ripples on the road
        for k in range(6):
            px = (k * 360 - off) % (W + 200) - 100
            ph = (t * 1.3 + k * 0.37) % 1
            r = 20 + 60 * ph
            d.ellipse([px - r, 1035 - r * 0.25, px + r, 1035 + r * 0.25], outline=(200, 220, 245), width=3)
    return f


R.world = world2


# ---------------- actions ----------------
def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=80):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, text_img(s, sz, col, OL, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name.startswith('umb'):
        umbrella(c, 80, 75, 0.95, UMB[int(name[3])])
    elif name == 'drop':
        drop(c, 80, 85, 1.4)
    elif name == 'rope':
        c.el(80, 80, 55, 55, None, (230, 190, 120), 14); c.el(80, 80, 55, 55, None, OL, 4)
        c.el(80, 80, 36, 36, None, (230, 190, 120), 12); c.el(80, 80, 36, 36, None, OL, 3)
    elif name.startswith('boot'):
        cols = [(255, 200, 40), (235, 60, 70), (60, 150, 230)]
        boot(c, 55, 110, 0.9, cols[int(name[4])]); boot(c, 95, 125, 0.9, cols[int(name[4])])
    elif name == 'branch':
        branch(c, 80, 80, 1.0)
    elif name.startswith('kid'):
        cc = [(255, 210, 170), (230, 180, 140), (255, 215, 180)][int(name[3])]
        c.el(80, 75, 55, 55, cc, OL, 5)
        c.pie(80, 70, 57, 180, 360, (70, 50, 40)); c.arc(80, 70, 57, 180, 360, OL, 5)
        eyes(c, [(60, 82), (100, 82)], 10, 0)
        c.arc(80, 100, 14, 20, 160, OL, 4)
        c.rr(30, 128, 130, 158, 14, [(240, 90, 90), (90, 160, 230), (120, 200, 90)][int(name[3])], OL, 4)
    elif name == 'bowl':
        bowl(c, 80, 105, 1.1)
    elif name.startswith('rb'):
        cc = [RED, ORANGE, YELLOW][int(name[2])]
        c.el(80, 80, 60, 60, cc, OL, 6)
        c.el(62, 62, 16, 12, (255, 255, 255), None)
    im = c.img(); _items[name] = im
    return im


def count_items(frame, ta, names, x0=1300, y=420, until=6.0, sc=1.25):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((until - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 200; yy = y + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(names[k]), x, yy, p * sc)
        paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, yy - 130, p)
        if ta - tk < 0.6:
            R.stars_burst(frame, x, yy, (ta - tk) / 0.6 * 0.9, n=6, r0=50, r1=130)


SAY = {'umb': ('CHE Ô NÀO!', 'KHÔNG ƯỚT!'), 'pump': ('ỌC ỌC ỌC!', 'KHÔNG LỘI NƯỚC!'),
       'tow': ('KÉO NÀO!', 'ĐI CHẬM NHÉ!'), 'boots': ('ỦNG XINH!', 'LAU KHÔ CHÂN!'),
       'tree': ('DỌN SẠCH!', 'VÀO NHÀ NHÉ!'), 'amphi': ('BÌ BÕM!', 'TRÁNH NƯỚC SÂU!'),
       'soup': ('THƠM QUÁ!', 'THỔI PHÙ PHÙ!'), 'rbtruck': ('CẦU VỒNG!', 'TRỜI SÁNG RỒI!')}
ITEMS = dict(umb=['umb0', 'umb1', 'umb2'], pump=['drop'] * 3, tow=['rope'] * 3, boots=['boot0', 'boot1', 'boot2'],
             tree=['branch'] * 3, amphi=['kid0', 'kid1', 'kid2'], soup=['bowl'] * 3, rbtruck=['rb0', 'rb1', 'rb2'])


def action(frame, kind, ta, fx):
    if kind not in B: return False
    count_items(frame, ta, ITEMS[kind], 1300, 420)
    a, b = SAY[kind]
    snd_text(frame, a, 1450, 175, ta, 6.3, (255, 215, 60))
    snd_text(frame, b, 1450, 175, ta, 8.4, (255, 255, 255))
    return True


def quiz_icon(o):
    return C.fit_img(C.pic(o['kind']), 215, 150)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'AI', f['tag'] + '?', ORANGE


def cap(s): return s[0].upper() + s[1:]


def quiz_voice(f):
    return ('Đố các bạn: ai ' + f['job'] + '?',
            'Đúng rồi! ' + cap(f['short']) + ' ' + f['job'] + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=True, quiz_voice=quiz_voice,
    teaser='TẬP 29: BÍP ĐI TRONG MƯA!', title1='XE BÍP NHỎ', title2='NGÀY MƯA',
    subtitle='Gặp tám bạn xe giúp mọi người khi trời mưa',
    preview_title='TRỜI MƯA RỒI! CÁC BẠN XE ĐÂU?',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Có mây đen kìa! Mình đi xem các bạn xe làm gì nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Tí tách, tí tách! Trời sắp mưa rồi!'),
                 (4.6, 'N', 'Xe Bíp nhỏ ngày mưa!'), (6.0, 'N', 'Tám bạn xe giúp mọi người!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Khi trời mưa, có rất nhiều bạn xe chăm chỉ giúp đỡ mọi người đó!'),
                 (22, 'B', 'Có mây đen kìa! Mình đi xem các bạn xe làm gì nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='MƯA TẠNH RỒI! DIỄU HÀNH NÀO!', parade_voice='Mưa tạnh rồi! Cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='TẤT CẢ CÁC BẠN XE NGÀY MƯA!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A29',
)
C.install(CFG)

_rf = R.render_frame


def rf_rain(si, t, cache):
    STATE['si'] = si
    return _rf(si, t, cache)


R.render_frame = rf_rain
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Ngày mưa • Xe chở ô • Xe cầu vồng', 'TẬP 29', ['umb', 'rbtruck', 'amphi'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

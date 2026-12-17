"""Tập 21: Xe Bíp đón Giáng sinh – gặp các bạn xe mùa Noel."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

GREY = (90, 90, 100); SNOW = (250, 252, 255); ICE = (215, 232, 250)
GOLD = (255, 205, 50); PINE = (40, 140, 70); DPINE = (25, 105, 55)
BULBS = [(240, 60, 70), (255, 205, 50), (70, 160, 240), (90, 200, 100), (255, 130, 190)]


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
    """cab with long nose: x0..x1+40 wide"""
    c.rr(x0, y0 + 80, x1 + 40, bottom, 18, col, OL, 5)
    cabin(c, x0, y0, x1, bottom, col, blink)
    headlight(c, x1 + 34, bottom - 40)


def santa_hat(c, x, y, s=1.0):
    c.poly([(x - 40 * s, y), (x + 40 * s, y), (x + 10 * s, y - 60 * s), (x - 20 * s, y - 70 * s)], (230, 50, 60), OL, 4)
    c.rr(x - 46 * s, y - 8 * s, x + 46 * s, y + 12 * s, 9 * s, SNOW, OL, 4)
    c.el(x - 24 * s, y - 70 * s, 12 * s, 12 * s, SNOW, OL, 4)


def pine(c, cx, base, h, w, star=True, balls=True):
    c.rr(cx - 0.08 * w, base - 0.12 * h, cx + 0.08 * w, base, 4, (140, 95, 60), OL, 4)
    for k in range(3):
        y1 = base - 0.1 * h - k * 0.27 * h
        ww = w * (1 - 0.25 * k) / 2
        c.poly([(cx - ww, y1), (cx + ww, y1), (cx, y1 - 0.42 * h)], PINE, OL, 4)
    if balls:
        rnd = random.Random(int(cx))
        for k in range(7):
            yy = base - 0.15 * h - rnd.uniform(0, 0.6) * h
            span = (w / 2) * (1 - (base - yy) / h) * 0.8
            c.el(cx + rnd.uniform(-span, span), yy, 0.045 * w, 0.045 * w, BULBS[k % 5], OL, 2)
    if star:
        c.poly(star_pts(cx, base - 0.93 * h, 0.12 * w), GOLD, OL, 3)


def gift_box(c, x0, y0, x1, y1, col, rib=GOLD):
    c.rr(x0, y0, x1, y1, 4, col, OL, 4)
    m = (x0 + x1) / 2
    c.rr(m - 7, y0, m + 7, y1, 2, rib, None)
    c.rr(x0, (y0 + y1) / 2 - 6, x1, (y0 + y1) / 2 + 6, 2, rib, None)
    c.rr(x0, y0, x1, y1, 4, None, OL, 4)
    c.el(m - 13, y0 - 6, 13, 8, rib, OL, 3); c.el(m + 13, y0 - 6, 13, 8, rib, OL, 3)


# ---------------- characters ----------------
def v_tree():          # xe chở cây thông
    col = (40, 150, 80)
    def d(c, blink, light):
        c.rr(10, 300, 545, 335, 6, (110, 80, 60), OL, 5)
        pine(c, 275, 302, 290, 420)
        c.ln([(545, 320), (560, 320)], OL, 8)
        front(c, 560, 170, 720, col, blink, 362)
    return 770, 400, [(90, 372, 28), (220, 372, 28), (470, 372, 28), (650, 372, 28)], d


def v_gift():          # xe chở quà
    col = (225, 50, 60)
    def d(c, blink, light):
        for k, (cc, w_, h_) in enumerate([((60, 150, 240), 110, 70), ((90, 190, 90), 90, 90), ((255, 205, 50), 120, 60), ((180, 110, 230), 90, 75)]):
            x0 = 40 + k * 120
            gift_box(c, x0, 80 - h_ + 10, x0 + w_, 82, cc, (255, 255, 255) if k == 2 else GOLD)
        c.rr(10, 80, 525, 290, 22, col, OL, 6)
        c.rr(250, 80, 285, 290, 2, GOLD, None)
        c.rr(10, 170, 525, 200, 2, GOLD, None)
        c.rr(10, 80, 525, 290, 22, None, OL, 6)
        c.el(268, 160, 40, 24, GOLD, OL, 4); c.el(268, 160, 12, 12, (230, 160, 30), OL, 3)
        front(c, 540, 90, 700, col, blink, 290)
        santa_hat(c, 620, 100, 0.9)
    return 750, 340, [(110, 305, 30), (400, 305, 30), (640, 305, 30)], d


def v_plow():          # xe dọn tuyết
    col = (255, 195, 40)
    def d(c, blink, light):
        c.rr(10, 120, 470, 285, 14, col, OL, 6)
        for k in range(5):
            c.poly([(30 + k * 90, 285), (70 + k * 90, 285), (110 + k * 90, 230), (70 + k * 90, 230)], (40, 40, 50), None)
        c.rr(10, 120, 470, 285, 14, None, OL, 6)
        for (dx, r) in [(80, 50), (170, 60), (270, 55), (370, 50)]:
            c.el(dx, 122, r, 34, SNOW, OL, 4)
        front(c, 480, 85, 640, col, blink, 285)
        c.rr(560, 60, 600, 88, 8, (255, 140, 40), OL, 4)
        c.poly([(690, 175), (790, 140), (800, 315), (700, 300)], (255, 140, 40), OL, 6)
        c.ln([(705, 200), (790, 175)], shade((255, 140, 40), 0.7), 6)
        c.ln([(708, 250), (795, 235)], shade((255, 140, 40), 0.7), 6)
        for (x, y, r) in [(790, 300, 26), (760, 310, 20)]:
            c.el(x, y, r, r * 0.7, SNOW, OL, 3)
    return 810, 345, [(100, 305, 34), (360, 305, 34), (580, 305, 34)], d


def v_sled():          # xe trượt tuyết
    col = (220, 50, 60)
    def d(c, blink, light):
        c.ln([(20, 290), (510, 290), (570, 270), (605, 225), (590, 190)], OL, 24)
        c.ln([(20, 290), (510, 290), (570, 270), (605, 225), (590, 190)], GOLD, 13)
        for x in (110, 300, 450):
            c.rr(x - 9, 215, x + 9, 290, 3, (150, 100, 60), OL, 3)
        c.rr(30, 60, 120, 230, 30, col, OL, 5)
        c.rr(40, 150, 520, 230, 30, col, OL, 6)
        for x in range(80, 440, 60):
            c.ln([(x, 165), (x, 215)], shade(col, 0.8), 5)
        c.rr(400, 70, 570, 235, 50, col, OL, 6)
        c.rr(415, 85, 555, 165, 30, (255, 235, 215), OL, 4)
        eyes(c, [(462, 125), (508, 125)], 15, blink)
        smile(c, 485, 190, 13)
        c.el(440, 200, 14, 8, (255, 150, 170), None); c.el(530, 200, 14, 8, (255, 150, 170), None)
        for x in (160, 240, 320):
            c.el(x, 240, 14, 14, GOLD, OL, 3)
        santa_hat(c, 485, 80, 0.9)
    return 620, 310, [], d


def v_cake():          # xe bánh kem
    col = (255, 140, 185)
    def d(c, blink, light):
        c.rr(110, 90, 410, 150, 10, (255, 245, 230), OL, 5)
        for k in range(8):
            c.el(130 + k * 38, 94, 16, 14, (255, 245, 230), None)
        c.rr(180, 40, 340, 92, 10, (255, 205, 225), OL, 5)
        for k in range(5):
            c.el(196 + k * 32, 44, 14, 12, (255, 205, 225), None)
        c.rr(180, 40, 340, 92, 10, None, OL, 5)
        for k in range(4):
            c.el(140 + k * 80, 120, 10, 10, (230, 50, 60), OL, 2)
        c.rr(253, 6, 267, 40, 4, (120, 180, 255), OL, 3)
        c.poly([(260, -2 + 6), (252, 10 + 4), (268, 10 + 4)], (255, 190, 40), None)
        c.rr(10, 150, 505, 320, 24, col, OL, 6)
        c.rr(60, 185, 380, 270, 16, (255, 245, 230), OL, 4)
        for k in range(4):
            x = 100 + k * 75
            c.poly([(x - 22, 230), (x + 22, 230), (x + 16, 262), (x - 16, 262)], (180, 120, 70), OL, 3)
            c.el(x, 222, 24, 16, [(255, 255, 255), (255, 200, 220), (200, 230, 255), (255, 240, 160)][k], OL, 3)
        for k in range(10):
            c.el(30 + k * 50, 150, 25, 15, (255, 255, 255), OL, 3)
        front(c, 520, 130, 680, col, blink, 320)
    return 730, 380, [(100, 350, 28), (400, 350, 28), (620, 350, 28)], d


def v_light():         # xe treo đèn
    col = (60, 140, 230)
    def d(c, blink, light):
        c.ln([(160, 270), (330, 100)], OL, 26); c.ln([(160, 270), (330, 100)], (180, 185, 200), 16)
        c.rr(290, 40, 420, 105, 10, (255, 140, 40), OL, 5)
        c.ln([(20, 250), (90, 200), (160, 170), (230, 150), (300, 110)], OL, 3)
        for k, (x, y) in enumerate([(40, 238), (90, 205), (135, 180), (185, 162), (235, 148), (280, 125)]):
            c.el(x, y + 12, 11, 15, BULBS[k % 5], OL, 3)
        c.rr(10, 260, 545, 335, 8, col, OL, 5)
        c.rr(130, 245, 200, 262, 4, GREY, OL, 3)
        c.ln([(545, 320), (560, 320)], OL, 8)
        front(c, 560, 170, 720, col, blink, 362)
        c.rr(610, 152, 680, 172, 6, (255, 205, 50), OL, 3)
    return 770, 400, [(90, 372, 28), (220, 372, 28), (470, 372, 28), (650, 372, 28)], d


def v_sing():          # xe ca nhạc
    col = (150, 85, 205)
    def d(c, blink, light):
        c.rr(250, 10, 420, 68, 10, (60, 60, 75), OL, 5)
        for x in (290, 380):
            c.el(x, 39, 22, 22, (120, 120, 140), OL, 4); c.el(x, 39, 9, 9, OL, None)
        c.rr(10, 60, 750, 300, 40, col, OL, 6)
        c.rr(10, 230, 750, 255, 2, (255, 205, 50), None)
        for k in range(4):
            x = 50 + k * 130
            c.rr(x, 95, x + 100, 175, 16, GLASS, OL, 4)
            c.el(x + 40, 150, 12, 9, [(230, 50, 60), (60, 150, 240), (90, 190, 90), (255, 140, 40)][k], None)
            c.ln([(x + 52, 148), (x + 52, 110)], OL, 4)
        c.rr(10, 60, 750, 300, 40, None, OL, 6)
        c.rr(590, 85, 735, 180, 26, GLASS, OL, 5)
        eyes(c, [(640, 130), (685, 130)], 16, blink)
        smile(c, 662, 215, 13)
        headlight(c, 742, 260)
    return 760, 345, [(140, 310, 32), (590, 310, 32)], d


def v_cocoa():         # xe ca cao nóng
    col = (165, 105, 65)
    def d(c, blink, light):
        for k in range(3):
            c.arc(220 + k * 40, 25, 18, 200, 340, (255, 255, 255), 6)
        c.arc(370, 100, 34, 280, 80, OL, 14); c.arc(370, 100, 34, 280, 80, SNOW, 8)
        c.rr(160, 45, 360, 175, 18, SNOW, OL, 5)
        c.el(260, 50, 92, 14, (120, 70, 40), OL, 4)
        c.rr(205, 30, 235, 52, 6, (255, 255, 255), OL, 3); c.rr(265, 32, 295, 54, 6, (255, 220, 230), OL, 3)
        c.el(260, 115, 30, 26, (230, 60, 70), None)
        c.rr(10, 170, 505, 340, 24, col, OL, 6)
        c.rr(60, 200, 380, 290, 12, (255, 235, 200), OL, 4)
        for k in range(8):
            c.rr(50 + k * 42, 190, 92 + k * 42, 215, 4, [(230, 50, 60), SNOW][k % 2], OL, 2)
        for k in range(3):
            x = 120 + k * 100
            c.rr(x - 25, 235, x + 25, 285, 8, [(60, 150, 240), (230, 50, 60), (90, 190, 90)][k], OL, 3)
        front(c, 520, 150, 680, col, blink, 340)
    return 730, 400, [(100, 370, 28), (400, 370, 28), (620, 370, 28)], d


B = dict(tree=v_tree, gift=v_gift, plow=v_plow, sled=v_sled, cake=v_cake, light=v_light, sing=v_sing, cocoa=v_cocoa)
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)

FRIENDS = [
    dict(kind='tree', name='XE CHỞ CÂY THÔNG', short='xe chở cây thông', job='chở cây thông Noel', tag='CHỞ CÂY THÔNG',
         rgb=(60, 170, 90), land='VƯỜN CÂY THÔNG', roof=(60, 150, 80), pitch=0.92,
         l0='Bíp bíp! Ồ, tuyết rơi trắng xóa!', l1='Ai chở cái cây xanh có ngôi sao kia nhỉ?',
         act='Xe chở cây thông chở cây thông Noel. Treo quả châu: một quả, hai quả, ba quả!',
         fl='Đèn trên cây thông nóng lắm, bé đừng chạm vào nhé!', bye='Tớ đi trang trí đây! Hẹn gặp lại!'),
    dict(kind='gift', name='XE CHỞ QUÀ', short='xe chở quà', job='chở những hộp quà', tag='CHỞ HỘP QUÀ',
         rgb=(230, 60, 70), land='BƯU ĐIỆN', roof=(230, 70, 80), pitch=1.08,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ơ, ai có nhiều hộp quà trên nóc kia?',
         act='Xe chở quà mang quà đến cho các bạn nhỏ: một hộp quà, hai hộp quà, ba hộp quà!',
         fl='Nhận quà, bé nhớ nói cảm ơn nhé!', bye='Tớ đi phát quà đây! Hẹn gặp lại!'),
    dict(kind='plow', name='XE DỌN TUYẾT', short='xe dọn tuyết', job='dọn tuyết cho đường sạch', tag='DỌN TUYẾT',
         rgb=(240, 160, 20), land='TRẠM DỌN TUYẾT', roof=(255, 150, 40), pitch=0.84,
         l0='Bíp bíp! Ôi, tuyết nhiều quá!', l1='Ai có cái lưỡi xúc to màu cam kia?',
         act='Xe dọn tuyết đẩy tuyết sang một bên. Xúc, xúc, xúc! Đường sạch rồi!',
         fl='Trời lạnh, bé nhớ mặc áo ấm, đội mũ len nhé!', bye='Tớ đi dọn tiếp đây! Hẹn gặp lại!'),
    dict(kind='sled', name='XE TRƯỢT TUYẾT', short='xe trượt tuyết', job='trượt trên tuyết vèo vèo', tag='TRƯỢT VÈO VÈO',
         rgb=(225, 60, 70), land='ĐỒI TUYẾT', roof=(120, 170, 230), pitch=1.18,
         l0='Bíp bíp! Ồ, đồi tuyết kìa!', l1='Ai không có bánh xe mà chạy được kia?',
         act='Xe trượt tuyết không có bánh xe. Bạn ấy trượt trên tuyết: vèo, vèo, vèo!',
         fl='Đi trượt tuyết phải có người lớn đi cùng nhé!', bye='Vèo! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='cake', name='XE BÁNH KEM', short='xe bánh kem', job='chở bánh kem thơm ngon', tag='BÁNH KEM THƠM NGON',
         rgb=(240, 100, 160), land='TIỆM BÁNH', roof=(255, 120, 170), pitch=1.12,
         l0='Bíp bíp! Ồ, thơm quá!', l1='Ai có cái bánh kem to trên nóc kia?',
         act='Xe bánh kem chở bánh thơm ngon cho bữa tiệc: một cái, hai cái, ba cái bánh!',
         fl='Ăn bánh xong, bé nhớ đánh răng nhé!', bye='Tớ đi giao bánh đây! Hẹn gặp lại!'),
    dict(kind='light', name='XE TREO ĐÈN', short='xe treo đèn', job='treo đèn nhấp nháy', tag='TREO ĐÈN NHẤP NHÁY',
         rgb=(60, 140, 230), land='QUẢNG TRƯỜNG', roof=(70, 150, 235), pitch=0.98,
         l0='Bíp bíp! Trời tối dần rồi!', l1='Ai có cái cần dài và dây đèn kia?',
         act='Xe treo đèn treo dây đèn lên cao. Đèn đỏ, đèn vàng, đèn xanh. Nhấp nháy, nhấp nháy!',
         fl='Bé không được chạm vào ổ điện nhé!', bye='Tớ đi treo đèn tiếp đây! Hẹn gặp lại!'),
    dict(kind='sing', name='XE CA NHẠC', short='xe ca nhạc', job='hát vang bài ca mừng', tag='HÁT VANG BÀI CA',
         rgb=(150, 85, 205), land='NHÀ HÁT', roof=(150, 90, 210), pitch=1.04,
         l0='Bíp bíp! Nghe nhạc vui quá!', l1='Ai có cái loa to trên nóc kia nhỉ?',
         act='Xe ca nhạc mở nhạc thật vui. Mình cùng hát nào: la la la! Leng keng, leng keng!',
         fl='Các bạn cùng vỗ tay theo nhạc nhé!', bye='La la la! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='cocoa', name='XE CA CAO NÓNG', short='xe ca cao nóng', job='mời ca cao nóng', tag='CA CAO NÓNG',
         rgb=(170, 110, 60), land='QUÁN ẤM ÁP', roof=(200, 80, 70), pitch=0.94,
         l0='Bíp bíp! Brr, lạnh quá!', l1='Ai có cái cốc to bốc khói kia nhỉ?',
         act='Xe ca cao nóng mời mọi người ca cao ấm áp: một cốc, hai cốc, ba cốc!',
         fl='Ca cao nóng lắm, bé thổi phù phù rồi mới uống nhé!', bye='Ấm áp quá! Hẹn gặp lại!'),
]


# ---------------- snowy world ----------------
def make_snowy():
    rnd = random.Random(21)
    base = make_bg()
    sky = Image.new('RGB', (W, H)); d = ImageDraw.Draw(sky)
    for y in range(780):
        t = y / 780
        d.line([(0, y), (W, y)], fill=(int(150 + 70 * t), int(190 + 50 * t), int(240 + 12 * t)))
    d.rectangle([0, 770, W, 795], fill=(235, 240, 250))
    d.rectangle([0, 790, W, 798], fill=(190, 200, 215))
    d.rectangle([0, 798, W, 1010], fill=(110, 115, 130))
    d.rectangle([0, 1010, W, 1020], fill=(230, 230, 230))
    d.rectangle([0, 1020, W, H], fill=SNOW)
    for k in range(40):
        x = rnd.uniform(0, W); y = rnd.uniform(1030, H)
        d.ellipse([x - 30, y - 6, x + 30, y + 6], fill=ICE)
    base['sky'] = sky
    SW = 3840
    c = Cv(SW, 420, 2)
    for i in range(9):
        x = i * 480 + rnd.randint(-60, 60)
        c.el(x, 420, 420, 240 + rnd.randint(-40, 40), SNOW if i % 2 else ICE, None)
    for i in range(14):
        x = rnd.randint(0, SW); y = rnd.randint(250, 330)
        pine(c, x, y + 60, 120, 80, star=False, balls=False)
    base['hills'] = c.img()
    c = Cv(SW, 360, 2)
    x = 30; i = 0
    while x < SW - 420:
        m = i % 4
        if m == 0:
            col = rnd.choice([(255, 225, 160), (255, 200, 170), (210, 225, 255), (200, 240, 210)])
            c.rr(x + 10, 170, x + 300, 362, 6, col, OL, 4)
            c.poly([(x - 15, 180), (x + 155, 70), (x + 325, 180)], (200, 70, 70), OL, 4)
            c.poly([(x - 15, 180), (x + 155, 70), (x + 325, 180), (x + 300, 168), (x + 155, 88), (x + 10, 168)], SNOW, OL, 3)
            c.rr(x + 220, 80, x + 260, 140, 4, (170, 90, 70), OL, 3)
            c.rr(x + 214, 72, x + 266, 90, 6, SNOW, OL, 3)
            for k in range(2):
                c.rr(x + 40 + k * 150, 215, x + 120 + k * 150, 290, 10, (255, 225, 120), OL, 3)
                c.ln([(x + 80 + k * 150, 215), (x + 80 + k * 150, 290)], OL, 3)
            c.rr(x + 125, 300, x + 185, 362, 6, (150, 100, 70), OL, 3)
            c.el(x + 155, 285, 26, 26, None, PINE, 8)
            c.el(x + 155, 262, 8, 6, (230, 50, 60), OL, 2)
            x += 360
        elif m == 1:
            pine(c, x + 90, 362, 300, 190)
            x += 200
        elif m == 2:
            c.el(x + 70, 320, 52, 45, SNOW, OL, 4); c.el(x + 70, 250, 38, 34, SNOW, OL, 4)
            c.el(x + 58, 242, 5, 5, OL, None); c.el(x + 82, 242, 5, 5, OL, None)
            c.poly([(x + 70, 252), (x + 102, 258), (x + 70, 260)], (255, 140, 40), OL, 2)
            c.rr(x + 42, 266, x + 98, 278, 5, (230, 50, 60), OL, 2)
            c.rr(x + 46, 200, x + 94, 220, 3, OL, None); c.rr(x + 38, 216, x + 102, 224, 3, OL, None)
            x += 150
        else:
            c.rr(x + 40, 150, x + 52, 362, 3, (70, 70, 80), OL, 3)
            c.rr(x + 20, 120, x + 72, 160, 10, (255, 225, 120), OL, 4)
            c.rr(x + 18, 112, x + 74, 126, 6, SNOW, OL, 3)
            x += 120
        i += 1
    base['trees'] = c.img()
    return base


R.BG.update(make_snowy())

_world0 = R.world


def snowy_world(off, t, *a, **k):
    f = _world0(off, t, *a, **k)
    d = ImageDraw.Draw(f)
    rnd = random.Random(9)
    for n in range(70):
        x0 = rnd.uniform(0, W + 400); sp = rnd.uniform(60, 140); r = rnd.uniform(4, 9); ph = rnd.uniform(0, 20)
        y = (ph * 60 + t * sp) % (H + 40) - 20
        x = (x0 - off * 0.3 * (r / 9) + 30 * math.sin(t * 1.5 + n)) % (W + 40) - 20
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
    return f


R.world = snowy_world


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
    if name.startswith('ball'):
        cc = BULBS[int(name[4:]) % 5]
        c.rr(68, 18, 92, 36, 3, GOLD, OL, 3)
        c.el(80, 90, 55, 55, cc, OL, 5)
        c.el(62, 72, 14, 10, (255, 255, 255), None)
    elif name.startswith('gift'):
        cc = [(60, 150, 240), (90, 190, 90), (180, 110, 230)][int(name[4:])]
        gift_box(c, 25, 50, 135, 145, cc)
    elif name.startswith('cake'):
        k = int(name[4:])
        c.poly([(35, 85), (125, 85), (112, 150), (48, 150)], (180, 120, 70), OL, 4)
        c.el(80, 72, 52, 34, [(255, 255, 255), (255, 200, 220), (200, 230, 255)][k], OL, 4)
        c.el(80, 38, 12, 12, (230, 50, 60), OL, 3)
    elif name.startswith('cup'):
        cc = [(60, 150, 240), (230, 50, 60), (90, 190, 90)][int(name[3:])]
        c.arc(122, 95, 22, 270, 90, OL, 12); c.arc(122, 95, 22, 270, 90, cc, 6)
        c.rr(35, 55, 125, 145, 12, cc, OL, 5)
        c.el(80, 58, 44, 9, (120, 70, 40), OL, 3)
        for k in range(3):
            c.arc(60 + k * 20, 25, 10, 200, 340, (255, 255, 255), 5)
    elif name == 'snowball':
        c.el(80, 80, 60, 50, SNOW, OL, 4)
    elif name == 'flake':
        for a in range(6):
            ang = math.radians(a * 60)
            c.ln([(80, 80), (80 + 60 * math.cos(ang), 80 + 60 * math.sin(ang))], (255, 255, 255), 9)
        c.el(80, 80, 12, 12, (255, 255, 255), None)
    elif name.startswith('note'):
        cc = BULBS[int(name[4:]) % 5]
        c.el(55, 120, 26, 20, cc, OL, 4)
        c.ln([(79, 118), (79, 25)], OL, 7)
        c.poly([(79, 25), (128, 45), (128, 68), (79, 50)], OL, None)
    elif name == 'bell':
        c.pie(80, 80, 50, 180, 360, GOLD); c.rr(30, 78, 130, 115, 6, GOLD, None)
        c.arc(80, 80, 50, 180, 360, OL, 5); c.ln([(30, 80), (30, 115), (130, 115), (130, 80)], OL, 5)
        c.el(80, 128, 13, 13, (230, 120, 40), OL, 4)
        c.el(80, 22, 18, 10, (230, 50, 60), OL, 3)
    elif name == 'star':
        c.poly(star_pts(80, 84, 70), GOLD, OL, 5)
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


def overlay(frame, col, a):
    if a <= 0: return
    ov = Image.new('RGB', (W, H), col)
    frame.paste(Image.blend(frame, ov, a))


def speed_lines(frame, ta, n=8, y0=250, y1=760, col=(255, 255, 255)):
    d = ImageDraw.Draw(frame)
    rnd = random.Random(11)
    for k in range(n):
        y = rnd.uniform(y0, y1); sp = rnd.uniform(1800, 2600); ph = rnd.uniform(0, 3)
        x = W + 300 - ((ph * 700 + ta * sp) % (W + 700))
        d.line([(x, y), (x + rnd.uniform(180, 360), y)], fill=col, width=8)


def float_notes(frame, ta, x0, y0, t0=1.0, t1=12.0, n=6, spread=500):
    if ta < t0: return
    a = clamp((ta - t0) / 0.4) * clamp((t1 - ta) / 0.4)
    for k in range(n):
        p = ((ta - t0) * 0.45 + k / n) % 1
        x = x0 + (k * 97) % spread + 40 * math.sin(ta * 2 + k)
        y = y0 - 420 * p
        paste_scaled(frame, item('note' + str(k)), x, y, 0.9 * a * clamp(min(p * 6, (1 - p) * 4)))


def light_string(frame, ta, t0, y=150, on=True):
    d = ImageDraw.Draw(frame)
    pts = [(1050 + i * 40, y + 50 * math.sin(i / 21 * math.pi * 2) ** 2 * 0 + 60 * abs(math.sin(i * math.pi / 7))) for i in range(22)]
    n = int(clamp((ta - t0) / 2.0) * 22)
    if n < 2: return
    d.line(pts[:n], fill=OL, width=4)
    for i, (x, yy) in enumerate(pts[:n]):
        if i % 2: continue
        bl = (int(ta * 4) + i // 2) % 3 != 0 or not on
        col = BULBS[(i // 2) % 5] if bl else (90, 90, 100)
        d.ellipse([x - 12, yy, x + 12, yy + 32], fill=col, outline=OL, width=3)
        if bl:
            ov = Image.new('RGBA', (80, 80), (0, 0, 0, 0))
            ImageDraw.Draw(ov).ellipse([10, 10, 70, 70], fill=col + (70,))
            frame.paste(ov, (int(x - 40), int(yy - 24)), ov)


def action(frame, kind, ta, fx):
    if kind not in B: return False
    v = R.VEH[kind]
    top = GROUND - v.Hh
    if kind == 'tree':
        count_items(frame, ta, ['ball0', 'ball1', 'ball3'], 1300, 420)
        if ta > 6.2:
            p = back_out((ta - 6.2) / 0.5) * clamp((12 - ta) / 0.4)
            paste_scaled(frame, item('star').rotate(10 * math.sin(ta * 3), resample=Image.BICUBIC), 1550, 420, 2.0 * p)
            snd_text(frame, 'NGÔI SAO SÁNG!', 1550, 230, ta, 6.4, (255, 215, 60))
        return True
    if kind == 'gift':
        count_items(frame, ta, ['gift0', 'gift1', 'gift2'], 1300, 430)
        snd_text(frame, 'QUÀ CHO BÉ!', 1500, 380, ta, 6.5, (255, 215, 60))
        snd_text(frame, 'CẢM ƠN!', 1500, 520, ta, 8.5, (255, 255, 255))
        return True
    if kind == 'plow':
        for k in range(3):
            tk = 1.2 + 1.2 * k
            if ta >= tk:
                tl = ta - tk
                for j in range(5):
                    ang = -0.6 - 0.25 * j
                    x = fx + 790 + 500 * tl * math.cos(ang) * (0.8 + 0.1 * j)
                    y = GROUND - 120 + 700 * tl * math.sin(ang) + 900 * tl * tl
                    if tl < 1.2:
                        paste_scaled(frame, item('snowball'), x, y, 0.6 + 0.1 * j)
            snd_text(frame, 'XÚC!', 1350 + 200 * k, 360, ta, 1.2 + 1.2 * k, (255, 255, 255))
        snd_text(frame, 'ĐƯỜNG SẠCH RỒI!', 1500, 330, ta, 5.2, (255, 215, 60))
        return True
    if kind == 'sled':
        speed_lines(frame, ta, n=12)
        for k in range(3):
            snd_text(frame, 'VÈO!', 1300 + k * 220, 330, ta, 1.5 + 1.2 * k, [(255, 215, 60), (255, 255, 255), (120, 200, 255)][k])
        snd_text(frame, 'KHÔNG CÓ BÁNH XE!', 1450, 300, ta, 6.0, (255, 255, 255), 70)
        return True
    if kind == 'cake':
        count_items(frame, ta, ['cake0', 'cake1', 'cake2'], 1300, 430)
        snd_text(frame, 'THƠM NGON QUÁ!', 1500, 380, ta, 6.5, (255, 215, 60))
        return True
    if kind == 'light':
        overlay(frame, (30, 35, 80), 0.4 * clamp(ta / 0.8) * clamp((12 - ta) / 0.5))
        light_string(frame, ta, 0.6, y=140)
        light_string(frame, ta, 1.6, y=330)
        snd_text(frame, 'NHẤP NHÁY!', 1450, 620, ta, 5.5, (255, 215, 60))
        return True
    if kind == 'sing':
        float_notes(frame, ta, fx + 220, top + 60, t0=0.5, n=7, spread=450)
        for k in range(3):
            snd_text(frame, 'LA!', 1350 + 200 * k, 360, ta, 1.5 + 1.0 * k, BULBS[k])
        for k in range(2):
            tk = 4.8 + 1.0 * k
            if ta >= tk:
                b = item('bell').rotate(25 * math.sin((ta - tk) * 10), resample=Image.BICUBIC)
                paste_scaled(frame, b, 1450 + 250 * k, 560, 1.3 * back_out((ta - tk) / 0.4) * clamp((12 - ta) / 0.4))
        snd_text(frame, 'LENG KENG!', 1580, 320, ta, 5.0, (255, 215, 60))
        return True
    if kind == 'cocoa':
        count_items(frame, ta, ['cup0', 'cup1', 'cup2'], 1300, 430)
        snd_text(frame, 'ẤM ÁP QUÁ!', 1500, 380, ta, 6.5, (255, 215, 60))
        snd_text(frame, 'PHÙ PHÙ!', 1500, 520, ta, 8.5, (255, 255, 255))
        return True
    return False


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
    teaser='TẬP 21: BÍP ĐÓN GIÁNG SINH!', title1='XE BÍP NHỎ', title2='ĐÓN GIÁNG SINH',
    subtitle='Gặp tám bạn xe mùa Noel tuyết trắng',
    preview_title='HÔM NAY BÍP ĐÓN NOEL!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Giáng sinh đến rồi! Các bạn đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Giáng sinh đến rồi! Các bạn xe đang chờ bé đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ đón Giáng sinh!'), (6.0, 'N', 'Gặp tám bạn xe mùa Noel nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Tuyết rơi trắng xóa! Mình xem các bạn xe chuẩn bị Giáng sinh thế nào nhé!'),
                 (22, 'B', 'Giáng sinh đến rồi! Các bạn đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CÁC BẠN XE MÙA NOEL DIỄU HÀNH!', parade_voice='Các bạn xe mùa Noel cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='GIÁNG SINH VUI VẺ!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A21',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Đón Giáng sinh • Xe chở quà • Xe dọn tuyết', 'TẬP 21', ['gift', 'plow'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

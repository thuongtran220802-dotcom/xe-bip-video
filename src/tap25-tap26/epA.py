"""Tập 25: Xe Bíp nhỏ đi siêu thị – gặp các bạn xe làm việc ở siêu thị."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

GREY = (90, 90, 100); GOLD = (255, 205, 50); WATER = (110, 190, 245)
FRUITC = [(235, 60, 60), (255, 150, 40), (255, 215, 50), (110, 190, 70)]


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


def fruit(c, x, y, r, col, leaf=True):
    c.el(x, y, r, r, col, OL, 4)
    c.el(x - r * 0.35, y - r * 0.35, r * 0.22, r * 0.16, (255, 255, 255), None)
    if leaf:
        c.ln([(x, y - r), (x + 3, y - r - 12)], (110, 70, 40), 5)
        c.el(x + 13, y - r - 8, 11, 6, (90, 180, 70), OL, 2)


def jug(c, x, y, s=1.0):
    c.rr(x - 38 * s, y - 50 * s, x + 38 * s, y + 55 * s, 18 * s, WATER, OL, 4)
    c.rr(x - 14 * s, y - 72 * s, x + 14 * s, y - 48 * s, 5 * s, (40, 110, 220), OL, 3)
    c.rr(x - 26 * s, y - 25 * s, x - 12 * s, y + 35 * s, 6 * s, (200, 235, 255), None)


def snowflake(c, x, y, r, col=(255, 255, 255), w=6):
    for a in range(3):
        ang = math.radians(a * 60)
        dx, dy = r * math.cos(ang), r * math.sin(ang)
        c.ln([(x - dx, y - dy), (x + dx, y + dy)], col, w)
    c.el(x, y, w, w, col, None)


def recycle(c, x, y, r, col=(60, 170, 80)):
    for a in range(3):
        a0 = a * 120 + 15
        c.arc(x, y, r, a0, a0 + 85, col, 14)
        ang = math.radians(a0 + 92)
        px, py = x + r * math.cos(ang), y + r * math.sin(ang)
        t = math.radians(a0 + 92 + 90)
        c.poly([(px + 20 * math.cos(t), py + 20 * math.sin(t)),
                (px + 16 * math.cos(t + 2.2), py + 16 * math.sin(t + 2.2)),
                (px + 16 * math.cos(t - 2.2), py + 16 * math.sin(t - 2.2))], col, None)


# ---------------- characters ----------------
def v_cart():          # xe đẩy hàng siêu thị
    col = (230, 60, 60)
    def d(c, blink, light):
        c.ln([(40, 40), (90, 40), (130, 290)], OL, 20); c.ln([(40, 40), (90, 40), (130, 290)], (200, 205, 215), 11)
        c.rr(20, 28, 70, 52, 10, col, OL, 4)
        fruit(c, 220, 95, 40, (235, 60, 60))
        c.rr(300, 40, 370, 130, 10, (255, 255, 255), OL, 4)
        c.rr(300, 40, 370, 70, 10, (70, 150, 235), OL, 4)
        c.el(445, 100, 58, 34, (240, 190, 110), OL, 4)
        c.poly([(90, 110), (560, 110), (520, 300), (130, 300)], (225, 230, 240), OL, 6)
        for k in range(1, 8):
            x = 90 + k * 59
            c.ln([(x, 112), (x - 5 * (k - 4) * 0 + (130 - 90) * 0 + x * 0 + 0 + (k * 0), 298)], (170, 175, 190), 4) if False else None
        for k in range(1, 8):
            xt = 90 + k * 59; xb = 130 + k * 49
            c.ln([(xt, 114), (xb, 296)], (165, 170, 185), 4)
        for k in range(1, 4):
            y = 110 + k * 47
            c.ln([(90 + (k * 47) * 0.21, y), (560 - (k * 47) * 0.21, y)], (165, 170, 185), 4)
        c.poly([(90, 110), (560, 110), (520, 300), (130, 300)], None, OL, 6)
        c.rr(250, 150, 480, 270, 50, col, OL, 5)
        eyes(c, [(330, 195), (395, 195)], 17, blink)
        smile(c, 362, 235, 13)
        c.ln([(130, 300), (140, 340), (510, 340), (520, 300)], OL, 12)
        c.ln([(130, 300), (140, 340), (510, 340), (520, 300)], (200, 205, 215), 6)
    return 600, 395, [(165, 368, 26), (480, 368, 26)], d


def v_fork():          # xe nâng hàng
    col = (255, 195, 30)
    def d(c, blink, light):
        c.rr(560, 20, 590, 340, 6, (90, 90, 105), OL, 4)
        c.rr(610, 20, 640, 340, 6, (90, 90, 105), OL, 4)
        c.rr(640, 60, 790, 200, 6, (200, 140, 80), OL, 5)
        c.ln([(640, 130), (790, 130)], shade((200, 140, 80), 0.75), 5)
        c.ln([(715, 60), (715, 200)], shade((200, 140, 80), 0.75), 5)
        c.rr(620, 200, 800, 222, 4, (70, 70, 80), OL, 4)
        c.ln([(150, 40), (150, 150)], OL, 14); c.ln([(470, 40), (470, 150)], OL, 14)
        c.rr(120, 25, 500, 55, 10, (70, 70, 80), OL, 4)
        c.rr(20, 150, 560, 330, 30, col, OL, 6)
        c.rr(20, 150, 170, 330, 30, shade(col, 0.8), OL, 6)
        c.rr(230, 120, 500, 250, 30, col, OL, 5)
        c.rr(250, 135, 480, 205, 16, GLASS, OL, 4)
        eyes(c, [(335, 170), (395, 170)], 16, blink)
        smile(c, 365, 225, 12)
        c.rr(300, 5, 360, 28, 8, (255, 140, 40), OL, 4)
        headlight(c, 545, 200)
    return 810, 395, [(130, 345, 50), (460, 355, 40)], d


def v_fruit():         # xe chở trái cây
    col = (90, 185, 80)
    def d(c, blink, light):
        for j in range(3):
            x0 = 25 + j * 175
            for i, (dx, dy) in enumerate([(40, 140), (90, 140), (140, 140), (65, 100), (115, 100)]):
                fruit(c, x0 + dx, dy, 28, FRUITC[(i + j) % 4], leaf=(i >= 3))
            c.rr(x0, 150, x0 + 170, 250, 8, (215, 160, 95), OL, 5)
            c.ln([(x0, 200), (x0 + 170, 200)], shade((215, 160, 95), 0.75), 5)
        c.rr(10, 250, 560, 320, 8, col, OL, 5)
        c.ln([(560, 300), (575, 300)], OL, 8)
        front(c, 575, 140, 735, col, blink, 345)
        c.el(655, 128, 26, 26, (255, 150, 40), OL, 4)
        c.el(660, 101, 11, 6, (90, 180, 70), OL, 2)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_water():         # xe chở nước
    col = (40, 120, 220)
    def d(c, blink, light):
        for j in range(5):
            jug(c, 75 + j * 100, 200, 0.95)
        for j in range(4):
            jug(c, 125 + j * 100, 90, 0.8)
        c.rr(10, 250, 560, 320, 8, col, OL, 5)
        c.rr(10, 250, 560, 268, 2, (255, 255, 255), None)
        c.rr(10, 250, 560, 320, 8, None, OL, 5)
        c.ln([(10, 150), (10, 250)], OL, 8); c.ln([(560, 150), (560, 250)], OL, 8)
        front(c, 575, 140, 735, col, blink, 345)
        c.el(655, 125, 14, 20, WATER, OL, 3)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_scrub():         # xe lau sàn
    col = (80, 200, 210)
    def d(c, blink, light):
        for (x, y, r) in [(60, 300, 26), (110, 250, 18), (40, 230, 14), (150, 305, 20), (90, 190, 11)]:
            c.el(x, y, r, r, (235, 250, 255), (120, 190, 230), 3)
            c.el(x - r * 0.35, y - r * 0.35, r * 0.25, r * 0.2, (255, 255, 255), None)
        c.rr(330, 20, 350, 120, 4, (90, 90, 105), OL, 3)
        c.rr(300, 10, 420, 40, 12, (90, 90, 105), OL, 4)
        c.rr(130, 100, 560, 320, 60, col, OL, 6)
        c.rr(130, 250, 560, 275, 2, (255, 255, 255), None)
        c.rr(130, 100, 560, 320, 60, None, OL, 6)
        c.rr(330, 130, 530, 230, 30, GLASS, OL, 4)
        eyes(c, [(405, 178), (465, 178)], 17, blink)
        smile(c, 435, 215, 12) if False else c.arc(435, 205, 14, 20, 160, OL, 5)
        c.el(220, 330, 75, 22, (255, 220, 60), OL, 5)
        for k in range(7):
            c.ln([(160 + k * 20, 345), (155 + k * 20, 362)], (255, 220, 60), 5)
        headlight(c, 552, 150)
    return 600, 375, [(470, 345, 30)], d


def v_deliv():         # xe giao hàng (xe ba gác điện)
    col = (250, 120, 40)
    def d(c, blink, light):
        c.rr(20, 90, 380, 300, 14, (210, 165, 110), OL, 6)
        c.ln([(20, 140), (380, 140)], shade((210, 165, 110), 0.75), 6)
        c.rr(170, 90, 230, 300, 2, (235, 70, 70), None)
        c.ln([(120, 60), (200, 92), (280, 60)], (235, 70, 70), 10)
        c.el(200, 90, 18, 14, (235, 70, 70), OL, 3)
        c.rr(20, 90, 380, 300, 14, None, OL, 6)
        c.rr(10, 300, 420, 330, 6, (80, 80, 95), OL, 4)
        c.ln([(420, 315), (520, 315), (560, 190)], OL, 16); c.ln([(420, 315), (520, 315), (560, 190)], col, 8)
        c.rr(400, 60, 600, 230, 40, col, OL, 6)
        c.rr(420, 80, 580, 145, 18, GLASS, OL, 4)
        eyes(c, [(480, 112), (530, 112)], 15, blink)
        smile(c, 505, 185, 12)
        c.rr(445, 30, 560, 62, 12, (60, 60, 70), OL, 4)
        headlight(c, 595, 200)
    return 640, 385, [(110, 355, 30), (310, 355, 30), (560, 355, 30)], d


def v_freeze():        # xe đông lạnh
    col = (120, 190, 245)
    def d(c, blink, light):
        c.rr(10, 70, 540, 320, 20, (245, 250, 255), OL, 6)
        c.rr(10, 70, 540, 110, 2, col, None)
        c.rr(10, 70, 540, 320, 20, None, OL, 6)
        snowflake(c, 120, 210, 55, (120, 190, 245), 9)
        snowflake(c, 420, 220, 45, (120, 190, 245), 8)
        c.poly([(250, 215), (300, 215), (275, 300)], (220, 165, 100), OL, 4)
        c.el(262, 200, 26, 24, (255, 170, 200), OL, 4)
        c.el(290, 196, 26, 24, (255, 245, 210), OL, 4)
        c.el(276, 172, 22, 20, (150, 100, 70), OL, 4)
        c.rr(40, 20, 140, 72, 10, (200, 210, 225), OL, 4)
        for k in range(4):
            c.ln([(55 + k * 25, 30), (55 + k * 25, 62)], (120, 130, 150), 4)
        front(c, 555, 130, 715, col, blink, 340)
    return 770, 380, [(110, 352, 28), (440, 352, 28), (650, 352, 28)], d


def v_recyc():         # xe tái chế
    col = (70, 175, 85)
    def d(c, blink, light):
        c.rr(10, 70, 540, 320, 30, col, OL, 6)
        c.rr(10, 70, 540, 120, 30, shade(col, 0.8), OL, 6)
        c.el(275, 215, 82, 82, (255, 255, 255), OL, 5)
        recycle(c, 275, 215, 55, col)
        for k, cc in enumerate([(70, 150, 235), (255, 205, 50), (235, 70, 70)]):
            x = 80 + k * 30
            c.rr(x - 14, 30 - k * 6, x + 14, 75, 8, cc, OL, 3)
        c.rr(420, 25, 470, 75, 6, (200, 200, 210), OL, 3)
        c.rr(10, 70, 540, 320, 30, None, OL, 6)
        front(c, 555, 130, 715, col, blink, 340)
    return 770, 380, [(110, 352, 28), (440, 352, 28), (650, 352, 28)], d


B = dict(cart=v_cart, fork=v_fork, fruit=v_fruit, water=v_water, scrub=v_scrub, deliv=v_deliv, freeze=v_freeze,
         recyc=v_recyc)
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)


def F(kind, name, short, job, tag, rgb, land, roof, pitch, l0, l1, act, fl, bye):
    return dict(kind=kind, name=name, short=short, job=job, tag=tag, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l1, act=act, fl=fl, bye=bye)


FRIENDS = [
    F('cart', 'XE ĐẨY HÀNG', 'xe đẩy hàng', 'chở đồ mẹ mua', 'CHỞ ĐỒ MẸ MUA', (230, 60, 60),
      'CỔNG SIÊU THỊ', (230, 70, 70), 1.1,
      'Bíp bíp! Đến siêu thị rồi!', 'Ai có cái giỏ lưới to kia nhỉ?',
      'Xe đẩy hàng chở đồ mẹ mua. Bỏ vào giỏ nào: quả táo, hộp sữa, cái bánh!',
      'Đi siêu thị, bé luôn đi cạnh bố mẹ nhé!', 'Lạch cạch! Hẹn gặp lại!'),
    F('fork', 'XE NÂNG HÀNG', 'xe nâng hàng', 'nâng thùng hàng lên cao', 'NÂNG HÀNG LÊN CAO', (245, 180, 20),
      'KHO HÀNG', (240, 170, 40), 0.86,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai có hai cái càng dài kia?',
      'Xe nâng hàng nâng thùng lên cao: một thùng, hai thùng, ba thùng!',
      'Xe nâng đang làm việc, bé đứng thật xa nhé!', 'Nâng lên nào! Hẹn gặp lại!'),
    F('fruit', 'XE CHỞ TRÁI CÂY', 'xe chở trái cây', 'mang trái cây tươi đến', 'TRÁI CÂY TƯƠI', (80, 170, 70),
      'QUẦY TRÁI CÂY', (90, 180, 80), 1.04,
      'Bíp bíp! Ồ, thơm quá!', 'Ai chở nhiều quả tròn tròn kia nhỉ?',
      'Xe chở trái cây mang quả tươi đến: quả táo, quả cam, quả chuối!',
      'Rửa trái cây thật sạch rồi mới ăn nhé!', 'Tớ đi chở quả tiếp đây! Hẹn gặp lại!'),
    F('water', 'XE CHỞ NƯỚC', 'xe chở nước', 'chở bình nước sạch', 'CHỞ NƯỚC SẠCH', (50, 130, 230),
      'QUẦY NƯỚC UỐNG', (60, 140, 230), 0.94,
      'Bíp bíp! Ồ, nắng quá!', 'Ai chở những bình nước xanh kia?',
      'Xe chở nước mang bình nước sạch: một bình, hai bình, ba bình!',
      'Bé nhớ uống nước mỗi ngày nhé!', 'Mát quá! Hẹn gặp lại!'),
    F('scrub', 'XE LAU SÀN', 'xe lau sàn', 'lau sàn sạch bóng', 'LAU SÀN SẠCH BÓNG', (60, 180, 195),
      'LỐI ĐI', (70, 190, 200), 1.16,
      'Bíp bíp! Ồ, sàn sáng bóng quá!', 'Ai có bàn chải tròn và bong bóng kia?',
      'Xe lau sàn lau sạch sàn nhà: một bong bóng, hai bong bóng, ba bong bóng!',
      'Sàn ướt trơn lắm, bé đi chậm thôi nhé!', 'Sạch bóng rồi! Hẹn gặp lại!'),
    F('deliv', 'XE GIAO HÀNG', 'xe giao hàng', 'mang đồ đến tận nhà', 'GIAO HÀNG TẬN NHÀ', (245, 110, 30),
      'QUẦY GIAO HÀNG', (245, 120, 40), 1.0,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai chở cái thùng có nơ đỏ kia?',
      'Xe giao hàng mang đồ đến tận nhà: một gói, hai gói, ba gói hàng!',
      'Nhận quà xong, bé nhớ nói cảm ơn nhé!', 'Tớ đi giao hàng đây! Hẹn gặp lại!'),
    F('freeze', 'XE ĐÔNG LẠNH', 'xe đông lạnh', 'giữ đồ ăn mát lạnh', 'GIỮ ĐỒ MÁT LẠNH', (90, 170, 235),
      'QUẦY ĐÔNG LẠNH', (100, 175, 235), 1.12,
      'Bíp bíp! Brừ, lạnh quá!', 'Ai có bông tuyết trắng kia nhỉ?',
      'Xe đông lạnh giữ kem mát lạnh: một cây kem, hai cây kem, ba cây kem!',
      'Ăn kem vừa đủ thôi, kẻo đau họng nhé!', 'Mát lạnh! Hẹn gặp lại!'),
    F('recyc', 'XE TÁI CHẾ', 'xe tái chế', 'gom đồ cũ đi tái chế', 'GOM ĐỒ TÁI CHẾ', (60, 160, 75),
      'GÓC TÁI CHẾ', (70, 170, 85), 0.9,
      'Bíp bíp! Sắp về nhà rồi!', 'Ai có mũi tên xanh xoay vòng kia?',
      'Xe tái chế gom đồ cũ: chai nhựa, lon nước, giấy báo!',
      'Bé bỏ rác đúng chỗ, giữ Trái Đất xanh nhé!', 'Xanh sạch đẹp! Hẹn gặp lại!'),
]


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
    if name == 'apple':
        fruit(c, 80, 88, 52, (235, 60, 60))
    elif name == 'orange':
        fruit(c, 80, 88, 52, (255, 150, 40))
    elif name == 'banana':
        c.arc(80, 30, 95, 50, 130, OL, 34); c.arc(80, 30, 95, 52, 128, (255, 215, 50), 24)
        c.rr(130, 70, 146, 90, 4, (110, 80, 40), None)
    elif name == 'milk':
        c.rr(40, 40, 120, 145, 10, (255, 255, 255), OL, 5)
        c.poly([(40, 40), (80, 10), (120, 40)], (70, 150, 235), OL, 5)
        c.rr(40, 75, 120, 110, 2, (70, 150, 235), None)
        c.rr(40, 40, 120, 145, 10, None, OL, 5)
    elif name == 'cake':
        c.el(80, 95, 62, 38, (240, 190, 110), OL, 5)
        for k in range(3):
            c.ln([(50 + k * 30, 75), (60 + k * 30, 112)], (200, 140, 70), 5)
    elif name.startswith('box'):
        cc = [(200, 140, 80), (215, 160, 95), (190, 130, 70)][int(name[3:])]
        c.rr(15, 30, 145, 135, 6, cc, OL, 5)
        c.ln([(15, 80), (145, 80)], shade(cc, 0.75), 5); c.ln([(80, 30), (80, 135)], shade(cc, 0.75), 5)
        c.rr(15, 30, 145, 135, 6, None, OL, 5)
    elif name == 'jug':
        jug(c, 80, 85, 1.0)
    elif name == 'bubble':
        c.el(80, 80, 58, 58, (225, 245, 255), (110, 180, 230), 5)
        c.el(58, 58, 16, 12, (255, 255, 255), None)
    elif name == 'gift':
        c.rr(20, 50, 140, 145, 8, (210, 165, 110), OL, 5)
        c.rr(70, 50, 90, 145, 2, (235, 70, 70), None)
        c.ln([(45, 25), (80, 50), (115, 25)], (235, 70, 70), 9)
        c.rr(20, 50, 140, 145, 8, None, OL, 5)
    elif name == 'icecream':
        c.poly([(50, 80), (110, 80), (80, 150)], (220, 165, 100), OL, 5)
        c.el(80, 62, 40, 36, (255, 170, 200), OL, 5)
        c.el(80, 28, 12, 12, (230, 50, 60), OL, 3)
    elif name == 'bottle':
        c.rr(55, 50, 105, 145, 16, (150, 210, 250), OL, 5)
        c.rr(66, 22, 94, 52, 5, (40, 110, 220), OL, 4)
        c.rr(55, 85, 105, 110, 2, (70, 175, 85), None)
        c.rr(55, 50, 105, 145, 16, None, OL, 5)
    elif name == 'can':
        c.rr(45, 30, 115, 140, 12, (235, 70, 70), OL, 5)
        c.rr(45, 65, 115, 100, 2, (255, 255, 255), None)
        c.rr(45, 30, 115, 140, 12, None, OL, 5)
    elif name == 'paper':
        c.rr(25, 35, 135, 135, 6, (245, 245, 235), OL, 5)
        for k in range(4):
            c.ln([(40, 60 + k * 18), (120, 60 + k * 18)], (150, 150, 160), 4)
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


SAY = {'cart': ('LẠCH CẠCH!', 'ĐI CẠNH MẸ!'), 'fork': ('NÂNG LÊN!', 'ĐỨNG XA NHÉ!'), 'fruit': ('THƠM QUÁ!', 'RỬA SẠCH NHÉ!'),
       'water': ('NƯỚC SẠCH!', 'UỐNG NƯỚC NHÉ!'), 'scrub': ('SẠCH BÓNG!', 'ĐI CHẬM THÔI!'), 'deliv': ('GIAO HÀNG!', 'CẢM ƠN!'),
       'freeze': ('MÁT LẠNH!', 'ĂN VỪA ĐỦ!'), 'recyc': ('TÁI CHẾ!', 'XANH SẠCH ĐẸP!')}
ITEMS = {'cart': ['apple', 'milk', 'cake'], 'fork': ['box0', 'box1', 'box2'], 'fruit': ['apple', 'orange', 'banana'],
         'water': ['jug'] * 3, 'scrub': ['bubble'] * 3, 'deliv': ['gift'] * 3, 'freeze': ['icecream'] * 3,
         'recyc': ['bottle', 'can', 'paper']}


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
    teaser='TẬP 25: BÍP ĐI SIÊU THỊ!', title1='XE BÍP NHỎ', title2='ĐI SIÊU THỊ',
    subtitle='Gặp tám bạn xe làm việc ở siêu thị',
    preview_title='HÔM NAY BÍP ĐI SIÊU THỊ!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ đi siêu thị cùng mẹ! Các bạn đi cùng nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Siêu thị có rất nhiều bạn xe chăm chỉ đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ đi siêu thị!'), (6.0, 'N', 'Gặp tám bạn xe làm việc ở siêu thị nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Siêu thị to quá! Mình cùng xem các bạn xe làm gì nhé!'),
                 (22, 'B', 'Hôm nay tớ đi siêu thị cùng mẹ! Các bạn đi cùng nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CÁC BẠN XE SIÊU THỊ DIỄU HÀNH!', parade_voice='Các bạn xe siêu thị cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='TẤT CẢ CÁC BẠN XE SIÊU THỊ!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A25',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Đi siêu thị • Xe nâng hàng • Xe đẩy hàng', 'TẬP 25', ['fork', 'cart'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

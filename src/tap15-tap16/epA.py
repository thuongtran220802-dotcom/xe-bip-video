"""Tập 15: Xe Bíp về nông trại – gặp các bạn xe làm việc ở nông trại."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

GREY = (90, 90, 100); LGREY = (200, 205, 215)
HAY = (245, 205, 90); HAYD = (215, 165, 60); CORN = (255, 215, 60)
LEAF = (80, 170, 70); MELON = (60, 150, 60); EGG = (255, 245, 225)


def headlight(c, x, y):
    c.el(x, y, 8, 11, (255, 245, 160), OL, 3)


def cabin(c, x0, y0, x1, y1, col, blink, glass=True):
    """rounded cab with face; returns nothing"""
    c.rr(x0, y0, x1, y1, 28, col)
    if glass:
        c.rr(x0 + 22, y0 + 16, x1 - 16, y0 + 70, 16, GLASS, OL, 4)
    c.rr(x0, y0, x1, y1, 28, None, OL, 5)
    cx = (x0 + x1) / 2 + 10
    eyes(c, [(cx - 22, y0 + 43), (cx + 20, y0 + 43)], 15, blink)
    smile(c, cx, y0 + 92, 11)
    headlight(c, x1 - 6, y0 + 105)


def bale(c, x, y, w, h):
    c.rr(x, y, x + w, y + h, 10, HAY, OL, 4)
    for k in range(1, 4):
        c.ln([(x + 8, y + h * k / 4), (x + w - 8, y + h * k / 4)], HAYD, 3)
    c.ln([(x + w * 0.3, y + 2), (x + w * 0.3, y + h - 2)], (170, 110, 60), 4)
    c.ln([(x + w * 0.7, y + 2), (x + w * 0.7, y + h - 2)], (170, 110, 60), 4)


def corncob(c, x, y, s=1.0):
    c.el(x, y, 20 * s, 44 * s, CORN, OL, 4)
    for k in range(3):
        c.ln([(x - 14 * s, y - 25 * s + k * 22 * s), (x + 14 * s, y - 25 * s + k * 22 * s)], (225, 175, 30), 3)
    c.poly([(x - 22 * s, y + 40 * s), (x - 30 * s, y - 20 * s), (x - 4 * s, y + 30 * s)], LEAF, OL, 3)
    c.poly([(x + 22 * s, y + 40 * s), (x + 30 * s, y - 20 * s), (x + 4 * s, y + 30 * s)], LEAF, OL, 3)


def melon(c, x, y, r):
    c.el(x, y, r * 1.2, r, MELON, OL, 4)
    for k in (-0.6, 0, 0.6):
        c.ln([(x + k * r, y - r * 0.85 + abs(k) * 0.2 * r), (x + k * r, y + r * 0.85 - abs(k) * 0.2 * r)], (40, 115, 45), 5)


# ---------------- characters ----------------
def v_cn():           # xe công nông chở bắp
    col = (60, 140, 230)
    def d(c, blink, light):
        c.rr(10, 150, 440, 240, 10, (200, 140, 80), OL, 5)
        for k in range(1, 4):
            c.ln([(10 + k * 107, 154), (10 + k * 107, 236)], (170, 110, 60), 4)
        for k in range(6):
            corncob(c, 60 + k * 66, 110 + (k % 2) * 10, 0.9)
        c.rr(430, 120, 460, 230, 6, GREY, OL, 4)
        c.ln([(560, 60), (560, 0)], OL, 9)
        c.el(560, 0, 12, 6, OL, None)
        cabin(c, 460, 70, 650, 250, col, blink)
    return 660, 300, [(110, 262, 38), (340, 262, 38), (580, 262, 38)], d


def v_seed():         # máy gieo hạt
    col = (240, 70, 70)
    def d(c, blink, light):
        c.rr(20, 90, 330, 190, 18, (255, 200, 40), OL, 5)
        for k in range(4):
            c.poly([(40 + k * 75, 190), (90 + k * 75, 190), (72 + k * 75, 240), (58 + k * 75, 240)], (230, 170, 30), OL, 4)
        for k in range(8):
            c.el(50 + k * 36, 80, 9, 12, (160, 110, 60), OL, 2)
        c.rr(320, 170, 380, 195, 6, GREY, OL, 4)
        c.ln([(470, 70), (470, 10)], OL, 9)
        cabin(c, 370, 70, 580, 270, col, blink)
    return 600, 330, [(90, 290, 32), (260, 290, 32), (420, 284, 44), (540, 296, 32)], d


def v_drone():        # máy bay tưới cây (drone)
    col = (90, 190, 240)
    def d(c, blink, light):
        for x in (80, 480):
            c.ln([(x, 70), (x + 40 if x < 300 else x - 40, 150)], GREY, 12)
            c.el(x, 50, 90, 16, (220, 230, 240), OL, 4)
            c.el(x, 64, 10, 14, OL, None)
        c.rr(120, 120, 440, 250, 56, col, OL, 6)
        c.rr(180, 240, 380, 320, 20, (170, 220, 255), OL, 5)
        c.rr(194, 254, 366, 300, 12, (120, 200, 250), None)
        for k in range(5):
            c.el(200 + k * 40, 338, 8, 10, (90, 170, 240), OL, 2)
        c.ln([(170, 300), (140, 390)], GREY, 9); c.ln([(390, 300), (420, 390)], GREY, 9)
        c.ln([(110, 392), (190, 392)], OL, 9); c.ln([(370, 392), (450, 392)], OL, 9)
        eyes(c, [(250, 170), (310, 170)], 18, blink)
        smile(c, 280, 222, 13)
    return 560, 400, [], d


def v_hay():          # xe chở rơm (máy kéo + rơ moóc)
    col = (90, 190, 90)
    def d(c, blink, light):
        c.rr(10, 210, 360, 262, 8, (190, 130, 80), OL, 5)
        bale(c, 24, 140, 150, 70); bale(c, 190, 140, 150, 70); bale(c, 105, 70, 150, 70)
        c.ln([(350, 240), (420, 240)], OL, 8)
        c.rr(420, 170, 560, 270, 20, col, OL, 5)
        c.ln([(470, 170), (470, 110)], OL, 9)
        cabin(c, 540, 70, 720, 270, col, blink)
    return 730, 330, [(80, 294, 34), (290, 294, 34), (500, 282, 46), (670, 296, 32)], d


def v_mower():        # xe cắt cỏ
    col = (255, 205, 40)
    def d(c, blink, light):
        c.rr(20, 200, 400, 250, 16, (80, 170, 80), OL, 5)
        for k in range(10):
            c.poly([(30 + k * 37, 250), (40 + k * 37, 228), (50 + k * 37, 250)], (60, 150, 60), None)
        c.rr(60, 120, 230, 200, 24, col, OL, 5)
        c.rr(90, 50, 150, 130, 12, (255, 140, 40), OL, 5)
        c.ln([(110, 50), (60, 20)], OL, 8)
        cabin(c, 230, 50, 420, 230, col, blink)
    return 440, 290, [(80, 262, 28), (360, 258, 32)], d


def v_egg():          # xe chở trứng
    col = (255, 150, 180)
    def d(c, blink, light):
        c.rr(10, 70, 420, 240, 20, (255, 250, 240), OL, 5)
        for r in range(3):
            for k in range(5):
                c.el(60 + k * 75, 110 + r * 48, 20, 24, EGG, OL, 3)
        c.rr(10, 200, 420, 240, 0, col, None)
        c.rr(10, 70, 420, 240, 20, None, OL, 5)
        cabin(c, 420, 70, 610, 260, col, blink)
    return 620, 310, [(110, 272, 38), (530, 272, 38)], d


def v_melon():        # xe chở dưa hấu
    col = (230, 70, 80)
    def d(c, blink, light):
        c.rr(10, 160, 440, 250, 10, (150, 110, 70), OL, 5)
        for (x, y, r) in [(70, 130, 46), (180, 130, 46), (290, 130, 46), (390, 136, 40), (125, 70, 44), (235, 70, 44), (340, 80, 40)]:
            melon(c, x, y, r)
        cabin(c, 440, 70, 640, 260, col, blink)
    return 650, 310, [(110, 272, 38), (340, 272, 38), (570, 272, 38)], d


def v_harv():         # máy gặt lúa
    col = (60, 170, 70)
    def d(c, blink, light):
        c.rr(150, 80, 560, 300, 30, col, OL, 6)
        c.rr(170, 100, 380, 150, 10, (255, 215, 60), OL, 4)
        c.ln([(470, 80), (470, 20)], OL, 10)
        c.rr(520, 40, 620, 70, 8, GREY, OL, 4)
        c.ln([(600, 60), (680, 130)], GREY, 14)
        c.rr(590, 120, 760, 160, 10, (255, 215, 60), OL, 4)
        cabin(c, 380, 140, 560, 300, col, blink)
        c.rr(10, 240, 180, 320, 12, (255, 205, 40), OL, 5)
        for k in range(6):
            c.poly([(20 + k * 27, 320), (33 + k * 27, 350), (46 + k * 27, 320)], (180, 180, 190), OL, 2)
        c.el(95, 220, 70, 70, None, (255, 205, 40), 8)
        for a in range(0, 360, 60):
            ra = math.radians(a)
            c.ln([(95, 220), (95 + 70 * math.cos(ra), 220 + 70 * math.sin(ra))], (255, 205, 40), 6)
    return 770, 400, [(270, 352, 46), (500, 360, 38)], d


B = dict(cn=v_cn, seed=v_seed, drone=v_drone, hay=v_hay, mower=v_mower, egg=v_egg, melon=v_melon, harv=v_harv)
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)

FRIENDS = [
    dict(kind='cn', name='XE CÔNG NÔNG', short='xe công nông', job='chở bắp về nhà', tag='CHỞ BẮP',
         rgb=(60, 140, 230), land='CỔNG NÔNG TRẠI', roof=(200, 90, 60), pitch=0.9,
         l0='Bíp bíp! Đến nông trại rồi!', l1='Ơ, ai chở nhiều bắp vàng thế kia?',
         act='Xe công nông chở bắp: một bắp, hai bắp, ba bắp!',
         fl='Bắp vàng ngọt lắm đó! Tạch tạch tạch!', bye='Tớ chở bắp về đây! Hẹn gặp lại!'),
    dict(kind='seed', name='MÁY GIEO HẠT', short='máy gieo hạt', job='gieo hạt giống xuống đất', tag='GIEO HẠT GIỐNG',
         rgb=(235, 70, 70), land='RUỘNG MỚI', roof=(160, 110, 60), pitch=1.06,
         l0='Bíp bíp! Ruộng rộng quá!', l1='Ai có cái thùng vàng đựng hạt kia?',
         act='Máy gieo hạt gieo hạt xuống đất. Hạt nảy mầm xanh rồi!',
         fl='Mỗi hạt nhỏ sẽ thành một cây to!', bye='Tớ đi gieo hạt đây! Hẹn gặp lại!'),
    dict(kind='drone', name='MÁY BAY TƯỚI CÂY', short='máy bay tưới cây', job='tưới nước cho cây', tag='TƯỚI NƯỚC CHO CÂY',
         rgb=(60, 160, 230), land='VƯỜN RAU', roof=(90, 180, 90), pitch=1.18, fly=True,
         l0='Bíp bíp! Vườn rau xanh quá!', l1='Ơ, ai bay vù vù trên kia nhỉ?',
         act='Máy bay tưới cây tưới nước. Rau lớn nhanh quá!',
         fl='Tớ bay trên cao, tưới nước cho cây uống!', bye='Tớ bay đi tưới cây đây! Hẹn gặp lại!'),
    dict(kind='hay', name='XE CHỞ RƠM', short='xe chở rơm', job='chở rơm cho các bạn bò', tag='CHỞ RƠM CHO BÒ',
         rgb=(70, 170, 70), land='CHUỒNG BÒ', roof=(210, 70, 60), pitch=0.86,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai chở nhiều kiện rơm vàng thế kia?',
         act='Xe chở rơm mang rơm cho các bạn bò: một, hai, ba kiện rơm!',
         fl='Các bạn bò ăn rơm no rồi! Ụm bò!', bye='Tớ chở rơm tiếp đây! Hẹn gặp lại!'),
    dict(kind='mower', name='XE CẮT CỎ', short='xe cắt cỏ', job='cắt cỏ gọn gàng', tag='CẮT CỎ',
         rgb=(240, 170, 20), land='BÃI CỎ', roof=(90, 180, 90), pitch=1.12,
         l0='Bíp bíp! Cỏ mọc cao quá!', l1='Ơ, ai nhỏ nhỏ màu vàng kia nhỉ?',
         act='Xe cắt cỏ cắt cỏ gọn gàng. Rừm rừm rừm!',
         fl='Cỏ ngắn rồi, các bạn ra chơi được nhé!', bye='Tớ cắt cỏ tiếp đây! Hẹn gặp lại!'),
    dict(kind='egg', name='XE CHỞ TRỨNG', short='xe chở trứng', job='chở trứng gà ra chợ', tag='CHỞ TRỨNG GÀ',
         rgb=(240, 110, 150), land='CHUỒNG GÀ', roof=(240, 120, 150), pitch=1.14,
         l0='Bíp bíp! Nghe tiếng gà kìa!', l1='Ai chở nhiều trứng trắng thế kia?',
         act='Xe chở trứng đi thật chậm: một quả, hai quả, ba quả trứng!',
         fl='Tớ đi chậm thôi, kẻo vỡ trứng!', bye='Tớ ra chợ đây! Hẹn gặp lại!'),
    dict(kind='melon', name='XE CHỞ DƯA HẤU', short='xe chở dưa hấu', job='chở dưa hấu ra chợ', tag='CHỞ DƯA HẤU',
         rgb=(220, 60, 70), land='VƯỜN DƯA', roof=(70, 160, 70), pitch=0.96,
         l0='Bíp bíp! Vườn dưa to quá!', l1='Ơ, ai chở quả tròn sọc xanh kia?',
         act='Xe chở dưa hấu chở dưa: một quả, hai quả, ba quả dưa!',
         fl='Dưa hấu ruột đỏ, ngọt mát lắm!', bye='Tớ đi giao dưa đây! Hẹn gặp lại!'),
    dict(kind='harv', name='MÁY GẶT LÚA', short='máy gặt lúa', job='gặt lúa chín vàng', tag='GẶT LÚA',
         rgb=(60, 160, 70), land='CÁNH ĐỒNG LÚA', roof=(240, 190, 40), pitch=0.8,
         l0='Bíp bíp! Cánh đồng vàng óng!', l1='Ai to to, có guồng quay kia nhỉ?',
         act='Máy gặt lúa gặt lúa chín vàng. Xoạt xoạt xoạt!',
         fl='Lúa thành gạo, gạo nấu cơm cho bé ăn!', bye='Tớ gặt lúa tiếp đây! Hẹn gặp lại!'),
]


# ---------------- farm world ----------------
def make_farm():
    rnd = random.Random(15)
    base = make_bg()
    SW = 3840
    c = Cv(SW, 420, 2)            # far: hills with field stripes, windmill
    for i in range(9):
        x = i * 480 + rnd.randint(-60, 60)
        h = 250 + rnd.randint(-40, 40)
        col = [(150, 210, 100), (235, 210, 100), (120, 195, 95)][i % 3]
        c.el(x, 420, 420, h, col, None)
    for i in range(3):
        x = 500 + i * 1300
        c.poly([(x - 30, 420), (x - 12, 180), (x + 12, 180), (x + 30, 420)], (250, 250, 250), None)
        for a in range(4):
            ra = math.radians(a * 90 + 20)
            c.ln([(x, 180), (x + 110 * math.cos(ra), 180 + 110 * math.sin(ra))], (240, 240, 245), 14)
        c.el(x, 180, 12, 12, (200, 90, 80), None)
    hills = c.img()
    c = Cv(SW, 360, 2)            # near: barn, silo, fence, haystack, sunflowers
    x = 30; i = 0
    while x < SW - 380:
        m = i % 4
        if m == 0:
            c.rr(x, 170, x + 260, 362, 6, (210, 70, 60), OL, 4)
            c.poly([(x - 18, 178), (x + 130, 80), (x + 278, 178)], (150, 60, 55), OL, 4)
            c.rr(x + 80, 250, x + 180, 362, 4, (250, 245, 235), OL, 4)
            c.ln([(x + 80, 250), (x + 180, 362)], (210, 70, 60), 6); c.ln([(x + 180, 250), (x + 80, 362)], (210, 70, 60), 6)
            c.rr(x + 105, 190, x + 155, 230, 4, (250, 245, 235), OL, 3)
            x += 300
        elif m == 1:
            c.rr(x, 120, x + 90, 362, 8, (200, 205, 215), OL, 4)
            c.el(x + 45, 120, 45, 34, (170, 175, 190), OL, 4)
            for k in range(4):
                c.ln([(x, 170 + k * 50), (x + 90, 170 + k * 50)], (170, 175, 190), 3)
            x += 140
        elif m == 2:
            c.el(x + 90, 330, 90, 70, HAY, OL, 4)
            c.el(x + 90, 290, 60, 50, HAY, OL, 4)
            for k in range(5):
                fx = x + 210 + k * 34
                c.ln([(fx, 362), (fx, 250 - (k % 2) * 20)], LEAF, 5)
                for a in range(8):
                    ra = math.radians(a * 45)
                    c.el(fx + 16 * math.cos(ra), 250 - (k % 2) * 20 + 16 * math.sin(ra), 9, 9, (255, 210, 40), None)
                c.el(fx, 250 - (k % 2) * 20, 9, 9, (140, 90, 40), None)
            x += 400
        else:
            g = rnd.choice([(60, 160, 70), (80, 180, 80)])
            c.rr(x + 40, 230, x + 62, 362, 6, (140, 95, 60), OL, 4)
            for (dx, dy, r) in [(51, 170, 62), (15, 210, 45), (88, 210, 45)]:
                c.el(x + dx, dy, r, r, g, OL, 4)
            for (dx, dy) in [(30, 190), (75, 160), (90, 215)]:
                c.el(x + dx, dy, 9, 9, (240, 60, 60), None)
            x += 180
        i += 1
    for fx in range(0, SW, 60):
        c.rr(fx, 300, fx + 14, 362, 3, (250, 245, 235), OL, 2)
    c.rr(0, 315, SW, 327, 3, (250, 245, 235), OL, 2)
    trees = c.img()
    base.update(hills=hills, trees=trees)
    sky = base['sky']; d = ImageDraw.Draw(sky)
    d.rectangle([0, 770, W, 798], fill=(200, 170, 120))
    d.rectangle([0, 798, W, 1010], fill=(170, 125, 80))
    d.rectangle([0, 1010, W, 1020], fill=(150, 105, 65))
    return base


R.BG.update(make_farm())


# ---------------- actions ----------------
def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255)):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, text_img(s, 80, col, OL, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'corn':
        corncob(c, 80, 75, 1.3)
    elif name == 'bale':
        bale(c, 10, 40, 140, 80)
    elif name == 'egg':
        c.el(80, 85, 46, 58, EGG, OL, 5)
        c.el(64, 62, 10, 14, (255, 255, 255), None)
    elif name == 'melon':
        melon(c, 80, 85, 55)
    elif name == 'sprout':
        c.ln([(80, 150), (80, 80)], LEAF, 8)
        c.el(55, 80, 26, 14, LEAF, OL, 3); c.el(105, 70, 26, 14, LEAF, OL, 3)
    elif name == 'cabbage':
        c.el(80, 100, 60, 50, (140, 210, 100), OL, 5)
        c.el(80, 100, 36, 30, (170, 230, 120), OL, 3)
    elif name == 'seed':
        c.el(80, 80, 12, 16, (160, 110, 60), OL, 3)
    elif name == 'drop':
        c.poly([(80, 40), (100, 90), (60, 90)], (120, 190, 255), None)
        c.el(80, 98, 22, 22, (120, 190, 255), OL, 3)
    elif name == 'grass':
        for k in range(6):
            c.poly([(20 + k * 22, 160), (32 + k * 22, 20 + (k % 3) * 20), (44 + k * 22, 160)], (70, 170, 70), OL, 2)
    elif name == 'rice':
        for k in range(5):
            x = 30 + k * 25
            c.ln([(x, 160), (x + 6, 40)], (200, 170, 50), 4)
            for j in range(4):
                c.el(x + 8 + 2 * j, 50 + j * 16, 7, 10, (250, 205, 60), None)
    elif name == 'cow':
        c.el(80, 95, 60, 40, (255, 255, 255), OL, 4)
        c.el(60, 85, 16, 12, OL, None); c.el(100, 105, 14, 10, OL, None)
        c.el(130, 70, 26, 24, (255, 255, 255), OL, 4)
        c.el(140, 82, 16, 10, (255, 190, 200), OL, 3)
        c.el(126, 62, 4, 4, OL, None)
        for x in (45, 70, 95, 115):
            c.ln([(x, 125), (x, 150)], OL, 6)
    im = c.img(); _items[name] = im
    return im


def count_items(frame, ta, names, x0=1150, y=400):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((6.0 - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 200; yy = y + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(names[k]), x, yy, p * 1.25)
        paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, yy - 130, p)


def grow_row(frame, ta, t0, x0, n, name, step=110, dt=0.5, y=1078):
    for k in range(n):
        tk = t0 + dt * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5)
        paste_scaled(frame, item(name), x0 + k * step, y, 0.6 * p, 'bottom')


def action(frame, kind, ta, fx):
    v = R.VEH.get(kind)
    if kind not in B: return False
    top = GROUND - v.Hh
    if kind == 'cn':
        count_items(frame, ta, ['corn', 'corn', 'corn'], 1250)
        for k in range(2):
            snd_text(frame, 'TẠCH TẠCH!', fx + 560, top - 70, ta, 6.5 + 2.2 * k, (255, 215, 60))
        return True
    if kind == 'seed':
        for k in range(8):
            p = ((ta * 1.3) + k / 8) % 1
            x = fx + 60 + (k % 4) * 75
            if ta < 6:
                paste_scaled(frame, item('seed'), x + 25, top + 240 + 60 * p, 0.7)
        grow_row(frame, ta, 4.5, 1000, 9, 'sprout', step=105, dt=0.3)
        snd_text(frame, 'GIEO HẠT!', 1500, 380, ta, 1.0, (255, 215, 60))
        snd_text(frame, 'NẢY MẦM!', 1500, 380, ta, 7.0, (120, 230, 120))
        return True
    if kind == 'drone':
        if ta < 8.5:
            for k in range(12):
                p = ((ta * 1.4) + k / 12) % 1
                x = fx + 190 + (k % 5) * 45
                paste_scaled(frame, item('drop'), x, top + 340 + 220 * p, 0.45 * clamp((1 - p) * 5))
        for k in range(4):
            sc = 0.3 + 0.35 * clamp((ta - 1 - k * 0.6) / 5)
            paste_scaled(frame, item('cabbage'), 1100 + k * 200, 1078, sc, 'bottom')
        snd_text(frame, 'TƯỚI NƯỚC!', fx + 280, top - 30, ta, 1.0, (120, 200, 255))
        snd_text(frame, 'RAU LỚN RỒI!', 1560, 520, ta, 7.0, (120, 230, 120))
        return True
    if kind == 'hay':
        count_items(frame, ta, ['bale', 'bale', 'bale'], 1250, 420)
        for k in range(3):
            if ta > 6.5:
                p = back_out((ta - 6.5 - 0.3 * k) / 0.5)
                if p > 0:
                    paste_scaled(frame, item('cow'), 1250 + k * 210, 600 + 6 * math.sin(ta * 5 + k), 1.3 * p)
        snd_text(frame, 'ỤM BÒ!', 1450, 380, ta, 7.5, (255, 255, 255))
        return True
    if kind == 'mower':
        cut = clamp((ta - 1) / 7)
        for k in range(9):
            x = 1000 + k * 100
            short = (k / 9) < cut
            paste_scaled(frame, item('grass'), x, 1078, 0.6 if not short else 0.22, 'bottom')
        for k in range(2):
            snd_text(frame, 'RỪM RỪM!', fx + 300, top - 40, ta, 1 + 3 * k, (255, 215, 60))
        snd_text(frame, 'GỌN GÀNG!', 1500, 480, ta, 8.0, (120, 230, 120))
        return True
    if kind == 'egg':
        count_items(frame, ta, ['egg', 'egg', 'egg'], 1250)
        snd_text(frame, 'CỤC TÁC!', 1450, 230, ta, 6.6, (255, 255, 255))
        snd_text(frame, 'ĐI CHẬM THÔI!', fx + 300, top - 40, ta, 9.0, (255, 215, 60))
        return True
    if kind == 'melon':
        count_items(frame, ta, ['melon', 'melon', 'melon'], 1250)
        snd_text(frame, 'NGỌT QUÁ!', 1450, 230, ta, 7.0, (255, 120, 130))
        return True
    if kind == 'harv':
        cut = clamp((ta - 1) / 7)
        for k in range(8):
            x = 1000 + k * 110
            if k / 8 >= cut:
                paste_scaled(frame, item('rice'), x, 1078, 0.6, 'bottom')
        for k in range(3):
            snd_text(frame, 'XOẠT XOẠT!', fx + 120, top - 40, ta, 0.8 + 2.6 * k, (255, 215, 60))
        if ta > 8:
            R.stars_burst(frame, 1500, 500, ta - 8)
            snd_text(frame, 'LÚA VỀ NHÀ!', 1500, 380, ta, 8.0, (255, 255, 255))
        return True
    return False


def quiz_icon(o):
    return C.fit_img(C.pic(o['kind']), 205, 150)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'AI', f['tag'] + '?', ORANGE


def cap(s): return s[0].upper() + s[1:]


def quiz_voice(f):
    return ('Đố các bạn: ai ' + f['job'] + '?',
            'Đúng rồi! ' + cap(f['short']) + ' ' + f['job'] + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=True, quiz_voice=quiz_voice,
    teaser='TẬP 15: BÍP VỀ NÔNG TRẠI!', title1='XE BÍP NHỎ', title2='VỀ NÔNG TRẠI',
    subtitle='Gặp các bạn xe làm việc ở nông trại',
    preview_title='HÔM NAY BÍP VỀ NÔNG TRẠI!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ về nông trại. Các bạn đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Các bạn xe ở nông trại đang chờ bé đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ về nông trại!'), (6.0, 'N', 'Gặp các bạn xe làm việc ở nông trại nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay Bíp về nông trại. Mình xem các bạn xe làm gì nhé!'),
                 (22, 'B', 'Hôm nay tớ về nông trại. Các bạn đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CÁC BẠN XE NÔNG TRẠI DIỄU HÀNH!', parade_voice='Các bạn xe nông trại cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='TẤT CẢ CÁC BẠN XE NÔNG TRẠI!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A15',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Về nông trại • Máy gặt lúa • Xe chở rơm', 'TẬP 15', ['hay', 'harv'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

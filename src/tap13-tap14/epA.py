"""Tập 13: Xe Bíp đi sân bay – gặp các bạn xe làm việc ở sân bay."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

GREY = (90, 90, 100); LGREY = (200, 205, 215); SKY = (60, 150, 220); NAVY = (40, 70, 150)
SUITS = [(240, 70, 70), (60, 150, 240), (255, 200, 40), (90, 190, 90), (190, 100, 220)]


def suitcase(c, x, y, w, h, col):
    c.rr(x + w * 0.3, y - h * 0.18, x + w * 0.7, y + 4, 6, None, OL, 4)
    c.rr(x, y, x + w, y + h, 10, col, OL, 4)
    c.ln([(x + w * 0.25, y + 6), (x + w * 0.25, y + h - 6)], shade(col, 0.75), 4)
    c.ln([(x + w * 0.75, y + 6), (x + w * 0.75, y + h - 6)], shade(col, 0.75), 4)


# ---------------- characters ----------------
def v_plane():
    def d(c, blink, light):
        c.poly([(40, 160), (20, 30), (90, 30), (200, 160)], SKY, OL, 5)
        c.poly([(40, 60), (85, 60), (110, 95), (50, 95)], (255, 205, 50), None)
        c.ln([(330, 280), (320, 330)], GREY, 9); c.ln([(430, 280), (440, 330)], GREY, 9)
        c.ln([(650, 270), (650, 335)], GREY, 9)
        c.rr(20, 140, 740, 290, 74, (250, 250, 252))
        c.rr(24, 236, 730, 256, 0, SKY, None)
        c.rr(20, 140, 740, 290, 74, None, OL, 5)
        for k in range(7):
            c.el(150 + k * 58, 190, 15, 17, GLASS, OL, 3)
        c.rr(560, 166, 610, 250, 10, (230, 235, 245), OL, 3)
        c.poly([(270, 236), (470, 236), (380, 300), (300, 300)], (170, 190, 220), OL, 5)
        c.rr(320, 296, 450, 338, 20, LGREY, OL, 4)
        c.el(450, 317, 12, 20, GREY, OL, 3)
        eyes(c, [(660, 196), (702, 196)], 15, blink)
        smile(c, 690, 240, 12)
    return 760, 380, [(320, 352, 28), (440, 352, 28), (650, 352, 26)], d


def v_tug():
    col = (255, 200, 40)
    def d(c, blink, light):
        for k in range(2):
            x0 = 10 + k * 200
            c.ln([(x0 + 180, 200), (x0 + 210, 200)], OL, 6)
            c.rr(x0, 160, x0 + 180, 222, 8, (120, 130, 150), OL, 4)
            suitcase(c, x0 + 12, 96, 70, 64, SUITS[k * 2])
            suitcase(c, x0 + 96, 110, 70, 50, SUITS[k * 2 + 1])
        c.ln([(450, 60), (450, 130)], GREY, 8); c.ln([(640, 60), (640, 130)], GREY, 8)
        c.rr(430, 36, 664, 62, 10, (255, 120, 40), OL, 4)
        c.rr(410, 120, 690, 236, 28, col)
        c.rr(410, 172, 690, 186, 0, OL, None)
        c.rr(410, 120, 690, 236, 28, None, OL, 5)
        c.el(684, 210, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(600, 150), (642, 150)], 15, blink)
        smile(c, 622, 210, 11)
    return 700, 270, [(50, 242, 26), (150, 242, 26), (250, 242, 26), (350, 242, 26), (470, 232, 38), (630, 232, 38)], d


def v_belt():
    col = (90, 190, 90)
    def d(c, blink, light):
        c.ln([(210, 300), (250, 190)], GREY, 12); c.ln([(330, 300), (330, 150)], GREY, 12)
        c.ln([(440, 250), (40, 50)], OL, 44)
        c.ln([(440, 250), (40, 50)], (70, 70, 85), 34)
        for k in range(9):
            x = 420 - k * 46; y = 240 - k * 23
            c.el(x, y, 7, 7, (150, 150, 165), None)
        c.ln([(430, 215), (40, 20)], (230, 230, 235), 5)
        suitcase(c, 110, 20, 60, 50, SUITS[0])
        suitcase(c, 250, 90, 60, 50, SUITS[1])
        c.rr(10, 250, 470, 330, 20, col)
        c.rr(10, 250, 470, 330, 20, None, OL, 5)
        c.rr(450, 180, 630, 330, 30, col)
        c.rr(474, 198, 612, 252, 16, GLASS, OL, 4)
        c.el(624, 300, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(522, 225), (566, 225)], 15, blink)
        smile(c, 545, 292, 11)
    return 640, 380, [(110, 345, 35), (520, 345, 35)], d


def v_stairs():
    col = (230, 70, 60)
    def d(c, blink, light):
        c.ln([(420, 90), (420, 320)], GREY, 14)
        pts = [(30, 330), (360, 80), (390, 80), (90, 330)]
        c.poly(pts, (220, 225, 235), OL, 5)
        for k in range(1, 9):
            x = 30 + k * 36; y = 330 - k * 27.5
            c.ln([(x, y), (x + 50, y)], OL, 4)
        c.ln([(10, 250), (340, 10)], (250, 250, 250), 7)
        for k in range(5):
            x = 40 + k * 70; y = 236 - k * 53
            c.ln([(x, y), (x + 20, y + 70)], GREY, 5)
        c.rr(350, 70, 480, 92, 6, (220, 225, 235), OL, 4)
        c.ln([(350, 10), (480, 10)], (250, 250, 250), 7); c.ln([(470, 10), (470, 80)], GREY, 5)
        c.rr(10, 320, 610, 380, 12, col)
        c.rr(10, 320, 610, 380, 12, None, OL, 5)
        c.rr(440, 220, 610, 380, 28, col)
        c.rr(462, 236, 594, 290, 16, GLASS, OL, 4)
        c.el(604, 350, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(508, 262), (550, 262)], 15, blink)
        smile(c, 530, 326, 11)
    return 620, 420, [(110, 385, 35), (510, 385, 35)], d


def v_fuel():
    cab = (220, 60, 60)
    def d(c, blink, light):
        c.rr(12, 196, 630, 222, 6, (80, 80, 90), OL, 4)
        c.rr(14, 56, 440, 206, 70, (250, 250, 252), OL, 5)
        c.rr(40, 120, 420, 146, 0, cab, None)
        c.rr(14, 56, 440, 206, 70, None, OL, 5)
        c.poly([(230, 70), (250, 104), (210, 104)], (255, 160, 30), None)
        c.el(230, 108, 20, 20, (255, 160, 30), None)
        c.el(80, 175, 22, 22, GREY, OL, 4)
        c.el(80, 175, 9, 9, (255, 200, 40), None)
        c.rr(436, 82, 630, 222, 28, cab)
        c.rr(462, 98, 612, 150, 16, GLASS, OL, 4)
        c.el(623, 186, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(515, 122), (557, 122)], 15, blink)
        smile(c, 536, 178, 11)
    return 640, 290, [(110, 252, 38), (230, 252, 38), (540, 252, 38)], d


def v_follow():
    col = (255, 205, 40)
    def d(c, blink, light):
        c.ln([(200, 60), (200, 84)], GREY, 8); c.ln([(300, 60), (300, 84)], GREY, 8)
        c.rr(150, 8, 350, 62, 12, col, OL, 5)
        c.poly([(190, 26), (280, 26), (280, 14), (320, 35), (280, 56), (280, 44), (190, 44)], OL, None)
        c.rr(110, 80, 380, 150, 34, col, OL, 5)
        c.rr(140, 92, 240, 140, 14, GLASS, OL, 4)
        c.rr(260, 92, 360, 140, 14, GLASS, OL, 4)
        c.rr(10, 130, 450, 232, 40, col)
        for k in range(11):
            c.rr(30 + k * 38, 174, 49 + k * 38, 192, 0, OL if k % 2 == 0 else col, None)
            c.rr(49 + k * 38, 192, 68 + k * 38, 210, 0, OL if k % 2 == 0 else col, None)
        c.rr(10, 130, 450, 232, 40, None, OL, 5)
        c.el(444, 160, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(372, 154), (412, 154)], 14, blink)
        smile(c, 392, 200, 10)
    return 460, 260, [(100, 228, 32), (360, 228, 32)], d


def v_abus():
    col = (60, 130, 230)
    def d(c, blink, light):
        c.rr(10, 70, 750, 262, 34, col)
        c.rr(12, 200, 748, 222, 0, (255, 255, 255), None)
        c.rr(10, 70, 750, 262, 34, None, OL, 5)
        for k in range(5):
            c.rr(40 + k * 120, 96, 130 + k * 120, 170, 12, GLASS, OL, 4)
        for x0 in (150, 390):
            c.rr(x0 - 6, 92, x0 + 4, 250, 0, (200, 220, 245), None)
        c.rr(640, 92, 736, 190, 18, GLASS, OL, 4)
        c.el(744, 232, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(668, 130), (708, 130)], 15, blink)
        smile(c, 690, 176, 11)
    return 760, 300, [(130, 262, 38), (630, 262, 38)], d


def tray(c, x, y, s=1.0):
    c.rr(x - 50 * s, y - 30 * s, x + 50 * s, y + 30 * s, 10 * s, (250, 250, 250), OL, 4)
    c.el(x - 20 * s, y, 18 * s, 18 * s, (255, 200, 60), OL, 3)
    c.rr(x + 6 * s, y - 16 * s, x + 40 * s, y + 16 * s, 6 * s, (120, 200, 90), OL, 3)


def v_cater():
    col = (250, 250, 252)
    def d(c, blink, light):
        for k in range(2):
            c.ln([(60 + k * 300, 230), (360 - k * 300, 320)], GREY, 10)
        c.rr(20, 60, 420, 232, 20, col)
        c.rr(20, 190, 420, 206, 0, (255, 140, 30), None)
        c.rr(20, 60, 420, 232, 20, None, OL, 5)
        c.el(220, 125, 44, 44, (255, 230, 120), OL, 4)
        c.ln([(160, 95), (160, 155)], OL, 6); c.ln([(280, 95), (280, 155)], OL, 6)
        c.ln([(150, 95), (150, 115)], OL, 4); c.ln([(170, 95), (170, 115)], OL, 4)
        c.rr(10, 320, 590, 372, 12, (255, 140, 30))
        c.rr(10, 320, 590, 372, 12, None, OL, 5)
        c.rr(440, 220, 590, 372, 28, (255, 140, 30))
        c.rr(460, 236, 576, 290, 16, GLASS, OL, 4)
        c.el(584, 345, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(498, 262), (540, 262)], 15, blink)
        smile(c, 520, 322, 11)
    return 600, 400, [(110, 365, 35), (500, 365, 35)], d


BUILDERS.update(plane=v_plane, tug=v_tug, belt=v_belt, stairs=v_stairs, fuel=v_fuel, follow=v_follow,
                abus=v_abus, cater=v_cater)
for k in ('plane', 'tug', 'belt', 'stairs', 'fuel', 'follow', 'abus', 'cater'):
    R.VEH[k] = Veh(k)

FRIENDS = [
    dict(kind='follow', name='XE DẪN ĐƯỜNG', short='xe dẫn đường', job='dẫn máy bay đi đúng đường', tag='DẪN ĐƯỜNG MÁY BAY',
         rgb=(235, 175, 10), land='CỔNG SÂN BAY', roof=(255, 190, 40), pitch=1.06,
         l0='Bíp bíp! Đến sân bay rồi!', l1='Ơ, ai có ô vuông đen vàng kia nhỉ?',
         act='Xe dẫn đường bật đèn, dẫn máy bay đi đúng đường!',
         fl='Đi theo tớ là không bị lạc đâu!', bye='Tớ đi dẫn đường đây! Hẹn gặp lại!'),
    dict(kind='abus', name='XE BUÝT SÂN BAY', short='xe buýt sân bay', job='chở khách ra máy bay', tag='CHỞ KHÁCH RA MÁY BAY',
         rgb=(60, 130, 230), land='NHÀ GA', roof=(60, 130, 230), pitch=0.92,
         l0='Bíp bíp! Nhà ga to quá!', l1='Ai dài dài, nhiều cửa thế kia?',
         act='Xe buýt sân bay chở khách: một bạn, hai bạn, ba bạn!',
         fl='Mọi người ngồi vững nhé! Mình ra máy bay nào!', bye='Tớ chở khách đây! Hẹn gặp lại!'),
    dict(kind='tug', name='XE KÉO HÀNH LÝ', short='xe kéo hành lý', job='kéo các xe hành lý', tag='KÉO HÀNH LÝ',
         rgb=(240, 170, 20), land='KHO HÀNH LÝ', roof=(255, 120, 40), pitch=1.0,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ơ, ai kéo nhiều va li thế kia?',
         act='Xe kéo hành lý kéo va li: một, hai, ba cái va li!',
         fl='Va li của các bạn đây, không sót cái nào!', bye='Tớ đi kéo hành lý đây! Hẹn gặp lại!'),
    dict(kind='belt', name='XE BĂNG CHUYỀN', short='xe băng chuyền', job='đưa va li lên máy bay', tag='ĐƯA VA LI LÊN MÁY BAY',
         rgb=(70, 170, 70), land='BÃI ĐỖ MÁY BAY', roof=(90, 190, 90), pitch=0.88,
         l0='Bíp bíp! Nhiều máy bay quá!', l1='Ai có cái băng chuyền dài kia?',
         act='Xe băng chuyền đưa va li lên máy bay. Rè rè rè!',
         fl='Va li đi lên, đi lên! Vui quá!', bye='Tớ làm việc tiếp đây! Hẹn gặp lại!'),
    dict(kind='fuel', name='XE CHỞ XĂNG', short='xe chở xăng', job='đổ xăng cho máy bay', tag='ĐỔ XĂNG MÁY BAY',
         rgb=(220, 60, 60), land='TRẠM XĂNG', roof=(220, 60, 60), pitch=0.84,
         l0='Bíp bíp! Đến trạm xăng rồi!', l1='Ơ, ai chở bồn tròn tròn kia?',
         act='Xe chở xăng đổ xăng cho máy bay. Đầy bình rồi!',
         fl='Có xăng rồi, máy bay bay xa được nhé!', bye='Tớ đi tiếp đây! Hẹn gặp lại!'),
    dict(kind='cater', name='XE CHỞ SUẤT ĂN', short='xe chở suất ăn', job='mang đồ ăn lên máy bay', tag='MANG ĐỒ ĂN LÊN MÁY BAY',
         rgb=(255, 130, 30), land='BẾP SÂN BAY', roof=(255, 140, 30), pitch=1.12,
         l0='Bíp bíp! Thơm quá đi!', l1='Ai có cái thùng nâng lên cao kia?',
         act='Xe chở suất ăn mang lên máy bay: cơm, nước cam, bánh ngọt!',
         fl='Đồ ăn ngon cho các bạn trên máy bay đây!', bye='Tớ đi giao đồ ăn đây! Hẹn gặp lại!'),
    dict(kind='stairs', name='XE CẦU THANG', short='xe cầu thang', job='đưa khách bước lên máy bay', tag='ĐƯA KHÁCH LÊN MÁY BAY',
         rgb=(225, 60, 60), land='CỬA SỐ 5', roof=(200, 70, 60), pitch=0.95,
         l0='Bíp bíp! Đến cửa số năm rồi!', l1='Ơ, ai có cái cầu thang cao kia?',
         act='Xe cầu thang giúp khách bước lên máy bay. Lên từ từ nhé!',
         fl='Bám tay vịn, đi từng bước một nhé!', bye='Tớ đi đón khách đây! Hẹn gặp lại!'),
    dict(kind='plane', name='MÁY BAY', short='máy bay', job='chở khách bay lên trời', tag='BAY LÊN TRỜI',
         rgb=SKY, land='ĐƯỜNG BĂNG', roof=(60, 150, 220), pitch=0.8,
         l0='Bíp bíp! Đến đường băng rồi!', l1='Ơ, ai có đôi cánh to thế kia?',
         act='Máy bay chạy thật nhanh rồi cất cánh. Vù vù vù!',
         fl='Tớ bay cao trên những đám mây!', bye='Tớ cất cánh đây! Hẹn gặp lại!'),
]


# ---------------- airport world ----------------
def make_airport():
    rnd = random.Random(53)
    base = make_bg()
    SW = 3840
    c = Cv(SW, 420, 2)            # far: terminals, tower
    x = 0; i = 0
    while x < SW:
        if i % 3 == 1:
            c.rr(x + 60, 120, x + 100, 430, 6, (215, 220, 235), None)
            c.poly([(x + 20, 120), (x + 140, 120), (x + 125, 60), (x + 35, 60)], (150, 200, 240), None)
            c.rr(x + 20, 40, x + 140, 64, 8, (190, 200, 220), None)
            c.ln([(x + 80, 40), (x + 80, 10)], (190, 200, 220), 5)
            c.el(x + 80, 8, 7, 7, (255, 110, 110), None)
            x += 190
        else:
            w = rnd.randint(380, 560); h = rnd.randint(150, 230)
            c.rr(x, 420 - h, x + w, 430, 30, (200, 215, 238), None)
            c.poly([(x - 10, 420 - h + 20), (x + w / 2, 420 - h - 40), (x + w + 10, 420 - h + 20)], (180, 200, 230), None)
            for xx in range(x + 20, x + w - 40, 46):
                c.rr(xx, 420 - h + 40, xx + 30, 400, 4, (170, 210, 245), None)
            x += w + rnd.randint(30, 90)
        i += 1
    hills = c.img()
    c = Cv(SW, 360, 2)            # near: hangars, windsock, small planes, fence
    x = 30; i = 0
    while x < SW - 360:
        if i % 3 == 0:
            hc = rnd.choice([(255, 210, 150), (190, 225, 255), (215, 195, 245), (255, 235, 150)])
            c.rr(x, 180, x + 300, 362, 6, hc, OL, 4)
            c.el(x + 150, 190, 150, 70, shade(hc, 0.85), OL, 4)
            c.rr(x, 180, x + 300, 362, 6, None, OL, 4)
            c.rr(x + 50, 240, x + 250, 362, 6, (120, 130, 150), OL, 4)
            for k in range(5):
                c.ln([(x + 50, 262 + k * 22), (x + 250, 262 + k * 22)], (150, 160, 180), 3)
            x += 360
        elif i % 3 == 1:
            c.ln([(x + 30, 360), (x + 30, 160)], GREY, 7)
            c.poly([(x + 30, 160), (x + 150, 172), (x + 150, 200), (x + 30, 212)], (255, 140, 30), OL, 3)
            for k in range(2):
                c.poly([(x + 54 + k * 48, 162), (x + 78 + k * 48, 165), (x + 78 + k * 48, 207), (x + 54 + k * 48, 210)], (255, 255, 255), None)
            x += 200
        else:
            px = x
            c.poly([(px + 20, 270), (px + 10, 210), (px + 40, 210), (px + 80, 270)], (255, 205, 50), OL, 3)
            c.rr(px + 10, 260, px + 300, 312, 26, (250, 250, 252), OL, 4)
            c.poly([(px + 110, 290), (px + 190, 290), (px + 160, 330), (px + 120, 330)], (170, 190, 220), OL, 3)
            for k in range(5):
                c.el(px + 70 + k * 30, 280, 6, 7, GLASS, OL, 2)
            c.ln([(px + 140, 312), (px + 140, 345)], GREY, 4); c.ln([(px + 260, 312), (px + 260, 345)], GREY, 4)
            c.el(px + 140, 348, 12, 12, OL, None); c.el(px + 260, 348, 12, 12, OL, None)
            x += 360
        i += 1
    for fx in range(0, SW, 70):
        c.ln([(fx, 300), (fx, 362)], (150, 150, 165), 4)
        c.el(fx, 350, 6, 6, (255, 220, 80) if (fx // 70) % 2 else (90, 170, 255), OL, 2)
    trees = c.img()
    base.update(hills=hills, trees=trees)
    return base


R.BG.update(make_airport())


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
    if name.startswith('suit'):
        suitcase(c, 30, 50, 100, 90, SUITS[int(name[4:])])
    elif name == 'meal':
        tray(c, 80, 80, 1.3)
    elif name == 'juice':
        c.poly([(50, 30), (110, 30), (100, 140), (60, 140)], (255, 170, 40), OL, 5)
        c.ln([(95, 40), (120, 6)], (240, 70, 90), 6)
        c.el(80, 60, 18, 18, (255, 210, 80), None)
    elif name == 'cake':
        c.rr(30, 80, 130, 140, 10, (255, 200, 150), OL, 5)
        c.rr(26, 64, 134, 92, 14, (255, 140, 180), OL, 5)
        c.el(80, 52, 14, 14, (230, 40, 60), OL, 4)
    elif name.startswith('kid'):
        k = int(name[3:])
        skin = [(255, 214, 170), (240, 190, 140), (255, 225, 190)][k % 3]
        hair = [(60, 40, 30), (30, 25, 25), (120, 70, 30)][k % 3]
        shirt = [(240, 80, 90), (70, 160, 240), (90, 190, 90)][k % 3]
        c.rr(45, 92, 115, 156, 24, shirt, OL, 4)
        c.el(80, 60, 36, 36, skin, OL, 4)
        c.pie(80, 58, 36, 180, 360, hair)
        c.el(80, 60, 36, 36, None, OL, 4)
        eyes(c, [(66, 66), (94, 66)], 6, 0)
        c.arc(80, 74, 10, 20, 160, OL, 3)
    elif name == 'chev':
        c.poly([(30, 30), (80, 30), (130, 80), (80, 130), (30, 130), (80, 80)], (255, 215, 60), OL, 5)
    elif name == 'cloud':
        for (dx, dy, r) in [(0, 0, 30), (28, -14, 36), (58, 0, 30)]:
            c.el(52 + dx, 90 + dy, r * 1.15, r, (255, 255, 255), OL, 3)
        for (dx, dy, r) in [(0, 0, 30), (28, -14, 36), (58, 0, 30)]:
            c.el(52 + dx, 90 + dy, r * 1.15 - 3, r - 3, (255, 255, 255), None)
    elif name == 'spark':
        c.poly(star_pts(80, 80, 60, n=4, inner=0.3), (255, 250, 200), OL, 4)
    im = c.img(); _items[name] = im
    return im


def count_items(frame, ta, names, x0=1000):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((6.0 - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 190; y = 400 + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(names[k]), x, y, p * 1.2)
        paste_scaled(frame, text_img(str(k + 1), 80, (255, 215, 60), OL, 8), x, y - 120, p)


_mini = {}
def mini_plane(s):
    if s not in _mini:
        im = C.pic('plane'); _mini[s] = C.fit_img(im, int(380 * s), int(200 * s))
    return _mini[s]


def action(frame, kind, ta, fx):
    d = ImageDraw.Draw(frame)
    v = R.VEH[kind]
    top = GROUND - v.Hh
    if kind == 'plane':
        for k in range(4):
            x = (1900 - ((ta * 160 + k * 520) % 2300))
            paste_scaled(frame, item('cloud'), x, 220 + 70 * (k % 2), 1.4)
        tt = ta - 2.5
        if tt > 0:
            x = 1700 - 230 * tt; y = 560 - 60 * tt - 12 * tt * tt
            if x > -300 and y > -200:
                mp = mini_plane(0.8).rotate(-12 * clamp(tt / 1.5), resample=Image.BICUBIC, expand=True)
                from PIL import ImageOps
                mp = ImageOps.mirror(mp)
                frame.paste(mp, (int(x - mp.width / 2), int(y - mp.height / 2)), mp)
        for k in range(2):
            snd_text(frame, 'VÙ VÙ!', fx + 400, top - 40, ta, 1 + 3.2 * k, (255, 215, 60))
        snd_text(frame, 'CẤT CÁNH!', 1450, 420, ta, 7.5, (255, 255, 255))
        return True
    if kind == 'tug':
        count_items(frame, ta, ['suit0', 'suit1', 'suit2'], 1250)
        return True
    if kind == 'belt':
        x0, y0 = fx + 440, top + 222; x1, y1 = fx + 40, top + 22
        for k in range(4):
            p = ((ta * 0.25) + k / 4) % 1
            x = x0 + (x1 - x0) * p; y = y0 + (y1 - y0) * p
            paste_scaled(frame, item('suit%d' % (k % 5 + 1)), x, y - 30, 0.55 * clamp(min(p, 1 - p) * 10))
        for k in range(2):
            snd_text(frame, 'RÈ RÈ!', fx + 520, top - 20, ta, 1 + 3.5 * k, (255, 255, 255))
        return True
    if kind == 'stairs':
        for k in range(3):
            tk = 1 + 1.6 * k
            if ta < tk: continue
            p = clamp((ta - tk) / 4.0)
            x = fx + 60 + 300 * p; y = top + 300 - 245 * p
            hop = -abs(math.sin((ta - tk) * 8)) * 8
            sc = 0.75 * (1 if p < 0.95 else clamp((1 - p) / 0.05 + 0.0))
            if p < 1:
                paste_scaled(frame, item('kid%d' % k), x, y - 55 + hop, max(0.01, sc))
        snd_text(frame, 'LÊN TỪ TỪ!', fx + 330, top - 60, ta, 1.2, (255, 215, 60))
        snd_text(frame, 'LÊN MÁY BAY!', fx + 330, top - 60, ta, 6.0, (255, 255, 255))
        return True
    if kind == 'fuel':
        gx, gy, gw, gh = 1720, 230, 140, 420
        lvl = clamp((ta - 1) / 6)
        d.rounded_rectangle([gx, gy, gx + gw, gy + gh], 30, fill=(255, 255, 255), outline=OL, width=6)
        hh = (gh - 24) * lvl
        if hh > 4:
            d.rounded_rectangle([gx + 12, gy + gh - 12 - hh, gx + gw - 12, gy + gh - 12], 20,
                                fill=(90, 200, 90) if lvl >= 1 else (255, 190, 40))
        for k in range(1, 4):
            yy = gy + gh * k / 4
            d.line([(gx, yy), (gx + 30, yy)], fill=OL, width=4)
        paste_scaled(frame, text_img('XĂNG', 54, (255, 255, 255), OL, 6), gx + gw / 2, gy - 45, 1)
        if lvl < 1:
            for k in range(4):
                p = ((ta * 1.2) + k / 4) % 1
                d.ellipse([gx - 70 - 10, gy + 80 + 300 * p - 13, gx - 70 + 10, gy + 80 + 300 * p + 13],
                          fill=(255, 200, 60), outline=OL, width=2)
            for k in range(2):
                snd_text(frame, 'ỌC ỌC!', fx + 320, top - 30, ta, 1 + 3 * k, (255, 215, 60))
        else:
            R.stars_burst(frame, gx + gw / 2, gy + gh / 2, ta - 7)
            snd_text(frame, 'ĐẦY BÌNH RỒI!', fx + 320, top - 30, ta, 7.2, (120, 230, 120))
        return True
    if kind == 'follow':
        for k in range(5):
            on = (int(ta * 4) - k) % 5 == 0 or (int(ta * 4) - k) % 5 == 1
            sc = 0.8 if not on else 1.0
            im = item('chev')
            paste_scaled(frame, im, fx + v.L + 120 + k * 140, GROUND - 70, sc * (0.6 if not on else 0.95))
        mp = mini_plane(0.75)
        if ta > 1.5:
            x = -mp.width + 230 * (ta - 1.5)
            frame.paste(mp, (int(x), int(792 - mp.height)), mp)
        if (ta * 4) % 2 < 1:
            d.ellipse([fx + 230, top + 0, fx + 270, top + 30], fill=(255, 240, 120), outline=OL, width=3)
        for k in range(2):
            snd_text(frame, 'THEO TỚ NÀO!', fx + 300, top - 60, ta, 1 + 4 * k, (255, 215, 60))
        return True
    if kind == 'abus':
        count_items(frame, ta, ['kid0', 'kid1', 'kid2'], 1150)
        return True
    if kind == 'cater':
        count_items(frame, ta, ['meal', 'juice', 'cake'], 1150)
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
    teaser='TẬP 13: BÍP ĐI SÂN BAY!', title1='XE BÍP NHỎ', title2='ĐI SÂN BAY',
    subtitle='Gặp các bạn xe làm việc ở sân bay',
    preview_title='HÔM NAY BÍP ĐI SÂN BAY!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ đi sân bay. Các bạn đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Các bạn xe ở sân bay đang chờ bé đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ đi sân bay!'), (6.0, 'N', 'Gặp các bạn xe làm việc ở sân bay nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay Bíp đi sân bay. Mình xem các bạn xe làm gì nhé!'),
                 (22, 'B', 'Hôm nay tớ đi sân bay. Các bạn đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CÁC BẠN XE SÂN BAY DIỄU HÀNH!', parade_voice='Các bạn xe sân bay cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='TẤT CẢ CÁC BẠN XE SÂN BAY!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A13',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Đi sân bay • Máy bay • Xe cầu thang', 'TẬP 13', ['stairs', 'plane'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

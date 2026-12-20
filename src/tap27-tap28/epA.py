"""Tập 27: Xe Bíp nhỏ đi sở thú – gặp các bạn xe chăm sóc các bạn thú."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

WATER = (110, 190, 245); HAY = (240, 205, 90); BAN = (255, 215, 50); SAND = (245, 215, 120)
MONK = (150, 100, 60); FACE = (240, 205, 160)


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


def banana(c, x, y, s=1.0, col=BAN):
    pts = [(x + 75 * s * math.cos(math.radians(a)), y - 60 * s + 110 * s * math.sin(math.radians(a))) for a in range(20, 161, 5)]
    pts += [(x + 62 * s * math.cos(math.radians(a)), y - 75 * s + 85 * s * math.sin(math.radians(a))) for a in range(160, 19, -5)]
    c.poly(pts, col, OL, max(3, int(5 * s)))
    c.rr(x + 56 * s, y - 28 * s, x + 70 * s, y - 10 * s, 3, (110, 80, 40), None)


def monkey(c, x, y, s=1.0, blink=0):
    c.el(x - 48 * s, y, 18 * s, 18 * s, MONK, OL, 4); c.el(x + 48 * s, y, 18 * s, 18 * s, MONK, OL, 4)
    c.el(x - 48 * s, y, 9 * s, 9 * s, FACE, None); c.el(x + 48 * s, y, 9 * s, 9 * s, FACE, None)
    c.el(x, y, 44 * s, 42 * s, MONK, OL, 5)
    c.el(x, y + 10 * s, 32 * s, 26 * s, FACE, OL, 3)
    eyes(c, [(x - 13 * s, y - 6 * s), (x + 13 * s, y - 6 * s)], 7 * s, blink)
    c.arc(x, y + 14 * s, 10 * s, 20, 160, OL, 4)


def hay(c, x0, y0, x1, y1):
    c.rr(x0, y0, x1, y1, 10, HAY, OL, 5)
    for k in range(1, 6):
        yy = y0 + (y1 - y0) * k / 6
        c.ln([(x0 + 8, yy), (x1 - 8, yy + 4)], shade(HAY, 0.8), 3)
    c.ln([(x0 + (x1 - x0) * 0.3, y0), (x0 + (x1 - x0) * 0.3, y1)], (200, 80, 60), 6)
    c.ln([(x0 + (x1 - x0) * 0.7, y0), (x0 + (x1 - x0) * 0.7, y1)], (200, 80, 60), 6)


def fishshape(c, x, y, s=1.0, col=(255, 150, 60)):
    c.poly([(x - 40 * s, y), (x - 70 * s, y - 28 * s), (x - 70 * s, y + 28 * s)], col, OL, 4)
    c.el(x, y, 50 * s, 30 * s, col, OL, 5)
    c.el(x + 24 * s, y - 7 * s, 7 * s, 7 * s, (255, 255, 255), OL, 2)


def paw(c, x, y, s=1.0, col=(150, 100, 60)):
    c.el(x, y + 12 * s, 30 * s, 26 * s, col, OL, 4)
    for (dx, dy) in [(-30, -22), (-10, -36), (12, -36), (32, -22)]:
        c.el(x + dx * s, y + dy * s, 11 * s, 13 * s, col, OL, 3)


# ---------------- characters ----------------
def v_safari():        # xe ngắm thú (sọc ngựa vằn)
    col = (250, 250, 245)
    def d(c, blink, light):
        for x in (30, 290, 540):
            c.rr(x, 50, x + 16, 190, 4, (90, 90, 105), OL, 3)
        c.rr(10, 30, 570, 66, 14, (90, 180, 80), OL, 5)
        for k in range(8):
            c.poly([(20 + k * 70, 66), (55 + k * 70, 66), (37 + k * 70, 86)], (90, 180, 80), OL, 3)
        # passengers (little heads)
        for k, cc in enumerate([(255, 210, 170), (230, 180, 140), (255, 215, 180)]):
            x = 110 + k * 150
            c.el(x, 150, 34, 34, cc, OL, 4)
            c.arc(x, 145, 34, 200, 340, (90, 60, 40), 14)
            c.el(x - 11, 150, 4, 6, OL, None); c.el(x + 11, 150, 4, 6, OL, None)
            c.arc(x, 160, 10, 20, 160, OL, 3)
        c.rr(10, 180, 570, 320, 20, col, OL, 6)
        for k in range(9):
            x = 40 + k * 62
            c.poly([(x, 182), (x + 22, 182), (x + 5, 318), (x - 17, 318)], (50, 45, 60), None)
        c.rr(10, 180, 570, 320, 20, None, OL, 6)
        front(c, 575, 140, 735, (245, 200, 70), blink, 345)
        c.ln([(745, 210), (775, 150)], OL, 6)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_banana():        # xe chở chuối
    col = (255, 200, 40)
    def d(c, blink, light):
        c.rr(10, 150, 560, 250, 8, (215, 160, 95), OL, 5)
        c.ln([(10, 200), (560, 200)], shade((215, 160, 95), 0.75), 5)
        for k in range(4):
            banana(c, 60 + k * 125, 175, 0.85)
        monkey(c, 470, 95, 1.0, blink)
        c.rr(10, 250, 560, 320, 8, col, OL, 5)
        c.ln([(560, 300), (575, 300)], OL, 8)
        front(c, 575, 140, 735, col, blink, 345)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_hay():           # xe chở cỏ
    col = (100, 180, 70)
    def d(c, blink, light):
        hay(c, 20, 160, 190, 250); hay(c, 200, 160, 370, 250); hay(c, 380, 160, 550, 250)
        hay(c, 110, 75, 280, 160); hay(c, 290, 75, 460, 160)
        for k in range(6):
            c.ln([(150 + k * 50, 75), (140 + k * 52, 50)], (120, 190, 70), 5)
        c.rr(10, 250, 560, 320, 8, col, OL, 5)
        c.ln([(560, 300), (575, 300)], OL, 8)
        front(c, 575, 140, 735, col, blink, 345)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_spray():         # xe tắm voi (xe phun nước)
    col = (60, 140, 230)
    def d(c, blink, light):
        c.rr(10, 120, 560, 300, 80, col, OL, 6)
        c.rr(40, 150, 530, 175, 12, shade(col, 1.25), None)
        c.rr(10, 120, 560, 300, 80, None, OL, 6)
        c.poly([(150, 215), (195, 175), (240, 215), (195, 260)], (255, 255, 255), None)
        c.el(195, 222, 30, 30, (255, 255, 255), None)
        c.poly([(170, 205), (195, 165), (220, 205)], (255, 255, 255), None)
        c.el(195, 215, 22, 22, WATER, OL, 3)
        c.poly([(178, 208), (195, 180), (212, 208)], WATER, None)
        # hose + nozzle up front-left with spray arc
        c.ln([(120, 120), (90, 60), (40, 40)], OL, 16); c.ln([(120, 120), (90, 60), (40, 40)], (250, 200, 50), 9)
        for k in range(6):
            c.el(70 - k * 13, 22 + k * 8 + (k % 2) * 6, 13 - k, 13 - k, WATER, OL, 3)
        c.rr(10, 300, 560, 322, 6, (80, 80, 95), OL, 4)
        c.ln([(560, 300), (575, 300)], OL, 8)
        front(c, 575, 140, 735, col, blink, 345)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_fish():          # xe chở cá
    col = (90, 200, 220)
    def d(c, blink, light):
        c.rr(10, 70, 540, 320, 20, (245, 250, 255), OL, 6)
        c.rr(10, 70, 540, 110, 2, col, None)
        c.rr(10, 70, 540, 320, 20, None, OL, 6)
        fishshape(c, 170, 215, 1.25, (255, 150, 60))
        fishshape(c, 390, 225, 1.0, (120, 170, 235))
        for (x, y) in [(300, 150), (320, 290), (470, 150)]:
            c.el(x, y, 10, 10, WATER, OL, 2)
        # penguin peeking on top
        c.el(420, 40, 40, 46, (50, 50, 65), OL, 5)
        c.el(420, 50, 26, 32, (255, 255, 255), None)
        eyes(c, [(408, 30), (432, 30)], 6, blink)
        c.poly([(410, 44), (430, 44), (420, 56)], (255, 170, 40), OL, 2)
        front(c, 555, 130, 715, col, blink, 340)
    return 770, 380, [(110, 352, 28), (440, 352, 28), (650, 352, 28)], d


def v_vet():           # xe thú y
    col = (250, 250, 250)
    def d(c, blink, light):
        c.rr(10, 90, 540, 320, 30, col, OL, 6)
        c.rr(10, 250, 540, 272, 2, (90, 190, 120), None)
        c.rr(10, 90, 540, 320, 30, None, OL, 6)
        c.rr(225, 140, 275, 260, 6, (90, 190, 120), OL, 4)
        c.rr(190, 175, 310, 225, 6, (90, 190, 120), OL, 4)
        c.rr(229, 178, 271, 222, 2, (90, 190, 120), None)
        paw(c, 430, 200, 0.9, (240, 120, 150))
        paw(c, 100, 200, 0.7, (240, 120, 150))
        c.rr(60, 60, 160, 92, 10, (90, 190, 120), OL, 4)
        front(c, 555, 130, 715, col, blink, 340)
    return 770, 380, [(110, 352, 28), (440, 352, 28), (650, 352, 28)], d


def v_clean():         # xe dọn chuồng
    col = (150, 110, 70)
    def d(c, blink, light):
        c.poly([(20, 120), (400, 120), (370, 290), (50, 290)], col, OL, 6)
        c.ln([(40, 170), (385, 170)], shade(col, 0.75), 5)
        for (x, y, cc) in [(110, 110, (200, 150, 60)), (180, 100, (230, 170, 60)), (260, 108, (180, 140, 60)), (330, 112, (215, 160, 70))]:
            c.el(x, y, 34, 18, cc, OL, 3)
        # broom
        c.ln([(430, 300), (330, 30)], OL, 14); c.ln([(430, 300), (330, 30)], (215, 170, 110), 8)
        c.poly([(305, 10), (360, 10), (380, 70), (285, 70)], (240, 200, 80), OL, 4)
        c.rr(10, 290, 420, 322, 6, (80, 80, 95), OL, 4)
        c.rr(410, 120, 620, 320, 36, (110, 170, 80), OL, 6)
        c.rr(435, 140, 600, 210, 18, GLASS, OL, 4)
        eyes(c, [(495, 175), (545, 175)], 15, blink)
        smile(c, 520, 250, 12)
        c.rr(470, 90, 560, 122, 10, (255, 170, 40), OL, 4)
        headlight(c, 612, 270)
    return 640, 385, [(120, 355, 30), (330, 355, 30), (540, 355, 30)], d


def v_guide():         # xe hướng dẫn (loa + bản đồ)
    col = (150, 90, 210)
    def d(c, blink, light):
        # map board
        c.rr(40, 20, 330, 190, 10, (250, 245, 225), OL, 6)
        c.ln([(70, 160), (130, 80), (200, 130), (300, 60)], (240, 90, 90), 7)
        for (x, y) in [(70, 160), (130, 80), (200, 130), (300, 60)]:
            c.el(x, y, 11, 11, (255, 210, 40), OL, 3)
        c.el(110, 140, 22, 16, (110, 190, 245), OL, 3)
        c.rr(170, 190, 190, 240, 4, (90, 90, 105), OL, 3)
        # loudspeaker
        c.ln([(470, 140), (470, 90)], OL, 8)
        c.poly([(440, 85), (520, 40), (520, 120)], (255, 205, 50), OL, 5)
        for k in range(3):
            c.arc(530, 80, 22 + k * 18, -40, 40, OL, 4)
        c.rr(10, 140, 640, 320, 50, col, OL, 6)
        c.rr(10, 250, 640, 272, 2, shade(col, 1.3), None)
        c.rr(10, 140, 640, 320, 50, None, OL, 6)
        c.rr(360, 160, 600, 240, 24, GLASS, OL, 4)
        eyes(c, [(450, 200), (510, 200)], 16, blink)
        smile(c, 480, 268, 15)
        headlight(c, 632, 290)
        c.poly([(60, 210), (160, 210), (160, 190), (200, 230), (160, 270), (160, 250), (60, 250)], (255, 255, 255), OL, 4)
    return 660, 385, [(140, 355, 32), (520, 355, 32)], d


B = dict(safari=v_safari, banana=v_banana, hay=v_hay, spray=v_spray, fish=v_fish, vet=v_vet, clean=v_clean,
         guide=v_guide)
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)


def F(kind, name, short, job, tag, rgb, land, roof, pitch, l0, l1, act, fl, bye):
    return dict(kind=kind, name=name, short=short, job=job, tag=tag, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l1, act=act, fl=fl, bye=bye)


FRIENDS = [
    F('safari', 'XE NGẮM THÚ', 'xe ngắm thú', 'chở khách đi ngắm thú', 'CHỞ KHÁCH NGẮM THÚ', (215, 165, 30),
      'CỔNG SỞ THÚ', (90, 170, 80), 1.0,
      'Bíp bíp! Đến sở thú rồi!', 'Ai có sọc đen trắng như ngựa vằn kia?',
      'Xe ngắm thú chở khách đi xem các bạn thú: một dấu chân, hai dấu chân, ba dấu chân!',
      'Ngồi trên xe, bé không thò tay ra ngoài nhé!', 'Đi ngắm thú thôi! Hẹn gặp lại!'),
    F('banana', 'XE CHỞ CHUỐI', 'xe chở chuối', 'mang chuối cho bạn khỉ', 'MANG CHUỐI CHO KHỈ', (240, 180, 10),
      'NHÀ BẠN KHỈ', (240, 180, 40), 1.12,
      'Bíp bíp! Ồ, nghe tiếng khỉ kêu!', 'Ai chở nhiều quả chuối vàng kia nhỉ?',
      'Xe chở chuối mang chuối cho bạn khỉ: một quả, hai quả, ba quả chuối!',
      'Bé không tự cho thú ăn khi chưa được cô chú cho phép nhé!', 'Khỉ ơi, chuối đến rồi! Hẹn gặp lại!'),
    F('hay', 'XE CHỞ CỎ', 'xe chở cỏ', 'mang cỏ cho hươu cao cổ', 'MANG CỎ CHO HƯƠU', (90, 170, 60),
      'NHÀ HƯƠU CAO CỔ', (230, 180, 70), 0.9,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai chở những bó cỏ vàng kia?',
      'Xe chở cỏ mang cỏ cho hươu cao cổ: một bó, hai bó, ba bó cỏ!',
      'Hươu cao cổ có cái cổ dài ơi là dài đó!', 'Hươu ơi, ăn ngon nhé! Hẹn gặp lại!'),
    F('spray', 'XE TẮM VOI', 'xe tắm voi', 'tắm mát cho bạn voi', 'TẮM MÁT CHO VOI', (50, 130, 230),
      'NHÀ BẠN VOI', (120, 130, 150), 0.84,
      'Bíp bíp! Ồ, nắng nóng quá!', 'Ai có cái vòi phun nước kia nhỉ?',
      'Xe tắm voi phun nước tắm cho bạn voi: một vòi, hai vòi, ba vòi nước!',
      'Tắm xong, bé nhớ lau khô người nhé!', 'Mát quá đi! Hẹn gặp lại!'),
    F('fish', 'XE CHỞ CÁ', 'xe chở cá', 'mang cá cho chim cánh cụt', 'MANG CÁ CHO CÁNH CỤT', (60, 170, 200),
      'HỒ CHIM CÁNH CỤT', (90, 190, 220), 1.06,
      'Bíp bíp! Brừ, mát lạnh quá!', 'Ai có bạn chim cánh cụt ngồi trên mui kia?',
      'Xe chở cá mang cá cho chim cánh cụt: một con cá, hai con cá, ba con cá!',
      'Ở sở thú, bé đi chậm, không chạy nhảy nhé!', 'Lạch bạch, lạch bạch! Hẹn gặp lại!'),
    F('vet', 'XE THÚ Y', 'xe thú y', 'chăm sóc thú bị ốm', 'CHĂM SÓC THÚ ỐM', (70, 170, 100),
      'TRẠM THÚ Y', (90, 190, 120), 1.02,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai có dấu cộng màu xanh kia?',
      'Xe thú y chăm sóc các bạn thú bị ốm: một miếng băng, hai miếng băng, ba miếng băng!',
      'Bé bị đau ở đâu thì nói ngay với bố mẹ nhé!', 'Mau khỏe nhé các bạn thú! Hẹn gặp lại!'),
    F('clean', 'XE DỌN CHUỒNG', 'xe dọn chuồng', 'giữ chuồng thú sạch sẽ', 'DỌN CHUỒNG SẠCH SẼ', (140, 100, 60),
      'KHU CHUỒNG THÚ', (150, 110, 70), 0.88,
      'Bíp bíp! Ồ, nhiều lá khô quá!', 'Ai có cây chổi to kia nhỉ?',
      'Xe dọn chuồng quét sạch lá khô: một chiếc lá, hai chiếc lá, ba chiếc lá!',
      'Bé bỏ rác đúng thùng, giữ sở thú sạch đẹp nhé!', 'Sạch sẽ rồi! Hẹn gặp lại!'),
    F('guide', 'XE HƯỚNG DẪN', 'xe hướng dẫn', 'chỉ đường cho mọi người', 'CHỈ ĐƯỜNG CHO BÉ', (150, 90, 210),
      'BẢN ĐỒ SỞ THÚ', (150, 90, 210), 1.16,
      'Bíp bíp! Sắp về nhà rồi!', 'Ai có cái loa và tấm bản đồ kia?',
      'Xe hướng dẫn chỉ đường cho mọi người: một mũi tên, hai mũi tên, ba mũi tên!',
      'Nếu bị lạc, bé đứng yên và tìm cô chú bảo vệ nhé!', 'Lối ra ở đây! Hẹn gặp lại!'),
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
    if name == 'paw':
        paw(c, 80, 90, 1.3)
    elif name == 'banana':
        banana(c, 80, 115, 1.0)
    elif name == 'hay':
        hay(c, 20, 40, 140, 130)
    elif name == 'drop':
        c.poly([(80, 15), (40, 90), (120, 90)], WATER, None); c.el(80, 100, 45, 45, WATER, None)
        c.arc(80, 100, 45, -30, 210, OL, 5); c.ln([(41, 78), (80, 15), (119, 78)], OL, 5)
        c.el(65, 95, 9, 13, (255, 255, 255), None)
    elif name == 'fish':
        fishshape(c, 92, 80, 1.1)
    elif name == 'plaster':
        c.rr(15, 55, 145, 105, 25, (245, 200, 160), OL, 5)
        c.rr(55, 58, 105, 102, 6, (255, 235, 215), OL, 3)
        for (x, y) in [(70, 70), (90, 70), (70, 90), (90, 90)]:
            c.el(x, y, 3, 3, (200, 150, 120), None)
    elif name == 'leaf':
        c.el(80, 80, 40, 64, (215, 150, 50), OL, 5); c.ln([(80, 20), (80, 150)], (160, 100, 40), 5)
    elif name == 'arrow':
        c.poly([(15, 60), (95, 60), (95, 30), (150, 80), (95, 130), (95, 100), (15, 100)], (255, 255, 255), OL, 5)
        c.poly([(30, 70), (100, 70), (100, 52), (130, 80), (100, 108), (100, 90), (30, 90)], (90, 190, 120), None)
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


SAY = {'safari': ('NGẮM THÚ!', 'TAY TRONG XE!'), 'banana': ('CHUỐI NGON!', 'HỎI CÔ CHÚ NHÉ!'),
       'hay': ('CỎ THƠM!', 'CỔ DÀI QUÁ!'), 'spray': ('XÌ XÌ XÌ!', 'LAU KHÔ NHÉ!'),
       'fish': ('CÁ TƯƠI!', 'ĐI CHẬM NHÉ!'), 'vet': ('MAU KHỎE!', 'NÓI VỚI MẸ!'),
       'clean': ('SẠCH SẼ!', 'BỎ RÁC ĐÚNG!'), 'guide': ('ĐI LỐI NÀY!', 'ĐỨNG YÊN NHÉ!')}
ITEMS = {k: [v] * 3 for k, v in dict(safari='paw', banana='banana', hay='hay', spray='drop', fish='fish',
                                     vet='plaster', clean='leaf', guide='arrow').items()}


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
    teaser='TẬP 27: BÍP ĐI SỞ THÚ!', title1='XE BÍP NHỎ', title2='ĐI SỞ THÚ',
    subtitle='Gặp tám bạn xe chăm sóc các bạn thú',
    preview_title='HÔM NAY BÍP ĐI SỞ THÚ!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ đi sở thú! Các bạn đi cùng nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Sở thú có rất nhiều bạn xe chăm chỉ đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ đi sở thú!'), (6.0, 'N', 'Gặp tám bạn xe chăm sóc các bạn thú nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Sở thú có khỉ, có voi, có hươu cao cổ! Mình cùng xem các bạn xe làm gì nhé!'),
                 (22, 'B', 'Hôm nay tớ đi sở thú! Các bạn đi cùng nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CÁC BẠN XE SỞ THÚ DIỄU HÀNH!', parade_voice='Các bạn xe sở thú cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='TẤT CẢ CÁC BẠN XE SỞ THÚ!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A27',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Đi sở thú • Xe chở chuối • Xe tắm voi', 'TẬP 27', ['banana', 'spray'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

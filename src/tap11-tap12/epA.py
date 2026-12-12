"""Tập 11: Xe Bíp dạo phố – gặp các bạn xe làm việc trong thành phố."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

GREY = (90, 90, 100); DGREEN = (40, 150, 90); SKY = (60, 150, 220); CREAM = (255, 240, 205)
BREAD = (225, 160, 70)


# ---------------- characters ----------------
def v_cyclo():
    col = (40, 120, 200)
    def d(c, blink, light):
        c.ln([(90, 320), (190, 240), (360, 270), (410, 335)], GREY, 12)
        c.ln([(190, 240), (180, 196)], GREY, 10)
        c.rr(140, 182, 220, 202, 8, OL, None)
        c.ln([(310, 128), (310, 210)], GREY, 8); c.ln([(470, 128), (470, 210)], GREY, 8)
        c.poly([(290, 140), (310, 96), (470, 96), (490, 140)], (255, 205, 50), OL, 5)
        for k in range(4):
            c.ln([(318 + k * 46, 98), (306 + k * 50, 138)], (240, 170, 40), 4)
        c.rr(290, 196, 500, 300, 34, col)
        c.rr(306, 190, 484, 214, 10, (230, 60, 70), OL, 4)
        c.rr(430, 292, 510, 312, 6, GREY, OL, 4)
        eyes(c, [(372, 244), (416, 244)], 17, blink)
        smile(c, 452, 282, 13)
    return 520, 380, [(90, 320, 60), (410, 335, 45)], d


def v_sweep():
    col = (255, 200, 40)
    def d(c, blink, light):
        c.rr(14, 60, 390, 212, 26, (250, 250, 250))
        c.rr(16, 120, 388, 146, 0, ORANGE, None)
        c.rr(14, 60, 390, 212, 26, None, OL, 5)
        c.el(200, 92, 24, 18, (120, 200, 255), OL, 3)
        c.rr(380, 82, 552, 212, 28, col)
        c.rr(404, 98, 534, 150, 16, GLASS, OL, 4)
        c.rr(440, 60, 500, 82, 6, ORANGE, OL, 4)
        wells(c, (110, 470), 252, 38)
        c.el(546, 184, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(452, 122), (494, 122)], 15, blink)
        smile(c, 473, 178, 11)
    return 560, 290, [(110, 252, 38), (470, 252, 38)], d


def v_water():
    cab = DGREEN
    def d(c, blink, light):
        c.rr(12, 196, 630, 222, 6, (80, 80, 90), OL, 4)
        c.rr(14, 56, 440, 206, 70, (80, 175, 245), OL, 5)
        c.rr(40, 86, 420, 104, 9, (170, 220, 255), None)
        c.poly([(230, 120), (250, 156), (210, 156)], (255, 255, 255), None)
        c.el(230, 162, 20, 20, (255, 255, 255), None)
        c.rr(0, 150, 26, 176, 6, GREY, OL, 4)
        c.rr(436, 82, 630, 222, 28, cab)
        c.rr(462, 98, 612, 150, 16, GLASS, OL, 4)
        wells(c, (110, 230, 540), 252, 38)
        c.el(623, 186, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(515, 122), (557, 122)], 15, blink)
        smile(c, 536, 178, 11)
    return 640, 290, [(110, 252, 38), (230, 252, 38), (540, 252, 38)], d


def v_mail():
    col = (250, 190, 40)
    def d(c, blink, light):
        c.rr(10, 40, 460, 222, 40, col)
        c.rr(12, 160, 458, 176, 0, DGREEN, None)
        c.rr(10, 40, 460, 222, 40, None, OL, 5)
        c.rr(350, 60, 444, 130, 18, GLASS, OL, 4)
        c.rr(110, 76, 250, 146, 8, (255, 255, 255), OL, 4)
        c.ln([(110, 78), (180, 118), (250, 78)], OL, 4)
        wells(c, (100, 370), 232, 38)
        c.el(455, 190, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(376, 96), (416, 96)], 15, blink)
        smile(c, 400, 156, 11)
    return 470, 270, [(100, 232, 38), (370, 232, 38)], d


def v_bucket():
    col = (230, 70, 60)
    def d(c, blink, light):
        c.ln([(150, 300), (300, 92)], GREY, 22)
        c.ln([(150, 300), (300, 92)], (150, 150, 165), 10)
        c.el(150, 300, 20, 20, GREY, OL, 4)
        c.rr(262, 30, 372, 100, 10, YELLOW, OL, 5)
        c.rr(262, 30, 372, 46, 6, (240, 160, 40), OL, 4)
        c.rr(10, 300, 440, 362, 10, col)
        c.rr(10, 342, 610, 368, 6, (80, 80, 90), OL, 4)
        c.rr(430, 222, 610, 362, 28, col)
        c.rr(456, 238, 594, 290, 16, GLASS, OL, 4)
        c.rr(486, 204, 560, 224, 6, ORANGE, OL, 4)
        wells(c, (110, 520), 392, 38)
        c.el(604, 330, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(503, 262), (545, 262)], 15, blink)
        smile(c, 524, 316, 11)
    return 620, 430, [(110, 392, 38), (520, 392, 38)], d


def loaf(c, x, y, s=1.0):
    c.el(x, y, 44 * s, 17 * s, BREAD, OL, 3)
    for k in (-1, 0, 1):
        c.ln([(x + k * 20 * s - 6 * s, y - 8 * s), (x + k * 20 * s + 6 * s, y + 2 * s)], (250, 220, 150), 3)


def v_bread():
    col = (205, 60, 55)
    def d(c, blink, light):
        c.rr(10, 110, 420, 262, 24, col)
        c.rr(50, 150, 330, 230, 10, CREAM, OL, 4)
        for (x, y) in [(110, 210), (200, 212), (280, 210), (150, 180), (240, 180)]:
            loaf(c, x, y)
        pts = [(36, 100), (350, 100), (370, 140), (16, 140)]
        c.poly(pts, (255, 255, 255), OL, 4)
        for k in range(6):
            x0 = 36 + k * 52
            c.poly([(x0, 100), (x0 + 26, 100), (x0 + 22, 140), (x0 - 6, 140)], (230, 60, 60), None)
        c.poly(pts, None, OL, 4)
        c.rr(400, 140, 512, 262, 24, col)
        c.rr(418, 156, 500, 200, 14, GLASS, OL, 4)
        c.rr(90, 56, 300, 98, 14, (255, 230, 120), OL, 4)
        loaf(c, 195, 77, 1.3)
        wells(c, (100, 430), 262, 38)
        c.el(507, 232, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(440, 222), (476, 222)], 13, blink)
        smile(c, 458, 250, 9)
    return 520, 300, [(100, 262, 38), (430, 262, 38)], d


BALC = [(240, 60, 70), (255, 205, 40), (60, 150, 240), (90, 200, 90), (190, 100, 220)]


def v_balloon():
    def d(c, blink, light):
        pos = [(90, 90), (175, 60), (260, 95), (130, 175), (225, 170)]
        for (x, y) in pos:
            c.ln([(x, y + 50), (180, 360)], (120, 110, 130), 3)
        for k, (x, y) in enumerate(pos):
            c.el(x, y, 46, 54, BALC[k], OL, 4)
            c.el(x - 15, y - 20, 9, 13, (255, 255, 255), None)
            c.poly([(x - 8, y + 58), (x + 8, y + 58), (x, y + 48)], BALC[k], OL, 3)
        c.rr(150, 350, 210, 372, 6, GREY, OL, 4)
        c.rr(20, 362, 360, 478, 30, PINK)
        c.rr(20, 362, 360, 386, 12, (255, 200, 225), OL, 4)
        eyes(c, [(168, 420), (212, 420)], 17, blink)
        smile(c, 190, 456, 13)
    return 380, 520, [(90, 482, 38), (290, 482, 38)], d


def v_tram():
    col = (215, 55, 60)
    def d(c, blink, light):
        c.ln([(300, 66), (350, 14), (420, 66)], OL, 5)
        c.ln([(320, 14), (380, 14)], OL, 6)
        c.rr(30, 60, 670, 84, 12, shade(col, 0.8), OL, 4)
        c.rr(10, 76, 690, 300, 36, col)
        c.rr(12, 190, 688, 214, 0, CREAM, None)
        c.rr(10, 76, 690, 300, 36, None, OL, 5)
        for k in range(4):
            c.rr(40 + k * 130, 104, 150 + k * 130, 172, 12, GLASS, OL, 4)
        c.rr(560, 100, 676, 180, 18, GLASS, OL, 4)
        c.rr(60, 228, 110, 290, 6, shade(col, 0.8), OL, 3)
        c.el(684, 250, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(596, 140), (640, 140)], 16, blink)
        smile(c, 620, 262, 12)
    return 700, 330, [(130, 310, 20), (210, 310, 20), (490, 310, 20), (570, 310, 20)], d


BUILDERS.update(cyclo=v_cyclo, sweep=v_sweep, water=v_water, mail=v_mail, bucket=v_bucket, bread=v_bread,
                balloon=v_balloon, tram=v_tram)
for k in ('cyclo', 'sweep', 'water', 'mail', 'bucket', 'bread', 'balloon', 'tram'):
    R.VEH[k] = Veh(k)

FRIENDS = [
    dict(kind='cyclo', name='XÍCH LÔ', short='xích lô', job='chở khách đi ngắm phố', tag='CHỞ KHÁCH NGẮM PHỐ',
         rgb=(40, 120, 200), land='PHỐ CỔ', roof=(200, 70, 60), pitch=0.92,
         l0='Bíp bíp! Vào phố rồi!', l1='Ơ, ai có ba bánh xe kia nhỉ?',
         act='Xích lô chở khách đi ngắm phố. Kính coong, kính coong!',
         fl='Ngồi xích lô ngắm phố vui lắm đó!', bye='Tớ đi dạo phố đây! Hẹn gặp lại!'),
    dict(kind='sweep', name='XE QUÉT ĐƯỜNG', short='xe quét đường', job='quét sạch đường phố', tag='QUÉT SẠCH ĐƯỜNG',
         rgb=(240, 180, 20), land='ĐẠI LỘ', roof=(240, 160, 40), pitch=0.86,
         l0='Bíp bíp! Đường đông vui quá!', l1='Ai có cái chổi tròn tròn kia?',
         act='Xe quét đường quay chổi vù vù. Đường sạch bong!',
         fl='Đường sạch thì ai cũng vui!', bye='Tớ đi quét tiếp đây! Hẹn gặp lại!'),
    dict(kind='water', name='XE TƯỚI CÂY', short='xe tưới cây', job='tưới nước cho cây xanh', tag='TƯỚI CÂY XANH',
         rgb=SKY, land='CÔNG VIÊN', roof=(60, 160, 80), pitch=0.9,
         l0='Bíp bíp! Công viên mát quá!', l1='Ơ, ai chở bồn nước to thế kia?',
         act='Xe tưới cây phun nước cho cây xanh. Xè xè xè!',
         fl='Uống nước rồi, cây xanh lớn nhanh nhé!', bye='Tớ đi tưới cây tiếp đây! Hẹn gặp lại!'),
    dict(kind='mail', name='XE ĐƯA THƯ', short='xe đưa thư', job='mang thư đến từng nhà', tag='MANG THƯ ĐẾN NHÀ',
         rgb=(240, 170, 20), land='BƯU ĐIỆN', roof=(250, 190, 40), pitch=1.06,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai có hình phong thư kia nhỉ?',
         act='Xe đưa thư mang thư đến từng nhà: một, hai, ba lá thư!',
         fl='Có thư của bé đây nhé!', bye='Tớ đi đưa thư đây! Hẹn gặp lại!'),
    dict(kind='bucket', name='XE THANG', short='xe thang', job='sửa đèn đường', tag='SỬA ĐÈN ĐƯỜNG',
         rgb=RED, land='NGÃ TƯ', roof=(90, 90, 110), pitch=0.84,
         l0='Bíp bíp! Đến ngã tư rồi!', l1='Ơ, ai có cái thang cao thế kia?',
         act='Xe thang đưa chú thợ lên cao sửa đèn đường!',
         fl='Đèn sáng rồi! Tối nay đường không tối nữa!', bye='Tớ đi sửa đèn tiếp đây! Hẹn gặp lại!'),
    dict(kind='bread', name='XE BÁNH MÌ', short='xe bánh mì', job='bán bánh mì thơm giòn', tag='BÁNH MÌ THƠM GIÒN',
         rgb=(205, 60, 55), land='TIỆM BÁNH', roof=(205, 60, 55), pitch=1.0,
         l0='Bíp bíp! Thơm quá đi!', l1='Ai chở bánh mì vàng ruộm kia?',
         act='Xe bánh mì bán bánh mì: một, hai, ba ổ bánh mì!',
         fl='Bánh mì nóng giòn đây! Ngon lắm!', bye='Tớ đi bán bánh mì đây! Hẹn gặp lại!'),
    dict(kind='balloon', name='XE BÓNG BAY', short='xe bóng bay', job='bán bóng bay nhiều màu', tag='BÓNG BAY NHIỀU MÀU',
         rgb=PINK, land='QUẢNG TRƯỜNG', roof=(255, 110, 170), pitch=1.18,
         l0='Bíp bíp! Quảng trường rộng quá!', l1='Ơ, ai có nhiều bóng bay thế kia?',
         act='Xe bóng bay có bóng đỏ, bóng vàng, bóng xanh!',
         fl='Bé thích bóng màu gì nào?', bye='Tớ đi chơi đây! Hẹn gặp lại!'),
    dict(kind='tram', name='TÀU ĐIỆN', short='tàu điện', job='chở nhiều người đi khắp phố', tag='CHỞ NHIỀU NGƯỜI',
         rgb=(215, 55, 60), land='GA TÀU ĐIỆN', roof=(215, 55, 60), pitch=0.8,
         l0='Bíp bíp! Đến ga rồi!', l1='Ai dài dài đang chạy tới kia?',
         act='Tàu điện chở nhiều người đi khắp phố. Leng keng, leng keng!',
         fl='Lên tàu điện nào các bạn ơi!', bye='Leng keng! Tớ chạy đây! Hẹn gặp lại!'),
]


# ---------------- city world ----------------
def make_city():
    rnd = random.Random(31)
    base = make_bg()
    SW = 3840
    c = Cv(SW, 420, 2)            # far skyline (bottom = 790)
    x = 0
    while x < SW:
        w = rnd.randint(140, 240); h = rnd.randint(170, 380)
        col = rnd.choice([(170, 195, 230), (160, 185, 225), (185, 205, 235), (175, 175, 220)])
        c.rr(x, 420 - h, x + w, 430, 6, col, None)
        for yy in range(int(420 - h) + 24, 400, 46):
            for xx in range(x + 18, x + w - 30, 42):
                c.rr(xx, yy, xx + 22, yy + 26, 3, (215, 230, 250), None)
        x += w + rnd.randint(10, 40)
    hills = c.img()
    c = Cv(SW, 360, 2)            # near shops & trees (bottom = 790)
    x = 30; i = 0
    while x < SW - 260:
        if i % 3 != 1:
            w = rnd.randint(180, 230); h = rnd.randint(200, 300)
            col = rnd.choice([(255, 210, 150), (255, 180, 170), (190, 225, 255), (255, 235, 150), (215, 195, 245),
                              (190, 235, 195)])
            c.rr(x, 360 - h, x + w, 362, 6, col, OL, 4)
            for k in range(3):
                yy = 360 - h + 26 + k * 62
                if yy + 44 < 245:
                    for xx in (x + 24, x + w - 74):
                        c.rr(xx, yy, xx + 50, yy + 44, 5, GLASS, OL, 3)
            aw = rnd.choice([RED, BLUE, GREEN, PURPLE, ORANGE])
            c.poly([(x - 8, 255), (x + w + 8, 255), (x + w, 290), (x, 290)], (255, 255, 255), OL, 3)
            for k in range(0, w, 40):
                c.poly([(x + k, 256), (x + k + 20, 256), (x + k + 20, 289), (x + k, 289)], aw, None)
            c.poly([(x - 8, 255), (x + w + 8, 255), (x + w, 290), (x, 290)], None, OL, 3)
            c.rr(x + 20, 300, x + w - 90, 360, 4, GLASS, OL, 3)
            c.rr(x + w - 70, 300, x + w - 24, 360, 4, BROWN, OL, 3)
            x += w + 20
        else:
            c.rr(x + 20, 120, x + 28, 360, 3, GREY, None)
            c.el(x + 24, 118, 16, 12, (255, 240, 170), OL, 3)
            g = rnd.choice([(60, 160, 70), (80, 180, 80)])
            c.rr(x + 90, 250, x + 106, 360, 5, BROWN, OL, 3)
            for (dx, dy, r) in [(98, 200, 55), (66, 236, 40), (130, 236, 40)]:
                c.el(x + dx, dy, r, r, g, OL, 4)
            x += 190
        i += 1
    trees = c.img()
    base.update(hills=hills, trees=trees)
    return base


R.BG.update(make_city())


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
    if name == 'letter':
        c.rr(14, 36, 146, 124, 8, (255, 255, 255), OL, 5)
        c.ln([(16, 40), (80, 88), (144, 40)], OL, 5)
        c.rr(108, 46, 132, 70, 3, RED, OL, 3)
    elif name == 'bread':
        loaf(c, 80, 80, 1.6)
    elif name == 'note':
        c.el(55, 120, 24, 18, OL, None); c.el(115, 108, 24, 18, OL, None)
        c.ln([(77, 120), (77, 30)], OL, 8); c.ln([(137, 108), (137, 20)], OL, 8)
        c.ln([(77, 32), (137, 22)], OL, 14)
    elif name == 'spark':
        c.poly(star_pts(80, 80, 60, n=4, inner=0.3), (255, 250, 200), OL, 4)
    elif name.startswith('bal'):
        col = BALC[int(name[3:])]
        c.ln([(80, 120), (86, 158)], (120, 110, 130), 3)
        c.el(80, 66, 46, 54, col, OL, 5)
        c.el(64, 46, 9, 13, (255, 255, 255), None)
    im = c.img(); _items[name] = im
    return im


def count_items(frame, ta, names, x0=1000):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5)
        x = x0 + k * 190; y = 400 + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(names[k]), x, y, p * 1.2)
        paste_scaled(frame, text_img(str(k + 1), 80, (255, 215, 60), OL, 8), x, y - 120, p)


def action(frame, kind, ta, fx):
    d = ImageDraw.Draw(frame)
    v = R.VEH[kind]
    top = GROUND - v.Hh
    if kind == 'cyclo':
        for k in range(5):
            p = ((ta * 0.35) + k / 5) % 1
            x = fx + 600 + 60 * math.sin(p * 6 + k) + 90 * (k % 2); y = top + 140 - 320 * p
            paste_scaled(frame, item('note'), x, y, 0.6 * (1 - p * 0.5))
        for k in range(2):
            snd_text(frame, 'KÍNH COONG!', fx + 300, top - 40, ta, 1 + 3.2 * k, (255, 215, 60))
        return True
    if kind == 'sweep':
        bx = fx + 520; by = GROUND - 22
        for k in range(8):
            a = ta * 14 + k * math.pi / 4
            d.line([(bx, by), (bx + 34 * math.cos(a), by + 34 * math.sin(a))], fill=(240, 170, 40), width=7)
        d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=GREY, outline=OL, width=3)
        rnd = random.Random(5)
        for k in range(10):
            lx = fx + 640 + k * 110 - 230 * ta
            col = rnd.choice([(200, 140, 60), (150, 190, 70), (220, 110, 60)])
            if lx > bx + 30:
                ly = GROUND - 12 - (k % 3) * 8
                d.ellipse([lx - 18, ly - 9, lx + 18, ly + 9], fill=col, outline=OL, width=2)
        for k in range(6):
            p = ((ta * 0.8) + k / 6) % 1
            paste_scaled(frame, item('spark'), fx - 40 - 220 * p, GROUND - 60 - 80 * math.sin(p * 3 + k), 0.5 * (1 - p))
        for k in range(2):
            snd_text(frame, 'SẠCH BONG!', fx + 280, top - 30, ta, 1 + 3.2 * k)
        return True
    if kind == 'water':
        tx = fx - 140; ty = 800
        g = 0.7 + 0.3 * clamp(ta / 8)
        d.rectangle([tx - 12, ty - 150, tx + 12, ty], fill=BROWN, outline=OL, width=3)
        for (dx, dy, r) in [(0, -210, 85), (-55, -150, 55), (55, -150, 55)]:
            rr = r * g
            d.ellipse([tx + dx - rr, ty + dy - rr, tx + dx + rr, ty + dy + rr], fill=(70, 175, 75), outline=OL, width=4)
        if ta > 4:
            for k in range(5):
                a = k * 1.26
                fxp = tx + 60 * g * math.cos(a); fyp = ty - 210 + 50 * g * math.sin(a)
                d.ellipse([fxp - 12, fyp - 12, fxp + 12, fyp + 12], fill=(255, 120, 160), outline=OL, width=2)
        x0, y0 = fx + 10, top + 162; x1, y1 = tx + 30, ty - 260
        for k in range(14):
            p = ((ta * 1.1) + k / 14) % 1
            x = x0 + (x1 - x0) * p; y = y0 + (y1 - y0) * p - 160 * math.sin(p * math.pi)
            d.ellipse([x - 9, y - 13, x + 9, y + 13], fill=(120, 200, 255), outline=(50, 120, 200), width=2)
        for k in range(2):
            snd_text(frame, 'XÈ XÈ!', fx + 300, top - 30, ta, 1 + 3.2 * k, (120, 220, 255))
        return True
    if kind == 'mail':
        count_items(frame, ta, ['letter'] * 3, 1100)
        return True
    if kind == 'bucket':
        px = fx + 470
        d.rectangle([px - 8, GROUND - 540, px + 8, GROUND - 120], fill=GREY, outline=OL, width=3)
        d.line([(px, GROUND - 540), (px - 70, GROUND - 560)], fill=GREY, width=10)
        on = ta > 4.5 and not (5 < ta < 5.3)
        lx, ly = px - 90, GROUND - 560
        if on:
            glow = Image.new('RGBA', (300, 300), (0, 0, 0, 0))
            ImageDraw.Draw(glow).ellipse([10, 10, 290, 290], fill=(255, 240, 150, 110))
            frame.paste(glow, (int(lx - 150), int(ly - 120)), glow)
        d = ImageDraw.Draw(frame)
        d.rounded_rectangle([lx - 40, ly - 10, lx + 40, ly + 30], 10, fill=(255, 240, 120) if on else (150, 150, 160), outline=OL, width=4)
        if ta < 4.5:
            snd_text(frame, 'CỘC CỘC!', fx + 320, top + 20, ta, 1.2)
        if on:
            R.stars_burst(frame, lx, ly, ta - 4.5)
            for k in range(2):
                snd_text(frame, 'ĐÈN SÁNG RỒI!', fx + 250, top - 20, ta, 5 + 3.2 * k, (255, 215, 60))
        return True
    if kind == 'bread':
        count_items(frame, ta, ['bread'] * 3, 1100)
        return True
    if kind == 'balloon':
        count_items(frame, ta, ['bal0', 'bal1', 'bal2'], 1150)
        if ta > 6:
            for k in range(5):
                p = ((ta - 6) * 0.25 + k / 5) % 1
                paste_scaled(frame, item('bal%d' % k), 200 + k * 330 + 40 * math.sin(ta + k), H - 150 - 900 * p, 0.9)
        return True
    if kind == 'tram':
        y = top + 14
        d.line([(0, y), (W, y)], fill=OL, width=4)
        for x in (150, 1750):
            d.rectangle([x - 6, y - 10, x + 6, GROUND - 100], fill=GREY)
        for k in range(2):
            snd_text(frame, 'LENG KENG!', fx + 350, top - 40, ta, 1 + 3.2 * k, (255, 215, 60))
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
    teaser='TẬP 11: BÍP DẠO PHỐ!', title1='XE BÍP NHỎ', title2='DẠO PHỐ',
    subtitle='Gặp các bạn xe làm việc trong thành phố',
    preview_title='HÔM NAY BÍP DẠO PHỐ!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ đi dạo phố. Các bạn đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Các bạn xe trong thành phố đang chờ bé đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ dạo phố!'), (6.0, 'N', 'Gặp các bạn xe làm việc trong thành phố nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay Bíp đi dạo phố. Mình xem các bạn xe làm gì nhé!'),
                 (22, 'B', 'Hôm nay tớ đi dạo phố. Các bạn đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CÁC BẠN XE THÀNH PHỐ DIỄU HÀNH!', parade_voice='Các bạn xe thành phố cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='TẤT CẢ CÁC BẠN XE THÀNH PHỐ!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A11',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Dạo phố • Xích lô • Tàu điện • Bóng bay', 'TẬP 11', ['cyclo', 'tram', 'balloon'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

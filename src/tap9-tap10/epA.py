"""Tập 9: Xe Bíp lên núi – gặp các bạn xe làm việc trên núi."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

GREY = (90, 90, 100); DGREEN = (60, 140, 70); SKY = (60, 150, 220); LOGC = (175, 115, 60)


# ---------------- characters ----------------
def v_jeep():
    col = DGREEN
    def d(c, blink, light):
        c.el(26, 170, 26, 44, (50, 45, 60), OL, 4)
        c.el(26, 170, 12, 22, (150, 150, 165), OL, 3)
        c.rr(80, 26, 300, 42, 6, GREY, OL, 4)
        c.rr(60, 40, 310, 150, 18, col)
        c.rr(80, 58, 180, 135, 10, GLASS, OL, 4)
        c.rr(195, 58, 292, 135, 10, GLASS, OL, 4)
        c.rr(34, 140, 462, 232, 24, col)
        wells(c, (125, 368), 222, 48)
        c.rr(442, 158, 470, 212, 6, GREY, OL, 4)
        c.el(452, 160, 10, 13, (255, 245, 160), OL, 3)
        c.rr(150, 180, 300, 196, 6, shade(col, 0.75), None)
        eyes(c, [(222, 92), (262, 92)], 17, blink)
        smile(c, 392, 196, 14)
    return 475, 300, [(125, 252, 48), (368, 252, 48)], d


def v_log():
    def d(c, blink, light):
        c.rr(22, 80, 36, 175, 4, GREY, OL, 3); c.rr(420, 80, 434, 175, 4, GREY, OL, 3)
        for (x0, y0, x1, y1) in [(30, 122, 430, 172), (50, 76, 410, 124), (120, 32, 350, 78)]:
            r = (y1 - y0) / 2
            c.rr(x0, y0, x1, y1, r, LOGC, OL, 4)
            c.el(x0 + r, (y0 + y1) / 2, r - 3, r - 3, (235, 195, 135), OL, 3)
            c.el(x0 + r, (y0 + y1) / 2, r * 0.45, r * 0.45, None, (190, 140, 80), 3)
        c.rr(10, 172, 452, 202, 6, BROWN, OL, 4)
        c.rr(10, 196, 650, 222, 6, (80, 80, 90), OL, 4)
        c.rr(448, 82, 650, 222, 28, RED)
        c.rr(476, 98, 630, 150, 16, GLASS, OL, 4)
        wells(c, (110, 230, 555), 252, 38)
        c.el(643, 186, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(528, 122), (570, 122)], 15, blink)
        smile(c, 549, 176, 11)
    return 660, 290, [(110, 252, 38), (230, 252, 38), (555, 252, 38)], d


def v_dozer():
    def d(c, blink, light):
        c.rr(320, 56, 338, 124, 4, GREY, OL, 3)
        c.rr(90, 20, 270, 128, 14, YELLOW)
        c.rr(110, 38, 250, 112, 10, GLASS, OL, 4)
        c.rr(56, 118, 430, 222, 14, YELLOW)
        c.ln([(400, 190), (480, 222)], GREY, 18)
        c.poly([(468, 130), (520, 120), (548, 296), (468, 296)], (240, 165, 40), OL, 5)
        c.rr(36, 214, 440, 298, 42, (60, 55, 70), OL, 5)
        for x in (82, 160, 238, 316, 394):
            c.el(x, 256, 26, 26, (150, 150, 165), OL, 4)
            c.el(x, 256, 8, 8, (255, 200, 40), None)
        eyes(c, [(160, 74), (202, 74)], 17, blink)
        smile(c, 330, 184, 15)
    return 555, 300, [], d


def v_tow():
    col = (40, 112, 225)
    def d(c, blink, light):
        c.ln([(150, 112), (24, 34)], GREY, 16)
        c.ln([(24, 34), (24, 150)], OL, 4)
        c.arc(34, 156, 12, 0, 200, OL, 5)
        c.rr(110, 96, 180, 156, 8, GREY, OL, 4)
        c.rr(20, 150, 430, 214, 10, col)
        c.rr(10, 196, 600, 222, 6, (80, 80, 90), OL, 4)
        c.rr(470, 62, 540, 84, 6, ORANGE, OL, 4)
        c.rr(420, 82, 600, 222, 28, col)
        c.rr(448, 98, 584, 150, 16, GLASS, OL, 4)
        wells(c, (120, 510), 252, 38)
        c.el(594, 186, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(500, 122), (542, 122)], 15, blink)
        smile(c, 521, 178, 11)
    return 610, 290, [(120, 252, 38), (510, 252, 38)], d


def v_milk():
    cab = SKY
    def d(c, blink, light):
        c.rr(12, 196, 630, 222, 6, (80, 80, 90), OL, 4)
        c.rr(14, 46, 440, 206, 78, WHITE, OL, 5)
        for (x, y, rx, ry) in [(90, 100, 34, 24), (200, 160, 40, 26), (300, 90, 30, 22), (380, 150, 26, 30), (150, 70, 18, 14)]:
            c.el(x, y, rx, ry, (55, 50, 60), None)
        c.rr(150, 112, 300, 150, 18, (120, 200, 255), OL, 3)
        c.rr(436, 82, 630, 222, 28, cab)
        c.rr(462, 98, 612, 150, 16, GLASS, OL, 4)
        wells(c, (110, 230, 540), 252, 38)
        c.el(623, 186, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(515, 122), (557, 122)], 15, blink)
        smile(c, 536, 178, 11)
    return 640, 290, [(110, 252, 38), (230, 252, 38), (540, 252, 38)], d


def v_veg():
    col = (100, 180, 70)
    def d(c, blink, light):
        for (x, y) in [(60, 118), (130, 112), (200, 118)]:
            c.el(x, y, 38, 34, (165, 225, 120), OL, 4)
            c.arc(x - 10, y + 6, 26, 200, 330, (100, 170, 70), 4)
            c.arc(x + 10, y + 6, 26, 210, 340, (100, 170, 70), 4)
        for x in (250, 280):
            c.poly([(x - 14, 70), (x + 14, 70), (x, 140)], ORANGE, OL, 3)
            c.ln([(x, 70), (x - 10, 46)], GREEN, 5); c.ln([(x, 70), (x + 10, 46)], GREEN, 5)
        c.rr(14, 132, 310, 212, 10, col)
        c.rr(290, 66, 450, 212, 26, col)
        c.rr(310, 84, 432, 140, 14, GLASS, OL, 4)
        c.rr(420, 118, 535, 212, 22, col)
        wells(c, (110, 430), 242, 38)
        c.el(526, 150, 8, 11, (255, 245, 160), OL, 3)
        eyes(c, [(350, 110), (392, 110)], 15, blink)
        smile(c, 480, 182, 11)
    return 545, 280, [(110, 242, 38), (430, 242, 38)], d


def v_cable():
    def d(c, blink, light):
        c.ln([(0, 34), (380, 16)], OL, 6)
        c.rr(150, 10, 230, 44, 10, GREY, OL, 4)
        c.el(170, 24, 10, 10, (200, 200, 210), OL, 3); c.el(210, 22, 10, 10, (200, 200, 210), OL, 3)
        c.ln([(190, 44), (190, 150)], GREY, 12)
        c.rr(70, 138, 310, 172, 14, (190, 40, 50), OL, 5)
        c.rr(60, 160, 320, 386, 32, RED)
        c.rr(82, 186, 298, 262, 16, GLASS, OL, 4)
        c.rr(60, 340, 320, 356, 0, (255, 255, 255), None)
        eyes(c, [(166, 300), (214, 300)], 18, blink)
        smile(c, 190, 334, 13)
    return 380, 580, [], d


def v_glider():
    def d(c, blink, light):
        c.el(220, 110, 212, 82, (255, 120, 170), OL, 5)
        for k, col in enumerate([YELLOW, (90, 200, 240), YELLOW]):
            x0 = 95 + 85 * k
            c.poly([(x0, 40), (x0 + 60, 32), (x0 + 60, 185), (x0, 185)], col, None)
        c.el(220, 168, 205, 72, (0, 0, 0, 0), None)
        c.arc(220, 110, 212, 180, 360, OL, 5)
        for (x0, x1) in [(30, 196), (110, 206), (330, 234), (410, 244)]:
            c.ln([(x0, 130 if x0 in (30, 410) else 150), (x1, 400)], (90, 80, 100), 3)
        c.el(220, 450, 74, 62, (60, 160, 220))
        c.rr(150, 450, 290, 470, 8, (40, 120, 180), None)
        eyes(c, [(198, 436), (242, 436)], 15, blink)
        smile(c, 220, 470, 11)
    return 440, 600, [], d


BUILDERS.update(jeep=v_jeep, log=v_log, dozer=v_dozer, tow=v_tow, milk=v_milk, veg=v_veg, cable=v_cable,
                glider=v_glider, grey=lambda: v_car((160, 160, 175)))
for k in ('jeep', 'log', 'dozer', 'tow', 'milk', 'veg', 'cable', 'glider', 'grey'):
    R.VEH[k] = Veh(k)

FRIENDS = [
    dict(kind='cable', name='CÁP TREO', short='cáp treo', job='đưa khách lên đỉnh núi', tag='LÊN ĐỈNH NÚI', rgb=RED,
         land='GA CÁP TREO', roof=(200, 40, 50), pitch=1.1,
         l0='Bíp bíp! Núi cao quá!', l1='Ơ, ai đang treo trên sợi dây kia?',
         act='Cáp treo chạy trên dây, đưa mọi người lên đỉnh núi!',
         fl='Ngồi trên tớ nhìn thấy cả mây đó!', bye='Tớ lên đỉnh núi đây! Hẹn gặp lại!'),
    dict(kind='jeep', name='XE JEEP', short='xe jeep', job='leo dốc giỏi nhất', tag='LEO DỐC GIỎI', rgb=DGREEN,
         land='ĐƯỜNG ĐÈO', roof=DGREEN, pitch=0.9,
         l0='Bíp bíp! Đường lên dốc rồi!', l1='Ai có bánh xe to thế kia?',
         act='Xe jeep leo dốc giỏi lắm. Brừm brừm, lên nào!',
         fl='Đường gồ ghề tớ cũng đi được!', bye='Brừm brừm! Tớ đi đây! Hẹn gặp lại!'),
    dict(kind='log', name='XE CHỞ GỖ', short='xe chở gỗ', job='chở những khúc gỗ to', tag='CHỞ GỖ', rgb=LOGC,
         land='XƯỞNG GỖ', roof=BROWN, pitch=0.84,
         l0='Bíp bíp! Rừng thông đẹp quá!', l1='Ơ, ai chở gì nặng thế kia?',
         act='Xe chở gỗ chở gỗ về xưởng: một, hai, ba khúc gỗ!',
         fl='Gỗ này để làm bàn ghế đó!', bye='Tớ về xưởng đây! Hẹn gặp lại!'),
    dict(kind='dozer', name='XE ỦI', short='xe ủi', job='đẩy đất làm đường', tag='ĐẨY ĐẤT LÀM ĐƯỜNG', rgb=YELLOW,
         land='CÔNG TRƯỜNG', roof=(240, 160, 40), pitch=0.8,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai có cái xẻng to thế kia?',
         act='Xe ủi đẩy đất ầm ầm, làm đường mới cho mọi người!',
         fl='Đường mới phẳng lì rồi nhé!', bye='Tớ đi làm đường tiếp đây! Hẹn gặp lại!'),
    dict(kind='tow', name='XE CỨU HỘ', short='xe cứu hộ', job='kéo xe bị hỏng', tag='KÉO XE HỎNG', rgb=BLUE,
         land='TRẠM CỨU HỘ', roof=(40, 112, 225), pitch=0.95,
         l0='Bíp bíp! Mình đi tiếp thôi!', l1='Ơ, ai có cái móc to thế kia?',
         act='Xe cứu hộ móc xe bị hỏng, kéo về nhà sửa!',
         fl='Bạn xe xám đừng lo, có tớ đây!', bye='Tớ đi giúp bạn đây! Hẹn gặp lại!'),
    dict(kind='glider', name='DÙ LƯỢN', short='dù lượn', job='bay lượn trên núi', tag='BAY LƯỢN', rgb=PINK,
         land='ĐỈNH ĐỒI', roof=(255, 110, 170), pitch=1.16,
         l0='Bíp bíp! Gió mát quá!', l1='Ai đang bay trên trời thế kia?',
         act='Dù lượn bay vù vù, lượn vòng trên núi!',
         fl='Gió thổi là tớ bay lên cao!', bye='Tớ bay đây! Hẹn gặp lại!'),
    dict(kind='milk', name='XE CHỞ SỮA', short='xe chở sữa', job='chở sữa tươi', tag='CHỞ SỮA TƯƠI', rgb=SKY,
         land='TRANG TRẠI BÒ SỮA', roof=(60, 150, 220), pitch=1.04,
         l0='Bíp bíp! Đến đồng cỏ rồi!', l1='Ơ, ai có đốm đen đốm trắng kia?',
         act='Xe chở sữa chở sữa tươi: một, hai, ba chai sữa!',
         fl='Uống sữa cho mau lớn nhé!', bye='Tớ đi giao sữa đây! Hẹn gặp lại!'),
    dict(kind='veg', name='XE CHỞ RAU', short='xe chở rau', job='chở rau xanh', tag='CHỞ RAU XANH', rgb=GREEN,
         land='VƯỜN RAU', roof=(100, 180, 70), pitch=1.08,
         l0='Bíp bíp! Vườn rau xanh quá!', l1='Ai chở bắp cải với cà rốt kia?',
         act='Xe chở rau chở rau ra chợ: một, hai, ba củ cà rốt!',
         fl='Ăn rau xanh cho khỏe nhé!', bye='Tớ ra chợ đây! Hẹn gặp lại!'),
]


# ---------------- mountain world ----------------
def make_mountain():
    rnd = random.Random(23)
    sky = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(sky)
    for y in range(H):
        t = min(1, y / 790)
        d.line([(0, y), (W, y)], fill=(int(120 + 100 * t), int(195 + 50 * t), 255))
    c = Cv(360, 360, 2)
    for i in range(12):
        a = math.radians(i * 30)
        c.poly([(180 + 95 * math.cos(a - 0.12), 180 + 95 * math.sin(a - 0.12)),
                (180 + 165 * math.cos(a), 180 + 165 * math.sin(a)),
                (180 + 95 * math.cos(a + 0.12), 180 + 95 * math.sin(a + 0.12))], (255, 220, 80), None)
    c.el(180, 180, 100, 100, (255, 215, 60), (240, 170, 40), 6)
    sun = c.img(); sky.paste(sun, (1560, -60), sun)
    d.rectangle([0, 780, W, 798], fill=(110, 190, 90))
    d.rectangle([0, 798, W, 1010], fill=(95, 95, 110))
    d.rectangle([0, 1010, W, 1020], fill=(230, 230, 230))
    d.rectangle([0, 1020, W, H], fill=(110, 190, 90))
    SW = 3840
    c = Cv(SW, 360, 2)
    for i in range(7):
        x = 150 + i * 540 + rnd.randint(-80, 80); y = rnd.randint(70, 200)
        for (dx, dy, r) in [(0, 0, 60), (55, -25, 70), (115, 0, 58), (55, 20, 55)]:
            c.el(x + dx, y + dy, r * 1.15, r, (255, 255, 255), None)
    clouds = c.img()
    c = Cv(SW, 420, 2)          # big mountains (bottom = 790)
    for i in range(6):
        x = 250 + i * 650 + rnd.randint(-80, 80)
        h = rnd.randint(250, 360); w = rnd.randint(330, 430)
        col = rnd.choice([(120, 150, 200), (110, 140, 185), (135, 160, 205)])
        c.poly([(x - w, 420), (x, 420 - h), (x + w, 420)], col, None)
        c.poly([(x, 420 - h), (x + w * 0.3, 420 - h * 0.7), (x + w * 0.12, 420 - h * 0.74), (x - w * 0.05, 420 - h * 0.66),
                (x - w * 0.18, 420 - h * 0.72), (x - w * 0.3, 420 - h * 0.7)], (255, 255, 255), None)
    for i in range(9):
        x = rnd.randint(0, SW)
        c.el(x, 430, rnd.randint(260, 420), rnd.randint(110, 170), (95, 170, 95), None)
    hills = c.img()
    c = Cv(SW, 360, 2)          # pines & little houses (bottom = 790)
    for i in range(6):
        c.el(i * 700 + 200, 370, 420, 110, (120, 195, 100), None)
    x = 40; i = 0
    while x < SW - 200:
        if i % 4 == 3:
            rc = rnd.choice([RED, BLUE, PURPLE, (240, 150, 40)])
            c.rr(x, 280, x + 130, 360, 4, (255, 245, 225), OL, 4)
            c.poly([(x - 15, 284), (x + 65, 225), (x + 145, 284)], rc, OL, 4)
            c.rr(x + 50, 310, x + 80, 360, 4, BROWN, OL, 3)
            c.rr(x + 92, 300, x + 118, 326, 3, GLASS, OL, 3)
            x += 220
        else:
            h = rnd.randint(150, 230)
            gc = rnd.choice([(40, 130, 70), (50, 145, 80), (35, 115, 65)])
            c.rr(x + 42, 330, x + 58, 360, 3, BROWN, OL, 3)
            for k in range(3):
                yy = 340 - k * h / 3.6
                ww = 55 - k * 12
                c.poly([(x + 50 - ww, yy), (x + 50, yy - h / 2.4), (x + 50 + ww, yy)], gc, OL, 4)
            x += rnd.randint(110, 170)
        i += 1
    trees = c.img()
    c = Cv(SW, 160, 2)
    for x in range(0, SW, 240):
        c.rr(x, 2, x + 130, 16, 6, (255, 255, 255), None)
    for k in range(50):
        fx = rnd.randint(0, SW); fy = rnd.randint(140, 152)
        col = rnd.choice([(255, 255, 255), YELLOW, PINK, (180, 130, 255)])
        for a in range(0, 360, 72):
            c.el(fx + 7 * math.cos(math.radians(a)), fy + 7 * math.sin(math.radians(a)), 5, 5, col, None)
        c.el(fx, fy, 4, 4, (255, 200, 40), None)
    road = c.img()
    return dict(sky=sky, clouds=clouds, hills=hills, trees=trees, road=road)


R.BG.update(make_mountain())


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
    if name == 'log':
        c.rr(10, 50, 150, 110, 30, LOGC, OL, 5)
        c.el(40, 80, 27, 27, (235, 195, 135), OL, 4); c.el(40, 80, 12, 12, None, (190, 140, 80), 3)
    elif name == 'milk':
        c.rr(55, 10, 105, 40, 6, SKY, OL, 4)
        c.rr(40, 36, 120, 150, 22, (255, 255, 255), OL, 5)
        c.rr(48, 80, 112, 115, 8, (120, 200, 255), OL, 3)
    elif name == 'carrot':
        c.poly([(50, 45), (110, 45), (80, 155)], ORANGE, OL, 5)
        for k in range(3): c.ln([(64 + 3 * k, 70 + 22 * k), (88 - 2 * k, 70 + 22 * k)], shade(ORANGE, 0.75), 3)
        c.ln([(80, 45), (60, 8)], GREEN, 8); c.ln([(80, 45), (80, 4)], GREEN, 8); c.ln([(80, 45), (100, 8)], GREEN, 8)
    im = c.img(); _items[name] = im
    return im


def count_items(frame, ta, name, x0=1000):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5)
        x = x0 + k * 190; y = 420 + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(name), x, y, p * 1.2)
        paste_scaled(frame, text_img(str(k + 1), 80, (255, 215, 60), OL, 8), x, y - 120, p)


def action(frame, kind, ta, fx):
    d = ImageDraw.Draw(frame)
    v = R.VEH[kind]
    top = GROUND - v.Hh
    if kind == 'cable':
        # long cable across the screen through the cabin's hanger, second cabin gliding
        d.line([(0, top + 34 + fx * 0.0473), (fx, top + 34)], fill=OL, width=6)
        d.line([(fx + 380, top + 16), (W, top + 16 - (W - fx - 380) * 0.0473)], fill=OL, width=6)
        p = (ta * 0.09) % 1
        sx = 1400 + 500 * p; sy = top + 16 - (sx - fx - 380) * 0.0473
        d.line([(sx, sy), (sx, sy + 60)], fill=GREY, width=6)
        d.rounded_rectangle([sx - 45, sy + 55, sx + 45, sy + 135], 14, fill=(255, 200, 40), outline=OL, width=4)
        d.rounded_rectangle([sx - 32, sy + 66, sx + 32, sy + 98], 8, fill=GLASS, outline=OL, width=3)
        for k in range(3):
            snd_text(frame, 'LÊN NÀO!', fx + 560, top + 120, ta, 1 + 3.2 * k, (255, 215, 60))
        return True
    if kind == 'jeep':
        for k in range(8):
            p = ((ta * 0.9) + k / 8) % 1
            r = 18 + 40 * p
            x = fx - 30 - 220 * p; y = GROUND - 30 - 60 * p
            g = int(200 + 40 * p)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(g, int(g * 0.9), int(g * 0.75)), outline=(170, 150, 120), width=3)
        for k in range(3):
            snd_text(frame, 'BRỪM BRỪM!', fx + 300, top - 20, ta, 1 + 3.2 * k)
        return True
    if kind == 'log':
        count_items(frame, ta, 'log', 1100)
        snd_text(frame, 'HÒ DÔ!', fx + 330, top - 10, ta, 6)
        return True
    if kind == 'dozer':
        bx = fx + 548
        rnd = random.Random(int(ta * 15))
        for k in range(26):
            p = rnd.random()
            x = bx + 30 + 200 * p; y = GROUND - 10 - 120 * math.sin(p * math.pi) * rnd.uniform(0.3, 1)
            r = rnd.uniform(8, 18)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(160, 110, 70), outline=(110, 75, 45), width=2)
        d.pieslice([bx + 20, GROUND - 90, bx + 260, GROUND + 90], 180, 360, fill=(150, 100, 60), outline=OL, width=4)
        for k in range(3):
            snd_text(frame, 'ẦM ẦM!', fx + 300, top - 30, ta, 1 + 3.2 * k)
        return True
    if kind == 'tow':
        g = R.VEH['grey']
        s_in = ease_out(clamp((ta - 0.3) / 1.2))
        gx = fx - g.L + 60 - 700 * (1 - s_in)
        g.draw(frame, gx, blink=R.blink(ta + 0.7), dist=gx * 2, bob=-30 * s_in)
        d = ImageDraw.Draw(frame)
        d.line([(fx + 24, top + 150), (gx + g.L - 10, GROUND - g.Hh + 60 - 30 * s_in)], fill=OL, width=5)
        if ta > 2:
            for k in range(3):
                snd_text(frame, 'KÉO NÀO!', fx + 300, top - 20, ta, 2 + 3.2 * k, (255, 215, 60))
        return True
    if kind == 'glider':
        for k in range(6):
            p = ((ta * 0.5) + k / 6) % 1
            x = W + 100 - (W + 400) * p; y = 160 + 110 * k % 520
            d.arc([x - 80, y - 25, x + 80, y + 25], 200, 340, fill=(255, 255, 255), width=6)
            d.arc([x + 50, y - 40, x + 100, y + 10], 270, 90, fill=(255, 255, 255), width=5)
        for k in range(3):
            snd_text(frame, 'VÙ VÙ!', fx + 500, top + 120, ta, 1 + 3.2 * k)
        return True
    if kind == 'milk':
        count_items(frame, ta, 'milk', 1100)
        snd_text(frame, 'SỮA TƯƠI!', fx + 330, top - 10, ta, 6, (255, 255, 255))
        return True
    if kind == 'veg':
        count_items(frame, ta, 'carrot', 1050)
        snd_text(frame, 'RAU XANH!', fx + 300, top - 10, ta, 6, (255, 255, 255))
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
    teaser='TẬP 9: BÍP LÊN NÚI!', title1='XE BÍP NHỎ', title2='LÊN NÚI',
    subtitle='Gặp các bạn xe làm việc trên núi',
    preview_title='HÔM NAY BÍP LÊN NÚI!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ lên núi chơi. Các bạn đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Các bạn xe trên núi đang chờ bé đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ lên núi!'), (6.0, 'N', 'Gặp các bạn xe làm việc trên núi nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay Bíp lên núi. Mình xem các bạn xe làm gì nhé!'),
                 (22, 'B', 'Hôm nay tớ lên núi chơi. Các bạn đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CÁC BẠN TRÊN NÚI DIỄU HÀNH!', parade_voice='Các bạn xe trên núi cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='TẤT CẢ CÁC BẠN TRÊN NÚI!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A9',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Lên núi • Cáp treo • Xe ủi • Dù lượn', 'TẬP 9', ['cable', 'dozer', 'jeep'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

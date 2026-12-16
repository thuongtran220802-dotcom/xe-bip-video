"""Tập 19: Xe Bíp đi ga tàu hỏa – gặp các bạn tàu hỏa."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

GREY = (90, 90, 100); LGREY = (200, 205, 215); SILVER = (215, 220, 230)
NAVY = (40, 60, 130); NIGHT = (30, 35, 80); LAMP = (255, 225, 120)


def headlight(c, x, y):
    c.el(x, y, 8, 11, (255, 245, 160), OL, 3)


def cabin(c, x0, y0, x1, y1, col, blink, glass=True):
    c.rr(x0, y0, x1, y1, 28, col)
    if glass:
        c.rr(x0 + 22, y0 + 16, x1 - 16, y0 + 70, 16, GLASS, OL, 4)
    c.rr(x0, y0, x1, y1, 28, None, OL, 5)
    cx = (x0 + x1) / 2 + 10
    eyes(c, [(cx - 22, y0 + 43), (cx + 20, y0 + 43)], 15, blink)
    smile(c, cx, y0 + 92, 11)
    headlight(c, x1 - 6, y0 + 105)


def mini_car(c, x, y, col, s=1.0):
    c.rr(x, y + 20 * s, x + 110 * s, y + 52 * s, 12 * s, col, OL, 3)
    c.rr(x + 22 * s, y, x + 82 * s, y + 26 * s, 10 * s, col, OL, 3)
    c.rr(x + 30 * s, y + 5 * s, x + 74 * s, y + 21 * s, 5 * s, GLASS, None)
    c.el(x + 25 * s, y + 54 * s, 12 * s, 12 * s, OL, None)
    c.el(x + 85 * s, y + 54 * s, 12 * s, 12 * s, OL, None)


# ---------------- characters ----------------
def v_steam():         # tàu hơi nước
    col = (225, 55, 60)
    def d(c, blink, light):
        c.rr(20, 40, 210, 250, 18, (40, 110, 70), OL, 5)          # cab
        c.rr(10, 26, 220, 56, 10, OL, None)                       # roof
        c.rr(50, 80, 180, 160, 14, GLASS, OL, 4)
        c.rr(180, 120, 520, 250, 50, col, OL, 6)                  # boiler
        for x in (260, 350, 440):
            c.rr(x, 120, x + 16, 250, 4, (255, 205, 60), OL, 3)
        c.rr(420, 30, 480, 125, 8, (60, 60, 70), OL, 4)           # chimney
        c.poly([(400, 30), (500, 30), (485, 58), (415, 58)], (60, 60, 70), OL, 4)
        c.el(330, 115, 34, 24, (255, 205, 60), OL, 4)             # dome
        c.el(540, 185, 62, 66, (90, 90, 105), OL, 6)              # face plate
        eyes(c, [(520, 168), (562, 168)], 15, blink)
        smile(c, 541, 210, 14)
        c.el(541, 112, 14, 12, (255, 245, 160), OL, 3)
        c.poly([(520, 252), (600, 300), (520, 300)], (255, 205, 60), OL, 4)   # cow catcher
        c.rr(20, 250, 560, 270, 6, OL, None)
    return 610, 330, [(110, 290, 40), (260, 290, 40), (400, 290, 40), (500, 300, 30)], d


def v_bullet():        # tàu cao tốc
    col = (250, 252, 255)
    def d(c, blink, light):
        c.poly([(10, 100), (520, 100), (680, 150), (770, 230), (770, 262), (10, 262)], col, OL, 6)
        c.poly([(10, 200), (770, 200), (770, 225), (10, 225)], (40, 110, 220), None)
        c.poly([(10, 230), (770, 230), (770, 240), (10, 240)], (230, 60, 70), None)
        c.poly([(10, 100), (520, 100), (680, 150), (770, 230), (770, 262), (10, 262)], None, OL, 6)
        for k in range(5):
            c.rr(40 + k * 92, 125, 110 + k * 92, 170, 12, GLASS, OL, 4)
        c.poly([(560, 112), (660, 145), (700, 185), (575, 185)], GLASS, OL, 4)
        eyes(c, [(605, 152), (648, 160)], 14, blink)
        smile(c, 690, 210, 12)
        headlight(c, 760, 245)
    return 780, 300, [(90, 278, 22), (180, 278, 22), (470, 278, 22), (560, 278, 22), (690, 278, 22)], d


def v_metro():         # tàu điện ngầm
    col = SILVER
    def d(c, blink, light):
        c.rr(10, 60, 620, 268, 30, col, OL, 6)
        c.rr(10, 200, 620, 225, 0, (60, 175, 110), None)
        for x in (60, 250):
            c.rr(x, 90, x + 70, 260, 8, (180, 188, 200), OL, 4)
            c.ln([(x + 35, 92), (x + 35, 258)], OL, 3)
            c.rr(x + 8, 100, x + 30, 150, 4, GLASS, None); c.rr(x + 40, 100, x + 62, 150, 4, GLASS, None)
        for x in (150, 340):
            c.rr(x, 95, x + 80, 150, 10, GLASS, OL, 4)
        c.rr(10, 60, 620, 268, 30, None, OL, 6)
        c.rr(450, 80, 605, 165, 20, GLASS, OL, 5)
        eyes(c, [(505, 122), (550, 122)], 16, blink)
        smile(c, 528, 200, 13)
        headlight(c, 612, 240)
        c.rr(450, 40, 560, 62, 6, (60, 175, 110), OL, 3)
    return 630, 310, [(90, 284, 26), (200, 284, 26), (420, 284, 26), (540, 284, 26)], d


def v_cargo():         # tàu chở hàng
    col = (255, 190, 40)
    def d(c, blink, light):
        c.rr(10, 220, 520, 252, 6, (110, 80, 60), OL, 5)
        for (x0, cc) in [(20, (230, 70, 60)), (270, (60, 140, 230))]:
            c.rr(x0, 100, x0 + 230, 220, 6, cc, OL, 5)
            for k in range(1, 7):
                c.ln([(x0 + k * 33, 108), (x0 + k * 33, 212)], shade(cc, 0.75), 4)
        c.ln([(520, 236), (560, 236)], OL, 8)
        c.rr(560, 150, 760, 262, 18, col, OL, 5)
        cabin(c, 560, 70, 720, 262, col, blink)
    return 770, 300, [(60, 272, 26), (190, 272, 26), (340, 272, 26), (470, 272, 26), (620, 272, 26), (720, 272, 26)], d


def v_auto():          # tàu chở ô tô
    col = (60, 170, 230)
    def d(c, blink, light):
        c.rr(10, 70, 530, 252, 8, None, OL, 6)
        c.rr(10, 140, 530, 152, 3, (110, 120, 140), OL, 3)
        c.rr(10, 236, 530, 252, 3, (110, 120, 140), OL, 3)
        for x in (10, 140, 270, 400, 520):
            c.rr(x, 70, x + 10, 252, 2, (110, 120, 140), OL, 2)
        c.rr(10, 62, 530, 74, 3, (110, 120, 140), OL, 3)
        for k, cc in enumerate([(240, 80, 90), (255, 205, 40), (120, 200, 90), (180, 110, 230)]):
            mini_car(c, 30 + k * 125, 84, cc, 0.85)
        for k, cc in enumerate([(90, 160, 240), (255, 140, 60), (240, 120, 180), (250, 250, 250)]):
            mini_car(c, 30 + k * 125, 168, cc, 0.85)
        c.ln([(530, 236), (560, 236)], OL, 8)
        c.rr(560, 150, 760, 262, 18, col, OL, 5)
        cabin(c, 560, 70, 720, 262, col, blink)
    return 770, 300, [(60, 272, 26), (190, 272, 26), (340, 272, 26), (470, 272, 26), (620, 272, 26), (720, 272, 26)], d


def v_goong():         # xe goòng kiểm tra đường ray
    col = (255, 205, 40)
    def d(c, blink, light):
        c.rr(60, 80, 80, 210, 4, GREY, OL, 3)
        c.ln([(10, 70), (130, 90)], (110, 80, 60), 12)
        c.el(70, 82, 12, 12, (60, 60, 70), OL, 3)
        c.rr(10, 205, 420, 240, 8, (150, 100, 60), OL, 5)
        c.rr(100, 150, 230, 205, 8, (240, 80, 70), OL, 4)          # toolbox
        c.ln([(125, 150), (125, 130), (205, 130), (205, 150)], OL, 6)
        cabin(c, 250, 60, 410, 238, col, blink)
        c.rr(240, 52, 420, 70, 6, (240, 80, 70), OL, 4)
    return 430, 280, [(80, 250, 30), (340, 250, 30)], d


def v_mono():          # tàu một ray
    col = (70, 200, 190)
    def d(c, blink, light):
        c.rr(0, 262, 700, 320, 6, (190, 190, 195), OL, 5)
        c.rr(10, 60, 690, 250, 70, col, OL, 6)
        c.rr(10, 200, 690, 220, 0, (255, 255, 255), None)
        for k in range(4):
            c.rr(70 + k * 105, 100, 150 + k * 105, 160, 14, GLASS, OL, 4)
        c.rr(10, 60, 690, 250, 70, None, OL, 6)
        c.rr(520, 85, 660, 165, 30, GLASS, OL, 5)
        eyes(c, [(570, 125), (612, 125)], 15, blink)
        smile(c, 592, 200, 13)
        for x in (120, 560):
            c.rr(x, 248, x + 40, 266, 4, GREY, OL, 3)
    return 700, 330, [], d


def v_sleep():         # tàu ngủ đêm
    col = NAVY
    def d(c, blink, light):
        c.rr(10, 70, 530, 262, 22, col, OL, 6)
        c.rr(10, 70, 530, 92, 10, (70, 90, 170), OL, 4)
        for k in range(4):
            c.rr(30 + k * 125, 115, 130 + k * 125, 180, 12, LAMP, OL, 4)
            c.pie(80 + k * 125, 182, 30, 180, 360, (130, 170, 240))     # pillow / bunk
        c.el(470, 215, 26, 26, (255, 235, 140), None)
        c.el(482, 205, 22, 22, col, None)                               # moon
        for (x, y) in [(60, 225), (180, 240), (300, 222), (400, 236)]:
            c.poly(star_pts(x, y, 12), (255, 235, 140), None)
        c.ln([(530, 236), (560, 236)], OL, 8)
        cabin(c, 560, 80, 720, 262, (120, 90, 200), blink)
    return 730, 300, [(70, 274, 26), (200, 274, 26), (340, 274, 26), (470, 274, 26), (610, 274, 26)], d


B = dict(steam=v_steam, bullet=v_bullet, metro=v_metro, cargo=v_cargo, auto=v_auto, goong=v_goong, mono=v_mono, sleep=v_sleep)
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)

FRIENDS = [
    dict(kind='steam', name='TÀU HƠI NƯỚC', short='tàu hơi nước', job='phun khói và kêu tu tu', tag='PHUN KHÓI, KÊU TU TU',
         rgb=(225, 55, 60), land='GA TÀU HỎA', roof=(225, 70, 70), pitch=0.9,
         l0='Bíp bíp! Đến ga tàu hỏa rồi!', l1='Ơ, ai có ống khói cao kia nhỉ?',
         act='Tàu hơi nước phun khói phì phò, kêu tu tu! Xình xịch, xình xịch!',
         fl='Chờ tàu thì đứng sau vạch vàng nhé!', bye='Tu tu! Tớ chạy đây! Hẹn gặp lại!'),
    dict(kind='bullet', name='TÀU CAO TỐC', short='tàu cao tốc', job='chạy nhanh như gió', tag='CHẠY NHANH NHƯ GIÓ',
         rgb=(40, 110, 220), land='GA CAO TỐC', roof=(60, 130, 230), pitch=1.08,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai có cái mũi dài nhọn kia nhỉ?',
         act='Tàu cao tốc chạy nhanh như gió: vèo, vèo, vèo! Chở khách đi xa thật nhanh!',
         fl='Tớ chạy nhanh lắm, nhưng rất an toàn!', bye='Vèo! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='metro', name='TÀU ĐIỆN NGẦM', short='tàu điện ngầm', job='chạy dưới lòng đất', tag='CHẠY DƯỚI LÒNG ĐẤT',
         rgb=(50, 160, 100), land='GA TÀU ĐIỆN NGẦM', roof=(60, 175, 110), pitch=1.0,
         l0='Bíp bíp! Ồ, có cầu thang đi xuống!', l1='Ai sáng bạc có sọc xanh kia nhỉ?',
         act='Tàu điện ngầm chạy trong đường hầm dưới lòng đất. Một bạn, hai bạn, ba bạn lên tàu!',
         fl='Lên tàu nhớ nắm chặt tay bố mẹ nhé!', bye='Tớ chui vào hầm đây! Hẹn gặp lại!'),
    dict(kind='cargo', name='TÀU CHỞ HÀNG', short='tàu chở hàng', job='chở những thùng hàng to', tag='CHỞ THÙNG HÀNG TO',
         rgb=(230, 150, 20), land='KHO HÀNG', roof=(255, 170, 40), pitch=0.86,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ơ, ai chở thùng đỏ thùng xanh kia?',
         act='Tàu chở hàng chở những thùng hàng to: một thùng, hai thùng, ba thùng!',
         fl='Tớ chở hàng đi khắp đất nước đó!', bye='Tớ đi giao hàng đây! Hẹn gặp lại!'),
    dict(kind='auto', name='TÀU CHỞ Ô TÔ', short='tàu chở ô tô', job='chở các bạn ô tô đi xa', tag='CHỞ CÁC BẠN Ô TÔ',
         rgb=(50, 150, 220), land='BÃI Ô TÔ', roof=(70, 170, 235), pitch=0.98,
         l0='Bíp bíp! Ồ, nhiều ô tô quá!', l1='Ai chở các bạn ô tô hai tầng kia?',
         act='Tàu chở ô tô chở các bạn ô tô đi xa: một xe, hai xe, ba xe!',
         fl='Bíp có muốn lên tàu đi chơi không?', bye='Tạm biệt Bíp! Hẹn gặp lại!'),
    dict(kind='goong', name='XE GOÒNG', short='xe goòng', job='kiểm tra đường ray', tag='KIỂM TRA ĐƯỜNG RAY',
         rgb=(230, 160, 20), land='TRẠM SỬA ĐƯỜNG RAY', roof=(240, 80, 70), pitch=1.15,
         l0='Bíp bíp! Có tiếng cốc cốc!', l1='Ơ, ai nhỏ xíu có hộp đồ nghề kia?',
         act='Xe goòng đi kiểm tra đường ray. Cốc, cốc, cốc! Đường ray chắc chắn rồi!',
         fl='Các bạn nhỏ không được chơi gần đường ray nhé!', bye='Tớ đi kiểm tra tiếp đây! Hẹn gặp lại!'),
    dict(kind='mono', name='TÀU MỘT RAY', short='tàu một ray', job='chạy trên đường ray trên cao', tag='CHẠY TRÊN CAO',
         rgb=(40, 170, 160), land='GA TRÊN CAO', roof=(70, 200, 190), pitch=1.1,
         l0='Bíp bíp! Nhìn lên cao kìa!', l1='Ai màu xanh ngọc tròn tròn kia nhỉ?',
         act='Tàu một ray chạy trên đường ray trên cao. Nhìn thấy cả thành phố luôn!',
         fl='Ngồi trên tớ nhìn xuống thích lắm đó!', bye='Tớ bay lên cao đây! Hẹn gặp lại!'),
    dict(kind='sleep', name='TÀU NGỦ ĐÊM', short='tàu ngủ đêm', job='chở khách đi đêm, có giường ngủ', tag='CÓ GIƯỜNG NGỦ',
         rgb=(110, 80, 200), land='GA ĐÊM', roof=(80, 90, 180), pitch=0.94,
         l0='Bíp bíp! Trời tối dần rồi!', l1='Ai có cửa sổ sáng đèn vàng kia?',
         act='Tàu ngủ đêm có giường ngủ. Trời tối rồi, mọi người ngủ ngon nhé! Khò khò!',
         fl='Đi tàu đêm, bé ngủ thật ngoan nhé!', bye='Chúc ngủ ngon! Hẹn gặp lại!'),
]


# ---------------- station world ----------------
def make_station():
    rnd = random.Random(19)
    base = make_bg()
    SW = 3840
    c = Cv(SW, 420, 2)          # far hills + bridge + distant train
    for i in range(9):
        x = i * 480 + rnd.randint(-60, 60)
        c.el(x, 420, 420, 240 + rnd.randint(-40, 40), (140, 210, 120) if i % 2 else (115, 195, 105), None)
    for i in range(2):
        x0 = 600 + i * 1900
        c.rr(x0, 250, x0 + 700, 272, 4, (200, 120, 90), OL, 3)
        for k in range(5):
            c.arc(x0 + 70 + k * 140, 330, 70, 180, 360, (200, 120, 90), 10)
            c.rr(x0 + k * 140 - 4, 260, x0 + k * 140 + 10, 420, 2, (200, 120, 90), OL, 2)
        for k in range(4):
            c.rr(x0 + 120 + k * 95, 205, x0 + 205 + k * 95, 250, 10, [(240, 80, 80), (255, 205, 40), (90, 160, 240), (120, 200, 90)][k], OL, 3)
    hills = c.img()
    c = Cv(SW, 360, 2)          # near: station buildings, lamps, signals, trees
    x = 30; i = 0
    while x < SW - 420:
        m = i % 4
        if m == 0:
            col = rnd.choice([(255, 225, 160), (255, 200, 170), (210, 225, 255)])
            c.rr(x + 10, 170, x + 330, 362, 6, col, OL, 4)
            c.poly([(x - 10, 175), (x + 170, 80), (x + 350, 175)], (200, 80, 70), OL, 4)
            c.el(x + 170, 140, 26, 26, (255, 255, 255), OL, 3)
            c.ln([(x + 170, 140), (x + 170, 124)], OL, 3); c.ln([(x + 170, 140), (x + 182, 146)], OL, 3)
            for k in range(3):
                c.rr(x + 40 + k * 95, 215, x + 100 + k * 95, 290, 20, GLASS, OL, 3)
            c.rr(x + 140, 300, x + 200, 362, 6, (150, 100, 70), OL, 3)
            x += 380
        elif m == 1:
            g = rnd.choice([(60, 160, 70), (80, 180, 80)])
            c.rr(x + 40, 230, x + 62, 362, 6, (140, 95, 60), OL, 4)
            for (dx, dy, r) in [(51, 170, 62), (15, 210, 45), (88, 210, 45)]:
                c.el(x + dx, dy, r, r, g, OL, 4)
            x += 170
        elif m == 2:
            c.rr(x + 40, 150, x + 52, 362, 3, (70, 70, 80), OL, 3)
            c.rr(x + 20, 120, x + 72, 160, 10, LAMP, OL, 4)
            x += 120
        else:
            c.rr(x + 40, 150, x + 52, 362, 3, (70, 70, 80), OL, 3)
            c.rr(x + 22, 90, x + 70, 210, 14, (50, 50, 60), OL, 4)
            for k, cc in enumerate([(240, 70, 70), (255, 205, 40), (90, 200, 90)]):
                c.el(x + 46, 112 + k * 38, 14, 14, cc, OL, 2)
            x += 130
        i += 1
    trees = c.img()
    c = Cv(SW, 160, 2)          # sleepers + rail (scroll 1.0)
    for x in range(0, SW, 64):
        c.rr(x + 6, 76, x + 50, 94, 3, (120, 85, 60), OL, 2)
    c.rr(0, 70, SW, 82, 2, (170, 175, 185), OL, 3)
    for k in range(70):
        fx = rnd.randint(0, SW); fy = rnd.randint(30, 60)
        c.el(fx, fy, 6, 4, (130, 125, 120), None)
    for k in range(120):
        fx = rnd.randint(0, SW)
        c.ln([(fx, 158), (fx + 4, 140)], (80, 160, 60), 3)
    road = c.img()
    base.update(hills=hills, trees=trees, road=road)
    sky = base['sky']; d = ImageDraw.Draw(sky)
    d.rectangle([0, 770, W, 796], fill=(225, 225, 230))
    d.rectangle([0, 784, W, 792], fill=(255, 215, 50))
    d.rectangle([0, 796, W, 1010], fill=(165, 155, 145))
    d.rectangle([0, 1010, W, 1020], fill=(140, 130, 120))
    return base


R.BG.update(make_station())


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
    if name.startswith('kid'):
        k = int(name[3:])
        skin = [(255, 214, 170), (240, 190, 140), (255, 225, 190)][k % 3]
        hair = [(60, 40, 30), (30, 25, 25), (120, 70, 30)][k % 3]
        shirt = [(60, 150, 240), (255, 205, 40), (240, 90, 120)][k % 3]
        c.rr(40, 100, 120, 160, 24, shirt, OL, 4)
        c.el(80, 70, 40, 40, skin, OL, 4)
        c.pie(80, 66, 42, 180, 360, hair)
        eyes(c, [(66, 74), (94, 74)], 7, 0); c.arc(80, 84, 12, 25, 155, OL, 4)
    elif name.startswith('box'):
        cc = [(230, 70, 60), (60, 140, 230), (90, 190, 90)][int(name[3:])]
        c.rr(15, 40, 145, 130, 6, cc, OL, 5)
        for k in range(1, 5):
            c.ln([(15 + k * 26, 46), (15 + k * 26, 124)], shade(cc, 0.75), 4)
    elif name.startswith('car'):
        cc = [(240, 80, 90), (255, 205, 40), (120, 200, 90)][int(name[3:])]
        mini_car(c, 22, 50, cc, 1.05)
    elif name == 'smoke':
        for (dx, dy, r) in [(0, 0, 30), (26, -18, 26), (50, 2, 28)]:
            c.el(55 + dx, 90 + dy, r, r, (245, 245, 250), OL, 4)
    elif name == 'hammer':
        c.ln([(40, 140), (110, 50)], (150, 100, 60), 12)
        c.rr(80, 25, 150, 60, 6, (120, 125, 140), OL, 4)
    elif name == 'moon':
        c.el(80, 80, 60, 60, (255, 235, 140), OL, 5)
        c.el(105, 62, 50, 50, None, None) if False else None
    elif name == 'zzz':
        pass
    elif name == 'line':
        c.rr(5, 66, 155, 94, 6, (255, 215, 50), OL, 4)
    elif name == 'sign':
        c.rr(74, 70, 86, 158, 3, GREY, OL, 3)
        c.rr(10, 20, 150, 80, 12, (40, 110, 220), OL, 4)
    im = c.img(); _items[name] = im
    return im


def count_items(frame, ta, names, x0=1250, y=400, until=6.0):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((until - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 200; yy = y + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(names[k]), x, yy, p * 1.25)
        paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, yy - 130, p)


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


def action(frame, kind, ta, fx):
    if kind not in B: return False
    v = R.VEH[kind]
    top = GROUND - v.Hh
    if kind == 'steam':
        for k in range(5):
            p = ((ta * 0.7) + k / 5) % 1
            paste_scaled(frame, item('smoke'), fx + 450 + 40 * p, top + 10 - 300 * p, (0.5 + 0.9 * p) * clamp((1 - p) * 4))
        for k in range(3):
            snd_text(frame, 'TU TU!', fx + 300, top - 110, ta, 0.8 + 3.0 * k, (255, 255, 255))
        snd_text(frame, 'XÌNH XỊCH!', 1550, 300, ta, 4.0, (255, 215, 60))
        if ta > 6.2:
            p = back_out((ta - 6.2) / 0.5) * clamp((12 - ta) / 0.4)
            paste_scaled(frame, item('line'), 1600, 540, 2.2 * p)
            snd_text(frame, 'VẠCH VÀNG!', 1600, 420, ta, 6.4, (255, 215, 60))
        return True
    if kind == 'bullet':
        speed_lines(frame, ta, n=12)
        for k in range(3):
            snd_text(frame, 'VÈO!', 1300 + k * 220, 330, ta, 1.5 + 1.2 * k, [(255, 215, 60), (255, 255, 255), (120, 200, 255)][k])
        snd_text(frame, 'NHANH NHƯ GIÓ!', 1500, 300, ta, 6.5, (255, 255, 255))
        return True
    if kind == 'metro':
        d = ImageDraw.Draw(frame)
        a = clamp(ta / 0.6) * clamp((12 - ta) / 0.5)
        if a > 0:
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rectangle([0, 0, W, 300], fill=(90, 75, 60, int(200 * a)))
            for k in range(8):
                od.ellipse([120 + k * 240, 230, 160 + k * 240, 270], fill=(255, 225, 120, int(255 * a)))
            frame.paste(Image.alpha_composite(frame.convert('RGBA'), ov).convert('RGB'))
        count_items(frame, ta, ['kid0', 'kid1', 'kid2'], 1300, 450)
        snd_text(frame, 'DƯỚI LÒNG ĐẤT!', 1500, 420, ta, 6.5, (255, 215, 60))
        return True
    if kind == 'cargo':
        count_items(frame, ta, ['box0', 'box1', 'box2'], 1300, 420)
        snd_text(frame, 'THÙNG HÀNG TO!', 1500, 420, ta, 6.5, (255, 215, 60))
        return True
    if kind == 'auto':
        count_items(frame, ta, ['car0', 'car1', 'car2'], 1300, 420)
        snd_text(frame, 'LÊN TÀU NÀO!', 1500, 420, ta, 6.5, (255, 215, 60))
        return True
    if kind == 'goong':
        for k in range(3):
            tk = 0.8 + 1.2 * k
            if tk <= ta < tk + 1.2:
                tl = ta - tk
                ang = 50 * math.sin(math.pi * clamp(tl / 0.5))
                h = item('hammer').rotate(ang, resample=Image.BICUBIC)
                paste_scaled(frame, h, 1500, 860, 1.6)
                if 0.45 < tl < 0.9:
                    R.stars_burst(frame, 1460, 960, (tl - 0.45) * 2, n=6, r0=30, r1=110)
            snd_text(frame, 'CỐC!', 1400 + 160 * k, 640, ta, 1.2 + 1.2 * k, (255, 255, 255))
        snd_text(frame, 'CHẮC CHẮN RỒI!', 1500, 380, ta, 5.0, (255, 215, 60))
        return True
    if kind == 'mono':
        d = ImageDraw.Draw(frame)
        d.rectangle([1100, 470, W, 500], fill=(190, 190, 195), outline=OL, width=4)
        for x in (1250, 1550, 1850):
            d.rectangle([x - 18, 500, x + 18, 960], fill=(200, 200, 205), outline=OL, width=4)
        p = (ta / 5.0) % 1
        mx = 1100 + 900 * p
        d.rounded_rectangle([mx - 120, 395, mx + 120, 470], 30, fill=(70, 200, 190), outline=OL, width=4)
        for k in range(3):
            d.rounded_rectangle([mx - 95 + k * 65, 410, mx - 50 + k * 65, 440], 8, fill=GLASS)
        snd_text(frame, 'TRÊN CAO!', 1500, 300, ta, 1.0, (255, 215, 60))
        snd_text(frame, 'NHÌN XA QUÁ!', 1500, 300, ta, 6.5, (255, 255, 255))
        return True
    if kind == 'sleep':
        overlay(frame, NIGHT, 0.45 * clamp(ta / 0.8) * clamp((12 - ta) / 0.5))
        paste_scaled(frame, item('moon'), 1650, 220, 1.8 * back_out(ta / 0.6))
        rnd = random.Random(5)
        for k in range(14):
            x = rnd.uniform(1000, 1900); y = rnd.uniform(80, 420)
            tw = 0.7 + 0.3 * math.sin(ta * 4 + k)
            ImageDraw.Draw(frame).polygon(star_pts(x, y, 14 * tw), fill=(255, 235, 140))
        for k in range(3):
            tk = 2 + 1.2 * k
            if ta > tk:
                tl = (ta - tk) % 3.6
                paste_scaled(frame, text_img('Z', 70 + 20 * k, (255, 255, 255), OL, 8), fx + 600 + 60 * tl, top - 40 - 60 * tl,
                             clamp(tl / 0.3) * clamp((3.6 - tl) / 0.5))
        snd_text(frame, 'KHÒ KHÒ…', 1400, 520, ta, 6.5, (255, 255, 255))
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
    teaser='TẬP 19: BÍP ĐI GA TÀU HỎA!', title1='XE BÍP NHỎ', title2='ĐI GA TÀU HỎA',
    subtitle='Gặp tám bạn tàu hỏa ở nhà ga',
    preview_title='HÔM NAY BÍP ĐI GA TÀU!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ đi ga tàu hỏa. Các bạn đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Các bạn tàu hỏa đang chờ bé ở nhà ga đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ đi ga tàu hỏa!'), (6.0, 'N', 'Gặp tám bạn tàu hỏa ở nhà ga nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay Bíp đi ga tàu hỏa. Mình xem có những bạn tàu nào nhé!'),
                 (22, 'B', 'Hôm nay tớ đi ga tàu hỏa. Các bạn đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CÁC BẠN TÀU HỎA DIỄU HÀNH!', parade_voice='Các bạn tàu hỏa cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='TẤT CẢ CÁC BẠN Ở NHÀ GA!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A19',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Đi ga tàu hỏa • Tàu cao tốc • Tàu hơi nước', 'TẬP 19', ['steam', 'bullet'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

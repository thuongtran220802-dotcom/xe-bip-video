"""Tập 17: Xe Bíp đi công viên vui chơi – gặp các bạn xe và trò chơi trong công viên."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

GREY = (90, 90, 100); LGREY = (200, 205, 215)
CREAM = (255, 245, 225); POP = (255, 240, 190); CANDY = (255, 160, 205)
WATER = (110, 190, 245); WATERD = (70, 150, 220)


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


def stripes_roof(c, x0, y0, x1, h, n, c1, c2):
    w = (x1 - x0) / n
    for k in range(n):
        c.poly([(x0 + k * w, y0 + h), (x0 + (k + 0.5) * w, y0), (x0 + (k + 1) * w, y0 + h)], c1 if k % 2 else c2, None)
    c.rr(x0, y0 + h - 8, x1, y0 + h + 14, 6, c1, OL, 4)
    for k in range(n):
        c.pie(x0 + (k + 0.5) * w, y0 + h + 12, w / 2, 0, 180, c2 if k % 2 else c1)


def popkernel(c, x, y, s=1.0):
    for (dx, dy) in [(0, 0), (8, -6), (-8, -5), (2, -12)]:
        c.el(x + dx * s, y + dy * s, 9 * s, 8 * s, POP, None)
    c.el(x, y, 12 * s, 10 * s, None, (220, 180, 90), 2)


def candyfloss(c, x, y, col, s=1.0):
    c.ln([(x, y + 40 * s), (x, y + 110 * s)], (240, 230, 210), 7)
    for (dx, dy, r) in [(0, 0, 36), (-24, 12, 26), (24, 12, 26), (0, -20, 26)]:
        c.el(x + dx * s, y + dy * s, r * s, r * s, col, None)
    c.el(x, y, 44 * s, 42 * s, None, shade(col, 0.8), 3)


# ---------------- characters ----------------
def v_tram():          # xe điện tham quan
    col = (70, 170, 230)
    def d(c, blink, light):
        stripes_roof(c, 10, 40, 600, 40, 8, (255, 255, 255), (240, 80, 90))
        for x in (40, 300, 560):
            c.rr(x - 8, 95, x + 8, 190, 4, LGREY, OL, 3)
        c.rr(10, 180, 470, 262, 20, col, OL, 5)
        for k in range(3):
            c.rr(40 + k * 140, 150, 140 + k * 140, 190, 10, (255, 215, 60), OL, 4)
        cabin(c, 450, 90, 620, 262, col, blink)
    return 630, 310, [(110, 272, 36), (370, 272, 36), (560, 272, 36)], d


def v_mini():          # tàu hỏa mini
    col = (240, 70, 70)
    def d(c, blink, light):
        # wagon
        c.rr(10, 140, 250, 240, 14, (255, 205, 40), OL, 5)
        c.rr(10, 110, 250, 140, 8, (60, 150, 240), OL, 4)
        for x in (60, 130, 200):
            c.el(x, 106, 22, 22, (255, 214, 170), OL, 3)
        c.ln([(250, 210), (290, 210)], OL, 8)
        # loco
        c.rr(290, 130, 520, 250, 20, col, OL, 5)
        c.rr(470, 40, 520, 110, 8, OL, None)
        c.poly([(455, 40), (535, 40), (520, 70), (470, 70)], GREY, OL, 4)
        c.rr(290, 60, 440, 140, 16, (60, 150, 240), OL, 5)
        c.rr(305, 72, 425, 120, 12, GLASS, OL, 4)
        c.el(560, 200, 28, 28, (255, 215, 60), OL, 4)
        c.poly([(520, 230), (580, 252), (520, 252)], GREY, OL, 3)
        eyes(c, [(345, 96), (385, 96)], 14, blink)
        smile(c, 470, 200, 14)
    return 600, 300, [(70, 264, 32), (190, 264, 32), (340, 264, 36), (470, 264, 36)], d


def v_bump():          # xe điện đụng
    col = (255, 120, 190)
    def d(c, blink, light):
        c.ln([(150, 120), (150, 0)], OL, 8)
        c.el(150, 0, 10, 10, (255, 215, 60), OL, 3)
        c.el(220, 215, 215, 50, GREY, OL, 5)
        c.rr(30, 100, 410, 220, 60, col, OL, 6)
        c.rr(60, 70, 230, 150, 30, shade(col, 1.15), OL, 5)
        c.el(120, 150, 26, 26, (255, 214, 170), OL, 3)
        c.ln([(160, 140), (200, 125)], OL, 6)
        eyes(c, [(290, 140), (340, 140)], 18, blink)
        smile(c, 315, 190, 14)
        c.el(395, 160, 9, 12, (255, 245, 160), OL, 3)
    return 440, 280, [(110, 255, 22), (330, 255, 22)], d


def v_pop():           # xe bỏng ngô
    col = (240, 60, 60)
    def d(c, blink, light):
        stripes_roof(c, 20, 10, 340, 40, 5, (255, 255, 255), col)
        c.rr(40, 70, 320, 200, 10, (230, 245, 255), OL, 5)
        for k in range(16):
            popkernel(c, 70 + (k * 37) % 230, 190 - (k // 6) * 30 - (k % 3) * 8, 1.0)
        c.rr(20, 200, 340, 290, 14, col, OL, 5)
        c.rr(60, 220, 300, 270, 10, (255, 215, 60), OL, 4)
        c.poly(star_pts(180, 245, 22), (255, 255, 255), OL, 3)
        c.ln([(340, 230), (420, 200)], GREY, 8)
        cabin(c, 340, 140, 500, 300, (255, 205, 40), blink, glass=True)
    return 520, 340, [(100, 306, 32), (270, 306, 32), (440, 306, 32)], d


def v_swan():          # thuyền thiên nga
    col = (255, 255, 255)
    def d(c, blink, light):
        c.el(260, 330, 260, 40, WATER, None)
        c.poly([(40, 170), (420, 170), (390, 300), (80, 300)], col, OL, 6)
        c.poly([(40, 170), (0, 120), (60, 180)], col, OL, 5)
        for k in range(3):
            c.arc(150 + k * 50, 190, 60, 20, 160, (210, 220, 235), 5)
        c.rr(130, 140, 330, 175, 12, (255, 150, 190), OL, 4)
        # neck + head
        c.ln([(390, 230), (460, 150), (430, 60), (450, 20)], col, 46)
        c.ln([(390, 230), (460, 150), (430, 60), (450, 20)], OL, 4) if False else None
        c.el(460, 40, 48, 40, col, OL, 5)
        c.poly([(500, 40), (545, 55), (500, 66)], (255, 150, 40), OL, 4)
        eyes(c, [(462, 32)], 13, blink)
        c.el(445, 66, 12, 7, (255, 170, 190), None)
        for k in range(5):
            c.arc(60 + k * 100, 332, 30, 200, 340, WATERD, 5)
    return 560, 360, [], d


def v_pony():          # ngựa gỗ xoay
    col = (255, 205, 230)
    def d(c, blink, light):
        c.rr(180, 0, 196, 330, 6, (255, 215, 60), OL, 4)
        c.el(190, 345, 190, 26, (90, 170, 240), OL, 5)
        c.el(170, 175, 120, 62, col, OL, 6)
        for x in (90, 130, 210, 250):
            c.ln([(x, 220), (x + (10 if x < 170 else -10), 300)], col, 18)
            c.el(x + (10 if x < 170 else -10), 302, 13, 9, (240, 120, 160), OL, 3)
        c.ln([(270, 150), (320, 70)], col, 54)
        c.el(345, 70, 58, 40, col, OL, 6)
        c.el(392, 84, 16, 14, shade(col, 0.9), OL, 3)
        for k in range(5):
            c.el(285 - k * 10, 40 + k * 20, 20, 16, (180, 110, 220), OL, 3)
        c.el(60, 170, 26, 40, (180, 110, 220), OL, 4)
        c.rr(140, 105, 220, 125, 6, (255, 80, 110), OL, 3)
        eyes(c, [(350, 60)], 15, blink)
        c.arc(372, 70, 14, 20, 140, OL, 4)
        c.poly([(320, 40), (330, 10), (345, 38)], col, OL, 4)
    return 420, 372, [], d


def v_candy():         # xe kẹo bông
    col = (160, 110, 230)
    def d(c, blink, light):
        stripes_roof(c, 10, 10, 330, 40, 5, (255, 255, 255), CANDY)
        for k, cc in enumerate([CANDY, (150, 210, 255), (255, 230, 120)]):
            candyfloss(c, 70 + k * 100, 110, cc, 0.9)
        c.rr(20, 190, 330, 280, 14, col, OL, 5)
        c.el(175, 225, 70, 26, (230, 230, 240), OL, 4)
        c.ln([(330, 230), (380, 210)], GREY, 8)
        cabin(c, 360, 130, 520, 290, CANDY, blink)
    return 540, 330, [(90, 296, 32), (260, 296, 32), (460, 296, 32)], d


def v_coast():         # tàu lượn siêu tốc
    col = (60, 200, 140)
    def d(c, blink, light):
        c.rr(0, 300, 760, 318, 4, (230, 80, 80), OL, 4)
        for x in range(30, 760, 90):
            c.rr(x, 318, x + 14, 340, 3, (230, 80, 80), OL, 2)
        for k in range(2):
            x0 = 20 + k * 300
            c.rr(x0, 150, x0 + 260, 270, 34, (255, 205, 40) if k == 0 else (90, 150, 240), OL, 5)
            for j in range(2):
                c.el(x0 + 80 + j * 90, 140, 26, 26, (255, 214, 170), OL, 3)
                c.ln([(x0 + 60 + j * 90, 120), (x0 + 40 + j * 90, 80)], (255, 214, 170), 10)
            c.ln([(x0 + 260, 230), (x0 + 300, 230)], OL, 8)
        c.rr(620, 110, 760, 270, 40, col, OL, 6)
        c.poly([(700, 110), (770, 160), (760, 200)], shade(col, 1.15), OL, 4)
        eyes(c, [(665, 165), (710, 165)], 16, blink)
        smile(c, 690, 225, 13)
    return 780, 340, [(80, 290, 18), (220, 290, 18), (380, 290, 18), (520, 290, 18), (680, 290, 18)], d


B = dict(tram=v_tram, mini=v_mini, bump=v_bump, pop=v_pop, swan=v_swan, pony=v_pony, candy=v_candy, coast=v_coast)
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)

FRIENDS = [
    dict(kind='tram', name='XE ĐIỆN THAM QUAN', short='xe điện tham quan', job='chở khách đi tham quan', tag='CHỞ KHÁCH THAM QUAN',
         rgb=(60, 160, 225), land='CỔNG CÔNG VIÊN', roof=(240, 80, 90), pitch=0.95,
         l0='Bíp bíp! Đến công viên rồi!', l1='Ơ, ai có mái che sọc đỏ kia nhỉ?',
         act='Xe điện tham quan chở khách: một bạn, hai bạn, ba bạn lên xe!',
         fl='Lên xe nào! Mình đi xem công viên nhé!', bye='Tớ đi đón khách đây! Hẹn gặp lại!'),
    dict(kind='mini', name='TÀU HỎA MINI', short='tàu hỏa mini', job='chở các bạn nhỏ đi vòng quanh', tag='CHỞ BÉ ĐI VÒNG QUANH',
         rgb=(235, 70, 70), land='GA TÀU MINI', roof=(60, 150, 240), pitch=1.12,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai kêu tu tu nhỏ xíu kia nhỉ?',
         act='Tàu hỏa mini chở các bạn nhỏ đi vòng quanh công viên. Tu tu!',
         fl='Xình xịch, xình xịch! Vui quá đi!', bye='Tu tu! Tớ chạy tiếp đây! Hẹn gặp lại!'),
    dict(kind='bump', name='XE ĐIỆN ĐỤNG', short='xe điện đụng', job='chạy vòng vòng, đụng nhẹ bình bịch', tag='ĐỤNG BÌNH BỊCH',
         rgb=(240, 90, 170), land='SÂN XE ĐIỆN ĐỤNG', roof=(255, 120, 190), pitch=1.2,
         l0='Bíp bíp! Nghe vui quá!', l1='Ơ, ai tròn tròn có cột cao kia?',
         act='Xe điện đụng chạy vòng vòng, đụng nhẹ: bình! bịch! Có vành cao su êm lắm!',
         fl='Đụng nhẹ thôi nhé, không đau đâu!', bye='Bình bịch! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='pop', name='XE BỎNG NGÔ', short='xe bỏng ngô', job='nổ bỏng ngô thơm phức', tag='NỔ BỎNG NGÔ',
         rgb=(230, 60, 60), land='QUẦY BỎNG NGÔ', roof=(240, 70, 70), pitch=1.05,
         l0='Bíp bíp! Thơm quá!', l1='Ai có hộp kính đầy hạt trắng kia?',
         act='Xe bỏng ngô nổ bỏng ngô: lốp bốp! Một túi, hai túi, ba túi!',
         fl='Bỏng ngô thơm giòn, mời các bạn nhé!', bye='Lốp bốp! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='swan', name='THUYỀN THIÊN NGA', short='thuyền thiên nga', job='đi chầm chậm trên mặt hồ', tag='ĐI TRÊN MẶT HỒ',
         rgb=(70, 150, 220), land='HỒ THIÊN NGA', roof=(110, 190, 245), pitch=1.16,
         l0='Bíp bíp! Hồ nước xanh quá!', l1='Ơ, ai cổ dài trắng tinh kia nhỉ?',
         act='Thuyền thiên nga đi chầm chậm trên mặt hồ. Các bạn vịt con bơi theo: một, hai, ba!',
         fl='Ngồi thuyền phải mặc áo phao nhé!', bye='Tớ bơi tiếp đây! Hẹn gặp lại!'),
    dict(kind='pony', name='NGỰA GỖ', short='ngựa gỗ', job='xoay vòng vòng theo tiếng nhạc', tag='XOAY THEO TIẾNG NHẠC',
         rgb=(220, 90, 170), land='VÒNG QUAY NGỰA GỖ', roof=(180, 110, 220), pitch=1.1,
         l0='Bíp bíp! Có tiếng nhạc kìa!', l1='Ai có bờm tím xinh xinh kia nhỉ?',
         act='Ngựa gỗ quay vòng vòng theo tiếng nhạc. Lên, xuống, lên, xuống!',
         fl='Tớ xoay chầm chậm, các bạn ngồi chắc nhé!', bye='Tạm biệt! Hẹn gặp lại!'),
    dict(kind='candy', name='XE KẸO BÔNG', short='xe kẹo bông', job='làm kẹo bông xốp mềm', tag='LÀM KẸO BÔNG',
         rgb=(160, 100, 220), land='QUẦY KẸO BÔNG', roof=(255, 160, 205), pitch=1.14,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ơ, ai chở mây hồng kia nhỉ?',
         act='Xe kẹo bông làm kẹo bông: màu hồng, màu xanh, màu vàng!',
         fl='Ăn kẹo xong nhớ súc miệng nhé!', bye='Tớ đi làm kẹo tiếp đây! Hẹn gặp lại!'),
    dict(kind='coast', name='TÀU LƯỢN SIÊU TỐC', short='tàu lượn siêu tốc', job='lên thật cao rồi lao xuống vèo vèo', tag='LAO XUỐNG VÈO VÈO',
         rgb=(50, 180, 120), land='TÀU LƯỢN', roof=(60, 200, 140), pitch=0.88,
         l0='Bíp bíp! Ồ, đường ray cao quá!', l1='Ai dài dài chạy trên đường ray kia?',
         act='Tàu lượn siêu tốc lên thật cao, rồi lao xuống: vèo vèo! A a a!',
         fl='Ngồi tàu lượn phải thắt dây an toàn nhé!', bye='Vèo! Tạm biệt! Hẹn gặp lại!'),
]


# ---------------- park world ----------------
def make_park():
    rnd = random.Random(17)
    base = make_bg()
    SW = 3840
    c = Cv(SW, 420, 2)          # far: hills + ferris wheels + coaster track
    for i in range(9):
        x = i * 480 + rnd.randint(-60, 60)
        c.el(x, 420, 420, 240 + rnd.randint(-40, 40), (140, 210, 120) if i % 2 else (115, 195, 105), None)
    for i in range(2):
        x = 700 + i * 1900; cy = 200; r = 160
        c.ln([(x, cy), (x - 90, 420)], (230, 230, 240), 10); c.ln([(x, cy), (x + 90, 420)], (230, 230, 240), 10)
        c.el(x, cy, r, r, None, (240, 240, 250), 8)
        for a in range(8):
            ra = math.radians(a * 45)
            c.ln([(x, cy), (x + r * math.cos(ra), cy + r * math.sin(ra))], (240, 240, 250), 5)
            col = [RED, YELLOW, BLUE, GREEN, PINK, PURPLE, ORANGE, (90, 200, 220)][a]
            c.rr(x + r * math.cos(ra) - 20, cy + r * math.sin(ra) - 4, x + r * math.cos(ra) + 20, cy + r * math.sin(ra) + 30, 8, col, OL, 3)
        c.el(x, cy, 20, 20, (255, 215, 60), OL, 3)
    pts = [(1500 + k * 10, 300 - 140 * math.sin(k / 18) ** 2) for k in range(70)]
    c.ln(pts, (230, 80, 80), 10)
    for (x, y) in pts[::8]:
        c.ln([(x, y), (x, 420)], (230, 80, 80), 4)
    hills = c.img()
    c = Cv(SW, 360, 2)          # near: tents, trees, booths, bunting
    x = 30; i = 0
    while x < SW - 360:
        m = i % 3
        if m == 0:
            cols = rnd.choice([((240, 70, 80), (255, 255, 255)), ((60, 140, 230), (255, 230, 120)), ((150, 90, 210), (255, 255, 255))])
            c.rr(x + 20, 220, x + 240, 362, 4, cols[1], OL, 4)
            for k in range(5):
                c.rr(x + 20 + k * 44, 220, x + 42 + k * 44, 362, 0, cols[0], None)
            c.rr(x + 20, 220, x + 240, 362, 4, None, OL, 4)
            c.poly([(x, 225), (x + 130, 110), (x + 260, 225)], cols[0], OL, 4)
            c.poly([(x + 130, 110), (x + 130, 70), (x + 165, 84), (x + 130, 96)], (255, 215, 60), OL, 3)
            c.rr(x + 100, 290, x + 160, 362, 20, OL, None)
            x += 300
        elif m == 1:
            g = rnd.choice([(60, 160, 70), (80, 180, 80)])
            c.rr(x + 40, 230, x + 62, 362, 6, (140, 95, 60), OL, 4)
            for (dx, dy, r) in [(51, 170, 62), (15, 210, 45), (88, 210, 45)]:
                c.el(x + dx, dy, r, r, g, OL, 4)
            x += 170
        else:
            for k in range(3):
                bx = x + 30 + k * 40; col = rnd.choice([RED, YELLOW, BLUE, PINK, GREEN])
                c.ln([(bx, 362), (bx + 10 * (k - 1), 200)], OL, 2)
                c.el(bx + 10 * (k - 1), 170 - k * 10, 26, 32, col, OL, 3)
            x += 160
        i += 1
    for k in range(0, SW, 120):
        c.ln([(k, 40), (k + 60, 70), (k + 120, 40)], (120, 100, 120), 3)
        c.poly([(k + 50, 62), (k + 70, 62), (k + 60, 92)], [RED, YELLOW, BLUE, GREEN][(k // 120) % 4], OL, 2)
    trees = c.img()
    base.update(hills=hills, trees=trees)
    sky = base['sky']; d = ImageDraw.Draw(sky)
    d.rectangle([0, 770, W, 798], fill=(240, 220, 190))
    d.rectangle([0, 798, W, 1010], fill=(215, 170, 130))
    d.rectangle([0, 1010, W, 1020], fill=(190, 145, 105))
    return base


R.BG.update(make_park())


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
    elif name == 'popbag':
        for k in range(7):
            popkernel(c, 45 + (k * 23) % 70, 40 - (k % 2) * 10, 1.1)
        c.poly([(35, 50), (125, 50), (110, 150), (50, 150)], (255, 255, 255), OL, 5)
        for k in range(3):
            c.poly([(48 + k * 26, 50), (60 + k * 26, 50), (62 + k * 24, 150), (54 + k * 24, 150)], (240, 60, 60), None)
    elif name == 'kernel':
        popkernel(c, 80, 80, 2.5)
    elif name.startswith('floss'):
        col = [CANDY, (150, 210, 255), (255, 230, 120)][int(name[5:])]
        candyfloss(c, 80, 55, col, 1.1)
    elif name == 'duck':
        c.el(75, 105, 50, 32, (255, 220, 60), OL, 4)
        c.el(108, 68, 28, 26, (255, 220, 60), OL, 4)
        c.poly([(130, 66), (155, 74), (130, 82)], (255, 140, 40), OL, 3)
        eyes(c, [(112, 62)], 7, 0)
    elif name == 'note':
        c.el(55, 120, 22, 17, (180, 110, 220), OL, 4)
        c.ln([(75, 118), (75, 30)], OL, 6)
        c.poly([(75, 30), (120, 46), (120, 64), (75, 50)], OL, None)
    elif name == 'smoke':
        for (dx, dy, r) in [(0, 0, 30), (26, -18, 26), (50, 2, 28)]:
            c.el(55 + dx, 90 + dy, r, r, (245, 245, 250), OL, 4)
    elif name == 'cart':
        c.rr(20, 60, 140, 120, 24, (255, 205, 40), OL, 5)
        c.el(60, 55, 18, 18, (255, 214, 170), OL, 3); c.el(100, 55, 18, 18, (240, 190, 140), OL, 3)
        c.el(50, 125, 12, 12, OL, None); c.el(110, 125, 12, 12, OL, None)
    elif name == 'vest':
        c.rr(30, 30, 130, 140, 26, (255, 130, 30), OL, 5)
        c.poly([(60, 30), (80, 70), (100, 30)], (255, 255, 255), OL, 4)
        c.rr(34, 80, 126, 96, 4, (255, 255, 255), None)
    elif name == 'belt':
        c.rr(10, 60, 150, 100, 14, (60, 140, 230), OL, 5)
        c.rr(60, 50, 100, 110, 8, LGREY, OL, 4)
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


def show_tip(frame, ta, name, x, y, t0=6.3):
    if ta < t0: return
    p = back_out((ta - t0) / 0.5) * clamp((12 - ta) / 0.4)
    paste_scaled(frame, item(name), x, y + 8 * math.sin(ta * 3), 1.6 * p)


def action(frame, kind, ta, fx):
    if kind not in B: return False
    v = R.VEH[kind]
    top = GROUND - v.Hh
    if kind == 'tram':
        count_items(frame, ta, ['kid0', 'kid1', 'kid2'], 1280)
        snd_text(frame, 'LÊN XE NÀO!', 1500, 380, ta, 6.5, (255, 215, 60))
        return True
    if kind == 'mini':
        for k in range(4):
            p = ((ta * 0.8) + k / 4) % 1
            paste_scaled(frame, item('smoke'), fx + 500 + 30 * p, top + 30 - 260 * p, (0.5 + 0.6 * p) * clamp((1 - p) * 4))
        for k in range(2):
            snd_text(frame, 'TU TU!', fx + 420, top - 80, ta, 1.0 + 3.2 * k, (255, 255, 255))
        snd_text(frame, 'XÌNH XỊCH!', 1500, 360, ta, 6.6, (255, 215, 60))
        return True
    if kind == 'bump':
        for k in range(2):
            ph = (ta % 2.0) / 2.0
            dx = 180 * (1 - abs(math.sin(math.pi * ph)))
            x = 1600 + (-1 if k == 0 else 1) * (40 + dx)
            paste_scaled(frame, item('cart') if k == 0 else item('cart'), x, 560, 1.3)
            if ta < 9 and ph > 0.42 and ph < 0.62:
                R.stars_burst(frame, 1600, 560, (ph - 0.42) * 4, n=6, r0=40, r1=120)
        for k in range(3):
            snd_text(frame, 'BÌNH! BỊCH!', 1600, 360, ta, 0.8 + 3.2 * k, (255, 120, 190))
        return True
    if kind == 'pop':
        if ta < 6.5:
            rnd = random.Random(int(ta * 8))
            for k in range(10):
                p = ((ta * 1.6) + k / 10) % 1
                x = fx + 60 + (k * 53) % 240 + 60 * p * (1 if k % 2 else -1)
                paste_scaled(frame, item('kernel'), x, top + 120 - 240 * p + 300 * p * p, 0.35)
        count_items(frame, ta, ['popbag', 'popbag', 'popbag'], 1330, 360, until=6.2)
        for k in range(2):
            snd_text(frame, 'LỐP BỐP!', fx + 200, top - 90, ta, 0.4 + 3 * k, (255, 215, 60))
        snd_text(frame, 'THƠM QUÁ!', 1550, 380, ta, 6.6, (255, 255, 255))
        return True
    if kind == 'swan':
        d = ImageDraw.Draw(frame)
        d.ellipse([1150, 860, 1900, 1000], fill=WATER, outline=WATERD, width=5)
        for k in range(3):
            tk = 1.5 + 1.0 * k
            if ta < tk: continue
            p = back_out((ta - tk) / 0.5)
            x = 1300 + k * 190 + 20 * math.sin(ta * 2 + k)
            paste_scaled(frame, item('duck'), x, 900, 0.9 * p)
            if ta < 6:
                paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, 780, p)
        show_tip(frame, ta, 'vest', 1560, 450)
        snd_text(frame, 'ÁO PHAO!', 1560, 300, ta, 6.6, (255, 215, 60))
        return True
    if kind == 'pony':
        for k in range(5):
            p = ((ta * 0.3) + k / 5) % 1
            paste_scaled(frame, item('note'), 1250 + k * 130 + 40 * math.sin(ta + k), 800 - 500 * p,
                         0.9 * clamp(min(p * 6, (1 - p) * 4)))
        snd_text(frame, 'LÊN… XUỐNG…', 1550, 300, ta, 2.0, (255, 255, 255))
        snd_text(frame, 'VÒNG VÒNG!', 1550, 300, ta, 7.0, (255, 215, 60))
        return True
    if kind == 'candy':
        count_items(frame, ta, ['floss0', 'floss1', 'floss2'], 1300, 380)
        snd_text(frame, 'NGỌT QUÁ!', 1500, 360, ta, 6.6, (255, 120, 190))
        return True
    if kind == 'coast':
        d = ImageDraw.Draw(frame)
        pts = [(1150 + k * 12, 820 - 420 * math.sin(math.pi * k / 60) ** 2) for k in range(61)]
        d.line(pts, fill=(230, 80, 80), width=12)
        for (x, y) in pts[::6]:
            d.line([(x, y), (x, 880)], fill=(230, 80, 80), width=5)
        p = (ta / 4.0) % 1
        i = int(p * 60)
        x, y = pts[i]
        paste_scaled(frame, item('cart'), x, y - 50, 1.0)
        for k in range(2):
            snd_text(frame, 'VÈO VÈO!', 1500, 300, ta, 2.0 + 4 * k, (255, 215, 60))
        show_tip(frame, ta, 'belt', fx + 400, top - 120, 6.4)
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
    teaser='TẬP 17: BÍP ĐI CÔNG VIÊN!', title1='XE BÍP NHỎ', title2='ĐI CÔNG VIÊN',
    subtitle='Gặp các bạn xe ở công viên vui chơi',
    preview_title='HÔM NAY BÍP ĐI CÔNG VIÊN!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ đi công viên. Các bạn đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Công viên vui chơi đang chờ bé đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ đi công viên!'), (6.0, 'N', 'Gặp các bạn xe ở công viên vui chơi nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay Bíp đi công viên. Mình xem có những trò gì nhé!'),
                 (22, 'B', 'Hôm nay tớ đi công viên. Các bạn đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CÁC BẠN CÔNG VIÊN DIỄU HÀNH!', parade_voice='Các bạn ở công viên cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='TẤT CẢ CÁC BẠN Ở CÔNG VIÊN!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A17',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Đi công viên • Tàu lượn • Xe điện đụng', 'TẬP 17', ['bump', 'coast'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

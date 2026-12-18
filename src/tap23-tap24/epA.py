"""Tập 23: Xe Bíp nhỏ đi chơi ban đêm – gặp các bạn xe làm việc buổi tối."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

GREY = (90, 90, 100); GOLD = (255, 205, 50); MOON = (255, 240, 170)
NIGHT0 = (18, 24, 70); NIGHT1 = (60, 60, 130)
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
    c.rr(x0, y0 + 80, x1 + 40, bottom, 18, col, OL, 5)
    cabin(c, x0, y0, x1, bottom, col, blink)
    headlight(c, x1 + 34, bottom - 40)


def fish_shape(c, x, y, s, col):
    c.poly([(x - 60 * s, y), (x - 95 * s, y - 28 * s), (x - 95 * s, y + 28 * s)], col, OL, 3)
    c.el(x, y, 62 * s, 32 * s, col, OL, 4)
    c.el(x + 30 * s, y - 6 * s, 7 * s, 7 * s, (255, 255, 255), OL, 2)
    c.arc(x + 40 * s, y + 6 * s, 10 * s, 20, 120, OL, 3)


# ---------------- characters ----------------
def v_lamp():          # xe sửa đèn đường
    col = (255, 175, 40)
    def d(c, blink, light):
        c.ln([(150, 270), (300, 90)], OL, 26); c.ln([(150, 270), (300, 90)], (190, 195, 210), 16)
        c.rr(240, 30, 400, 100, 12, (240, 70, 60), OL, 5)
        c.rr(255, 15, 385, 35, 6, (200, 50, 50), OL, 3)
        c.el(320, 0 + 8, 18, 10, (255, 245, 160), OL, 3)
        c.rr(120, 245, 190, 262, 4, GREY, OL, 3)
        c.rr(10, 260, 545, 335, 8, col, OL, 5)
        for k in range(5):
            c.poly([(40 + k * 100, 335), (80 + k * 100, 335), (110 + k * 100, 260), (70 + k * 100, 260)], (45, 45, 55), None)
        c.rr(10, 260, 545, 335, 8, None, OL, 5)
        c.ln([(545, 320), (560, 320)], OL, 8)
        front(c, 560, 170, 720, col, blink, 362)
        c.rr(610, 152, 680, 172, 6, (255, 140, 40), OL, 3)
    return 770, 400, [(90, 372, 28), (220, 372, 28), (470, 372, 28), (650, 372, 28)], d


def v_paver():         # xe trải nhựa đường (xe lu nhỏ)
    col = (250, 205, 40)
    def d(c, blink, light):
        c.rr(60, 60, 110, 130, 8, (80, 80, 90), OL, 4)
        for k in range(3):
            c.el(85 + k * 18, 40 - k * 18, 18 + k * 6, 14 + k * 4, (200, 200, 210), None)
        c.rr(20, 120, 560, 290, 26, col, OL, 6)
        c.rr(20, 230, 560, 250, 2, (60, 60, 70), None)
        c.rr(20, 120, 560, 290, 26, None, OL, 6)
        c.rr(330, 40, 540, 200, 24, col, OL, 5)
        c.rr(355, 58, 520, 130, 16, GLASS, OL, 4)
        eyes(c, [(415, 95), (462, 95)], 15, blink)
        smile(c, 438, 165, 12)
        c.rr(400, 20, 470, 42, 8, (255, 140, 40), OL, 4)
        c.rr(-0, 300, 160, 330, 4, (60, 60, 70), OL, 4)
        c.rr(560, 230, 760, 370, 60, (150, 150, 165), OL, 6)
        c.rr(585, 255, 735, 345, 40, (175, 175, 190), None)
        c.ln([(560, 250), (540, 250)], OL, 10)
        headlight(c, 555, 150)
    return 770, 380, [(120, 330, 48), (380, 330, 48)], d


def v_nbus():          # xe buýt đêm
    col = (60, 110, 210)
    def d(c, blink, light):
        c.rr(10, 50, 790, 320, 40, col, OL, 6)
        c.rr(10, 235, 790, 258, 2, (255, 205, 50), None)
        for k in range(5):
            x = 40 + k * 110
            c.rr(x, 85, x + 90, 175, 14, (255, 230, 140), OL, 4)
        c.rr(10, 50, 790, 320, 40, None, OL, 6)
        c.rr(610, 75, 775, 185, 26, GLASS, OL, 5)
        eyes(c, [(665, 125), (715, 125)], 16, blink)
        smile(c, 690, 220, 13)
        c.rr(250, 20, 520, 55, 10, (40, 40, 60), OL, 4)
        headlight(c, 782, 280)
        c.poly(star_pts(300, 37, 12), GOLD, None, 0)
        c.el(470, 37, 11, 11, MOON, None)
    return 800, 365, [(150, 330, 35), (640, 330, 35)], d


def v_fish():          # xe đông lạnh chở cá
    col = (90, 195, 220)
    def d(c, blink, light):
        c.rr(10, 70, 540, 320, 20, (240, 250, 255), OL, 6)
        c.rr(10, 70, 540, 110, 2, col, None)
        c.rr(10, 70, 540, 320, 20, None, OL, 6)
        fish_shape(c, 190, 210, 1.15, (255, 140, 60))
        fish_shape(c, 380, 230, 0.85, (120, 160, 240))
        for k in range(3):
            c.poly(star_pts(80 + k * 200, 90, 12, n=6, inner=0.5), (255, 255, 255), OL, 2)
        front(c, 555, 130, 715, col, blink, 340)
    return 770, 380, [(110, 352, 28), (440, 352, 28), (650, 352, 28)], d


def v_cont():          # xe container
    col = (225, 60, 60)
    def d(c, blink, light):
        c.rr(10, 60, 580, 300, 6, (40, 150, 110), OL, 6)
        for k in range(12):
            c.ln([(40 + k * 45, 75), (40 + k * 45, 285)], shade((40, 150, 110), 0.75), 6)
        c.rr(10, 60, 580, 300, 6, None, OL, 6)
        c.rr(10, 300, 600, 330, 4, (70, 70, 80), OL, 4)
        front(c, 600, 120, 760, col, blink, 345)
        c.rr(630, 100, 660, 125, 4, (120, 120, 130), OL, 3)
    return 810, 385, [(80, 355, 30), (160, 355, 30), (480, 355, 30), (700, 355, 30)], d


def v_star():          # xe ngắm sao
    col = (120, 80, 200)
    def d(c, blink, light):
        c.pie(270, 120, 110, 180, 360, (70, 60, 140))
        c.arc(270, 120, 110, 180, 360, OL, 5)
        c.ln([(270, 100), (370, -0 + 30)], OL, 30); c.ln([(270, 100), (370, 30)], (230, 230, 245), 20)
        c.el(370, 30, 16, 16, (120, 200, 255), OL, 3)
        for (x, y) in [(220, 60), (300, 75), (250, 95)]:
            c.poly(star_pts(x, y, 11), GOLD, None, 0)
        c.rr(10, 120, 530, 330, 30, col, OL, 6)
        for k in range(4):
            c.poly(star_pts(80 + k * 120, 230, 26), GOLD, OL, 3)
        c.rr(10, 120, 530, 330, 30, None, OL, 6)
        front(c, 545, 140, 705, col, blink, 340)
        c.el(705 - 60, 140, 22, 22, MOON, OL, 3); c.el(705 - 52, 134, 18, 18, col, None)
    return 760, 385, [(110, 355, 30), (420, 355, 30), (640, 355, 30)], d


def v_line():          # xe kẻ vạch đường
    col = (245, 245, 250)
    def d(c, blink, light):
        c.rr(40, 120, 200, 260, 14, (240, 90, 50), OL, 5)
        c.rr(40, 160, 200, 180, 2, (255, 255, 255), None)
        c.rr(40, 120, 200, 260, 14, None, OL, 5)
        c.rr(220, 140, 420, 260, 14, (200, 200, 210), OL, 5)
        c.el(320, 200, 40, 40, (255, 255, 255), OL, 4); c.el(320, 200, 14, 14, (200, 200, 210), OL, 3)
        c.rr(10, 260, 545, 320, 10, (90, 90, 105), OL, 5)
        c.rr(60, 320, 110, 345, 4, OL, None)
        c.rr(20, 345, 150, 356, 3, (255, 255, 255), None)
        front(c, 560, 150, 720, (240, 90, 50), blink, 345)
    return 770, 385, [(240, 355, 30), (470, 355, 30), (650, 355, 30)], d


def v_story():         # xe kể chuyện
    col = (240, 120, 170)
    def d(c, blink, light):
        c.poly([(150, 90), (270, 70), (270, 150), (150, 170)], (255, 250, 235), OL, 5)
        c.poly([(270, 70), (390, 90), (390, 170), (270, 150)], (255, 250, 235), OL, 5)
        for k in range(3):
            c.ln([(170, 105 + k * 18), (250, 92 + k * 18)], (180, 170, 200), 4)
            c.ln([(290, 92 + k * 18), (370, 105 + k * 18)], (180, 170, 200), 4)
        c.rr(10, 160, 520, 335, 26, col, OL, 6)
        c.rr(50, 195, 370, 290, 16, (255, 240, 200), OL, 4)
        for k, cc in enumerate([(230, 60, 70), (70, 160, 240), (90, 190, 90), (255, 205, 50), (180, 110, 230)]):
            c.rr(75 + k * 56, 215, 115 + k * 56, 285, 4, cc, OL, 3)
        front(c, 535, 140, 695, col, blink, 335)
        c.poly(star_pts(450, 230, 26), GOLD, OL, 3)
    return 745, 380, [(100, 350, 30), (400, 350, 30), (630, 350, 30)], d


B = dict(lamp=v_lamp, paver=v_paver, nbus=v_nbus, fish=v_fish, cont=v_cont, star=v_star, line=v_line, story=v_story)
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)


def F(kind, name, short, job, tag, rgb, land, roof, pitch, l0, l1, act, fl, bye):
    return dict(kind=kind, name=name, short=short, job=job, tag=tag, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l1, act=act, fl=fl, bye=bye)


FRIENDS = [
    F('lamp', 'XE SỬA ĐÈN ĐƯỜNG', 'xe sửa đèn đường', 'thắp sáng đèn đường', 'SỬA ĐÈN ĐƯỜNG', (245, 165, 30),
      'ĐƯỜNG LÀNG', (240, 150, 50), 0.92,
      'Bíp bíp! Ồ, trời tối rồi!', 'Ai có cái giỏ cao cao kia nhỉ?',
      'Xe sửa đèn đường thắp sáng đèn: một ngọn, hai ngọn, ba ngọn đèn!',
      'Trời tối, bé đi đường phải có người lớn dắt tay nhé!', 'Đèn sáng rồi! Hẹn gặp lại!'),
    F('paver', 'XE TRẢI NHỰA', 'xe trải nhựa', 'làm đường mới phẳng lì', 'LÀM ĐƯỜNG MỚI', (235, 185, 30),
      'CÔNG TRƯỜNG ĐÊM', (250, 190, 40), 0.84,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai có cái trục lăn to kia?',
      'Xe trải nhựa làm đường mới. Lăn, lăn, lăn! Đường phẳng lì rồi!',
      'Nhựa đường nóng lắm, bé đứng thật xa nhé!', 'Tớ đi làm đường tiếp đây! Hẹn gặp lại!'),
    F('nbus', 'XE BUÝT ĐÊM', 'xe buýt đêm', 'đưa mọi người về nhà', 'ĐƯA MỌI NGƯỜI VỀ NHÀ', (100, 160, 250),
      'TRẠM XE BUÝT', (70, 120, 220), 0.98,
      'Bíp bíp! Ồ, đèn sáng trưng kìa!', 'Ai có nhiều cửa sổ vàng kia nhỉ?',
      'Xe buýt đêm đưa mọi người về nhà: một bạn, hai bạn, ba bạn!',
      'Lên xe buýt, bé ngồi ngay ngắn nhé!', 'Tớ chạy tiếp đây! Hẹn gặp lại!'),
    F('fish', 'XE CHỞ CÁ', 'xe chở cá', 'mang cá tươi ra chợ', 'CHỞ CÁ TƯƠI', (60, 170, 210),
      'CẢNG CÁ', (60, 150, 200), 1.06,
      'Bíp bíp! Ồ, gió biển mát quá!', 'Ai có hình con cá to kia nhỉ?',
      'Xe chở cá chở cá tươi ra chợ sớm: một con, hai con, ba con cá!',
      'Bé ăn cá cho thông minh nhé!', 'Tớ đi ra chợ đây! Hẹn gặp lại!'),
    F('cont', 'XE CONTAINER', 'xe công-te-nơ', 'chở thùng hàng thật to', 'CHỞ THÙNG HÀNG TO', (40, 150, 110),
      'BẾN CẢNG', (40, 150, 110), 0.82,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai có cái thùng xanh dài kia?',
      'Xe công-te-nơ chở hàng đi xa: một thùng, hai thùng, ba thùng!',
      'Xe to có điểm mù, bé đừng chơi gần xe nhé!', 'Tớ đi đường xa đây! Hẹn gặp lại!'),
    F('star', 'XE NGẮM SAO', 'xe ngắm sao', 'nhìn những vì sao lấp lánh', 'NGẮM SAO', (180, 140, 250),
      'ĐỒI NGẮM SAO', (120, 80, 200), 1.12,
      'Bíp bíp! Ồ, nhiều sao quá!', 'Ai có cái ống nhòm dài kia nhỉ?',
      'Xe ngắm sao nhìn lên trời. Đếm sao nào: một ngôi, hai ngôi, ba ngôi sao!',
      'Bé nhìn kìa, ông trăng tròn sáng quá!', 'Lấp lánh! Hẹn gặp lại!'),
    F('line', 'XE KẺ VẠCH', 'xe kẻ vạch', 'sơn vạch trắng trên đường', 'KẺ VẠCH TRẮNG', (240, 90, 50),
      'NGÃ TƯ', (240, 100, 60), 0.95,
      'Bíp bíp! Ồ, đường vắng quá!', 'Ai có thùng sơn trắng kia nhỉ?',
      'Xe kẻ vạch sơn vạch trắng trên đường: một vạch, hai vạch, ba vạch!',
      'Qua đường, bé đi trên vạch và nắm tay người lớn nhé!', 'Tớ kẻ tiếp đây! Hẹn gặp lại!'),
    F('story', 'XE KỂ CHUYỆN', 'xe kể chuyện', 'đọc truyện cổ tích cho bé', 'KỂ CHUYỆN CỔ TÍCH', (235, 100, 160),
      'THƯ VIỆN', (230, 110, 160), 1.18,
      'Bíp bíp! Ồ, sắp đến giờ ngủ rồi!', 'Ai có quyển sách to trên nóc kia?',
      'Xe kể chuyện mở sách ra: một quyển, hai quyển, ba quyển sách!',
      'Nghe chuyện xong, bé đi ngủ sớm nhé!', 'Ngày xửa ngày xưa… Chúc ngủ ngon!'),
]


# ---------------- night world ----------------
def make_night():
    rnd = random.Random(23)
    base = R.make_bg() if hasattr(R, 'make_bg') else make_bg()
    sky = Image.new('RGB', (W, H)); d = ImageDraw.Draw(sky)
    for y in range(780):
        t = y / 780
        d.line([(0, y), (W, y)], fill=tuple(int(NIGHT0[i] + (NIGHT1[i] - NIGHT0[i]) * t) for i in range(3)))
    for _ in range(90):
        x = rnd.uniform(0, W); y = rnd.uniform(10, 520); r = rnd.choice([2, 2, 3, 4])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 230))
    c = Cv(320, 320, 2)
    c.el(160, 160, 150, 150, (255, 245, 190) + (0,), None) if False else None
    c.el(160, 160, 110, 110, MOON, (230, 200, 110), 6)
    for (x, y, r) in [(120, 130, 18), (190, 190, 24), (180, 110, 12)]:
        c.el(x, y, r, r, (240, 220, 150), None)
    moon = c.img()
    glow = Image.new('RGBA', (420, 420), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for k in range(10):
        r = 200 - k * 8
        gd.ellipse([210 - r, 210 - r, 210 + r, 210 + r], fill=(255, 245, 190, 10))
    sky.paste(glow, (1490, -100), glow)
    sky.paste(moon, (1540, -50), moon)
    d.rectangle([0, 770, W, 795], fill=(150, 150, 165))
    d.rectangle([0, 790, W, 798], fill=(115, 115, 130))
    d.rectangle([0, 798, W, 1010], fill=(70, 72, 88))
    d.rectangle([0, 1010, W, 1020], fill=(210, 210, 215))
    d.rectangle([0, 1020, W, H], fill=(55, 120, 70))
    base['sky'] = sky
    SW = 3840
    c = Cv(SW, 360, 2)
    for i in range(6):
        x = 200 + i * 640 + rnd.randint(-80, 80); y = rnd.randint(150, 280)
        for (dx, dy, r) in [(0, 0, 50), (50, -20, 58), (100, 0, 48)]:
            c.el(x + dx, y + dy, r * 1.2, r * 0.8, (90, 95, 150), None)
    base['clouds'] = c.img()
    c = Cv(SW, 420, 2)
    for i in range(9):
        x = i * 480 + rnd.randint(-60, 60)
        c.el(x, 420, 420, 240 + rnd.randint(-40, 40), (40, 70, 90) if i % 2 else (35, 60, 85), None)
    base['hills'] = c.img()
    c = Cv(SW, 360, 2)
    x = 30; i = 0
    while x < SW - 420:
        m = i % 3
        if m == 0:
            col = rnd.choice([(90, 80, 140), (70, 90, 140), (110, 80, 120), (80, 100, 120)])
            hgt = rnd.randint(170, 300)
            c.rr(x, 362 - hgt, x + 230, 362, 6, col, OL, 4)
            for r_ in range((hgt - 40) // 60):
                for q in range(3):
                    lit = rnd.random() < 0.65
                    c.rr(x + 25 + q * 70, 362 - hgt + 25 + r_ * 60, x + 65 + q * 70, 362 - hgt + 60 + r_ * 60, 5,
                         (255, 220, 110) if lit else (50, 50, 80), OL, 2)
            x += 270
        elif m == 1:
            c.rr(x + 40, 150, x + 52, 362, 3, (60, 60, 75), OL, 3)
            c.rr(x + 20, 120, x + 72, 160, 10, (255, 225, 120), OL, 4)
            x += 120
        else:
            c.rr(x + 60, 250, x + 80, 362, 4, (90, 60, 40), OL, 3)
            c.el(x + 70, 210, 70, 80, (30, 90, 60), OL, 4)
            x += 160
        i += 1
    base['trees'] = c.img()
    return base


R.BG.update(make_night())
_world0 = R.world
_glow = None


def night_world(off, t, *a, **k):
    f = _world0(off, t, *a, **k)
    d = ImageDraw.Draw(f)
    rnd = random.Random(5)
    for n in range(14):
        x = rnd.uniform(0, W); y = rnd.uniform(40, 480); ph = rnd.uniform(0, 6)
        s = 6 + 6 * (0.5 + 0.5 * math.sin(t * 3 + ph))
        d.polygon(star_pts(x, y, s), fill=(255, 245, 180))
    for n in range(10):
        x0 = rnd.uniform(0, W); ph = rnd.uniform(0, 6)
        x = (x0 - off * 0.4 + 40 * math.sin(t * 0.8 + ph)) % (W + 40) - 20
        y = 700 + 60 * math.sin(t * 1.1 + ph * 2)
        a = 0.5 + 0.5 * math.sin(t * 4 + ph)
        r = 5 + 3 * a
        d.ellipse([x - r, y - r, x + r, y + r], fill=(int(200 + 55 * a), 255, int(120 + 60 * a)))
    return f


R.world = night_world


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
    if name == 'bulb':
        for a in range(8):
            ang = math.radians(a * 45)
            c.ln([(80 + 52 * math.cos(ang), 70 + 52 * math.sin(ang)), (80 + 72 * math.cos(ang), 70 + 72 * math.sin(ang))], (255, 230, 100), 6)
        c.el(80, 70, 40, 42, (255, 235, 120), OL, 5)
        c.rr(62, 105, 98, 140, 6, (150, 150, 165), OL, 4)
    elif name == 'cone':
        c.poly([(80, 15), (120, 130), (40, 130)], (255, 130, 40), OL, 5)
        c.poly([(68, 55), (92, 55), (100, 80), (60, 80)], (255, 255, 255), None)
        c.rr(25, 128, 135, 145, 4, (255, 130, 40), OL, 4)
    elif name.startswith('kid'):
        k = int(name[3:])
        cc = [(230, 60, 70), (70, 160, 240), (90, 190, 90)][k]
        c.rr(40, 90, 120, 155, 20, cc, OL, 5)
        c.el(80, 60, 38, 38, (255, 215, 180), OL, 5)
        c.pie(80, 55, 40, 180, 360, (70, 50, 40)) if k != 1 else c.pie(80, 55, 40, 170, 370, (60, 40, 30))
        c.el(67, 64, 5, 6, OL, None); c.el(93, 64, 5, 6, OL, None)
        c.arc(80, 72, 10, 20, 160, OL, 4)
    elif name.startswith('fish'):
        cc = [(255, 140, 60), (120, 160, 240), (250, 200, 60)][int(name[4:])]
        fish_shape(c, 90, 80, 0.95, cc)
    elif name.startswith('box'):
        cc = [(230, 60, 60), (60, 140, 230), (250, 190, 40)][int(name[3:])]
        c.rr(15, 40, 145, 125, 4, cc, OL, 5)
        for k in range(5):
            c.ln([(35 + k * 22, 50), (35 + k * 22, 115)], shade(cc, 0.75), 5)
        c.rr(15, 40, 145, 125, 4, None, OL, 5)
    elif name == 'star':
        c.poly(star_pts(80, 84, 66), GOLD, OL, 5)
        c.el(62, 82, 6, 7, OL, None); c.el(98, 82, 6, 7, OL, None)
        c.arc(80, 94, 10, 20, 160, OL, 4)
    elif name == 'dash':
        c.rr(10, 62, 150, 98, 8, (255, 255, 255), OL, 5)
    elif name.startswith('book'):
        cc = [(230, 60, 70), (70, 160, 240), (90, 190, 90)][int(name[4:])]
        c.rr(25, 25, 135, 140, 8, cc, OL, 5)
        c.rr(40, 25, 50, 140, 2, shade(cc, 0.7), None)
        c.poly(star_pts(90, 80, 26), GOLD, OL, 3)
        c.rr(25, 25, 135, 140, 8, None, OL, 5)
    elif name == 'moon':
        c.el(80, 80, 62, 62, MOON, (230, 200, 110), 5)
        c.el(105, 62, 52, 52, (0, 0, 0, 0), None) if False else None
        c.el(62, 78, 7, 4, OL, None); c.el(98, 78, 7, 4, OL, None)
        c.arc(80, 92, 14, 20, 160, OL, 4)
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


SAY = {'lamp': ('SÁNG RỒI!', 'LẤP LÁNH!'), 'paver': ('LĂN LĂN LĂN!', 'PHẲNG LÌ!'), 'nbus': ('VỀ NHÀ THÔI!', 'NGỒI NGAY NGẮN!'),
       'fish': ('CÁ TƯƠI!', 'RA CHỢ SỚM!'), 'cont': ('TO QUÁ!', 'ĐI ĐƯỜNG XA!'), 'star': ('LẤP LÁNH!', 'SAO BĂNG!'),
       'line': ('VẠCH TRẮNG!', 'AN TOÀN!'), 'story': ('NGÀY XỬA NGÀY XƯA…', 'CHÚC NGỦ NGON!')}
ITEMS = {'lamp': ['bulb'] * 3, 'paver': ['cone'] * 3, 'nbus': ['kid0', 'kid1', 'kid2'], 'fish': ['fish0', 'fish1', 'fish2'],
         'cont': ['box0', 'box1', 'box2'], 'star': ['star'] * 3, 'line': ['dash'] * 3, 'story': ['book0', 'book1', 'book2']}


def action(frame, kind, ta, fx):
    if kind not in B: return False
    count_items(frame, ta, ITEMS[kind], 1300, 420)
    if kind == 'star' and ta > 6.2:
        tl = ta - 6.2
        if tl < 1.6:
            x = 1900 - 700 * tl; y = 120 + 260 * tl
            d = ImageDraw.Draw(frame)
            d.line([(x, y), (x + 220, y - 80)], fill=(255, 250, 200), width=8)
            paste_scaled(frame, item('star'), x, y, 0.6)
        if ta > 8.2:
            p = back_out((ta - 8.2) / 0.5) * clamp((12 - ta) / 0.4)
            paste_scaled(frame, item('moon'), 1500, 420, 1.6 * p)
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
    teaser='TẬP 23: BÍP ĐI CHƠI BAN ĐÊM!', title1='XE BÍP NHỎ', title2='ĐI CHƠI BAN ĐÊM',
    subtitle='Gặp tám bạn xe làm việc buổi tối',
    preview_title='HÔM NAY BÍP ĐI BAN ĐÊM!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Trời tối rồi! Các bạn đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Bật đèn, xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Trời tối rồi! Các bạn xe vẫn đang làm việc đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ đi chơi ban đêm!'), (6.0, 'N', 'Gặp tám bạn xe làm việc buổi tối nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Ông trăng lên cao, sao lấp lánh! Mình xem các bạn xe làm gì ban đêm nhé!'),
                 (22, 'B', 'Trời tối rồi! Các bạn đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Bật đèn, xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CÁC BẠN XE BAN ĐÊM DIỄU HÀNH!', parade_voice='Các bạn xe ban đêm cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='CHÚC CÁC BẠN NGỦ NGON!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A23',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Đi chơi ban đêm • Xe ngắm sao • Xe buýt đêm', 'TẬP 23', ['star', 'nbus'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

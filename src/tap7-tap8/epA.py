"""Tập 7: Xe Bíp đi biển – học tiếng kêu của các bạn ở biển."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

SEA = (70, 175, 235); SEA2 = (40, 140, 215)
PAD = GROUND - 770   # boats float on the sea line (screen y 770)
TEAL = (50, 165, 160)


def water(c, L, y):
    c.rr(-10, y, L + 10, y + 40, 0, SEA, None)
    for x in range(0, L + 40, 46):
        c.el(x, y + 2, 26, 12, SEA, None)
        c.arc(x, y + 12, 22, 200, 340, (255, 255, 255), 5)


# ---------------- characters ----------------
def v_sail():
    def d(c, blink, light):
        c.rr(198, 22, 212, 236, 4, (150, 98, 55), OL, 4)
        c.poly([(212, 22), (262, 34), (212, 48)], PINK, OL, 4)
        c.poly([(220, 40), (220, 218), (380, 218)], (255, 255, 255), OL, 5)
        c.poly([(190, 70), (190, 218), (70, 218)], YELLOW, OL, 5)
        c.poly([(15, 226), (410, 226), (355, 292), (70, 292)], (230, 80, 70), OL, 5)
        c.rr(40, 236, 385, 246, 0, (255, 255, 255), None)
        eyes(c, [(250, 262), (292, 262)], 14, blink)
        smile(c, 271, 288, 10)
        water(c, 420, 284)
    return 420, 300 + PAD, [], d


def v_speed():
    def d(c, blink, light):
        c.rr(0, 160, 34, 236, 8, (150, 150, 165), OL, 4)
        c.poly([(210, 182), (290, 118), (318, 118), (300, 184)], GLASS, OL, 5)
        c.poly([(20, 184), (440, 178), (395, 262), (52, 262)], YELLOW, OL, 5)
        c.rr(50, 200, 400, 212, 0, RED, None)
        eyes(c, [(330, 224), (372, 222)], 15, blink)
        smile(c, 352, 252, 10)
        water(c, 440, 254)
    return 450, 275 + PAD, [], d


def v_ship():
    def d(c, blink, light):
        c.rr(262, 36, 330, 116, 6, RED, OL, 5)
        c.rr(262, 36, 330, 58, 6, (55, 50, 65), OL, 5)
        c.rr(140, 106, 480, 214, 14, WHITE, OL, 5)
        for x in range(185, 460, 62):
            c.el(x, 152, 20, 20, GLASS, OL, 4)
        c.poly([(10, 206), (632, 206), (578, 302), (62, 302)], (45, 80, 160), OL, 5)
        c.rr(30, 222, 612, 236, 0, (255, 255, 255), None)
        eyes(c, [(480, 258), (524, 258)], 16, blink)
        smile(c, 502, 288, 11)
        water(c, 640, 292)
    return 640, 310 + PAD, [], d


def v_heli():
    gr = GREEN
    def d(c, blink, light):
        c.rr(272, 44, 292, 72, 4, (90, 90, 100), OL, 3)
        c.rr(60, 30, 510, 46, 7, (90, 90, 100), OL, 4)
        c.rr(10, 134, 160, 164, 12, gr)
        c.poly([(10, 86), (48, 138), (10, 150)], gr, OL, 4)
        c.el(26, 96, 30, 9, (150, 150, 165), OL, 3)
        c.ln([(190, 236), (190, 264)], OL, 8); c.ln([(380, 236), (380, 264)], OL, 8)
        c.ln([(150, 266), (420, 266)], OL, 9)
        c.el(290, 160, 165, 95, gr)
        c.rr(330, 92, 432, 160, 30, GLASS, OL, 4)
        eyes(c, [(352, 198), (396, 196)], 15, blink)
        smile(c, 374, 230, 11)
    return 520, 275, [], d


def v_sub():
    pu = PURPLE
    def d(c, blink, light):
        c.ln([(300, 66), (300, 22), (336, 22)], OL, 9)
        c.ln([(300, 66), (300, 22), (336, 22)], (150, 150, 165), 5)
        c.rr(210, 60, 340, 132, 20, pu)
        c.poly([(28, 150), (0, 112), (0, 240), (28, 220)], shade(pu, 0.8), OL, 4)
        c.el(290, 190, 262, 88, pu)
        for x in (150, 230, 310):
            c.el(x, 180, 24, 24, GLASS, OL, 4)
        eyes(c, [(430, 168), (474, 166)], 16, blink)
        smile(c, 452, 202, 11)
        c.rr(-10, 206, 570, 300, 0, SEA, None)
        for x in range(0, 600, 46):
            c.el(x, 208, 26, 12, SEA, None)
            c.arc(x, 218, 22, 200, 340, (255, 255, 255), 5)
    return 560, 290 + PAD, [], d


def v_fish():
    def d(c, blink, light):
        c.ln([(150, 206), (150, 50)], (150, 98, 55), 10)
        c.ln([(150, 56), (40, 150)], (150, 98, 55), 7)
        for k in range(5):
            c.ln([(40 + 22 * k, 150 - 19 * k), (52 + 22 * k, 205)], (90, 80, 100), 3)
        c.rr(318, 106, 452, 206, 12, WHITE, OL, 5)
        c.rr(338, 124, 432, 166, 10, GLASS, OL, 4)
        c.rr(410, 70, 430, 108, 4, RED, OL, 3)
        c.poly([(10, 200), (512, 200), (470, 282), (52, 282)], TEAL, OL, 5)
        c.rr(40, 214, 480, 226, 0, YELLOW, None)
        eyes(c, [(380, 246), (422, 246)], 14, blink)
        smile(c, 401, 272, 10)
        water(c, 520, 274)
    return 520, 290 + PAD, [], d


def v_balloon():
    def d(c, blink, light):
        for x0, x1 in ((140, 150), (220, 210)):
            c.ln([(x0, 325), (x1, 386)], (110, 80, 60), 4)
        c.el(180, 170, 165, 170, RED)
        c.el(180, 170, 105, 170, YELLOW)
        c.el(180, 170, 45, 170, RED)
        c.poly([(70, 290), (290, 290), (225, 336), (135, 336)], BLUE, OL, 5)
        c.rr(118, 382, 242, 456, 12, BROWN, OL, 5)
        c.ln([(124, 404), (236, 404)], shade(BROWN, 0.7), 4)
        c.el(180, 175, 75, 50, (255, 245, 225), None)
        eyes(c, [(152, 170), (208, 170)], 18, blink)
        smile(c, 180, 208, 16)
    return 360, 460, [], d


BUILDERS.update(sail=v_sail, speed=v_speed, ship=v_ship, heli=v_heli, sub=v_sub, fish=v_fish, balloon=v_balloon)
for k in ('sail', 'speed', 'ship', 'heli', 'sub', 'fish', 'balloon'):
    R.VEH[k] = Veh(k)

LIGHT_BLUE = (60, 170, 230)
FRIENDS = [
    dict(kind='sail', name='THUYỀN BUỒM', short='thuyền buồm', snd='phần phật', tag='PHẦN PHẬT!', rgb=(230, 80, 70),
         land='BẾN THUYỀN', roof=(230, 80, 70), boat=True, pitch=1.08,
         l0='Bíp bíp! Biển đây rồi! Đẹp quá!', l1='Ơ, ai có cánh buồm trắng thế kia?',
         act='Gió thổi buồm kêu phần phật, thuyền lướt trên sóng!',
         fl='Gió thổi là tớ đi được rồi!', bye='Tớ ra khơi đây! Hẹn gặp lại!'),
    dict(kind='speed', name='CA NÔ', short='ca nô', snd='vù vù', tag='VÙ VÙ!', rgb=YELLOW,
         land='BÃI TẮM', roof=(240, 150, 40), boat=True, pitch=1.15,
         l0='Bíp bíp! Đi dọc bờ biển nào!', l1='Ai chạy nhanh thế nhỉ?',
         act='Ca nô chạy vù vù, nước bắn tung tóe!',
         fl='Tớ chạy nhanh nhất trên biển đó!', bye='Vù vù! Tớ chạy đây! Hẹn gặp lại!'),
    dict(kind='ship', name='TÀU THỦY', short='tàu thủy', snd='tu tu', tag='TU TU!', rgb=LIGHT_BLUE,
         land='BẾN CẢNG', roof=(45, 80, 160), boat=True, pitch=0.82,
         l0='Bíp bíp! Đến bến cảng rồi!', l1='Ơ, ai to thật to kia nhỉ?',
         act='Tàu thủy kéo còi tu tu, chở mọi người đi xa!',
         fl='Tớ chở được rất nhiều người đó!', bye='Tu tu! Tớ đi đây! Hẹn gặp lại!'),
    dict(kind='heli', name='TRỰC THĂNG', short='trực thăng', snd='phạch phạch', tag='PHẠCH PHẠCH!', rgb=GREEN,
         land='TRẠM CỨU HỘ', roof=(230, 70, 80), pitch=0.95,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai có cánh quạt trên đầu thế?',
         act='Trực thăng quay cánh quạt phạch phạch phạch!',
         fl='Tớ bay lên cao để ngắm biển đó!', bye='Tớ bay đây! Hẹn gặp lại!'),
    dict(kind='sub', name='TÀU NGẦM', short='tàu ngầm', snd='ục ục', tag='ỤC ỤC!', rgb=PURPLE,
         land='THỦY CUNG', roof=(60, 150, 200), boat=True, pitch=0.9,
         l0='Bíp bíp! Biển xanh quá!', l1='Ơ, ai đang trốn dưới nước kia?',
         act='Tàu ngầm lặn xuống biển, bong bóng nổi lên ục ục!',
         fl='Dưới biển có nhiều cá xinh lắm!', bye='Tớ lặn xuống đây! Hẹn gặp lại!'),
    dict(kind='ice', name='XE KEM', short='xe kem', snd='kính coong', tag='KÍNH COONG!', rgb=PINK,
         land='TIỆM KEM', roof=(255, 110, 170), pitch=1.14,
         l0='Bíp bíp! Trời nắng quá!', l1='Ơ, tiếng chuông kính coong ở đâu thế?',
         act='Xe kem kêu kính coong, bán kem mát lạnh!',
         fl='Đi biển ăn kem là vui nhất!', bye='Tớ đi bán kem đây! Hẹn gặp lại!'),
    dict(kind='fish', name='THUYỀN ĐÁNH CÁ', short='thuyền đánh cá', snd='tạch tạch', tag='TẠCH TẠCH!', rgb=TEAL,
         land='LÀNG CHÀI', roof=(150, 98, 55), boat=True, pitch=0.92,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai đang thả lưới kia nhỉ?',
         act='Thuyền đánh cá kêu tạch tạch, kéo lưới đầy cá!',
         fl='Một, hai, ba, bốn con cá!', bye='Tớ về bến đây! Hẹn gặp lại!'),
    dict(kind='balloon', name='KHINH KHÍ CẦU', short='khinh khí cầu', snd='phừng phừng', tag='PHỪNG PHỪNG!', rgb=RED,
         land='ĐỒI CÁT', roof=(240, 160, 40), pitch=1.02,
         l0='Bíp bíp! Lên đồi cát nào!', l1='Ai tròn tròn to to thế kia?',
         act='Khinh khí cầu phun lửa phừng phừng để bay lên cao!',
         fl='Tớ bay cao ngắm cả bãi biển!', bye='Tớ bay lên đây! Hẹn gặp lại!'),
]


# ---------------- beach world ----------------
def make_beach():
    rnd = random.Random(17)
    sky = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(sky)
    for y in range(H):
        if y < 560:
            t = y / 560; c = (int(110 + 110 * t), int(195 + 45 * t), 255)
        elif y < 770:
            t = (y - 560) / 210; c = (int(110 - 60 * t), int(205 - 55 * t), int(245 - 25 * t))
        else:
            c = (0, 0, 0)
        d.line([(0, y), (W, y)], fill=c)
    for k in range(40):
        x = rnd.randint(0, W); y = rnd.randint(575, 760)
        d.arc([x - 30, y - 8, x + 30, y + 8], 200, 340, fill=(220, 245, 255), width=3)
    c = Cv(360, 360, 2)
    for i in range(12):
        a = math.radians(i * 30)
        c.poly([(180 + 95 * math.cos(a - 0.12), 180 + 95 * math.sin(a - 0.12)),
                (180 + 165 * math.cos(a), 180 + 165 * math.sin(a)),
                (180 + 95 * math.cos(a + 0.12), 180 + 95 * math.sin(a + 0.12))], (255, 220, 80), None)
    c.el(180, 180, 100, 100, (255, 215, 60), (240, 170, 40), 6)
    sun = c.img(); sky.paste(sun, (1560, -60), sun)
    d.rectangle([0, 770, W, 798], fill=(245, 222, 165))
    d.rectangle([0, 798, W, 1010], fill=(95, 95, 110))
    d.rectangle([0, 1010, W, 1020], fill=(230, 230, 230))
    d.rectangle([0, 1020, W, H], fill=(245, 222, 165))
    SW = 3840
    c = Cv(SW, 360, 2)
    for i in range(7):
        x = 150 + i * 540 + rnd.randint(-80, 80); y = rnd.randint(70, 230)
        for (dx, dy, r) in [(0, 0, 60), (55, -25, 70), (115, 0, 58), (55, 20, 55)]:
            c.el(x + dx, y + dy, r * 1.15, r, (255, 255, 255), None)
    clouds = c.img()
    c = Cv(SW, 420, 2)          # far islands on the horizon (y 370 → horizon at local 190)
    for i in range(5):
        x = 300 + i * 780 + rnd.randint(-100, 100)
        c.pie(x, 192, rnd.randint(110, 190), 180, 360, (95, 170, 130))
        c.pie(x + 90, 192, 90, 180, 360, (80, 155, 120))
    hills = c.img()
    c = Cv(SW, 360, 2)          # palms, umbrellas, sandcastles on the shore (bottom = 790)
    x = 60; i = 0
    while x < SW - 200:
        m = i % 3
        if m == 0:
            c.poly([(x + 40, 360), (x + 62, 360), (x + 70, 200), (x + 58, 120), (x + 48, 200)], (160, 110, 60), OL, 4)
            for a in (-150, -110, -70, -30, 10):
                aa = math.radians(a)
                c.poly([(x + 58, 120), (x + 58 + 95 * math.cos(aa) - 18, 120 + 95 * math.sin(aa) + 40),
                        (x + 58 + 110 * math.cos(aa), 120 + 110 * math.sin(aa) + 30)], (60, 165, 75), OL, 4)
            c.el(x + 50, 132, 12, 12, (150, 98, 55), OL, 3); c.el(x + 68, 136, 12, 12, (150, 98, 55), OL, 3)
            x += 260
        elif m == 1:
            col = rnd.choice([RED, BLUE, PINK, GREEN])
            c.ln([(x + 60, 360), (x + 60, 250)], OL, 6)
            c.pie(x + 60, 262, 80, 180, 360, col)
            c.pie(x + 60, 262, 80, 225, 270, (255, 255, 255))
            c.pie(x + 60, 262, 80, 315, 360, (255, 255, 255))
            c.arc(x + 60, 262, 80, 180, 360, OL, 4)
            x += 230
        else:
            sc = (235, 200, 120)
            c.rr(x, 300, x + 110, 360, 4, sc, OL, 4)
            c.rr(x + 25, 262, x + 85, 302, 4, sc, OL, 4)
            c.poly([(x + 55, 228), (x + 55, 262), (x + 80, 245)], RED, OL, 3)
            c.ln([(x + 55, 228), (x + 55, 262)], OL, 3)
            x += 250
        i += 1
    trees = c.img()
    c = Cv(SW, 160, 2)
    for x in range(0, SW, 240):
        c.rr(x, 2, x + 130, 16, 6, (255, 255, 255), None)
    for k in range(40):
        fx = rnd.randint(0, SW); fy = rnd.randint(140, 152)
        if k % 2:
            c.poly(star_pts(fx, fy, 12), (255, 140, 90), OL, 2)
        else:
            c.pie(fx, fy + 6, 12, 180, 360, (255, 200, 210)); c.arc(fx, fy + 6, 12, 180, 360, OL, 2)
    road = c.img()
    return dict(sky=sky, clouds=clouds, hills=hills, trees=trees, road=road)


R.BG.update(make_beach())


# ---------------- actions ----------------
def fishy(d, x, y, col, s=1.0, flip=False):
    sgn = -1 if flip else 1
    d.ellipse([x - 26 * s, y - 15 * s, x + 26 * s, y + 15 * s], fill=col, outline=OL, width=3)
    d.polygon([(x - sgn * 22 * s, y), (x - sgn * 44 * s, y - 15 * s), (x - sgn * 44 * s, y + 15 * s)], fill=col, outline=OL)
    d.ellipse([x + sgn * 10 * s - 4, y - 7 * s - 4, x + sgn * 10 * s + 4, y - 7 * s + 4], fill=OL)


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255)):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, text_img(s, 80, col, OL, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def action(frame, kind, ta, fx):
    d = ImageDraw.Draw(frame)
    v = R.VEH[kind]
    top = GROUND - v.Hh
    if kind == 'sail':
        for k in range(7):
            p = ((ta * 0.45) + k / 7) % 1
            x = 300 + 1600 * p; y = 520 + 40 * k % 200
            d.arc([x - 70, y - 20, x + 70, y + 20], 200, 340, fill=(255, 255, 255), width=6)
            d.arc([x + 40, y - 35, x + 90, y + 5], 270, 90, fill=(255, 255, 255), width=5)
        for k in range(3):
            snd_text(frame, 'PHẦN PHẬT!', fx + 300, top + 20, ta, 1 + 3.2 * k)
        return True
    if kind == 'speed':
        rnd = random.Random(int(ta * 20))
        for k in range(40):
            p = rnd.random()
            x = fx - 20 - 260 * p; y = 760 - 120 * math.sin(p * math.pi) * rnd.uniform(0.4, 1.1)
            r = rnd.uniform(5, 13)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 250, 255), outline=(90, 170, 230))
        for j in range(4):
            yy = top + 220 + 22 * j
            d.line([(fx - 380 - 30 * j, yy), (fx - 60, yy)], fill=(255, 255, 255), width=6)
        for k in range(3):
            snd_text(frame, 'VÙ VÙ!', fx + 330, top + 70, ta, 1 + 3.2 * k)
        return True
    if kind == 'ship':
        cx, cy = fx + 296, top + 30
        for k in range(6):
            p = ((ta * 0.35) + k / 6) % 1
            r = 22 + 46 * p
            x = cx + 160 * p + 12 * math.sin(ta * 2 + k); y = cy - 330 * p
            g = int(215 + 35 * p)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(g, g, g), outline=(170, 170, 180), width=3)
        for k in range(3):
            snd_text(frame, 'TU TU!', fx + 560, top + 10, ta, 1 + 3.2 * k, (255, 215, 60))
        return True
    if kind == 'heli':
        cx, cy = fx + 285, top + 38
        w = 250 * abs(math.cos(ta * 25))
        ov = Image.new('RGBA', (600, 60), (0, 0, 0, 0))
        ImageDraw.Draw(ov).ellipse([0, 10, 600, 50], fill=(200, 200, 210, 120))
        frame.paste(ov, (int(cx - 300), int(cy - 30)), ov)
        d.rectangle([cx - w, cy - 6, cx + w, cy + 6], fill=(90, 90, 100))
        for k in range(10):
            p = ((ta * 0.8) + k / 10) % 1
            x = cx + (k - 5) * 70 * (0.6 + p); y = GROUND - 10 - 30 * p
            d.line([(x, y), (x + (k - 5) * 10, y - 8)], fill=(255, 255, 255), width=5)
        for k in range(3):
            snd_text(frame, 'PHẠCH PHẠCH!', fx + 300, top - 40, ta, 1 + 3.2 * k)
        return True
    if kind == 'sub':
        for k in range(14):
            p = ((ta * 0.4) + k / 14) % 1
            x = fx + 300 + 40 * math.sin(k * 2.1 + ta * 3) + (k % 3) * 60 - 60; y = 770 - 360 * p
            r = 8 + 10 * p
            d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 245, 255), outline=(90, 170, 230), width=3)
        for k in range(4):
            x = 1500 + ((ta * 70 + k * 120) % 420); y = 620 + 40 * k
            fishy(d, x, y, [ORANGE, YELLOW, PINK, GREEN][k], 1.0)
        for k in range(3):
            snd_text(frame, 'ỤC ỤC!', fx + 470, top + 60, ta, 1 + 3.2 * k)
        return True
    if kind == 'ice':
        R._old_ice(frame, kind, ta, fx)
        for k in range(3):
            snd_text(frame, 'KÍNH COONG!', fx + 380, top - 40, ta, 1 + 3.2 * k, (255, 215, 60))
        return True
    if kind == 'fish':
        cols = [ORANGE, YELLOW, PINK, BLUE]
        for k in range(4):
            tk = 1.5 + 1.0 * k
            if ta < tk: continue
            p = back_out((ta - tk) / 0.5)
            x = 1010 + k * 150; y = 470 - 90 * p + 10 * math.sin(ta * 5 + k)
            fishy(d, x, y, cols[k], 1.7)
            n = text_img(str(k + 1), 76, (255, 215, 60), OL, 8)
            paste_scaled(frame, n, x, y - 85, p)
        snd_text(frame, 'TẠCH TẠCH!', fx + 380, top + 60, ta, 0.5)
        snd_text(frame, 'TẠCH TẠCH!', fx + 380, top + 60, ta, 8.5)
        return True
    if kind == 'balloon':
        R.flame(d, fx + 180, top + 345, 0.55 + 0.1 * math.sin(ta * 9), ta)
        for k in range(3):
            snd_text(frame, 'PHỪNG PHỪNG!', fx + 600, top + 120, ta, 1 + 3.2 * k, (255, 215, 60))
        return True
    return False


R._old_ice = R.action


def quiz_icon(o):
    return C.fit_img(C.pic(o['kind']), 205, 150)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI! ' + f['name'] + '!', '"' + f['tag'][:-1] + '"', f['rgb']
    return 'AI KÊU', '"' + f['tag'][:-1] + '"?', ORANGE


def quiz_voice(f):
    return ('Đố các bạn: ai kêu ' + f['snd'] + '?',
            'Đúng rồi! ' + f['short'][0].upper() + f['short'][1:] + ' kêu ' + f['snd'] + '! Các bạn giỏi quá!')


def cap(s): return s[0].upper() + s[1:]


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=True, quiz_voice=quiz_voice,
    teaser='TẬP 7: BÍP ĐI BIỂN!', title1='XE BÍP NHỎ', title2='ĐI BIỂN',
    subtitle='Nghe tiếng kêu của các bạn ở biển',
    preview_title='HÔM NAY BÍP ĐI BIỂN!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ đi biển. Các bạn đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Các bạn ở biển đang chờ bé đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ đi biển!'), (5.9, 'N', 'Nghe tiếng kêu của các bạn nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay Bíp đi biển. Mình cùng nghe các bạn kêu thế nào nhé!'),
                 (22, 'B', 'Hôm nay tớ đi biển. Các bạn đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' kêu ' + f['snd'] + '!',
    parade_title='CÁC BẠN Ở BIỂN DIỄU HÀNH!', parade_voice='Các bạn ở biển cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ': ' + f['snd'] + '!',
    grid_title='TẤT CẢ CÁC BẠN Ở BIỂN!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Đi biển • Tàu thủy • Ca nô • Khinh khí cầu', 'TẬP 7', ['ship', 'balloon', 'speed'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

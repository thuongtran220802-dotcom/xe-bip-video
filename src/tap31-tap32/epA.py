"""Tập 31: Xe Bíp nhỏ đi bến cảng – gặp các bạn xe và tàu làm việc ở cảng biển."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

SEA = (70, 160, 225); SEA2 = (50, 130, 205); FOAM = (235, 248, 255)
CONT = [(230, 70, 60), (60, 140, 220), (250, 190, 40), (80, 180, 90), (240, 120, 50), (150, 90, 200)]
HULL_RED = (215, 60, 55)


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


def container(c, x0, y0, x1, y1, col, w=5):
    c.rr(x0, y0, x1, y1, 4, col, OL, w)
    n = max(2, int((x1 - x0) / 26))
    for k in range(1, n):
        x = x0 + (x1 - x0) * k / n
        c.ln([(x, y0 + 6), (x, y1 - 6)], shade(col, 0.75), max(2, w - 2))
    c.rr(x0, y0, x1, y1, 4, None, OL, w)


def water_base(c, x0, x1, y, h=50):
    c.rr(x0, y, x1, y + h, 22, SEA, None)
    for k in range(int((x1 - x0) / 60) + 1):
        c.arc(x0 + 30 + k * 60, y + 8, 22, 200, 340, FOAM, 6)


def hull(c, x0, x1, y0, y1, col, bow=60):
    c.poly([(x0, y0), (x1 + bow, y0), (x1, y1), (x0 + 25, y1)], col, OL, 6)
    c.rr(x0 + 6, y1 - 30, x1 - 4, y1 - 14, 2, shade(col, 0.7), None)
    c.poly([(x0, y0), (x1 + bow, y0), (x1, y1), (x0 + 25, y1)], None, OL, 6)


def boat_face(c, x, y, blink, s=1.0):
    eyes(c, [(x - 24 * s, y), (x + 22 * s, y)], 15 * s, blink)
    smile(c, x, y + 40 * s, 11 * s)


def life_ring(c, x, y, r=30, col=(240, 80, 60), inner=(250, 170, 30)):
    c.el(x, y, r, r, col, OL, 5); c.el(x, y, r * 0.45, r * 0.45, inner, OL, 4)
    for a in (45, 135, 225, 315):
        ang = math.radians(a)
        c.ln([(x + r * 0.5 * math.cos(ang), y + r * 0.5 * math.sin(ang)),
              (x + r * 0.97 * math.cos(ang), y + r * 0.97 * math.sin(ang))], (255, 255, 255), 8)


def fish_icon(c, x, y, s, col):
    c.el(x, y, 40 * s, 24 * s, col, OL, 4)
    c.poly([(x - 36 * s, y), (x - 62 * s, y - 20 * s), (x - 62 * s, y + 20 * s)], col, OL, 4)
    c.el(x + 18 * s, y - 5 * s, 5 * s, 5 * s, OL, None)


# ---------------- characters ----------------
def v_crane():          # cần cẩu cảng (cẩu khung bánh lốp)
    col = (250, 190, 40)
    def d(c, blink, light):
        # legs
        c.rr(40, 60, 80, 345, 8, col, OL, 6)
        c.rr(600, 60, 640, 345, 8, col, OL, 6)
        c.rr(20, 330, 120, 352, 6, shade(col, 0.8), OL, 4)
        c.rr(560, 330, 660, 352, 6, shade(col, 0.8), OL, 4)
        # top beam
        c.rr(20, 40, 700, 90, 10, col, OL, 6)
        for k in range(8):
            c.ln([(60 + k * 80, 46), (100 + k * 80, 84)], shade(col, 0.8), 5)
        # trolley + cabin with face
        c.rr(250, 70, 430, 150, 16, (255, 255, 255), OL, 5)
        c.rr(268, 84, 412, 120, 10, GLASS, OL, 4)
        eyes(c, [(315, 102), (365, 102)], 13, blink)
        smile(c, 340, 135, 9)
        # cables + hanging container
        c.ln([(290, 150), (290, 225)], OL, 5); c.ln([(390, 150), (390, 225)], OL, 5)
        container(c, 230, 225, 450, 300, CONT[1])
        headlight(c, 700, 65)
    return 720, 385, [(70, 355, 30), (610, 355, 30)], d


def v_fork():           # xe nâng
    col = (240, 130, 40)
    def d(c, blink, light):
        # mast + forks in front (right)
        c.rr(470, 30, 500, 345, 6, (90, 90, 105), OL, 4)
        c.rr(510, 30, 540, 345, 6, (90, 90, 105), OL, 4)
        c.rr(540, 300, 690, 318, 4, (120, 120, 135), OL, 4)
        container(c, 545, 200, 690, 298, CONT[0])
        # body
        c.rr(40, 200, 470, 330, 30, col, OL, 6)
        c.rr(10, 230, 70, 330, 18, (80, 80, 95), OL, 5)  # counterweight
        # overhead guard + seat with face screen
        c.ln([(150, 200), (170, 50), (440, 50), (455, 200)], OL, 12)
        c.ln([(150, 200), (170, 50), (440, 50), (455, 200)], (70, 70, 85), 6)
        c.rr(200, 80, 420, 200, 26, shade(col, 1.15), OL, 5)
        c.rr(220, 95, 400, 140, 14, GLASS, OL, 4)
        eyes(c, [(285, 118), (335, 118)], 14, blink)
        smile(c, 310, 172, 10)
        headlight(c, 462, 240)
    return 700, 385, [(140, 355, 34), (400, 355, 30)], d


def v_trailer():        # xe đầu kéo công-te-nơ
    col = (60, 120, 210)
    def d(c, blink, light):
        container(c, 10, 150, 560, 300, CONT[2])
        c.rr(10, 300, 570, 320, 5, (80, 80, 95), OL, 4)
        c.ln([(560, 300), (575, 300)], OL, 8)
        front(c, 575, 120, 745, col, blink, 345)
        c.rr(590, 60, 610, 125, 6, (160, 160, 170), OL, 4)  # exhaust stack
    return 800, 385, [(90, 355, 30), (170, 355, 30), (450, 355, 30), (690, 355, 30)], d


def v_tug():            # tàu kéo
    col = (230, 70, 60)
    def d(c, blink, light):
        water_base(c, 0, 640, 320, 60)
        hull(c, 20, 560, 220, 340, col, bow=60)
        # tyres along the hull (fenders)
        for k in range(5):
            c.el(80 + k * 100, 250, 20, 20, (60, 60, 70), OL, 4)
        # wheelhouse
        c.rr(260, 70, 500, 225, 24, (255, 255, 255), OL, 6)
        c.rr(280, 90, 480, 140, 14, GLASS, OL, 4)
        boat_face(c, 380, 165, blink, 0.9)
        c.rr(300, 20, 340, 75, 8, (60, 60, 70), OL, 4)   # funnel
        c.rr(300, 20, 340, 36, 4, col, None)
        # tow rope coil at back
        c.el(110, 200, 40, 20, (230, 190, 120), OL, 5); c.el(110, 192, 26, 12, (210, 170, 100), OL, 4)
    return 660, 390, [], d


def v_ferry():          # phà
    col = (90, 180, 120)
    def d(c, blink, light):
        water_base(c, 0, 780, 320, 60)
        c.rr(20, 240, 760, 345, 14, col, OL, 6)
        c.rr(30, 300, 750, 318, 2, (255, 255, 255), None)
        c.rr(20, 240, 760, 345, 14, None, OL, 6)
        # cars on deck
        for k, cc in enumerate([(240, 90, 120), (60, 150, 230), (250, 200, 50)]):
            x = 60 + k * 150
            c.rr(x, 190, x + 120, 240, 16, cc, OL, 4)
            c.rr(x + 25, 165, x + 95, 195, 12, cc, OL, 4)
            c.el(x + 28, 240, 14, 14, (60, 60, 70), OL, 3); c.el(x + 92, 240, 14, 14, (60, 60, 70), OL, 3)
        # bridge with face
        c.rr(520, 60, 740, 240, 26, (255, 255, 255), OL, 6)
        c.rr(540, 80, 720, 130, 14, GLASS, OL, 4)
        boat_face(c, 630, 160, blink, 0.95)
        c.ln([(20, 240), (0, 300)], OL, 10)  # ramp
    return 800, 390, [], d


def v_pilot():          # tàu hoa tiêu
    col = (250, 170, 30)
    def d(c, blink, light):
        water_base(c, 0, 600, 320, 60)
        hull(c, 20, 500, 220, 340, col, bow=80)
        c.rr(150, 80, 430, 225, 30, (255, 255, 255), OL, 6)
        c.rr(170, 98, 410, 145, 14, GLASS, OL, 4)
        boat_face(c, 290, 172, blink, 0.9)
        # signal flags + light
        c.ln([(190, 80), (190, 10)], OL, 5)
        c.poly([(190, 12), (250, 26), (190, 42)], (240, 70, 60), OL, 4)
        c.el(400, 60, 18, 18, (255, 230, 90), OL, 4)
        life_ring(c, 470, 265, 24)
    return 620, 390, [], d


def v_water():          # xe bồn nước ngọt
    col = (60, 170, 220)
    def d(c, blink, light):
        c.rr(10, 120, 555, 300, 90, (235, 245, 255), OL, 6)
        c.rr(40, 150, 525, 172, 12, (255, 255, 255), None)
        c.rr(10, 120, 555, 300, 90, None, OL, 6)
        # water drop logo
        c.poly([(280, 160), (250, 215), (310, 215)], col, None)
        c.el(280, 225, 32, 32, col, None)
        c.el(268, 220, 7, 10, (255, 255, 255), None)
        c.rr(10, 300, 565, 322, 6, (80, 80, 95), OL, 4)
        c.ln([(-5, 250), (30, 250)], OL, 18); c.ln([(-5, 250), (30, 250)], (70, 70, 80), 10)
        c.ln([(555, 300), (575, 300)], OL, 8)
        front(c, 575, 140, 735, col, blink, 345)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_ship():           # tàu công-te-nơ
    col = HULL_RED
    def d(c, blink, light):
        water_base(c, 0, 800, 330, 55)
        hull(c, 10, 690, 230, 350, (40, 70, 130), bow=90)
        c.rr(16, 318, 690, 336, 2, col, None)
        # containers stacked
        for row in range(2):
            for k in range(6):
                container(c, 30 + k * 80, 180 - row * 55, 105 + k * 80, 230 - row * 55, CONT[(k + row * 2) % 6], 4)
        # bridge tower with face
        c.rr(530, 40, 700, 230, 22, (255, 255, 255), OL, 6)
        c.rr(545, 60, 685, 110, 14, GLASS, OL, 4)
        boat_face(c, 615, 150, blink, 0.95)
        c.rr(560, 0, 600, 45, 8, (60, 60, 70), OL, 4)
        c.rr(560, 0, 600, 16, 4, col, None)
    return 800, 390, [], d


B = dict(crane=v_crane, fork=v_fork, trailer=v_trailer, tug=v_tug, ferry=v_ferry, pilot=v_pilot, water=v_water, ship=v_ship)
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)


def F(kind, name, short, job, tag, rgb, land, roof, pitch, l0, l1, act, fl, bye):
    return dict(kind=kind, name=name, short=short, job=job, tag=tag, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l1, act=act, fl=fl, bye=bye)


FRIENDS = [
    F('crane', 'CẦN CẨU CẢNG', 'cần cẩu cảng', 'nhấc thùng hàng lên xuống', 'NHẤC THÙNG HÀNG', (235, 170, 20),
      'CỔNG BẾN CẢNG', (250, 190, 40), 0.88,
      'Bíp bíp! Đến bến cảng rồi!', 'Ồ, ai cao thật là cao kia nhỉ?',
      'Cần cẩu cảng nhấc thùng hàng lên xuống: một thùng, hai thùng, ba thùng!',
      'Bé không đứng gần chỗ cần cẩu đang làm việc nhé!', 'Lên nào, xuống nào! Hẹn gặp lại!'),
    F('fork', 'XE NÂNG', 'xe nâng', 'xếp hàng thật ngay ngắn', 'NÂNG HÀNG XẾP GỌN', (235, 120, 40),
      'KHO HÀNG', (240, 130, 40), 1.02,
      'Bíp bíp! Đến kho hàng rồi!', 'Ai có hai cái càng dài phía trước kia?',
      'Xe nâng xếp hàng thật ngay ngắn: một hộp, hai hộp, ba hộp hàng!',
      'Ở nhà, bé cũng xếp đồ chơi gọn gàng như xe nâng nhé!', 'Xếp gọn gàng rồi! Hẹn gặp lại!'),
    F('trailer', 'XE ĐẦU KÉO', 'xe đầu kéo', 'chở thùng hàng đi thật xa', 'CHỞ THÙNG HÀNG', (50, 110, 205),
      'BÃI CÔNG-TE-NƠ', (60, 120, 210), 0.84,
      'Bíp bíp! Ồ, nhiều thùng hàng nhiều màu quá!', 'Ai dài ơi là dài, có nhiều bánh xe kia?',
      'Xe đầu kéo có thật nhiều bánh: một bánh, hai bánh, ba bánh xe!',
      'Xe to không nhìn thấy bé đâu, bé luôn đứng thật xa xe to nhé!', 'Tin tin! Lên đường thôi! Hẹn gặp lại!'),
    F('tug', 'TÀU KÉO', 'tàu kéo', 'đưa tàu lớn vào bến', 'KÉO TÀU LỚN', (220, 60, 55),
      'CẦU TÀU', (230, 70, 60), 1.0,
      'Bíp bíp! Ra đến cầu tàu rồi!', 'Ai nhỏ nhỏ mà khỏe ghê kia nhỉ?',
      'Tàu kéo nhỏ nhưng rất khỏe: kéo một, kéo hai, kéo ba!',
      'Ra gần biển, bé luôn đi cùng người lớn nhé!', 'Hò dô ta! Hẹn gặp lại!'),
    F('ferry', 'PHÀ', 'phà', 'chở ô tô qua sông', 'CHỞ XE QUA SÔNG', (70, 165, 100),
      'BẾN PHÀ', (90, 180, 120), 0.94,
      'Bíp bíp! Đến bến phà rồi!', 'Ai chở được cả ô tô trên lưng kia?',
      'Phà chở ô tô qua sông: một xe, hai xe, ba xe!',
      'Đi phà, bé ngồi yên và mặc áo phao nhé!', 'Qua sông rồi! Hẹn gặp lại!'),
    F('pilot', 'TÀU HOA TIÊU', 'tàu hoa tiêu', 'dẫn đường cho tàu lớn', 'DẪN ĐƯỜNG CHO TÀU', (240, 160, 20),
      'TRẠM HOA TIÊU', (250, 170, 30), 1.12,
      'Bíp bíp! Ồ, có lá cờ đỏ phấp phới!', 'Ai chạy nhanh trên sóng có lá cờ kia?',
      'Tàu hoa tiêu dẫn đường cho tàu lớn: một lá cờ, hai lá cờ, ba lá cờ!',
      'Muốn đi đâu, bé hỏi người lớn dẫn đường nhé!', 'Đi lối này! Hẹn gặp lại!'),
    F('water', 'XE BỒN NƯỚC', 'xe bồn nước', 'mang nước sạch cho tàu', 'MANG NƯỚC SẠCH', (50, 160, 215),
      'TRẠM CẤP NƯỚC', (60, 170, 220), 1.06,
      'Bíp bíp! Ồ, các tàu khát nước rồi!', 'Ai có cái bồn tròn và giọt nước xanh kia?',
      'Xe bồn mang nước sạch cho tàu: một giọt, hai giọt, ba giọt nước!',
      'Bé nhớ uống đủ nước mỗi ngày và không để vòi nước chảy hoài nhé!', 'Ực ực! Mát quá! Hẹn gặp lại!'),
    F('ship', 'TÀU CÔNG-TE-NƠ', 'tàu công-te-nơ', 'chở hàng đi khắp biển', 'CHỞ HÀNG QUA BIỂN', (40, 70, 140),
      'NGỌN HẢI ĐĂNG', (215, 60, 55), 0.8,
      'Bíp bíp! Tu tu! Tiếng gì to thế nhỉ?', 'Ai to nhất bến cảng, chở cả núi thùng hàng kia?',
      'Tàu công-te-nơ chở hàng đi khắp biển: một thùng đỏ, hai thùng xanh, ba thùng vàng!',
      'Tu tu! Chào bé! Tớ đi xa rồi lại về nhé!', 'Tu tu! Lên đường ra khơi! Hẹn gặp lại!'),
]

# ---------------- harbour world ----------------
_hb = {}


def harbour_strips():
    if _hb: return _hb
    rnd = random.Random(31)
    SW = 3840
    c = Cv(SW, 220, 2)
    c.rr(0, 0, SW, 220, 0, SEA, None)
    for k in range(80):
        x = rnd.randint(0, SW); y = rnd.randint(20, 200)
        c.arc(x, y, rnd.randint(14, 26), 200, 340, FOAM, 4)
    # far ships silhouettes
    for k in range(5):
        x = 200 + k * 760 + rnd.randint(-80, 80)
        c.poly([(x, 70), (x + 260, 70), (x + 230, 105), (x + 20, 105)], (90, 110, 150), None)
        for j in range(4):
            c.rr(x + 20 + j * 50, 40, x + 65 + j * 50, 70, 3, rnd.choice(CONT), None)
        c.rr(x + 220, 20, x + 250, 70, 4, (235, 235, 240), None)
    sea = c.img()
    c = Cv(SW, 360, 2)
    x = 30; i = 0
    while x < SW - 300:
        if i % 3 == 1:   # gantry crane silhouette
            cc = rnd.choice([(250, 190, 40), (230, 80, 60), (70, 140, 220)])
            c.rr(x, 60, x + 22, 360, 4, cc, OL, 3)
            c.rr(x + 120, 60, x + 142, 360, 4, cc, OL, 3)
            c.rr(x - 120, 40, x + 220, 70, 4, cc, OL, 3)
            c.ln([(x + 60, 70), (x + 60, 150)], OL, 3)
            container(c, x + 30, 150, x + 110, 190, rnd.choice(CONT), 3)
            x += 300
        else:            # stacked containers
            nc = rnd.randint(2, 4)
            for col in range(2):
                for r_ in range(nc - col):
                    container(c, x + col * 130, 320 - r_ * 52, x + 125 + col * 130, 366 - r_ * 52, rnd.choice(CONT), 3)
            x += 300
        i += 1
    stacks = c.img()
    _hb.update(sea=sea, stacks=stacks)
    return _hb


def world2(off, t, lm=None, lmx=0):
    h = harbour_strips()
    f = R.BG['sky'].copy()
    R.scroll(f, R.BG['clouds'], off * 0.05 + t * 12, 40)
    R.scroll(f, h['sea'], off * 0.15 + t * 8, 560)
    R.scroll(f, h['stacks'], off * 0.5, 430)
    # seagulls
    d = ImageDraw.Draw(f)
    for k in range(4):
        gx = (k * 520 + t * 60) % (W + 200) - 100
        gy = 200 + 40 * math.sin(t * 1.3 + k)
        d.arc([gx - 26, gy - 12, gx, gy + 12], 200, 340, fill=OL, width=5)
        d.arc([gx, gy - 12, gx + 26, gy + 12], 200, 340, fill=OL, width=5)
    if lm is not None and -600 < lmx < W:
        f.paste(lm, (int(lmx), 790 - lm.height), lm)
    R.scroll(f, R.BG['road'], off, 893)
    return f


R.world = world2


# ---------------- actions ----------------
def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=80):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, C.fit_text(s, sz, col, 760, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name.startswith('box'):
        container(c, 10, 45, 150, 120, CONT[int(name[3])])
    elif name == 'crate':
        c.rr(25, 30, 135, 135, 6, (220, 170, 100), OL, 5)
        c.ln([(25, 30), (135, 135)], (170, 120, 60), 7); c.ln([(135, 30), (25, 135)], (170, 120, 60), 7)
        c.rr(25, 30, 135, 135, 6, None, OL, 5)
    elif name == 'wheel':
        c.el(80, 80, 62, 62, (50, 50, 60), OL, 5); c.el(80, 80, 30, 30, (200, 200, 210), OL, 4)
        c.el(80, 80, 9, 9, (120, 120, 130), None)
    elif name == 'rope':
        c.el(80, 80, 55, 55, None, (230, 190, 120), 14); c.el(80, 80, 55, 55, None, OL, 4)
        c.el(80, 80, 36, 36, None, (230, 190, 120), 12); c.el(80, 80, 36, 36, None, OL, 3)
    elif name.startswith('car'):
        cc = [(240, 90, 120), (60, 150, 230), (250, 200, 50)][int(name[3])]
        c.rr(15, 70, 145, 120, 18, cc, OL, 5); c.rr(40, 40, 120, 76, 14, cc, OL, 5)
        c.rr(52, 48, 108, 70, 8, GLASS, OL, 3)
        c.el(45, 122, 17, 17, (60, 60, 70), OL, 4); c.el(115, 122, 17, 17, (60, 60, 70), OL, 4)
    elif name == 'flag':
        c.ln([(40, 150), (40, 15)], OL, 7)
        c.poly([(42, 18), (140, 45), (42, 78)], (240, 70, 60), OL, 5)
    elif name == 'drop':
        c.poly([(80, 20), (45, 85), (115, 85)], (90, 180, 240), None)
        c.el(80, 100, 40, 40, (90, 180, 240), None)
        c.arc(80, 100, 40, -40, 220, OL, 5)
        c.ln([(48, 78), (80, 20), (112, 78)], OL, 5)
        c.el(66, 94, 8, 12, (255, 255, 255), None)
    elif name.startswith('cnt'):
        container(c, 10, 45, 150, 120, [CONT[0], CONT[1], CONT[2]][int(name[3])])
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


SAY = {'crane': ('LÊN NÀO!', 'ĐỨNG XA NHÉ!'), 'fork': ('NÂNG LÊN!', 'XẾP GỌN GÀNG!'),
       'trailer': ('TIN TIN!', 'ĐỨNG XA XE TO!'), 'tug': ('HÒ DÔ TA!', 'ĐI CÙNG NGƯỜI LỚN!'),
       'ferry': ('QUA SÔNG!', 'MẶC ÁO PHAO!'), 'pilot': ('ĐI LỐI NÀY!', 'HỎI NGƯỜI LỚN!'),
       'water': ('ỰC ỰC!', 'UỐNG ĐỦ NƯỚC!'), 'ship': ('TU TU!', 'RA KHƠI NÀO!')}
ITEMS = dict(crane=['box0', 'box1', 'box2'], fork=['crate'] * 3, trailer=['wheel'] * 3, tug=['rope'] * 3,
             ferry=['car0', 'car1', 'car2'], pilot=['flag'] * 3, water=['drop'] * 3, ship=['cnt0', 'cnt1', 'cnt2'])


def action(frame, kind, ta, fx):
    if kind not in B: return False
    count_items(frame, ta, ITEMS[kind], 1300, 420)
    a, b = SAY[kind]
    snd_text(frame, a, 1500, 175, ta, 6.3, (255, 215, 60))
    snd_text(frame, b, 1500, 175, ta, 8.4, (255, 255, 255))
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
    teaser='TẬP 31: BÍP ĐI BẾN CẢNG!', title1='XE BÍP NHỎ', title2='ĐI BẾN CẢNG',
    subtitle='Gặp tám bạn xe và tàu ở cảng biển',
    preview_title='HÔM NAY BÍP ĐI BẾN CẢNG!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ đi bến cảng! Các bạn đi cùng nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Tu tu! Bến cảng có rất nhiều bạn xe và tàu đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ đi bến cảng!'), (6.0, 'N', 'Gặp tám bạn xe và tàu nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Bến cảng có biển xanh, có thùng hàng nhiều màu, có tàu to ơi là to!'),
                 (22, 'B', 'Hôm nay tớ đi bến cảng! Các bạn đi cùng nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CÁC BẠN BẾN CẢNG DIỄU HÀNH!', parade_voice='Các bạn bến cảng cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='TẤT CẢ CÁC BẠN BẾN CẢNG!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A31',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Đi bến cảng • Cần cẩu • Tàu công-te-nơ', 'TẬP 31', ['tug', 'ship', 'crane'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

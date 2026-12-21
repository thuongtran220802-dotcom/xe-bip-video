"""Tập 30: Bé học an toàn giao thông cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

CHEEK = (255, 150, 170)
SKIN = (250, 215, 178); SKIN2 = (232, 190, 150)
LRED = (235, 50, 55); LYEL = (255, 200, 30); LGRN = (60, 190, 90)
WHITE_ = (255, 255, 255)


def face(c, x, y, s, blink):
    eyes(c, [(x - 30 * s, y), (x + 30 * s, y)], 16 * s, blink)
    c.arc(x, y + 22 * s, 20 * s, 25, 155, OL, 6)
    c.el(x - 52 * s, y + 24 * s, 13 * s, 8 * s, CHEEK, None)
    c.el(x + 52 * s, y + 24 * s, 13 * s, 8 * s, CHEEK, None)


def legs(c, x, ybot, col=(60, 70, 110), shoe=(235, 70, 70)):
    for dx in (-36, 36):
        c.rr(x + dx - 13, ybot - 70, x + dx + 13, ybot - 8, 10, col, OL, 4)
        c.el(x + dx + (8 if dx > 0 else -8), ybot - 4, 26, 13, shoe, OL, 4)


def arms(c, x, y, half, col, wave_up=True):
    for side in (-1, 1):
        sx = x + side * half
        hx, hy = (sx + side * 60, y - 70) if (wave_up and side == 1) else (sx + side * 50, y + 55)
        c.ln([(sx, y), (hx, hy)], OL, 22); c.ln([(sx, y), (hx, hy)], col, 13)
        c.el(hx, hy, 16, 16, SKIN, OL, 4)


# ---------------- mascots ----------------
def m_light():
    def d(c, blink, light):
        legs(c, 210, 400)
        c.rr(200, 300, 220, 340, 3, (90, 90, 100), OL, 4)
        arms(c, 210, 170, 85, (70, 70, 85))
        c.rr(120, 10, 300, 310, 40, (60, 60, 75), OL, 7)
        for k, (col, dim) in enumerate([(LRED, (120, 40, 45)), (LYEL, (130, 110, 40)), (LGRN, (40, 100, 60))]):
            c.el(210, 62 + k * 90, 38, 38, (255, 250, 235) if k == 1 else col, OL, 5)
            if k != 1: c.el(196, 48 + k * 90, 10, 8, WHITE_, None)
        face(c, 210, 148, 0.6, blink)
    return 420, 410, [], d


def m_zebra():
    def d(c, blink, light):
        legs(c, 210, 400)
        arms(c, 210, 200, 140, (60, 60, 75))
        c.rr(40, 70, 380, 340, 30, (70, 70, 85), OL, 7)
        for k in range(5):
            c.rr(70 + k * 64, 90, 110 + k * 64, 320, 6, WHITE_, None)
        c.rr(40, 70, 380, 340, 30, None, OL, 7)
        c.rr(120, 140, 300, 250, 40, (255, 250, 235), OL, 5)
        face(c, 210, 185, 0.85, blink)
    return 420, 410, [], d


def helmet_shape(c, x, y, s, col):
    c.pie(x, y, 110 * s, 180, 360, col)
    c.arc(x, y, 110 * s, 180, 360, OL, 6)
    c.rr(x - 125 * s, y - 8 * s, x + 125 * s, y + 18 * s, 10 * s, shade(col, 0.8), OL, 5)
    c.rr(x - 18 * s, y - 108 * s, x + 18 * s, y - 2 * s, 8 * s, WHITE_, None)
    c.el(x - 55 * s, y - 70 * s, 18 * s, 12 * s, (255, 255, 255, 200), None)


def m_helmet():
    def d(c, blink, light):
        legs(c, 210, 400)
        arms(c, 210, 265, 70, (90, 150, 230))
        c.rr(130, 240, 290, 340, 36, (90, 150, 230), OL, 6)
        c.el(210, 175, 95, 90, SKIN, OL, 6)
        face(c, 210, 175, 0.85, blink)
        helmet_shape(c, 210, 140, 0.95, (240, 60, 70))
        c.ln([(125, 150), (160, 235), (210, 250), (260, 235), (295, 150)], OL, 7)
        c.ln([(125, 150), (160, 235), (210, 250), (260, 235), (295, 150)], (60, 60, 70), 3)
        c.rr(198, 240, 222, 258, 4, (255, 210, 40), OL, 3)
    return 420, 410, [], d


def seat(c, x, y, s, col=(90, 120, 200)):
    c.rr(x - 90 * s, y - 230 * s, x + 90 * s, y + 10 * s, 40 * s, col, OL, 6)
    c.rr(x - 110 * s, y - 20 * s, x + 110 * s, y + 70 * s, 30 * s, col, OL, 6)


def m_belt():
    def d(c, blink, light):
        seat(c, 210, 300, 1.15)
        c.rr(150, 220, 270, 330, 30, (255, 170, 60), OL, 5)
        c.el(210, 170, 70, 66, SKIN2, OL, 5)
        c.pie(210, 162, 72, 182, 358, (60, 45, 45)); c.arc(210, 162, 72, 182, 358, OL, 5)
        face(c, 210, 175, 0.62, blink)
        c.ln([(140, 215), (275, 325)], OL, 26); c.ln([(140, 215), (275, 325)], (60, 60, 75), 17)
        c.ln([(150, 300), (270, 300)], OL, 26); c.ln([(150, 300), (270, 300)], (60, 60, 75), 17)
        c.rr(250, 285, 290, 318, 6, (210, 210, 220), OL, 4)
    return 420, 410, [], d


def walk_icon(c, x, y, s, col=WHITE_):
    c.el(x + 6 * s, y - 70 * s, 16 * s, 16 * s, col, None)
    c.ln([(x, y - 48 * s), (x - 6 * s, y + 5 * s)], col, max(3, int(16 * s)))
    c.ln([(x - 6 * s, y + 5 * s), (x - 30 * s, y + 60 * s)], col, max(3, int(14 * s)))
    c.ln([(x - 6 * s, y + 5 * s), (x + 22 * s, y + 60 * s)], col, max(3, int(14 * s)))
    c.ln([(x - 2 * s, y - 38 * s), (x - 32 * s, y - 5 * s)], col, max(3, int(12 * s)))
    c.ln([(x - 2 * s, y - 38 * s), (x + 30 * s, y - 12 * s)], col, max(3, int(12 * s)))


def m_walk():
    def d(c, blink, light):
        c.rr(198, 250, 222, 340, 3, (150, 150, 160), OL, 4)
        legs(c, 210, 400)
        arms(c, 210, 190, 110, (40, 100, 210))
        c.rr(80, 20, 340, 270, 30, (40, 100, 210), OL, 7)
        c.rr(95, 35, 325, 255, 22, None, WHITE_, 5)
        c.poly([(130, 245), (300, 245), (215, 60)], WHITE_, None)
        walk_icon(c, 205, 160, 0.95, (40, 100, 210))
        c.rr(150, 190, 270, 250, 20, (255, 250, 235), OL, 4)
        face(c, 210, 212, 0.55, blink)
    return 420, 410, [], d


def heart(c, x, y, s, col=(240, 70, 110)):
    c.el(x - 24 * s, y - 12 * s, 28 * s, 28 * s, col, None)
    c.el(x + 24 * s, y - 12 * s, 28 * s, 28 * s, col, None)
    c.poly([(x - 50 * s, y - 2 * s), (x + 50 * s, y - 2 * s), (x, y + 50 * s)], col, None)
    c.arc(x - 24 * s, y - 12 * s, 28 * s, 135, 330, OL, 5)
    c.arc(x + 24 * s, y - 12 * s, 28 * s, 210, 45, OL, 5)
    c.ln([(x - 48 * s, y + 6 * s), (x, y + 50 * s), (x + 48 * s, y + 6 * s)], OL, 5)


def m_hand():   # bạn Nắm Tay: hai bàn tay nắm lấy nhau, có mặt cười
    def d(c, blink, light):
        legs(c, 210, 400)
        # big hand body
        for k, h in enumerate([70, 92, 96, 82]):
            x = 120 + k * 58
            c.rr(x, 140 - h, x + 52, 200, 26, SKIN, OL, 6)
        c.rr(105, 120, 315, 340, 60, SKIN, OL, 7)
        c.rr(112, 120, 308, 160, 2, SKIN, None)
        c.ln([(110, 230), (60, 170)], OL, 46); c.ln([(110, 230), (60, 170)], SKIN, 34)
        # small hand holding on the right
        c.el(335, 280, 42, 36, SKIN2, OL, 5)
        c.ln([(370, 290), (410, 330)], OL, 30); c.ln([(370, 290), (410, 330)], (255, 170, 60), 20)
        face(c, 210, 240, 0.85, blink)
        heart(c, 210, 315, 0.35)
    return 430, 410, [], d


def m_look():   # bạn Ống Nhòm
    def d(c, blink, light):
        legs(c, 210, 400)
        arms(c, 210, 270, 110, (120, 80, 190))
        c.rr(110, 240, 310, 340, 40, (150, 95, 210), OL, 6)
        for x in (130, 290):
            c.rr(x - 72, 50, x + 72, 250, 40, (150, 95, 210), OL, 7)
            c.el(x, 120, 58, 58, (60, 60, 75), OL, 6)
            c.el(x, 120, 44, 44, GLASS, OL, 4)
            if blink:
                c.arc(x, 112, 26, 30, 150, OL, 6)
            else:
                c.el(x + 6, 124, 20, 22, (35, 30, 45), None); c.el(x + 13, 114, 7, 7, WHITE_, None)
        c.rr(190, 100, 230, 170, 8, (100, 60, 150), OL, 5)
        c.arc(210, 205, 26, 25, 155, OL, 6)
    return 420, 410, [], d


def ball_shape(c, x, y, r, blink=None):
    c.el(x, y, r, r, WHITE_, OL, 7)
    c.poly(star_pts(x, y, r * 0.42, n=5, inner=0.8), (60, 60, 75), None)
    for a in range(5):
        ang = math.radians(-90 + a * 72)
        cx, cy = x + r * 0.86 * math.cos(ang), y + r * 0.86 * math.sin(ang)
        c.pie(cx, cy, r * 0.24, 0, 360, (60, 60, 75))
    c.el(x, y, r, r, None, OL, 7)


def m_ball():
    def d(c, blink, light):
        legs(c, 210, 400)
        arms(c, 210, 200, 140, (240, 120, 60))
        ball_shape(c, 210, 190, 160)
        c.rr(120, 140, 300, 250, 50, (255, 250, 235), OL, 5)
        face(c, 210, 185, 0.85, blink)
    return 420, 410, [], d


def F(kind, name, short, noun, wx, tag, rgb, land, roof, pitch, l0, l1, act, fl, bye):
    return dict(kind=kind, name=name, short=short, noun=noun, wx=wx, tag=tag, rgb=rgb, land=land, roof=roof,
                pitch=pitch, l0=l0, l1=l1, act=act, fl=fl, bye=bye)


FRIENDS = [
    F('light', 'ĐÈN GIAO THÔNG', 'bạn Đèn Giao Thông', 'đèn giao thông', 'đỏ dừng, vàng chậm, xanh đi',
      'ĐỎ DỪNG – XANH ĐI', (235, 50, 55), 'NGÃ TƯ', (235, 70, 70), 1.0,
      'Bíp bíp! Đến ngã tư rồi!', 'Ai có ba con mắt đỏ, vàng, xanh kia nhỉ?',
      'Đèn đỏ: dừng lại! Đèn vàng: đi chậm! Đèn xanh: được đi!',
      'Đèn đỏ thì mọi người phải dừng lại nhé!', 'Đèn xanh rồi! Hẹn gặp lại!'),
    F('zebra', 'VẠCH KẺ ĐƯỜNG', 'bạn Vạch Kẻ Đường', 'vạch kẻ đường', 'chỗ đi bộ qua đường',
      'QUA ĐƯỜNG Ở ĐÂY', (90, 140, 200), 'TRƯỜNG MẦM NON', (240, 150, 60), 0.92,
      'Bíp bíp! Đến trường mầm non rồi!', 'Ai có những sọc trắng dài kia nhỉ?',
      'Bé qua đường ở vạch kẻ trắng: một vạch, hai vạch, ba vạch!',
      'Qua đường phải đi ở vạch kẻ và có người lớn dắt nhé!', 'Đi thẳng, không chạy nhé! Hẹn gặp lại!'),
    F('helmet', 'MŨ BẢO HIỂM', 'bạn Mũ Bảo Hiểm', 'mũ bảo hiểm', 'bảo vệ cái đầu',
      'BẢO VỆ CÁI ĐẦU', (240, 60, 70), 'BÃI GỬI XE', (240, 80, 80), 1.12,
      'Bíp bíp! Ồ, nhiều xe máy quá!', 'Ai đội chiếc mũ đỏ thật chắc kia?',
      'Ngồi xe máy phải đội mũ bảo hiểm: bố đội mũ, mẹ đội mũ, bé cũng đội mũ!',
      'Đội mũ xong, bé nhớ cài quai nghe tách một cái nhé!', 'Tách! Cài quai rồi! Hẹn gặp lại!'),
    F('belt', 'DÂY AN TOÀN', 'bạn Dây An Toàn', 'dây an toàn', 'giữ bé ngồi chắc trên ô tô',
      'THẮT DÂY TRÊN Ô TÔ', (80, 110, 200), 'BÃI ĐỖ Ô TÔ', (90, 120, 200), 1.06,
      'Bíp bíp! Mình chuẩn bị đi xa nào!', 'Ai đang ngồi trên chiếc ghế xanh kia nhỉ?',
      'Ngồi ô tô phải thắt dây an toàn: ngồi vào ghế, kéo dây, cài tách!',
      'Bé ngồi ghế sau và không thò đầu, thò tay ra ngoài cửa sổ nhé!', 'Ngồi chắc rồi! Hẹn gặp lại!'),
    F('walk', 'BIỂN ĐI BỘ', 'bạn Biển Đi Bộ', 'biển đi bộ', 'nhắc bé đi trên vỉa hè',
      'ĐI TRÊN VỈA HÈ', (40, 100, 210), 'VỈA HÈ', (60, 120, 220), 0.96,
      'Bíp bíp! Đi tiếp nào!', 'Ai có hình người đang đi bộ kia nhỉ?',
      'Bé đi bộ trên vỉa hè: một bước, hai bước, ba bước!',
      'Bé đi bên trong vỉa hè, không đi xuống lòng đường nhé!', 'Đi bộ vui quá! Hẹn gặp lại!'),
    F('hand', 'NẮM TAY', 'bạn Nắm Tay', 'nắm tay người lớn', 'giữ bé an toàn khi ra đường',
      'NẮM TAY NGƯỜI LỚN', (240, 90, 120), 'CHỢ', (240, 110, 140), 1.16,
      'Bíp bíp! Ồ, đường đông người quá!', 'Ai có bàn tay to đang nắm tay bé kia?',
      'Ra đường, bé luôn nắm tay người lớn: nắm tay bố, nắm tay mẹ, nắm tay ông bà!',
      'Bé không buông tay chạy đi một mình nhé!', 'Nắm chặt tay nhé! Hẹn gặp lại!'),
    F('look', 'ỐNG NHÒM', 'bạn Ống Nhòm', 'nhìn trái nhìn phải', 'nhắc bé nhìn kỹ trước khi qua đường',
      'NHÌN TRÁI, NHÌN PHẢI', (150, 90, 210), 'CÔNG VIÊN', (150, 95, 210), 0.9,
      'Bíp bíp! Sắp qua đường rồi!', 'Ai có đôi mắt to tròn như ống nhòm kia?',
      'Trước khi qua đường: nhìn bên trái, nhìn bên phải, nhìn bên trái lần nữa!',
      'Có xe đang tới thì bé đứng chờ trên vỉa hè nhé!', 'Nhìn kỹ rồi! Hẹn gặp lại!'),
    F('ball', 'QUẢ BÓNG', 'bạn Quả Bóng', 'chơi ở sân chơi', 'nhắc bé không chơi dưới lòng đường',
      'CHƠI Ở SÂN CHƠI', (240, 120, 60), 'SÂN CHƠI', (90, 170, 80), 1.2,
      'Bíp bíp! Ồ, sân chơi kìa!', 'Ai tròn tròn, lăn lăn kia nhỉ?',
      'Bé chơi bóng ở sân chơi, ở công viên, ở sân nhà!',
      'Bóng lăn ra đường, bé không chạy theo mà gọi người lớn nhé!', 'Lăn lăn! Hẹn gặp lại!'),
]


def cap(s): return s[0].upper() + s[1:]


MK = dict(light=m_light, zebra=m_zebra, helmet=m_helmet, belt=m_belt, walk=m_walk, hand=m_hand, look=m_look, ball=m_ball)
for f in FRIENDS:
    f['job'] = f['wx']
    BUILDERS[f['kind']] = MK[f['kind']]
    R.VEH[f['kind']] = Veh(f['kind'])


_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name.startswith('lamp'):
        col = [LRED, LYEL, LGRN][int(name[4])]
        c.rr(35, 10, 125, 150, 20, (60, 60, 75), OL, 5)
        c.el(80, 80, 40, 40, col, OL, 5); c.el(66, 66, 10, 8, WHITE_, None)
    elif name == 'stripe':
        c.rr(10, 50, 150, 110, 8, WHITE_, OL, 5)
    elif name == 'helmet':
        helmet_shape(c, 80, 110, 0.6, (240, 60, 70))
    elif name.startswith('step'):
        k = int(name[4])
        if k == 0: seat(c, 80, 115, 0.45)
        elif k == 1:
            c.ln([(25, 40), (135, 130)], OL, 26); c.ln([(25, 40), (135, 130)], (60, 60, 75), 16)
        else:
            c.rr(30, 50, 130, 110, 14, (210, 210, 220), OL, 5)
            t = text_img('TÁCH!', 40, (235, 50, 55), None, 0)
            c.im.alpha_composite(t.resize((t.width * 2, t.height * 2)), (int(80 * 2 - t.width), int(80 * 2 - t.height)))
    elif name == 'foot':
        c.el(80, 100, 32, 46, (255, 200, 150), OL, 5)
        for (dx, dy, r) in [(-24, -40, 11), (-7, -50, 10), (10, -50, 9), (24, -44, 8), (34, -32, 7)]:
            c.el(80 + dx, 70 + dy, r, r * 1.1, (255, 200, 150), OL, 4)
    elif name == 'heart':
        heart(c, 80, 75, 1.2)
    elif name.startswith('arr'):
        left = name[3] == 'L'
        pts = [(15, 60), (95, 60), (95, 30), (150, 80), (95, 130), (95, 100), (15, 100)]
        if left: pts = [(160 - x, y) for x, y in pts]
        c.poly(pts, (150, 95, 210), OL, 6)
    elif name == 'ball':
        ball_shape(c, 80, 80, 62)
    elif name == 'tree':
        c.rr(68, 90, 92, 150, 4, (130, 85, 50), OL, 4)
        c.el(80, 65, 55, 55, (80, 175, 80), OL, 5)
    elif name == 'house':
        c.poly([(15, 75), (80, 15), (145, 75)], (235, 80, 80), OL, 5)
        c.rr(30, 72, 130, 150, 4, (255, 230, 170), OL, 5)
        c.rr(65, 100, 95, 150, 4, (150, 100, 60), OL, 4)
    im = c.img(); _items[name] = im
    return im


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=84):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, C.fit_text(s, sz, col, 760, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def count_imgs(frame, ta, imgs, x0=1330, y=600, until=6.0):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((until - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 200; yy = y + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, imgs[k], x, yy, p)
        paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, yy - 150, p)
        if ta - tk < 0.6:
            R.stars_burst(frame, x, yy, (ta - tk) / 0.6 * 0.9, n=6, r0=50, r1=130)


FBY = {f['kind']: f for f in FRIENDS}
ITEMS = {'light': ['lamp0', 'lamp1', 'lamp2'], 'zebra': ['stripe'] * 3, 'helmet': ['helmet'] * 3,
         'belt': ['step0', 'step1', 'step2'], 'walk': ['foot'] * 3, 'hand': ['heart'] * 3,
         'look': ['arrL', 'arrR', 'arrL'], 'ball': ['ball', 'tree', 'house']}
SAY = {'light': ('ĐỎ LÀ DỪNG!', 'XANH MỚI ĐI!'), 'zebra': ('ĐI VẠCH KẺ!', 'KHÔNG CHẠY NHÉ!'),
       'helmet': ('ĐỘI MŨ NÀO!', 'CÀI QUAI TÁCH!'), 'belt': ('THẮT DÂY!', 'NGỒI GHẾ SAU!'),
       'walk': ('ĐI VỈA HÈ!', 'KHÔNG XUỐNG ĐƯỜNG!'), 'hand': ('NẮM TAY NÀO!', 'KHÔNG BUÔNG TAY!'),
       'look': ('NHÌN TRÁI!', 'NHÌN PHẢI!'), 'ball': ('SÂN CHƠI!', 'GỌI NGƯỜI LỚN!')}


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    imgs = [C.fit_img(item(n), 170, 170) for n in ITEMS[kind]]
    count_imgs(frame, ta, imgs)
    a, b = SAY[kind]
    snd_text(frame, a, 1530, 300, ta, 6.3, FBY[kind]['rgb'] if kind != 'zebra' else (255, 255, 255))
    snd_text(frame, b, 1530, 300, ta, 8.4, (255, 215, 60))
    return True


def quiz_icon(o):
    return C.fit_img(C.pic(o['kind']), 210, 190)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb'] if f['kind'] != 'zebra' else ORANGE
    return 'ĐÂU LÀ', f['name'] + '?', ORANGE


QN = {'light': 'đèn giao thông', 'zebra': 'vạch kẻ đường', 'helmet': 'mũ bảo hiểm', 'belt': 'dây an toàn',
      'walk': 'biển đi bộ', 'hand': 'bạn Nắm Tay', 'look': 'bạn Ống Nhòm', 'ball': 'quả bóng'}


def quiz_voice(f):
    return ('Đố các bạn: đâu là ' + QN[f['kind']] + '?',
            'Đúng rồi! Đây là ' + f['short'] + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=False, quiz_voice=quiz_voice,
    teaser='TẬP 30: BÉ ĐI ĐƯỜNG AN TOÀN!', title1='AN TOÀN', title2='GIAO THÔNG',
    subtitle='Bé học đi đường an toàn cùng xe Bíp!',
    preview_title='HÔM NAY HỌC ĐI ĐƯỜNG AN TOÀN!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp màu cam đây!'),
                   (22, 26.8, 'Mình đi gặp tám bạn giữ an toàn nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Đi ra đường phải thật cẩn thận đó!'),
                 (4.6, 'N', 'Bé học an toàn giao thông!'), (6.0, 'N', 'Đi đường an toàn nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp màu cam đây!'),
                 (17.2, 'N', 'Có tám bạn nhỏ sẽ dạy bé đi đường an toàn! Mình cùng học nhé!'),
                 (22, 'B', 'Mình đi gặp tám bạn giữ an toàn nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ': ' + f['wx'] + '!',
    parade_title='CÁC BẠN AN TOÀN DIỄU HÀNH!', parade_voice='Các bạn cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ': ' + f['wx'] + '!',
    grid_title='TẤT CẢ CÁC BẠN AN TOÀN!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/B30',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('AN TOÀN GIAO THÔNG', 'Đèn giao thông • Mũ bảo hiểm • Nắm tay', 'TẬP 30', ['light', 'helmet', 'hand'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

"""Tập 28: Bé học bộ phận cơ thể cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

CHEEK = (255, 150, 170)
SKIN = (250, 215, 178); SKIN2 = (240, 200, 160); HAIR = (55, 42, 45); HAIR2 = (80, 55, 40)
WHITE_ = (255, 255, 255); HL = (255, 215, 0)


# ---------------- body part icons ----------------
def part(c, k, x, y, s=1.0, skin=SKIN):
    if k == 'eye':
        for a in range(215, 330, 23):
            ang = math.radians(a)
            px, py = x + 60 * s * math.cos(ang), y + 36 * s * math.sin(ang)
            c.ln([(px, py), (px + 16 * s * math.cos(ang), py + 16 * s * math.sin(ang))], OL, max(3, int(6 * s)))
        c.el(x, y, 60 * s, 36 * s, WHITE_, OL, 5)
        c.el(x, y, 27 * s, 27 * s, (70, 140, 220), OL, 4)
        c.el(x, y, 13 * s, 13 * s, OL, None)
        c.el(x - 9 * s, y - 9 * s, 6 * s, 6 * s, WHITE_, None)
    elif k == 'nose':
        c.poly([(x - 14 * s, y - 55 * s), (x + 14 * s, y - 55 * s), (x + 36 * s, y + 18 * s), (x - 36 * s, y + 18 * s)], skin, OL, 5)
        c.el(x, y + 22 * s, 46 * s, 28 * s, skin, OL, 5)
        c.rr(x - 30 * s, y + 2 * s, x + 30 * s, y + 20 * s, 2, skin, None)
        c.el(x - 16 * s, y + 28 * s, 8 * s, 6 * s, shade(skin, 0.6), None)
        c.el(x + 16 * s, y + 28 * s, 8 * s, 6 * s, shade(skin, 0.6), None)
        c.el(x - 6 * s, y - 20 * s, 6 * s, 14 * s, (255, 240, 225), None)
    elif k == 'ear':
        c.el(x, y, 42 * s, 60 * s, skin, OL, 5)
        c.arc(x + 4 * s, y - 6 * s, 24 * s, 160, 360, shade(skin, 0.7), max(3, int(7 * s)))
        c.arc(x + 4 * s, y - 6 * s, 24 * s, 0, 70, shade(skin, 0.7), max(3, int(7 * s)))
        c.el(x + 2 * s, y + 4 * s, 8 * s, 12 * s, shade(skin, 0.8), None)
    elif k == 'mouth':
        c.el(x, y, 60 * s, 32 * s, (230, 70, 95), OL, 5)
        c.el(x, y + 2 * s, 42 * s, 15 * s, (130, 35, 55), None)
        c.rr(x - 30 * s, y - 13 * s, x + 30 * s, y - 3 * s, 3, WHITE_, None)
        c.el(x, y + 9 * s, 18 * s, 6 * s, (255, 130, 150), None)
    elif k == 'tooth':
        c.poly([(x - 44 * s, y - 10 * s), (x + 44 * s, y - 10 * s), (x + 34 * s, y + 52 * s), (x + 12 * s, y + 56 * s),
                (x, y + 26 * s), (x - 12 * s, y + 56 * s), (x - 34 * s, y + 52 * s)], WHITE_, OL, 5)
        c.rr(x - 48 * s, y - 50 * s, x + 48 * s, y + 6 * s, 26 * s, WHITE_, OL, 5)
        c.rr(x - 40 * s, y - 16 * s, x + 40 * s, y + 4 * s, 2, WHITE_, None)
        c.el(x - 16 * s, y - 20 * s, 5 * s, 7 * s, OL, None); c.el(x + 16 * s, y - 20 * s, 5 * s, 7 * s, OL, None)
        c.arc(x, y - 10 * s, 12 * s, 20, 160, OL, max(3, int(4 * s)))
        c.el(x + 30 * s, y - 36 * s, 6 * s, 9 * s, (220, 240, 255), None)
    elif k == 'hand':
        for i, (dx, h) in enumerate([(-27, 50), (-9, 62), (9, 60), (27, 48)]):
            c.rr(x + (dx - 8) * s, y - (10 + h) * s, x + (dx + 8) * s, y + 10 * s, 8 * s, skin, OL, 4)
        c.ln([(x - 26 * s, y + 24 * s), (x - 58 * s, y - 8 * s)], OL, int(24 * s))
        c.ln([(x - 26 * s, y + 24 * s), (x - 58 * s, y - 8 * s)], skin, int(15 * s))
        c.rr(x - 36 * s, y - 14 * s, x + 36 * s, y + 55 * s, 22 * s, skin, OL, 5)
        c.rr(x - 30 * s, y - 14 * s, x + 30 * s, y - 2 * s, 2, skin, None)
    elif k == 'foot':
        c.el(x, y + 18 * s, 30 * s, 44 * s, skin, OL, 5)
        for (dx, dy, r) in [(-22, -40, 10), (-6, -48, 9), (9, -48, 8), (22, -42, 7), (32, -32, 6)]:
            c.el(x + dx * s, y + dy * s, r * s, r * 1.1 * s, skin, OL, 4)
    elif k == 'hair':
        for (dx, dy, r) in [(-40, 10, 26), (40, 10, 26), (-28, -22, 28), (28, -22, 28), (0, -34, 30), (0, 6, 34)]:
            c.el(x + dx * s, y + dy * s, r * s, r * s, HAIR2, OL, 4)
        for (dx, dy, r) in [(-40, 10, 22), (40, 10, 22), (-28, -22, 24), (28, -22, 24), (0, -34, 26), (0, 6, 32)]:
            c.el(x + dx * s, y + dy * s, r * s, r * s, HAIR2, None)
        c.arc(x - 10 * s, y - 20 * s, 20 * s, 200, 300, shade(HAIR2, 1.5), max(3, int(5 * s)))
        c.poly([(x + 40 * s, y - 40 * s), (x + 10 * s, y - 62 * s), (x + 12 * s, y - 20 * s)], (255, 120, 170), OL, 4)
        c.poly([(x + 40 * s, y - 40 * s), (x + 70 * s, y - 62 * s), (x + 68 * s, y - 20 * s)], (255, 120, 170), OL, 4)
        c.el(x + 40 * s, y - 40 * s, 9 * s, 9 * s, (240, 90, 150), OL, 3)


def ring(c, x, y, rx, ry):
    c.el(x, y, rx, ry, None, OL, 13)
    c.el(x, y, rx, ry, None, HL, 7)


# ---------------- kid characters ----------------
def make_kid(k, shirt, skin, hair, girl=False):
    def builder():
        def d(c, blink, light):
            up = k == 'hand'
            # legs + shoes
            c.rr(165, 300, 198, 368, 12, (60, 80, 140), OL, 4)
            c.rr(222, 300, 255, 368, 12, (60, 80, 140), OL, 4)
            for sx_ in (178, 244):
                c.el(sx_ + (-6 if sx_ < 210 else 6), 376, 30, 15, (235, 70, 70) if k != 'foot' else (255, 255, 255), OL, 4)
            # arms
            for side in (-1, 1):
                sx0 = 210 + side * 68
                hx, hy = (210 + side * 150, 160) if up else (210 + side * 125, 300)
                c.ln([(sx0, 245), (hx, hy)], OL, 28); c.ln([(sx0, 245), (hx, hy)], shirt if not up else skin, 19)
                c.el(hx, hy, 20 if not up else 24, 20 if not up else 24, skin, OL, 4)
            # body
            c.rr(135, 215, 285, 318, 40, shirt, OL, 6)
            c.el(210, 268, 38, 38, WHITE_, OL, 4)
            part(c, k, 210, 268 if k != 'foot' else 272, 0.42, skin)
            # ears
            c.el(120, 140, 17, 24, skin, OL, 5); c.el(300, 140, 17, 24, skin, OL, 5)
            c.el(120, 140, 7, 11, shade(skin, 0.8), None); c.el(300, 140, 7, 11, shade(skin, 0.8), None)
            # head
            c.el(210, 135, 92, 88, skin, OL, 6)
            # hair
            if girl:
                c.el(120, 120, 30, 70, hair, OL, 5); c.el(300, 120, 30, 70, hair, OL, 5)
                c.el(210, 135, 88, 84, skin, None)
            c.pie(210, 130, 94, 182, 358, hair)
            c.arc(210, 130, 94, 182, 358, OL, 6)
            for bx in (150, 185, 225, 262):
                c.el(bx, 92, 24, 18, hair, None)
            if girl:
                c.poly([(285, 62), (255, 40), (258, 85)], (255, 120, 170), OL, 4)
                c.poly([(285, 62), (318, 42), (312, 88)], (255, 120, 170), OL, 4)
                c.el(285, 63, 10, 10, (240, 90, 150), OL, 3)
            # face
            eyes(c, [(176, 145), (244, 145)], 17, blink)
            c.el(210, 170, 9, 7, shade(skin, 0.75), None)
            if k in ('mouth', 'tooth'):
                c.pie(210, 186, 30, 0, 180, (150, 40, 60)); c.arc(210, 186, 30, 0, 180, OL, 5)
                c.ln([(180, 186), (240, 186)], OL, 5)
                c.rr(186, 188, 234, 198, 3, WHITE_, None)
            else:
                c.arc(210, 182, 24, 25, 155, OL, 6)
            c.el(150, 178, 16, 9, CHEEK, None); c.el(270, 178, 16, 9, CHEEK, None)
            # highlight ring around the body part
            if k == 'eye': ring(c, 176, 145, 34, 32); ring(c, 244, 145, 34, 32)
            elif k == 'nose': ring(c, 210, 168, 24, 20)
            elif k == 'ear': ring(c, 118, 140, 30, 38); ring(c, 302, 140, 30, 38)
            elif k in ('mouth', 'tooth'): ring(c, 210, 200, 44, 30)
            elif k == 'hand': ring(c, 60, 160, 40, 40); ring(c, 360, 160, 40, 40)
            elif k == 'foot': ring(c, 172, 374, 44, 26); ring(c, 250, 374, 44, 26)
            elif k == 'hair': ring(c, 210, 80, 110, 52)
        return 420, 400, [], d
    return builder


def F(kind, name, short, noun, wx, tag, rgb, land, roof, pitch, l0, l1, act, fl, bye, skin, hair, girl):
    return dict(kind=kind, name=name, short=short, noun=noun, wx=wx, tag=tag, rgb=rgb, land=land, roof=roof,
                pitch=pitch, l0=l0, l1=l1, act=act, fl=fl, bye=bye, skin=skin, hair=hair, girl=girl)


FRIENDS = [
    F('eye', 'MẮT', 'bạn Mắt', 'đôi mắt', 'để nhìn', 'ĐỂ NHÌN', (50, 125, 230),
      'ĐỒI NGẮM CẢNH', (60, 130, 230), 1.12,
      'Bíp bíp! Ồ, cảnh đẹp quá!', 'Ai có đôi mắt to tròn kia nhỉ?',
      'Mắt để nhìn! Bé nhìn thấy ông mặt trời, ngôi sao, quả bóng!',
      'Không dụi mắt bằng tay bẩn bé nhé!', 'Chớp chớp! Hẹn gặp lại!', SKIN, HAIR, False),
    F('nose', 'MŨI', 'bạn Mũi', 'cái mũi', 'để ngửi', 'ĐỂ NGỬI', (255, 140, 30),
      'TIỆM BÁNH', (245, 140, 40), 1.06,
      'Bíp bíp! Ồ, thơm quá!', 'Ai đang hít hà mùi thơm kia nhỉ?',
      'Mũi để ngửi! Bé ngửi thấy bông hoa, bánh mì, quả cam! Hít hà!',
      'Hắt xì thì lấy tay áo che lại nhé!', 'Hít hà! Hẹn gặp lại!', SKIN2, HAIR, True),
    F('ear', 'TAI', 'bạn Tai', 'đôi tai', 'để nghe', 'ĐỂ NGHE', (150, 85, 205),
      'NHÀ ÂM NHẠC', (150, 90, 200), 1.16,
      'Bíp bíp! Ồ, có tiếng nhạc!', 'Ai đang lắng nghe kia nhỉ?',
      'Tai để nghe! Bé nghe tiếng chuông, tiếng trống, tiếng chim hót!',
      'Bé không cho vật nhỏ vào tai nhé!', 'Nghe rõ rồi! Hẹn gặp lại!', SKIN, HAIR2, False),
    F('mouth', 'MIỆNG', 'bạn Miệng', 'cái miệng', 'để nói và ăn', 'ĐỂ NÓI VÀ ĂN', (235, 55, 75),
      'LỚP HỌC', (230, 70, 80), 1.2,
      'Bíp bíp! Đến lớp học rồi!', 'Ai đang cười tươi kia nhỉ?',
      'Miệng để nói và ăn! Bé nói: xin chào, cảm ơn, xin lỗi!',
      'Bé nhớ nói lời hay, ý đẹp nhé!', 'Cảm ơn Bíp! Hẹn gặp lại!', SKIN2, HAIR, True),
    F('tooth', 'RĂNG', 'bạn Răng', 'hàm răng', 'để nhai', 'ĐỂ NHAI', (40, 170, 170),
      'PHÒNG NHA SĨ', (60, 180, 180), 1.1,
      'Bíp bíp! Đi tiếp nào!', 'Ai có hàm răng trắng tinh kia?',
      'Răng để nhai! Bé đánh răng với bàn chải, kem đánh răng, cốc nước!',
      'Đánh răng sáng và tối mỗi ngày nhé!', 'Trắng tinh! Hẹn gặp lại!', SKIN, HAIR2, False),
    F('hand', 'BÀN TAY', 'bạn Bàn Tay', 'bàn tay', 'để cầm và vỗ tay', 'ĐỂ CẦM, VỖ TAY', (80, 185, 75),
      'SÂN CHƠI', (80, 170, 80), 1.0,
      'Bíp bíp! Ồ, sân chơi đây rồi!', 'Ai đang giơ hai tay chào kia?',
      'Bàn tay để cầm và vỗ tay! Mình cùng vỗ tay nào: một, hai, ba!',
      'Rửa tay bằng xà phòng trước khi ăn nhé!', 'Vỗ tay nào! Hẹn gặp lại!', SKIN2, HAIR, True),
    F('foot', 'BÀN CHÂN', 'bạn Bàn Chân', 'bàn chân', 'để đi, chạy, nhảy', 'ĐỂ ĐI, CHẠY, NHẢY', (150, 98, 55),
      'SÂN BÓNG', (90, 170, 80), 0.94,
      'Bíp bíp! Ồ, sân bóng rộng quá!', 'Ai đang nhún nhảy kia nhỉ?',
      'Bàn chân để đi, chạy, nhảy! Bé bước nào: một bước, hai bước, ba bước!',
      'Đi dép khi ra ngoài để bảo vệ đôi chân nhé!', 'Nhảy lò cò! Hẹn gặp lại!', SKIN, HAIR, False),
    F('hair', 'MÁI TÓC', 'bạn Mái Tóc', 'mái tóc', 'ở trên đầu', 'Ở TRÊN ĐẦU', (240, 100, 165),
      'TIỆM CẮT TÓC', (255, 120, 180), 1.18,
      'Bíp bíp! Sắp về nhà rồi!', 'Ai có mái tóc và chiếc nơ xinh kia?',
      'Mái tóc ở trên đầu! Bé chải tóc với cái lược, chiếc nơ, cái mũ!',
      'Gội đầu cho tóc sạch thơm nhé!', 'Gọn gàng rồi! Hẹn gặp lại!', SKIN2, HAIR2, True),
]


def cap(s): return s[0].upper() + s[1:]


SHIRT = dict(eye=(70, 140, 235), nose=(255, 150, 50), ear=(160, 100, 215), mouth=(240, 80, 95), tooth=(60, 185, 185),
             hand=(90, 190, 85), foot=(190, 140, 90), hair=(255, 130, 185))
for f in FRIENDS:
    f['job'] = f['wx']
    BUILDERS[f['kind']] = make_kid(f['kind'], SHIRT[f['kind']], f['skin'], f['hair'], f['girl'])
    R.VEH[f['kind']] = Veh(f['kind'])

_icons = {}
def icon(k, sz=200):
    key = (k, sz)
    if key not in _icons:
        c = Cv(200, 200, 2)
        c.el(100, 100, 96, 96, (255, 250, 235), None)
        part(c, k, 100 + (8 if k == 'hand' else 0), 100 + (10 if k in ('hair', 'hand') else 0), 1.25)
        _icons[key] = C.fit_img(c.img(), sz, sz)
    return _icons[key]


_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    Y_ = (255, 210, 40); G_ = (80, 185, 75); B_ = (50, 125, 230); P_ = (150, 85, 205); R_ = (235, 55, 60)
    if name == 'sun':
        for a in range(8):
            ang = math.radians(a * 45)
            c.ln([(80 + 50 * math.cos(ang), 80 + 50 * math.sin(ang)), (80 + 74 * math.cos(ang), 80 + 74 * math.sin(ang))], Y_, 9)
        c.el(80, 80, 44, 44, Y_, OL, 5)
        c.el(66, 75, 5, 6, OL, None); c.el(94, 75, 5, 6, OL, None); c.arc(80, 88, 12, 20, 160, OL, 4)
    elif name == 'star':
        c.poly(star_pts(80, 84, 66), Y_, OL, 5)
    elif name == 'ball':
        c.el(80, 80, 62, 62, B_, OL, 5); c.arc(80, 80, 62, 200, 340, (255, 255, 255), 8)
        c.arc(80, 80, 62, 20, 160, R_, 8)
    elif name == 'flower':
        for a in range(5):
            ang = math.radians(a * 72 - 90)
            c.el(80 + 36 * math.cos(ang), 70 + 36 * math.sin(ang), 26, 26, (255, 130, 185), OL, 4)
        c.el(80, 70, 20, 20, Y_, OL, 4); c.ln([(80, 100), (80, 155)], G_, 7)
    elif name == 'bread':
        c.el(80, 85, 68, 42, (225, 165, 85), OL, 5)
        for k in range(3): c.ln([(48 + k * 30, 65), (62 + k * 30, 105)], (180, 115, 50), 6)
    elif name == 'orange':
        c.el(80, 88, 52, 52, (255, 140, 30), OL, 5); c.el(60, 68, 12, 9, (255, 255, 255), None)
        c.ln([(80, 36), (84, 22)], (110, 70, 40), 6); c.el(98, 26, 14, 8, G_, OL, 3)
    elif name == 'bell':
        c.poly([(40, 120), (55, 50), (105, 50), (120, 120)], Y_, OL, 5)
        c.el(80, 52, 26, 22, Y_, OL, 5); c.rr(32, 115, 128, 130, 6, Y_, OL, 5)
        c.el(80, 140, 12, 12, (200, 140, 30), OL, 4); c.el(80, 28, 8, 8, None, OL, 5)
    elif name == 'drum':
        c.rr(25, 55, 135, 135, 12, R_, OL, 5)
        for k in range(4): c.ln([(25 + k * 37, 60), (44 + k * 37, 130)], (255, 230, 120), 5)
        c.el(80, 55, 55, 18, (250, 245, 230), OL, 5)
        c.ln([(110, 40), (150, 10)], OL, 7); c.el(150, 10, 8, 8, (255, 255, 255), OL, 3)
    elif name == 'bird':
        c.el(80, 90, 52, 40, B_, OL, 5); c.el(115, 62, 28, 26, B_, OL, 5)
        c.poly([(138, 58), (158, 66), (138, 72)], (255, 170, 40), OL, 3)
        c.el(120, 56, 5, 6, OL, None); c.el(70, 92, 28, 16, shade(B_, 1.3), OL, 3)
        c.poly([(30, 85), (5, 70), (10, 100)], B_, OL, 4)
    elif name.startswith('say'):
        txt = ['XIN CHÀO', 'CẢM ƠN', 'XIN LỖI'][int(name[3])]
        c.rr(8, 18, 152, 118, 26, (255, 255, 255), OL, 5)
        c.poly([(45, 114), (40, 150), (80, 114)], (255, 255, 255), OL, 5)
        c.rr(47, 104, 78, 118, 2, (255, 255, 255), None)
        im = c.img()
        t = C.fit_text(txt, 44, [(235, 55, 75), (80, 160, 75), (50, 125, 230)][int(name[3])], 130)
        im.alpha_composite(t, ((160 - t.width) // 2, 68 - t.height // 2))
        _items[name] = im
        return im
    elif name == 'brush':
        c.ln([(20, 140), (115, 45)], OL, 22); c.ln([(20, 140), (115, 45)], (80, 160, 230), 13)
        c.rr(98, 15, 150, 55, 6, (255, 255, 255), OL, 4)
        c.rr(105, 22, 143, 40, 4, (120, 210, 230), None)
    elif name == 'paste':
        c.poly([(20, 60), (120, 40), (120, 120), (20, 100)], (255, 255, 255), OL, 5)
        c.rr(118, 60, 148, 100, 6, (80, 160, 230), OL, 4)
        c.ln([(40, 70), (100, 60)], (235, 55, 75), 8); c.ln([(40, 90), (100, 90)], (80, 160, 230), 8)
    elif name == 'cup':
        c.poly([(40, 35), (120, 35), (110, 145), (50, 145)], (120, 200, 250), OL, 5)
        c.el(80, 35, 40, 10, (200, 235, 255), OL, 4)
        c.el(66, 90, 8, 30, (220, 245, 255), None)
    elif name == 'clap':
        part(c, 'hand', 88, 78, 1.0)
        for a in (-60, -30, 0):
            ang = math.radians(a - 90)
            c.ln([(80 + 70 * math.cos(ang), 75 + 70 * math.sin(ang)), (80 + 82 * math.cos(ang), 75 + 82 * math.sin(ang))], Y_, 6)
    elif name == 'step':
        part(c, 'foot', 80, 85, 1.2)
    elif name == 'comb':
        c.rr(15, 50, 145, 80, 8, (255, 130, 185), OL, 5)
        for k in range(12): c.rr(22 + k * 10.5, 78, 28 + k * 10.5, 120, 2, (255, 130, 185), OL, 2)
    elif name == 'bow':
        c.poly([(80, 80), (15, 35), (15, 125)], (255, 120, 170), OL, 5); c.poly([(80, 80), (145, 35), (145, 125)], (255, 120, 170), OL, 5)
        c.el(80, 80, 18, 18, (240, 90, 150), OL, 4)
    elif name == 'hat':
        c.el(80, 105, 74, 24, (250, 215, 120), OL, 5)
        c.pie(80, 100, 45, 180, 360, (250, 215, 120)); c.arc(80, 100, 45, 180, 360, OL, 5)
        c.rr(36, 88, 124, 100, 2, (235, 70, 90), None)
    im = c.img(); _items[name] = im
    return im


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=84):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, text_img(s, sz, col, OL, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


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
ITEMS = {'eye': ['sun', 'star', 'ball'], 'nose': ['flower', 'bread', 'orange'], 'ear': ['bell', 'drum', 'bird'],
         'mouth': ['say0', 'say1', 'say2'], 'tooth': ['brush', 'paste', 'cup'], 'hand': ['clap'] * 3,
         'foot': ['step'] * 3, 'hair': ['comb', 'bow', 'hat']}
SAY = {'eye': ('NHÌN NÀO!', 'KHÔNG DỤI MẮT!'), 'nose': ('HÍT HÀ!', 'CHE KHI HẮT XÌ!'), 'ear': ('NGHE NÀO!', 'GIỮ TAI SẠCH!'),
       'mouth': ('XIN CHÀO!', 'LỜI HAY Ý ĐẸP!'), 'tooth': ('NHAI NHAI!', 'ĐÁNH RĂNG NHÉ!'), 'hand': ('VỖ TAY!', 'RỬA TAY NHÉ!'),
       'foot': ('NHẢY NÀO!', 'ĐI DÉP NHÉ!'), 'hair': ('CHẢI TÓC!', 'GỘI ĐẦU NHÉ!')}


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    imgs = [C.fit_img(item(n), 170, 170) for n in ITEMS[kind]]
    count_imgs(frame, ta, imgs)
    a, b = SAY[kind]
    snd_text(frame, a, 1500, 300, ta, 6.3, FBY[kind]['rgb'])
    snd_text(frame, b, 1500, 300, ta, 8.4, (255, 255, 255))
    return True


def quiz_icon(o):
    return icon(o['kind'], 200)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'ĐÂU LÀ', f['name'] + '?', ORANGE


def quiz_voice(f):
    return ('Đố các bạn: đâu là ' + f['noun'] + '?',
            'Đúng rồi! Đây là ' + f['noun'] + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=False, quiz_voice=quiz_voice,
    teaser='TẬP 28: BÉ HỌC CƠ THỂ!', title1='BÉ HỌC', title2='BỘ PHẬN CƠ THỂ',
    subtitle='Cùng xe Bíp: mắt, mũi, tai, miệng, tay, chân…',
    preview_title='HÔM NAY HỌC VỀ CƠ THỂ!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp màu cam đây!'),
                   (22, 26.8, 'Mình đi gặp tám bạn nhỏ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Cơ thể của bé thật kỳ diệu đó!'),
                 (4.6, 'N', 'Bé học bộ phận cơ thể!'), (6.0, 'N', 'Mắt, mũi, tai, miệng, tay, chân!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp màu cam đây!'),
                 (17.2, 'N', 'Mỗi bộ phận có một việc riêng! Mình cùng tìm hiểu nhé!'),
                 (22, 'B', 'Mình đi gặp tám bạn nhỏ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['noun']) + ' ' + f['wx'] + '!',
    parade_title='CÁC BẠN NHỎ DIỄU HÀNH!', parade_voice='Các bạn nhỏ cùng diễu hành nào!',
    parade_line=lambda f: cap(f['noun']) + ' ' + f['wx'] + '!',
    grid_title='TẤT CẢ CÁC BẠN NHỎ!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='name',
    out='/home/claude/work/B28',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('BÉ HỌC CƠ THỂ', 'Mắt • Mũi • Tai • Miệng • Tay • Chân', 'TẬP 28', ['eye', 'hand', 'ear'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

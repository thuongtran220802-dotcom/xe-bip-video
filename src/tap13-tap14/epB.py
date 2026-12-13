"""Tập 14: Bé học thói quen tốt cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

CHEEK = (255, 150, 170); WATER = (150, 215, 255); FOAM = (255, 255, 255)


def face(c, x, y, s, blink):
    eyes(c, [(x - 0.42 * s, y), (x + 0.42 * s, y)], 0.17 * s, blink)
    c.el(x - 0.75 * s, y + 0.38 * s, 0.15 * s, 0.09 * s, CHEEK, None)
    c.el(x + 0.75 * s, y + 0.38 * s, 0.15 * s, 0.09 * s, CHEEK, None)
    c.arc(x, y + 0.22 * s, 0.26 * s, 25, 155, OL, 6)


def draw_char(c, k, blink=0):
    if k == 'brush':
        col = (80, 170, 240)
        c.el(200, 22, 70, 20, (120, 225, 230), OL, 4)
        for j in range(5):
            c.rr(146 + j * 22, 30, 164 + j * 22, 92, 6, (255, 255, 255), OL, 3)
        c.rr(130, 86, 270, 170, 34, col, OL, 6)
        c.rr(150, 150, 250, 396, 48, col, OL, 6)
        c.rr(168, 330, 232, 350, 8, (255, 255, 255), None)
        face(c, 200, 225, 100, blink)
    elif k == 'soap':
        for (x, y, r) in [(120, 180, 40), (180, 150, 52), (250, 165, 44), (300, 195, 30), (90, 120, 22), (230, 95, 26)]:
            c.el(x, y, r, r, (235, 245, 255), OL, 4)
            c.el(x - r * 0.35, y - r * 0.35, r * 0.2, r * 0.2, (255, 255, 255), None)
        c.rr(50, 200, 350, 396, 70, (255, 160, 200), OL, 6)
        c.rr(80, 215, 320, 240, 12, (255, 200, 225), None)
        face(c, 200, 290, 120, blink)
    elif k == 'cup':
        c.poly([(100, 90), (300, 90), (272, 396), (128, 396)], (225, 245, 255), OL, 6)
        c.poly([(112, 180), (288, 180), (272, 384), (128, 384)], WATER, None)
        c.ln([(112, 180), (288, 180)], (90, 170, 230), 5)
        c.ln([(130, 110), (145, 360)], (255, 255, 255), 8)
        c.poly([(100, 90), (300, 90), (272, 396), (128, 396)], None, OL, 6)
        c.el(200, 90, 100, 14, (240, 250, 255), OL, 5)
        face(c, 200, 260, 105, blink)
    elif k == 'veg':
        for a in (-30, 0, 30):
            ra = math.radians(a - 90)
            c.el(200 + 55 * math.cos(ra), 100 + 55 * math.sin(ra), 26, 48, (80, 180, 70), OL, 4)
        c.poly([(95, 140), (305, 140), (220, 390), (180, 390)], (255, 140, 30), OL, 6)
        c.el(200, 140, 105, 34, (255, 140, 30), OL, 6)
        c.el(200, 140, 98, 28, (255, 140, 30), None)
        for (y, w) in [(300, 40), (340, 25)]:
            c.ln([(200 - w, y), (200 - w + 22, y)], (215, 100, 20), 5)
        face(c, 200, 205, 100, blink)
    elif k == 'toybox':
        c.el(130, 150, 50, 50, (240, 70, 80), OL, 5)
        c.ln([(90, 140), (170, 140)], (255, 255, 255), 6)
        c.rr(210, 90, 300, 180, 10, (60, 150, 240), OL, 5)
        c.el(255, 135, 16, 16, (255, 220, 60), None)
        c.rr(50, 170, 350, 396, 24, (255, 200, 50), OL, 6)
        c.rr(40, 160, 360, 205, 16, (255, 120, 40), OL, 6)
        for (x, y) in [(90, 360), (310, 360)]:
            c.poly(star_pts(x, y, 22), (255, 255, 255), None)
        face(c, 200, 280, 110, blink)
    elif k == 'bin':
        c.rr(160, 58, 240, 90, 14, (40, 120, 60), OL, 5)
        c.rr(70, 82, 330, 132, 20, (60, 160, 80), OL, 6)
        c.poly([(92, 130), (308, 130), (282, 396), (118, 396)], (90, 190, 100), OL, 6)
        for x in (150, 250):
            c.ln([(x, 150), (x - 4 if x < 200 else x + 4, 380)], (60, 160, 80), 6)
        face(c, 200, 240, 110, blink)
    elif k == 'tub':
        for (x, y, r) in [(90, 200, 40), (150, 180, 50), (215, 186, 46), (280, 176, 50), (330, 205, 34)]:
            c.el(x, y, r, r, FOAM, OL, 4)
        c.el(140, 120, 18, 18, (235, 245, 255), OL, 3); c.el(250, 110, 24, 24, (235, 245, 255), OL, 3)
        c.rr(100, 360, 130, 396, 8, (200, 170, 90), OL, 4); c.rr(270, 360, 300, 396, 8, (200, 170, 90), OL, 4)
        c.rr(30, 200, 370, 372, 70, (110, 200, 240), OL, 6)
        c.rr(20, 196, 380, 230, 16, (250, 250, 255), OL, 5)
        face(c, 200, 285, 105, blink)
    elif k == 'pillow':
        c.poly([(260, 120), (330, 40), (360, 150)], (90, 110, 220), OL, 5)
        c.el(334, 36, 20, 20, (255, 255, 255), OL, 4)
        c.rr(30, 150, 370, 390, 90, (190, 175, 250), OL, 6)
        c.rr(60, 175, 340, 200, 12, (215, 205, 255), None)
        for (x, y) in [(80, 330), (320, 330), (90, 220)]:
            c.poly(star_pts(x, y, 18), (255, 230, 90), None)
        face(c, 200, 265, 115, blink)


def make_char(k):
    def builder():
        def d(c, blink, light):
            draw_char(c, k, blink)
        return 400, 400, [], d
    return builder


FRIENDS = [
    dict(kind='brush', name='BÀN CHẢI', short='bàn chải', hab='đánh răng', tag='ĐÁNH RĂNG', rgb=(60, 150, 235),
         land='PHÒNG TẮM', roof=(60, 150, 235), pitch=1.12,
         l0='Bíp bíp! Chào buổi sáng!', l1='Ơ, ai có mái tóc trắng xù kia nhỉ?',
         act='Bé đánh răng sáng và tối. Chải chải, sạch bong!',
         fl='Đánh răng mỗi sáng và tối nhé, răng sẽ trắng khỏe!', bye='Chải chải! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='soap', name='XÀ PHÒNG', short='xà phòng', hab='rửa tay', tag='RỬA TAY', rgb=(240, 110, 170),
         land='BỒN RỬA TAY', roof=(240, 120, 170), pitch=1.2,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai có nhiều bong bóng thế kia?',
         act='Bé rửa tay bằng xà phòng trước khi ăn. Kì cọ, kì cọ!',
         fl='Rửa tay sạch thì vi trùng chạy mất!', bye='Bong bóng bay! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='veg', name='BẠN CÀ RỐT', short='bạn cà rốt', hab='ăn rau củ', tag='ĂN RAU CỦ', rgb=(245, 130, 20),
         land='NHÀ BẾP', roof=(245, 140, 30), pitch=1.0,
         l0='Bíp bíp! Thơm quá đi!', l1='Ơ, ai có cái lá xanh trên đầu kia?',
         act='Bé ăn rau củ: cà rốt, bông cải, cà chua! Ngon quá!',
         fl='Ăn rau củ giúp bé cao lớn, khỏe mạnh!', bye='Ăn rau nhé! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='cup', name='CỐC NƯỚC', short='cốc nước', hab='uống nước', tag='UỐNG NƯỚC', rgb=(60, 160, 230),
         land='BÀN ĂN', roof=(90, 180, 240), pitch=1.08,
         l0='Bíp bíp! Trời nắng quá!', l1='Ai trong veo, mát lạnh thế kia?',
         act='Bé uống đủ nước mỗi ngày: một cốc, hai cốc, ba cốc!',
         fl='Uống nước rồi, bé chơi khỏe hơn nhé!', bye='Ực ực! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='toybox', name='HỘP ĐỒ CHƠI', short='hộp đồ chơi', hab='dọn đồ chơi', tag='DỌN ĐỒ CHƠI', rgb=(240, 170, 20),
         land='PHÒNG CHƠI', roof=(255, 190, 40), pitch=0.95,
         l0='Bíp bíp! Đến phòng chơi rồi!', l1='Ơ, ai đang ôm quả bóng kia nhỉ?',
         act='Chơi xong, bé cất đồ chơi vào hộp: một, hai, ba!',
         fl='Phòng gọn gàng, bé vui, mẹ cũng vui!', bye='Gọn gàng nhé! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='bin', name='THÙNG RÁC', short='thùng rác', hab='bỏ rác đúng chỗ', tag='BỎ RÁC ĐÚNG CHỖ', rgb=(70, 170, 80),
         land='CÔNG VIÊN', roof=(70, 170, 80), pitch=0.85,
         l0='Bíp bíp! Công viên đẹp quá!', l1='Ai mặc áo xanh lá đứng kia nhỉ?',
         act='Bé bỏ rác vào thùng: vỏ chuối, giấy, vỏ hộp sữa!',
         fl='Bỏ rác đúng chỗ, công viên luôn sạch đẹp!', bye='Sạch đẹp nhé! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='tub', name='BỒN TẮM', short='bồn tắm', hab='tắm sạch', tag='TẮM SẠCH', rgb=(60, 170, 230),
         land='NHÀ CỦA BÉ', roof=(90, 180, 240), pitch=1.04,
         l0='Bíp bíp! Chiều rồi đó!', l1='Ơ, ai đội nhiều bọt trắng thế kia?',
         act='Bé tắm sạch sẽ mỗi ngày. Bọt xà phòng thơm quá!',
         fl='Tắm xong người thơm tho, mát mẻ!', bye='Thơm tho nhé! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='pillow', name='CÁI GỐI', short='cái gối', hab='đi ngủ sớm', tag='NGỦ SỚM', rgb=(140, 110, 230),
         land='PHÒNG NGỦ', roof=(150, 120, 230), pitch=0.92,
         l0='Bíp bíp! Trời tối rồi!', l1='Ai mềm mềm, êm êm thế kia?',
         act='Buổi tối, bé đi ngủ sớm. Ngủ ngon nhé!',
         fl='Ngủ sớm thì sáng mai bé dậy thật khỏe!', bye='Chúc ngủ ngon! Hẹn gặp lại!'),
]


def cap(s): return s[0].upper() + s[1:]


for f in FRIENDS:
    f['job'] = 'giúp bé ' + f['hab']
    BUILDERS[f['kind']] = make_char(f['kind'])
    R.VEH[f['kind']] = Veh(f['kind'])

_mini = {}
def mini(k, sz=200):
    key = (k, sz)
    if key not in _mini:
        c = Cv(400, 400, 2); draw_char(c, k)
        im = c.img(); im = im.crop(im.getbbox())
        _mini[key] = C.fit_img(im, sz, sz)
    return _mini[key]


_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'cup':
        c.poly([(45, 30), (115, 30), (105, 140), (55, 140)], (225, 245, 255), OL, 5)
        c.poly([(50, 70), (110, 70), (104, 134), (56, 134)], WATER, None)
        c.poly([(45, 30), (115, 30), (105, 140), (55, 140)], None, OL, 5)
    elif name == 'carrot':
        c.el(80, 30, 14, 26, (80, 180, 70), OL, 3)
        c.poly([(45, 50), (115, 50), (82, 150), (78, 150)], (255, 140, 30), OL, 5)
    elif name == 'broc':
        c.rr(68, 90, 92, 150, 8, (150, 210, 110), OL, 4)
        for (x, y, r) in [(55, 75, 30), (105, 75, 30), (80, 50, 34)]:
            c.el(x, y, r, r, (60, 160, 70), OL, 4)
    elif name == 'tomato':
        c.el(80, 90, 55, 50, (235, 60, 60), OL, 5)
        c.poly(star_pts(80, 45, 22, n=5, inner=0.4), (80, 170, 70), OL, 3)
    elif name == 'ball':
        c.el(80, 80, 55, 55, (240, 70, 80), OL, 5)
        c.ln([(28, 70), (132, 70)], (255, 255, 255), 8)
    elif name == 'block':
        c.rr(30, 30, 130, 130, 12, (60, 150, 240), OL, 5)
        c.el(80, 80, 22, 22, (255, 220, 60), None)
    elif name == 'duck':
        c.el(70, 100, 55, 38, (255, 215, 60), OL, 5)
        c.el(105, 55, 30, 30, (255, 215, 60), OL, 5)
        c.poly([(130, 52), (155, 60), (130, 68)], (255, 150, 30), OL, 3)
        c.el(110, 48, 5, 5, OL, None)
    elif name == 'peel':
        c.poly([(80, 40), (40, 130), (65, 105), (80, 140), (95, 105), (120, 130)], (255, 220, 60), OL, 5)
        c.rr(72, 22, 88, 44, 4, (140, 100, 60), OL, 3)
    elif name == 'paper':
        c.poly([(40, 50), (75, 30), (120, 55), (110, 120), (70, 135), (35, 105)], (250, 250, 250), OL, 5)
        c.ln([(60, 60), (95, 100)], (180, 180, 190), 4)
    elif name == 'milk':
        c.poly([(50, 50), (80, 25), (110, 50)], (100, 170, 240), OL, 4)
        c.rr(50, 50, 110, 140, 6, (250, 250, 255), OL, 5)
        c.rr(50, 80, 110, 110, 0, (100, 170, 240), None)
        c.rr(50, 50, 110, 140, 6, None, OL, 5)
    elif name == 'tooth':
        c.poly([(30, 50), (130, 50), (120, 120), (100, 150), (85, 110), (75, 110), (60, 150), (40, 120)], (255, 255, 255), OL, 5)
        c.el(80, 50, 52, 32, (255, 255, 255), OL, 5)
        c.el(80, 52, 48, 26, (255, 255, 255), None)
        eyes(c, [(62, 70), (98, 70)], 8, 0)
        c.arc(80, 82, 12, 20, 160, OL, 4)
    elif name == 'minibrush':
        c.rr(10, 70, 150, 90, 10, (80, 170, 240), OL, 4)
        for j in range(4):
            c.rr(100 + j * 12, 40, 108 + j * 12, 72, 3, (255, 255, 255), OL, 2)
    elif name == 'bubble':
        c.el(80, 80, 60, 60, (225, 240, 255), OL, 4)
        c.el(58, 58, 14, 14, (255, 255, 255), None)
    elif name == 'spark':
        c.poly(star_pts(80, 80, 60, n=4, inner=0.3), (255, 250, 200), OL, 4)
    elif name == 'box':
        c.rr(15, 60, 145, 150, 12, (255, 200, 50), OL, 5)
        c.rr(8, 50, 152, 72, 8, (255, 120, 40), OL, 5)
    elif name == 'minibin':
        c.rr(30, 30, 130, 52, 8, (60, 160, 80), OL, 5)
        c.poly([(38, 52), (122, 52), (112, 150), (48, 150)], (90, 190, 100), OL, 5)
    elif name == 'moon':
        c.el(80, 80, 60, 60, (255, 230, 120), OL, 5)
        c.el(108, 62, 52, 52, (0, 0, 0, 0), None)
    elif name == 'z':
        im = text_img('Z', 120, (190, 175, 250), OL, 10)
        _items[name] = im; return im
    im = c.img(); _items[name] = im
    return im


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255)):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, text_img(s, 84, col, OL, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def count_items(frame, ta, names, x0=1300, y=380):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((6.0 - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 200; yy = y + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(names[k]), x, yy, p * 1.25)
        paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, yy - 130, p)


def fly_into(frame, ta, names, tx, ty, starts=((1450, 820), (1830, 860), (1600, 880))):
    for k in range(3):
        tk = 1.4 + 1.3 * k
        sx, sy = starts[k]
        if ta < tk:
            paste_scaled(frame, item(names[k]), sx, sy, 0.8)
            continue
        p = clamp((ta - tk) / 0.9)
        if p >= 1: continue
        e = ease_out(p)
        x = sx + (tx - sx) * e; y = sy + (ty - sy) * e - 260 * math.sin(math.pi * p)
        paste_scaled(frame, item(names[k]).rotate(360 * p), x, y, 0.8 * (1 - 0.4 * p))
    for k in range(3):
        tk = 1.4 + 1.3 * k + 0.9
        if ta >= tk:
            paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), tx - 140 + 140 * k, ty - 230,
                         back_out((ta - tk) / 0.3))


FBY = {f['kind']: f for f in FRIENDS}


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    d = ImageDraw.Draw(frame)
    top = GROUND - 400
    if kind == 'brush':
        tx, ty = 1660, 560
        paste_scaled(frame, item('tooth'), tx, ty, 2.4)
        if ta < 7:
            paste_scaled(frame, item('minibrush'), tx + 60 * math.sin(ta * 10), ty - 40 + 30 * math.sin(ta * 3), 1.6)
            for k in range(6):
                p = ((ta * 0.6) + k / 6) % 1
                paste_scaled(frame, item('bubble'), tx - 150 + k * 60, ty - 120 - 200 * p, 0.35 * (1 - p))
            for k in range(2):
                snd_text(frame, 'CHẢI CHẢI!', tx, ty - 330, ta, 0.8 + 3 * k)
        else:
            R.stars_burst(frame, tx, ty, ta - 7)
            snd_text(frame, 'SẠCH BONG!', tx, ty - 330, ta, 7.2, (255, 215, 60))
        return True
    if kind == 'soap':
        sx, sy = 1660, 760
        d.rounded_rectangle([sx - 180, sy - 30, sx + 180, sy + 60], 30, fill=(240, 245, 250), outline=OL, width=5)
        d.rectangle([sx - 10, sy - 170, sx + 10, sy - 30], fill=(170, 175, 190), outline=OL, width=3)
        d.line([(sx, sy - 170), (sx - 70, sy - 170)], fill=(170, 175, 190), width=16)
        for k in range(4):
            p = ((ta * 1.5) + k / 4) % 1
            d.ellipse([sx - 70 - 7, sy - 160 + 120 * p - 10, sx - 70 + 7, sy - 160 + 120 * p + 10], fill=WATER, outline=(60, 130, 200), width=2)
        for k in range(10):
            p = ((ta * 0.35) + k / 10) % 1
            x = sx - 160 + (k * 37) % 320 + 30 * math.sin(ta * 2 + k)
            paste_scaled(frame, item('bubble'), x, sy - 40 - 520 * p, (0.3 + 0.25 * (k % 3) / 2) * clamp(min(p * 8, (1 - p) * 4)))
        snd_text(frame, 'KÌ CỌ!', sx, 300, ta, 1.0)
        snd_text(frame, 'KÌ CỌ!', sx, 300, ta, 3.6)
        snd_text(frame, 'TAY SẠCH RỒI!', sx - 60, 300, ta, 7.0, (255, 215, 60))
        return True
    if kind == 'veg':
        count_items(frame, ta, ['carrot', 'broc', 'tomato'])
        snd_text(frame, 'NGON QUÁ!', 1500, 300, ta, 7.0, (255, 215, 60))
        return True
    if kind == 'cup':
        count_items(frame, ta, ['cup', 'cup', 'cup'])
        snd_text(frame, 'ỰC ỰC!', 1600, 300, ta, 7.0, (120, 200, 255))
        return True
    if kind == 'toybox':
        tx, ty = 1660, 640
        fly_into(frame, ta, ['ball', 'block', 'duck'], tx, ty)
        paste_scaled(frame, item('box'), tx, ty + 60, 2.0)
        snd_text(frame, 'GỌN GÀNG!', tx, 300, ta, 6.0, (255, 215, 60))
        return True
    if kind == 'bin':
        tx, ty = 1660, 640
        fly_into(frame, ta, ['peel', 'paper', 'milk'], tx, ty)
        paste_scaled(frame, item('minibin'), tx, ty + 60, 2.0)
        snd_text(frame, 'VÀO THÙNG!', tx, 300, ta, 6.0, (120, 230, 120))
        return True
    if kind == 'tub':
        hx, hy = 1660, 250
        d.line([(hx + 120, 120), (hx + 120, hy - 20), (hx + 40, hy - 20)], fill=(170, 175, 190), width=16)
        d.chord([hx - 80, hy - 60, hx + 80, hy + 40], 0, 180, fill=(190, 195, 210), outline=OL, width=4)
        rnd = random.Random(3)
        for k in range(16):
            p = ((ta * 1.4) + k / 16) % 1
            x = hx - 60 + (k * 41) % 120 + 40 * p * (1 if k % 2 else -1)
            y = hy + 20 + 520 * p
            d.ellipse([x - 7, y - 11, x + 7, y + 11], fill=WATER, outline=(60, 130, 200), width=2)
        for k in range(6):
            p = ((ta * 0.4) + k / 6) % 1
            paste_scaled(frame, item('bubble'), fx + 60 + k * 55, top + 120 - 300 * p, 0.35 * clamp((1 - p) * 4))
        snd_text(frame, 'ÀO ÀO!', hx, 520, ta, 1.0, (120, 200, 255))
        snd_text(frame, 'THƠM QUÁ!', hx, 520, ta, 6.5, (255, 215, 60))
        return True
    if kind == 'pillow':
        a = clamp(ta / 1.5) * clamp((12 - ta) / 1.0)
        ov = Image.new('RGB', (W, 790), (30, 40, 100))
        reg = frame.crop((0, 0, W, 790))
        frame.paste(Image.blend(reg, ov, 0.55 * a), (0, 0))
        if a > 0.05:
            paste_scaled(frame, item('moon'), 1380, 230, 1.6 * a)
            rnd = random.Random(8)
            for k in range(14):
                x = rnd.randint(1100, 1880); y = rnd.randint(60, 480)
                tw = 0.6 + 0.4 * math.sin(ta * 3 + k)
                d = ImageDraw.Draw(frame)
                d.polygon(star_pts(x, y, 14 * tw), fill=(255, 235, 120))
        for k in range(3):
            p = ((ta * 0.35) + k / 3) % 1
            paste_scaled(frame, item('z'), fx + 360 + 120 * p + 40 * k, top + 80 - 260 * p, (0.4 + 0.4 * p) * clamp((1 - p) * 4))
        snd_text(frame, 'NGỦ NGON!', 1640, 640, ta, 6.0, (255, 235, 120))
        return True
    return False


def quiz_icon(o):
    return mini(o['kind'], 200)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'AI GIÚP BÉ', f['tag'] + '?', ORANGE


def quiz_voice(f):
    return ('Đố các bạn: ai giúp bé ' + f['hab'] + '?',
            'Đúng rồi! ' + cap(f['short']) + ' giúp bé ' + f['hab'] + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=False, quiz_voice=quiz_voice,
    teaser='TẬP 14: THÓI QUEN TỐT!', title1='BÉ HỌC', title2='THÓI QUEN TỐT',
    subtitle='Cùng xe Bíp đánh răng, rửa tay, ngủ sớm',
    preview_title='HÔM NAY HỌC THÓI QUEN TỐT!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay mình học thói quen tốt. Đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Tám người bạn nhỏ đang chờ bé đó!'),
                 (4.6, 'N', 'Bé học thói quen tốt!'), (5.9, 'N', 'Cùng xe Bíp đánh răng, rửa tay, ngủ sớm nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay mình gặp bàn chải, xà phòng, cốc nước và nhiều bạn nữa!'),
                 (22, 'B', 'Hôm nay mình học thói quen tốt. Đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' giúp bé ' + f['hab'] + '!',
    parade_title='CÁC BẠN THÓI QUEN TỐT DIỄU HÀNH!', parade_voice='Các bạn nhỏ cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' giúp bé ' + f['hab'] + '!',
    grid_title='BÉ NHỚ THÓI QUEN TỐT NHÉ!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/B14',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('THÓI QUEN TỐT', 'Đánh răng • Rửa tay • Ăn rau • Ngủ sớm', 'TẬP 14', ['brush', 'pillow', 'soap'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

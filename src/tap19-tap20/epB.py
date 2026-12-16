"""Tập 20: Bé học nhạc cụ cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

CHEEK = (255, 150, 170)
GOLD = (255, 200, 50); WOOD = (190, 120, 60); DWOOD = (130, 80, 45)
RB = [(235, 60, 60), (255, 150, 40), (255, 215, 50), (80, 190, 80), (60, 150, 235), (70, 80, 190), (150, 90, 210)]


def face(c, x, y, blink, er=20, gap=40, mr=28, cheek=True):
    eyes(c, [(x - gap, y), (x + gap, y)], er, blink)
    c.arc(x, y + 22, mr, 25, 155, OL, 6)
    if cheek:
        c.el(x - gap - 26, y + 28, 16, 9, CHEEK, None); c.el(x + gap + 26, y + 28, 16, 9, CHEEK, None)


def draw_char(c, k, blink=0):
    if k == 'trong':          # trống
        c.ln([(110, 40), (210, 130)], WOOD, 16); c.el(110, 40, 16, 16, (255, 240, 220), OL, 4)
        c.ln([(300, 40), (200, 130)], WOOD, 16); c.el(300, 40, 16, 16, (255, 240, 220), OL, 4)
        c.rr(70, 150, 330, 360, 30, (235, 60, 70), OL, 6)
        for k2 in range(6):
            x = 85 + k2 * 46
            c.ln([(x, 175), (x + 23, 335), (x + 46, 175)], (255, 230, 120), 5)
        c.rr(60, 330, 340, 365, 12, (255, 215, 60), OL, 5)
        c.el(200, 150, 140, 42, (255, 245, 225), OL, 6)
        c.rr(60, 140, 340, 165, 10, (255, 215, 60), OL, 5)
        c.el(200, 136, 130, 30, (255, 245, 225), None)
        face(c, 200, 230, blink, 20, 42, 26)
    elif k == 'piano':        # đàn pi-a-nô
        c.rr(40, 60, 360, 300, 24, (150, 90, 210), OL, 6)
        c.rr(70, 85, 330, 175, 18, (255, 245, 225), OL, 5)
        c.rr(30, 200, 370, 255, 8, (255, 255, 255), OL, 5)
        for k2 in range(1, 10):
            c.ln([(30 + k2 * 34, 200), (30 + k2 * 34, 255)], OL, 3)
        for k2 in (0, 1, 3, 4, 5, 7, 8):
            c.rr(52 + k2 * 34, 200, 74 + k2 * 34, 232, 3, OL, None)
        c.rr(50, 300, 80, 370, 6, (120, 70, 180), OL, 5); c.rr(320, 300, 350, 370, 6, (120, 70, 180), OL, 5)
        face(c, 200, 118, blink, 18, 40, 22)
    elif k == 'ghita':        # đàn ghi-ta
        c.rr(182, 0, 218, 150, 8, DWOOD, OL, 5)
        c.rr(170, 0, 230, 40, 10, (90, 55, 35), OL, 5)
        c.el(200, 175, 92, 82, (245, 150, 60), OL, 6)
        c.el(200, 290, 125, 105, (245, 150, 60), OL, 6)
        c.el(200, 175, 87, 77, (245, 150, 60), None)
        c.el(200, 235, 34, 34, (90, 55, 35), OL, 5)
        c.rr(150, 320, 250, 340, 6, DWOOD, OL, 4)
        for dx in (-9, -3, 3, 9):
            c.ln([(200 + dx, 20), (200 + dx, 330)], (240, 240, 240), 2)
        face(c, 200, 160, blink, 17, 38, 20)
    elif k == 'ken':          # kèn trumpet
        c.rr(20, 205, 230, 245, 18, GOLD, OL, 5)
        c.rr(60, 255, 200, 285, 14, GOLD, OL, 5)
        c.ln([(200, 270), (230, 250)], GOLD, 20)
        for x in (90, 130, 170):
            c.rr(x - 13, 160, x + 13, 290, 6, (255, 220, 100), OL, 4)
            c.el(x, 155, 16, 10, (255, 240, 200), OL, 4)
        c.el(20, 225, 14, 26, (230, 170, 40), OL, 4)
        c.poly([(220, 200), (270, 120), (270, 330), (220, 250)], GOLD, OL, 5)
        c.el(300, 225, 95, 110, GOLD, OL, 6)
        c.el(300, 225, 75, 88, (255, 225, 120), None)
        face(c, 300, 210, blink, 17, 34, 22)
    elif k == 'sao':          # sáo trúc
        pts = [(40, 330), (360, 90)]
        c.ln(pts, OL, 82); c.ln(pts, (225, 195, 110), 70)
        for t in (0.12, 0.88):
            x = 40 + 320 * t; y = 330 - 240 * t
            c.ln([(x - 22, y - 30), (x + 22, y + 30)], (160, 120, 60), 8)
        for k2 in range(6):
            t = 0.5 + 0.06 * k2
            c.el(40 + 320 * t, 330 - 240 * t, 7, 7, (90, 60, 30), None)
        c.rr(80, 300, 100, 380, 6, (230, 60, 70), None)
        c.el(90, 385, 14, 18, (230, 60, 70), OL, 3)
        face(c, 140, 245, blink, 15, 30, 18, cheek=False)
        c.el(100, 285, 12, 7, CHEEK, None); c.el(190, 285, 12, 7, CHEEK, None)
    elif k == 'chuong':       # chuông
        c.el(200, 50, 30, 30, None, (200, 150, 40), 12)
        c.pie(200, 200, 135, 180, 360, GOLD)
        c.rr(65, 195, 335, 290, 10, GOLD, None)
        c.poly([(65, 270), (335, 270), (370, 320), (30, 320)], GOLD, None)
        c.arc(200, 200, 135, 180, 360, OL, 6)
        c.ln([(65, 200), (65, 270), (30, 320), (370, 320), (335, 270), (335, 200)], OL, 6)
        c.el(200, 345, 30, 30, (230, 120, 40), OL, 5)
        c.rr(60, 285, 340, 300, 6, (230, 60, 70), None)
        face(c, 200, 200, blink, 20, 42, 26)
    elif k == 'danbau':       # đàn bầu
        c.ln([(70, 230), (70, 50)], DWOOD, 10)
        c.el(70, 150, 32, 40, (240, 200, 120), OL, 5)
        c.ln([(70, 52), (380, 215)], (240, 240, 240), 3)
        c.rr(20, 210, 385, 330, 22, WOOD, OL, 6)
        c.rr(40, 300, 365, 318, 6, DWOOD, None)
        c.el(330, 260, 20, 20, (90, 55, 35), OL, 4)
        face(c, 200, 250, blink, 19, 40, 22)
    elif k == 'dango':        # đàn gõ
        for i, col in enumerate(RB):
            x = 40 + i * 47; h = 200 - i * 16
            c.rr(x, 250 - h / 2, x + 38, 250 + h / 2, 10, col, OL, 4)
            c.el(x + 19, 250 - h / 2 + 18, 5, 5, (255, 255, 255), None)
        c.rr(25, 330, 375, 385, 14, WOOD, OL, 5)
        c.ln([(300, 60), (370, 130)], DWOOD, 8); c.el(296, 56, 18, 18, (240, 70, 90), OL, 4)
        c.ln([(110, 50), (60, 130)], DWOOD, 8); c.el(114, 46, 18, 18, (60, 140, 230), OL, 4)
        eyes(c, [(160, 350), (240, 350)], 14, blink)
        c.arc(200, 362, 16, 25, 155, OL, 5)


def make_char(k):
    def builder():
        def d(c, blink, light):
            draw_char(c, k, blink)
        return 400, 400, [], d
    return builder


def F(kind, name, short, wx, tag, rgb, land, roof, pitch, l0, l1, act, fl, bye):
    return dict(kind=kind, name=name, short=short, wx=wx, tag=tag, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l1, act=act, fl=fl, bye=bye)


FRIENDS = [
    F('trong', 'BẠN TRỐNG', 'bạn Trống', 'kêu thùng thùng', 'THÙNG THÙNG!', (225, 50, 60), 'NHÀ VĂN HÓA', (235, 70, 80), 0.88,
      'Bíp bíp! Ơ, tiếng gì thế nhỉ?', 'Ai có hai cái dùi gỗ kia nhỉ?',
      'Bạn Trống kêu thùng thùng! Mình cùng gõ nhé: một, hai, ba!',
      'Ngày khai giảng, tớ đánh trống chào bé đó!', 'Thùng thùng! Hẹn gặp lại!'),
    F('piano', 'BẠN PI-A-NÔ', 'bạn Pi-a-nô', 'kêu đô rê mi', 'ĐÔ RÊ MI!', (140, 80, 200), 'LỚP HỌC NHẠC', (150, 90, 210), 1.12,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai có phím đen phím trắng kia?',
      'Bạn Pi-a-nô có phím đen, phím trắng. Bấm phím nghe: đô, rê, mi!',
      'Đô rê mi pha son la si đô!', 'Tạm biệt! Hẹn gặp lại!'),
    F('ghita', 'BẠN GHI-TA', 'bạn Ghi-ta', 'kêu tưng tưng', 'TƯNG TƯNG!', (230, 130, 40), 'SÂN KHẤU NHỎ', (245, 150, 60), 1.0,
      'Bíp bíp! Ồ, có sân khấu kìa!', 'Ai có cái cổ dài và dây đàn kia?',
      'Bạn Ghi-ta có sáu sợi dây. Gảy dây đàn nghe: tưng, tưng, tưng!',
      'Gảy nhẹ thôi nhé, tớ hát hay lắm!', 'Tưng tưng! Hẹn gặp lại!'),
    F('ken', 'BẠN KÈN', 'bạn Kèn', 'kêu te te te', 'TE TE TE!', (220, 160, 20), 'BAN NHẠC', (255, 190, 40), 1.06,
      'Bíp bíp! Nghe vui tai quá!', 'Ơ, ai sáng vàng óng kia nhỉ?',
      'Bạn Kèn màu vàng óng. Thổi kèn nghe: te, te, te!',
      'Thổi kèn phải hít một hơi thật sâu đó!', 'Te te! Tạm biệt! Hẹn gặp lại!'),
    F('sao', 'BẠN SÁO TRÚC', 'bạn Sáo Trúc', 'kêu tí ti tí ti', 'TÍ TI TÍ TI!', (170, 130, 50), 'LŨY TRE LÀNG', (120, 180, 90), 1.2,
      'Bíp bíp! Ồ, lũy tre xanh quá!', 'Ai dài dài làm bằng tre kia nhỉ?',
      'Bạn Sáo Trúc làm từ cây tre. Thổi sáo nghe: tí, ti, tí, ti!',
      'Tớ thổi cho các bạn trâu nghe đó!', 'Tạm biệt! Hẹn gặp lại!'),
    F('chuong', 'BẠN CHUÔNG', 'bạn Chuông', 'kêu leng keng', 'LENG KENG!', (230, 170, 20), 'TRƯỜNG MẦM NON', (240, 120, 160), 1.15,
      'Bíp bíp! Đến trường mầm non rồi!', 'Ơ, ai vàng vàng đung đưa kia?',
      'Bạn Chuông lắc lắc: leng keng, leng keng! Chuông reo là vào lớp rồi!',
      'Nghe tiếng tớ là các bạn vào lớp nhé!', 'Leng keng! Hẹn gặp lại!'),
    F('danbau', 'BẠN ĐÀN BẦU', 'bạn Đàn Bầu', 'kêu tình tang', 'TÌNH TANG!', (170, 100, 50), 'ĐÌNH LÀNG', (200, 80, 60), 0.95,
      'Bíp bíp! Ồ, đình làng đẹp quá!', 'Ai chỉ có một sợi dây đàn kia?',
      'Bạn Đàn Bầu chỉ có một sợi dây thôi. Gảy đàn nghe: tình tang, tình tang!',
      'Tớ là cây đàn của Việt Nam mình đó!', 'Tình tang! Hẹn gặp lại!'),
    F('dango', 'BẠN ĐÀN GÕ', 'bạn Đàn Gõ', 'kêu tinh tinh tang', 'TINH TINH TANG!', (60, 140, 220), 'PHÒNG ÂM NHẠC', (90, 160, 240), 1.1,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai có nhiều thanh bảy màu kia?',
      'Bạn Đàn Gõ có bảy thanh bảy màu. Gõ nhẹ nghe: tinh, tinh, tang!',
      'Thanh dài kêu trầm, thanh ngắn kêu cao!', 'Tinh tang! Tạm biệt! Hẹn gặp lại!'),
]


def cap(s): return s[0].upper() + s[1:]


for f in FRIENDS:
    f['job'] = f['wx']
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
    if name.startswith('note'):
        col = RB[int(name[4:]) % 7]
        c.el(55, 120, 26, 20, col, OL, 4)
        c.ln([(79, 118), (79, 25)], OL, 7)
        c.poly([(79, 25), (128, 45), (128, 68), (79, 50)], OL, None)
    elif name.startswith('dnote'):
        col = RB[int(name[5:]) % 7]
        c.el(40, 125, 22, 17, col, OL, 4); c.el(115, 110, 22, 17, col, OL, 4)
        c.ln([(60, 123), (60, 35)], OL, 6); c.ln([(135, 108), (135, 20)], OL, 6)
        c.poly([(60, 35), (135, 20), (135, 40), (60, 55)], OL, None)
    elif name == 'bell':
        c.pie(80, 80, 50, 180, 360, GOLD); c.rr(30, 78, 130, 115, 6, GOLD, None)
        c.arc(80, 80, 50, 180, 360, OL, 5); c.ln([(30, 80), (30, 115), (130, 115), (130, 80)], OL, 5)
        c.el(80, 128, 13, 13, (230, 120, 40), OL, 4); c.el(80, 25, 10, 10, None, OL, 4)
    elif name == 'bamboo':
        c.rr(65, 10, 95, 150, 8, (120, 180, 90), OL, 4)
        for y in (55, 105): c.ln([(65, y), (95, y)], OL, 4)
        c.el(115, 60, 26, 10, (120, 180, 90), OL, 3)
    im = c.img(); _items[name] = im
    return im


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=84):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, text_img(s, sz, col, OL, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def beats(frame, ta, words, x0=1300, y=420, until=6.0, cols=None):
    """three pops at ta 1.5/2.5/3.5 matching the demo sounds, with numbers"""
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.4) * clamp((until - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 220; yy = y + 8 * math.sin(ta * 4 + k)
        col = cols[k] if cols else RB[(k * 2) % 7]
        paste_scaled(frame, text_img(words[k], 92, col, OL, 10), x, yy, p)
        paste_scaled(frame, text_img(str(k + 1), 70, (255, 255, 255), OL, 8), x, yy - 110, p)
        if ta - tk < 0.6:
            R.stars_burst(frame, x, yy, (ta - tk) / 0.6 * 0.9, n=6, r0=50, r1=130)


def float_notes(frame, ta, x0, y0, t0=6.0, t1=12.0, n=6, spread=500):
    if ta < t0: return
    a = clamp((ta - t0) / 0.4) * clamp((t1 - ta) / 0.4)
    for k in range(n):
        p = ((ta - t0) * 0.45 + k / n) % 1
        x = x0 + (k * 97) % spread + 40 * math.sin(ta * 2 + k)
        y = y0 - 420 * p
        nm = ('dnote' if k % 2 else 'note') + str(k)
        paste_scaled(frame, item(nm), x, y, 0.9 * a * clamp(min(p * 6, (1 - p) * 4)))


FBY = {f['kind']: f for f in FRIENDS}


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    top = GROUND - 400
    cx = fx + 200
    wob = 1 + 0.05 * math.sin(ta * 18) if (1.5 <= ta < 4.2 or 6.5 <= ta < 9) else 1
    if kind == 'trong':
        beats(frame, ta, ['THÙNG!', 'THÙNG!', 'THÙNG!'])
        snd_text(frame, 'THÙNG THÙNG!', 1500, 300, ta, 6.5, (255, 215, 60))
        float_notes(frame, ta, 1150, 800)
    elif kind == 'piano':
        beats(frame, ta, ['ĐÔ', 'RÊ', 'MI'], cols=[RB[0], RB[2], RB[4]])
        if ta >= 6.5:
            names = ['ĐÔ', 'RÊ', 'MI', 'PHA', 'SON', 'LA', 'SI', 'ĐÔ']
            for i in range(8):
                tk = 6.6 + 0.3 * i
                if ta >= tk:
                    paste_scaled(frame, text_img(names[i], 64, RB[i % 7], OL, 7), 1120 + i * 100, 520 - i * 40,
                                 back_out((ta - tk) / 0.3) * clamp((12 - ta) / 0.4))
        float_notes(frame, ta, 1150, 900, t0=9.0)
    elif kind == 'ghita':
        beats(frame, ta, ['TƯNG!', 'TƯNG!', 'TƯNG!'], y=520)
        snd_text(frame, 'SÁU SỢI DÂY!', 1450, 140, ta, 0.5, (255, 215, 60), 70)
        snd_text(frame, 'TƯNG TƯNG!', 1500, 500, ta, 6.5, (255, 215, 60))
        float_notes(frame, ta, 1150, 900, t0=6.5)
    elif kind == 'ken':
        beats(frame, ta, ['TE!', 'TE!', 'TE!'])
        snd_text(frame, 'TÒ TE TÍ TE!', 1500, 300, ta, 6.5, (255, 215, 60))
        float_notes(frame, ta, fx + 380, top + 200, t0=1.2, n=7, spread=400)
    elif kind == 'sao':
        for i in range(4):
            paste_scaled(frame, item('bamboo'), 1250 + i * 180, 1078, 1.6 * back_out(ta / 0.5), 'bottom')
        beats(frame, ta, ['TÍ', 'TI', 'TÍ'], y=380)
        snd_text(frame, 'TÍ TI TÍ TI!', 1500, 300, ta, 6.5, (255, 255, 255))
        float_notes(frame, ta, fx + 320, top + 150, t0=1.2, n=6, spread=420)
    elif kind == 'chuong':
        for k in range(3):
            tk = 1.5 + 1.0 * k
            if ta < tk: continue
            p = back_out((ta - tk) / 0.4) * clamp((6 - ta) / 0.4)
            if p <= 0: continue
            b = item('bell').rotate(25 * math.sin((ta - tk) * 10) * math.exp(-(ta - tk)), resample=Image.BICUBIC)
            paste_scaled(frame, b, 1300 + k * 220, 440, 1.3 * p)
            paste_scaled(frame, text_img(str(k + 1), 70, (255, 215, 60), OL, 8), 1300 + k * 220, 300, p)
        snd_text(frame, 'LENG KENG!', 1500, 300, ta, 6.5, (255, 215, 60))
        snd_text(frame, 'VÀO LỚP NÀO!', 1500, 480, ta, 8.0, (255, 255, 255))
    elif kind == 'danbau':
        beats(frame, ta, ['TÌNH', 'TANG', 'TÌNH'])
        snd_text(frame, 'ĐÀN CỦA VIỆT NAM!', 1450, 330, ta, 6.3, (255, 215, 60), 76)
        float_notes(frame, ta, 1150, 900, t0=7.0)
    elif kind == 'dango':
        beats(frame, ta, ['TINH!', 'TINH!', 'TANG!'], y=380)
        if ta >= 6.5:
            for i in range(8):
                tk = 6.6 + 0.25 * i
                if ta >= tk:
                    paste_scaled(frame, R.text_img(str(i + 1), 64, RB[i % 7], OL, 7) if hasattr(R, 'text_img') else text_img(str(i + 1), 64, RB[i % 7], OL, 7),
                                 1150 + i * 85, 560 - i * 35, back_out((ta - tk) / 0.3) * clamp((12 - ta) / 0.4))
        snd_text(frame, 'TRẦM… CAO!', 1500, 240, ta, 8.8, (255, 255, 255))
    return True


def quiz_icon(o):
    return mini(o['kind'], 200)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'ĐÂU LÀ', f['name'] + '?', ORANGE


def quiz_voice(f):
    return ('Đố các bạn: đâu là ' + f['short'] + '?',
            'Đúng rồi! Đây là ' + f['short'] + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=False, quiz_voice=quiz_voice,
    teaser='TẬP 20: BÉ HỌC NHẠC CỤ!', title1='BÉ HỌC', title2='NHẠC CỤ',
    subtitle='Cùng xe Bíp: trống, đàn, kèn, sáo và chuông',
    preview_title='HÔM NAY HỌC NHẠC CỤ!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay mình đi nghe các nhạc cụ. Đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Tám bạn nhạc cụ đang chờ bé đó!'),
                 (4.6, 'N', 'Bé học nhạc cụ!'), (5.9, 'N', 'Trống, đàn, kèn, sáo và chuông!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay mình gặp bạn Trống, bạn Pi-a-nô, bạn Kèn và nhiều bạn nữa!'),
                 (22, 'B', 'Hôm nay mình đi nghe các nhạc cụ. Đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['wx'] + '!',
    parade_title='CÁC BẠN NHẠC CỤ DIỄU HÀNH!', parade_voice='Các bạn nhạc cụ cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['wx'] + '!',
    grid_title='TẤT CẢ CÁC BẠN NHẠC CỤ!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='name',
    out='/home/claude/work/B20',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('BÉ HỌC NHẠC CỤ', 'Trống • Đàn • Kèn • Sáo • Chuông', 'TẬP 20', ['trong', 'ghita', 'ken'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

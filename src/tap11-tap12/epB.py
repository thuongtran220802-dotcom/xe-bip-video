"""Tập 12: Bé học con vật và tiếng kêu cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

CAT = (160, 165, 195); DOG = (200, 140, 85); HEN = (255, 250, 240); DUCK = (255, 215, 60)
COW = (255, 255, 255); PIG = (255, 170, 185); GOAT = (235, 228, 210); FROG = (110, 200, 90)
BEAK = (255, 160, 30); CHEEK = (255, 150, 170); NOSE = (255, 120, 150)


def animal(c, k, cx, cy, s, blink=0, w=6, body=True):
    """draw animal k; head centred at (cx,cy), head radius s."""
    col = dict(cat=CAT, dog=DOG, hen=HEN, duck=DUCK, cow=COW, pig=PIG, goat=GOAT, frog=FROG)[k]
    if body:
        by = cy + 1.25 * s
        c.el(cx - 0.45 * s, by + 0.62 * s, 0.26 * s, 0.13 * s, shade(col, 0.75) if k not in ('hen', 'duck') else BEAK, OL, 4)
        c.el(cx + 0.45 * s, by + 0.62 * s, 0.26 * s, 0.13 * s, shade(col, 0.75) if k not in ('hen', 'duck') else BEAK, OL, 4)
        if k == 'cat':
            c.ln([(cx + 0.6 * s, by + 0.2 * s), (cx + 1.05 * s, by - 0.2 * s), (cx + 1.0 * s, by - 0.6 * s)], OL, 0.2 * s + 6)
            c.ln([(cx + 0.6 * s, by + 0.2 * s), (cx + 1.05 * s, by - 0.2 * s), (cx + 1.0 * s, by - 0.6 * s)], col, 0.2 * s)
        if k == 'pig':
            c.arc(cx + 0.85 * s, by - 0.05 * s, 0.14 * s, 180, 520, OL, 5)
        if k in ('hen', 'duck'):
            c.poly([(cx + 0.55 * s, by - 0.2 * s), (cx + 1.0 * s, by - 0.55 * s), (cx + 0.75 * s, by + 0.2 * s)],
                   (240, 60, 60) if k == 'hen' else shade(col, 0.9), OL, 4)
        c.el(cx, by, 0.72 * s, 0.6 * s, col, OL, w)
        if k == 'cow':
            c.el(cx - 0.3 * s, by - 0.1 * s, 0.18 * s, 0.14 * s, (50, 45, 60), None)
            c.el(cx + 0.35 * s, by + 0.2 * s, 0.14 * s, 0.11 * s, (50, 45, 60), None)
        if k in ('hen', 'duck'):
            c.el(cx - 0.55 * s, by, 0.25 * s, 0.38 * s, shade(col, 0.9), OL, 4)
    # ears / horns behind head
    if k == 'cat':
        for sg in (-1, 1):
            c.poly([(cx + sg * 0.85 * s, cy - 0.3 * s), (cx + sg * 0.75 * s, cy - 1.15 * s), (cx + sg * 0.2 * s, cy - 0.85 * s)], col, OL, w)
            c.poly([(cx + sg * 0.72 * s, cy - 0.45 * s), (cx + sg * 0.7 * s, cy - 0.95 * s), (cx + sg * 0.35 * s, cy - 0.8 * s)], NOSE, None)
    if k == 'pig':
        for sg in (-1, 1):
            c.poly([(cx + sg * 0.8 * s, cy - 0.4 * s), (cx + sg * 0.85 * s, cy - 1.1 * s), (cx + sg * 0.3 * s, cy - 0.9 * s)], col, OL, w)
    if k == 'cow':
        for sg in (-1, 1):
            c.poly([(cx + sg * 0.45 * s, cy - 0.75 * s), (cx + sg * 0.75 * s, cy - 1.25 * s), (cx + sg * 0.62 * s, cy - 0.7 * s)], (245, 230, 190), OL, 4)
            c.el(cx + sg * 1.0 * s, cy - 0.35 * s, 0.32 * s, 0.16 * s, col, OL, w)
    if k == 'goat':
        for sg in (-1, 1):
            c.arc(cx + sg * 0.55 * s, cy - 0.95 * s, 0.32 * s, 180 if sg < 0 else 270, 360 if sg < 0 else 450, (150, 130, 110), 0.14 * s)
            c.el(cx + sg * 1.0 * s, cy - 0.15 * s, 0.36 * s, 0.15 * s, col, OL, w)
    if k == 'hen':
        for j in range(3):
            c.el(cx - 0.3 * s + j * 0.3 * s, cy - 0.95 * s, 0.2 * s, 0.24 * s, (235, 50, 60), OL, 4)
    if k == 'frog':
        for sg in (-1, 1):
            c.el(cx + sg * 0.48 * s, cy - 0.72 * s, 0.36 * s, 0.36 * s, col, OL, w)
    # head
    if k == 'dog':
        c.el(cx, cy, 0.95 * s, 0.9 * s, col, OL, w)
    elif k == 'frog':
        c.el(cx, cy, 1.05 * s, 0.75 * s, col, OL, w)
        for sg in (-1, 1):
            c.el(cx + sg * 0.48 * s, cy - 0.72 * s, 0.3 * s, 0.3 * s, col, None)
    else:
        c.el(cx, cy, s, 0.92 * s, col, OL, w)
    if k == 'cow':
        c.el(cx + 0.45 * s, cy - 0.45 * s, 0.25 * s, 0.2 * s, (50, 45, 60), None)
    # eyes
    if k == 'frog':
        ep = [(cx - 0.48 * s, cy - 0.72 * s), (cx + 0.48 * s, cy - 0.72 * s)]; er = 0.2 * s
    else:
        ep = [(cx - 0.36 * s, cy - 0.22 * s), (cx + 0.36 * s, cy - 0.22 * s)]; er = 0.15 * s
    eyes(c, ep, er, blink)
    # muzzles
    if k in ('cat', 'dog', 'goat'):
        c.el(cx - 0.62 * s, cy + 0.2 * s, 0.13 * s, 0.08 * s, CHEEK, None)
        c.el(cx + 0.62 * s, cy + 0.2 * s, 0.13 * s, 0.08 * s, CHEEK, None)
    if k == 'cat':
        c.poly([(cx - 0.1 * s, cy + 0.08 * s), (cx + 0.1 * s, cy + 0.08 * s), (cx, cy + 0.2 * s)], NOSE, OL, 3)
        c.arc(cx - 0.1 * s, cy + 0.22 * s, 0.1 * s, 0, 150, OL, 4); c.arc(cx + 0.1 * s, cy + 0.22 * s, 0.1 * s, 30, 180, OL, 4)
        for sg in (-1, 1):
            for j in (-1, 1):
                c.ln([(cx + sg * 0.3 * s, cy + 0.2 * s + j * 0.05 * s), (cx + sg * 0.85 * s, cy + 0.15 * s + j * 0.14 * s)], OL, 3)
    if k == 'dog':
        for sg in (-1, 1):
            c.el(cx + sg * 0.88 * s, cy + 0.05 * s, 0.24 * s, 0.5 * s, shade(DOG, 0.7), OL, w)
        c.el(cx, cy + 0.35 * s, 0.4 * s, 0.3 * s, (245, 225, 195), OL, 4)
        c.el(cx, cy + 0.2 * s, 0.14 * s, 0.1 * s, OL, None)
        c.el(cx, cy + 0.55 * s, 0.1 * s, 0.13 * s, (240, 90, 110), OL, 3)
    if k == 'hen':
        c.poly([(cx - 0.18 * s, cy + 0.05 * s), (cx + 0.18 * s, cy + 0.05 * s), (cx, cy + 0.35 * s)], BEAK, OL, 4)
        c.el(cx, cy + 0.5 * s, 0.1 * s, 0.14 * s, (235, 50, 60), OL, 3)
        c.el(cx - 0.6 * s, cy + 0.15 * s, 0.13 * s, 0.08 * s, CHEEK, None)
        c.el(cx + 0.6 * s, cy + 0.15 * s, 0.13 * s, 0.08 * s, CHEEK, None)
    if k == 'duck':
        c.el(cx, cy + 0.3 * s, 0.45 * s, 0.17 * s, BEAK, OL, 4)
        c.ln([(cx - 0.35 * s, cy + 0.3 * s), (cx + 0.35 * s, cy + 0.3 * s)], OL, 3)
        c.el(cx - 0.6 * s, cy + 0.12 * s, 0.13 * s, 0.08 * s, CHEEK, None)
        c.el(cx + 0.6 * s, cy + 0.12 * s, 0.13 * s, 0.08 * s, CHEEK, None)
        c.ln([(cx, cy - 0.9 * s), (cx + 0.1 * s, cy - 1.15 * s)], shade(DUCK, 0.8), 5)
    if k == 'cow':
        c.el(cx, cy + 0.42 * s, 0.62 * s, 0.36 * s, (255, 185, 195), OL, 4)
        c.el(cx - 0.22 * s, cy + 0.42 * s, 0.07 * s, 0.1 * s, (200, 100, 120), None)
        c.el(cx + 0.22 * s, cy + 0.42 * s, 0.07 * s, 0.1 * s, (200, 100, 120), None)
    if k == 'pig':
        c.el(cx, cy + 0.3 * s, 0.38 * s, 0.26 * s, (255, 140, 160), OL, 4)
        c.el(cx - 0.13 * s, cy + 0.3 * s, 0.07 * s, 0.1 * s, (180, 80, 100), None)
        c.el(cx + 0.13 * s, cy + 0.3 * s, 0.07 * s, 0.1 * s, (180, 80, 100), None)
        c.el(cx - 0.65 * s, cy + 0.2 * s, 0.13 * s, 0.08 * s, (255, 120, 140), None)
        c.el(cx + 0.65 * s, cy + 0.2 * s, 0.13 * s, 0.08 * s, (255, 120, 140), None)
    if k == 'goat':
        c.el(cx, cy + 0.42 * s, 0.4 * s, 0.28 * s, (250, 245, 235), OL, 4)
        c.el(cx, cy + 0.32 * s, 0.1 * s, 0.07 * s, OL, None)
        c.poly([(cx - 0.12 * s, cy + 0.66 * s), (cx + 0.12 * s, cy + 0.66 * s), (cx, cy + 1.0 * s)], (250, 245, 235), OL, 4)
    if k == 'frog':
        c.arc(cx, cy - 0.05 * s, 0.6 * s, 30, 150, OL, 6)
        c.el(cx - 0.7 * s, cy + 0.12 * s, 0.14 * s, 0.08 * s, CHEEK, None)
        c.el(cx + 0.7 * s, cy + 0.12 * s, 0.14 * s, 0.08 * s, CHEEK, None)
    if k in ('dog', 'cow', 'pig', 'goat') and False:
        pass


def make_char(k):
    def builder():
        def d(c, blink, light):
            animal(c, k, 200, 165, 120, blink)
        return 400, 400, [], d
    return builder


FRIENDS = [
    dict(kind='cat', name='CON MÈO', short='con mèo', snd='meo meo', rgb=(150, 160, 235), land='NHÀ BÀ', roof=(200, 80, 70), pitch=1.18,
         l0='Bíp bíp! Đi thăm trang trại nào!', l1='Ơ, ai có râu dài thế kia?',
         fl='Meo meo! Tớ thích nằm sưởi nắng lắm!', bye='Meo meo! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='dog', name='CON CHÓ', short='con chó', snd='gâu gâu', rgb=(170, 110, 60), land='CỔNG TRANG TRẠI', roof=(170, 110, 60), pitch=0.95,
         l0='Bíp bíp! Đến cổng rồi!', l1='Ai có tai cụp cụp kia nhỉ?',
         fl='Gâu gâu! Tớ trông nhà giỏi lắm đó!', bye='Gâu gâu! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='hen', name='CON GÀ TRỐNG', short='con gà trống', snd='ò ó o', rgb=(230, 50, 60), land='CHUỒNG GÀ', roof=(230, 60, 60), pitch=1.08,
         l0='Bíp bíp! Trời sáng rồi!', l1='Ơ, ai có mào đỏ thế kia?',
         fl='Ò ó o! Tớ gọi mọi người dậy mỗi sáng!', bye='Ò ó o! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='duck', name='CON VỊT', short='con vịt', snd='cạp cạp', rgb=(235, 180, 20), land='AO VỊT', roof=(60, 150, 220), pitch=1.14,
         l0='Bíp bíp! Ao nước trong quá!', l1='Ai có cái mỏ dẹt dẹt kia nhỉ?',
         fl='Cạp cạp! Tớ bơi giỏi lắm đó!', bye='Cạp cạp! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='cow', name='CON BÒ', short='con bò', snd='ụm bò', rgb=(250, 250, 250), land='ĐỒNG CỎ', roof=(90, 170, 80), pitch=0.82,
         l0='Bíp bíp! Đồng cỏ xanh quá!', l1='Ơ, ai có đốm đen đốm trắng kia?',
         fl='Ụm bò! Tớ thích ăn cỏ non lắm!', bye='Ụm bò! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='pig', name='CON HEO', short='con heo', snd='ụt ịt', rgb=(240, 110, 140), land='CHUỒNG HEO', roof=(240, 120, 150), pitch=0.9,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai có cái mũi tròn tròn kia nhỉ?',
         fl='Ụt ịt! Tớ ăn no rồi ngủ khò khò!', bye='Ụt ịt! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='goat', name='CON DÊ', short='con dê', snd='be be', rgb=(205, 160, 100), land='ĐỒI CỎ', roof=(150, 120, 90), pitch=1.04,
         l0='Bíp bíp! Lên đồi nào!', l1='Ơ, ai có râu với sừng cong kia?',
         fl='Be be! Tớ leo đồi giỏi lắm!', bye='Be be! Tạm biệt! Hẹn gặp lại!'),
    dict(kind='frog', name='CON ẾCH', short='con ếch', snd='ộp ộp', rgb=(60, 160, 60), land='BỜ AO', roof=(60, 160, 60), pitch=1.22,
         l0='Bíp bíp! Đến bờ ao rồi!', l1='Ai đang nhảy tanh tách kia nhỉ?',
         fl='Ộp ộp! Tớ nhảy xa lắm đó!', bye='Ộp ộp! Tạm biệt! Hẹn gặp lại!'),
]


def cap(s): return s[0].upper() + s[1:]


def sound_up(f): return f['snd'].upper() + '!'


for f in FRIENDS:
    f['tag'] = sound_up(f)
    f['act'] = 'Một chú, hai chú, ba chú ' + f['short'][4:] + '! ' + cap(f['snd']) + '!'
    BUILDERS[f['kind']] = make_char(f['kind'])
    R.VEH[f['kind']] = Veh(f['kind'])

_mini = {}
def mini(k, sz=120, body=False):
    key = (k, sz, body)
    if key not in _mini:
        c = Cv(sz, sz, 2)
        if body: animal(c, k, sz / 2, sz * 0.38, sz * 0.27)
        else: animal(c, k, sz / 2, sz * 0.58, sz * 0.34, body=False)
        _mini[key] = c.img()
    return _mini[key]


# ---------------- farm world ----------------
def make_farm():
    rnd = random.Random(41)
    base = make_bg()
    SW = 3840
    c = Cv(SW, 360, 2)
    x = 40; i = 0
    while x < SW - 260:
        if i % 3 == 0:
            rc = rnd.choice([(205, 60, 55), (190, 70, 60)])
            c.rr(x, 190, x + 200, 360, 4, rc, OL, 4)
            c.poly([(x - 18, 196), (x + 100, 110), (x + 218, 196)], (120, 80, 60), OL, 4)
            c.rr(x + 60, 260, x + 140, 360, 4, (255, 245, 225), OL, 4)
            c.ln([(x + 60, 260), (x + 140, 360)], OL, 4); c.ln([(x + 140, 260), (x + 60, 360)], OL, 4)
            c.rr(x + 80, 200, x + 120, 236, 4, (255, 245, 225), OL, 3)
            x += 260
        elif i % 3 == 1:
            for k in range(2):
                hx = x + 60 + k * 110
                c.el(hx, 320, 55, 45, (240, 200, 90), OL, 4)
                c.ln([(hx - 30, 300), (hx + 30, 300)], (210, 160, 60), 4)
            x += 260
        else:
            g = rnd.choice([(60, 160, 70), (80, 180, 80)])
            c.rr(x + 40, 230, x + 62, 360, 6, (140, 95, 60), OL, 4)
            for (dx, dy, r) in [(51, 170, 62), (15, 210, 45), (88, 210, 45)]:
                c.el(x + dx, dy, r, r, g, OL, 4)
            for (dx, dy) in [(30, 160), (70, 190), (50, 225)]:
                c.el(x + dx, dy, 9, 9, (240, 70, 60), OL, 2)
            x += 170
        i += 1
    for fx in range(0, SW, 60):        # fence
        c.rr(fx, 300, fx + 16, 362, 3, (250, 235, 205), OL, 3)
    c.rr(0, 315, SW, 327, 3, (250, 235, 205), OL, 3)
    c.rr(0, 340, SW, 352, 3, (250, 235, 205), OL, 3)
    trees = c.img()
    base.update(trees=trees)
    return base


R.BG.update(make_farm())


# ---------------- actions ----------------
def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255)):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, text_img(s, 90, col, OL, 10), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


FBY = {f['kind']: f for f in FRIENDS}


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    f = FBY[kind]
    v = R.VEH[kind]; top = GROUND - v.Hh
    if ta < 6.6:
        for j in range(3):
            tk = 0.6 + 0.9 * j
            if ta < tk: continue
            sc = back_out((ta - tk) / 0.4) * (1 if ta < 6.2 else clamp((6.6 - ta) / 0.4))
            hop = -abs(math.sin((ta - tk) * 5)) * 20
            x = 760 + j * 330; y = 420 + hop
            paste_scaled(frame, mini(kind, 260, True), x, y, sc)
            paste_scaled(frame, text_img(str(j + 1), 90, (255, 215, 60), OL, 9), x, y - 170, sc)
        snd_text(frame, f['tag'], 500, 560, ta, 3.6, (255, 215, 60))
    else:
        tl = ta - 6.6
        p = back_out(tl / 0.6)
        for j in range(6):
            a = j * math.pi / 3 + tl * 1.2
            r = 280 * p
            paste_scaled(frame, mini(kind, 150), fx + 200 + r * math.cos(a), top + 190 + r * 0.7 * math.sin(a),
                         p * (1 if tl < 5 else clamp((5.4 - tl) / 0.4)))
    return True


def quiz_icon(o):
    return mini(o['kind'], 220)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'CON GÌ KÊU', f['tag'].replace('!', '?'), ORANGE


def quiz_voice(f):
    return ('Đố các bạn: con gì kêu ' + f['snd'] + '?',
            'Đúng rồi! ' + cap(f['short']) + ' kêu ' + f['snd'] + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=False, quiz_voice=quiz_voice,
    teaser='TẬP 12: BÉ HỌC CON VẬT!', title1='BÉ HỌC', title2='CON VẬT',
    subtitle='Cùng xe Bíp về trang trại nghe tiếng kêu',
    preview_title='HÔM NAY BÉ HỌC CON VẬT!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ về trang trại. Đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Tám bạn con vật đang chờ bé đó!'),
                 (4.6, 'N', 'Bé học con vật!'), (5.9, 'N', 'Cùng xe Bíp về trang trại nghe tiếng kêu nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay mình gặp mèo, chó, gà, vịt và nhiều bạn nữa!'),
                 (22, 'B', 'Hôm nay tớ về trang trại. Đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' kêu ' + f['snd'] + '!',
    parade_title='CÁC BẠN CON VẬT DIỄU HÀNH!', parade_voice='Các bạn con vật cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' kêu ' + f['snd'] + '!',
    grid_title='TẤT CẢ CÁC BẠN CON VẬT!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='name',
    out='/home/claude/work/B12',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('BÉ HỌC CON VẬT', 'Mèo • Chó • Gà • Vịt • Bò • Heo', 'TẬP 12', ['cat', 'cow', 'duck'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

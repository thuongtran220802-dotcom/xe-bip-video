"""Tập 44: Trái cây siêu nhân (trượt vỏ chuối -> quả chuối; đói meo hết sức -> quả cam)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out, ease_in_out

BX = 330
BIP = R.VEH['car']
WHEEL_X = BX + 275
CHEEK = (255, 150, 170)
LEAF = (80, 175, 70); DLEAF = (50, 130, 55)
BANANA = (255, 215, 50); ORANGE_F = (255, 150, 30); MELON = (60, 160, 70); MANGO = (255, 190, 50)
BROWN = (120, 80, 45)


def face(c, x, y, blink, er=20, gap=40, mr=28, cheek=True):
    eyes(c, [(x - gap, y), (x + gap, y)], er, blink)
    c.arc(x, y + 22, mr, 25, 155, OL, 6)
    if cheek:
        c.el(x - gap - 26, y + 28, 16, 9, CHEEK, None); c.el(x + gap + 26, y + 28, 16, 9, CHEEK, None)


def leafy(c, x, y, ang, ln, w, col=LEAF):
    a = math.radians(ang)
    ex, ey = x + ln * math.cos(a), y + ln * math.sin(a)
    px, py = -math.sin(a) * w, math.cos(a) * w
    mx, my = (x + ex) / 2, (y + ey) / 2
    c.poly([(x, y), (mx + px, my + py), (ex, ey), (mx - px, my - py)], col, OL, 4)


def cape(c, x0, x1, y0, col):
    c.poly([(x0, y0), (x1, y0), (x1 + 40, y0 + 230), (x0 - 40, y0 + 230)], col, OL, 5)


def crescent(cx, cy, r0, r1, a0, a1, n=24):
    out = [(cx + r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    inn = [(cx + r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), cy + r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n))) for i in range(n + 1)]
    return out + inn


def draw_char(c, k, blink=0, hero=True):
    if k == 'banana':
        if hero: cape(c, 150, 300, 150, (230, 60, 70))
        c.poly(crescent(30, 205, 150, 290, -48, 48), BANANA, OL, 6)
        c.poly(crescent(30, 205, 255, 280, -38, 38, 12), shade(BANANA, 0.88), None)
        c.rr(200, 0, 236, 48, 8, (140, 170, 60), OL, 4)              # stem
        c.poly([(205, 392), (232, 418), (250, 392)], BROWN, OL, 4)     # tip
        c.rr(188, 150, 312, 188, 16, (40, 40, 60), OL, 4)              # hero mask
        face(c, 252, 172, blink, 15, 30, 20, cheek=False)
        c.el(252, 260, 32, 26, (255, 255, 255), OL, 4)
        c.poly(star_pts(252, 260, 20, n=5, inner=0.45), (230, 60, 60), None)
    elif k == 'orange':
        if hero: cape(c, 120, 280, 140, (60, 120, 230))
        c.el(200, 235, 150, 150, ORANGE_F, OL, 6)
        rnd = random.Random(5)
        for _ in range(18):
            a = rnd.uniform(0, 6.28); r = rnd.uniform(30, 130)
            c.el(200 + r * math.cos(a), 235 + r * math.sin(a), 4, 4, shade(ORANGE_F, 0.85), None)
        c.el(140, 160, 30, 18, (255, 200, 120), None)
        c.rr(192, 70, 208, 100, 5, BROWN, OL, 3)
        leafy(c, 205, 85, -30, 90, 22)
        c.rr(125, 190, 275, 228, 16, (40, 40, 60), OL, 4)
        face(c, 200, 210, blink, 16, 36, 24, cheek=False)
        c.el(200, 310, 32, 26, (255, 255, 255), OL, 4)
        c.poly(star_pts(200, 310, 20, n=5, inner=0.45), (60, 120, 230), None)
    elif k == 'watermelon':
        c.el(200, 240, 175, 140, MELON, OL, 6)
        for dx in (-120, -60, 0, 60, 120):
            hh = 140 * math.sqrt(1 - (dx / 175) ** 2) - 6
            pts = [(200 + dx + 10 * math.sin(j * 1.4), 240 - hh + 2 * hh * j / 10) for j in range(11)]
            c.ln(pts, (35, 110, 45), 12)
        c.el(200, 240, 175, 140, None, OL, 6)
        c.rr(194, 88, 206, 110, 4, BROWN, OL, 3)
        face(c, 200, 240, blink)
    elif k == 'mango':
        c.el(200, 240, 130, 165, MANGO, OL, 6)
        c.el(260, 190, 50, 70, (255, 150, 60), None)
        c.el(150, 160, 26, 40, (255, 230, 140), None)
        c.rr(194, 60, 208, 85, 4, BROWN, OL, 3)
        leafy(c, 205, 75, -150, 90, 22)
        face(c, 200, 235, blink)


def make_char(k):
    def builder():
        def d(c, blink, light):
            draw_char(c, k, blink)
        return 400, 420, [], d
    return builder


def F(kind, name, short, rgb, land, roof, pitch, l0='', alarm='', hero='', hero_v='', act='', fl='', bye='',
      qt=('', ''), qv=('', ''), tag=None):
    return dict(kind=kind, name=name, short=short, job=short, tag=tag or name, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l0, alarm=alarm, hero=hero, hero_v=hero_v, act=act, fl=fl, bye=bye, qt=qt, qv=qv)


FRIENDS = [
    F('banana', 'QUẢ CHUỐI', 'quả chuối', (235, 185, 20), 'VƯỜN CHUỐI', (240, 200, 50), 1.1,
      'Ối! Vỏ chuối! Tớ trượt rồi!', 'TRƯỢT VỎ CHUỐI!', 'CHUỐI ĐẾN!', 'Chuối siêu nhân đến rồi!',
      'Chuối nhặt vỏ, bỏ vào thùng rác: một, hai, ba!',
      'Cây chuối không phải cây gỗ, mà là cây cỏ khổng lồ đấy!',
      'Ăn xong nhớ bỏ vỏ vào thùng rác!',
      ('TRÁI CÂY NÀO', 'DỌN VỎ CHO BÍP?'),
      ('Đố cả nhà: trái cây nào dọn vỏ cho Bíp?', 'Đúng rồi! Quả chuối! Cả nhà giỏi quá!'), 'DỌN VỎ'),
    F('orange', 'QUẢ CAM', 'quả cam', (245, 140, 30), 'CHỢ QUÊ', (245, 150, 40), 1.0,
      'Ối! Bụng đói meo, hết sức rồi!', 'HẾT SỨC RỒI!', 'CAM ĐẾN!', 'Cam siêu nhân đến rồi!',
      'Cam ép một ly nước mát, Bíp uống: một, hai, ba!',
      'Thả quả cam vào nước thì nổi, bóc vỏ ra lại chìm đấy!',
      'Mệt thì dừng nghỉ, đừng cố lái!',
      ('TRÁI CÂY NÀO', 'TIẾP SỨC CHO BÍP?'),
      ('Đố cả nhà: trái cây nào tiếp sức cho Bíp?', 'Đúng rồi! Quả cam! Cả nhà giỏi quá!'), 'TIẾP SỨC'),
    F('watermelon', 'DƯA HẤU', 'dưa hấu', (60, 160, 70), 'CÁNH ĐỒNG', (80, 170, 80), 0.9),
    F('mango', 'QUẢ XOÀI', 'quả xoài', (245, 180, 40), 'VƯỜN XOÀI', (245, 190, 60), 1.15),
]
FBY = {f['kind']: f for f in FRIENDS}

for f in FRIENDS:
    BUILDERS[f['kind']] = make_char(f['kind'])
    R.VEH[f['kind']] = Veh(f['kind'])


def cap(s): return s[0].upper() + s[1:]


# ---------------- props ----------------
_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'peel':
        for ang in (200, 270, 340):
            leafy(c, 80, 95, ang, 70, 20, BANANA)
        c.el(80, 100, 30, 18, BANANA, OL, 5)
        c.rr(72, 105, 88, 140, 5, BROWN, OL, 3)
    elif name == 'juice':
        c.poly([(40, 30), (120, 30), (110, 140), (50, 140)], (240, 245, 250), OL, 5)
        c.poly([(46, 60), (114, 60), (106, 134), (54, 134)], ORANGE_F, None)
        c.ln([(95, 10), (85, 100)], (230, 60, 90), 8)
        c.el(118, 40, 20, 20, ORANGE_F, OL, 4)
        c.el(60, 80, 6, 14, (255, 220, 160), None)
    elif name == 'bin':
        c.rr(35, 45, 125, 150, 10, (60, 160, 90), OL, 5)
        c.rr(25, 25, 135, 50, 8, (50, 130, 75), OL, 5)
        for x in (60, 80, 100):
            c.ln([(x, 65), (x, 135)], (40, 110, 60), 5)
    im = c.img(); _items[name] = im
    return im


PEELS = [(WHEEL_X + 10, GROUND - 6), (WHEEL_X + 170, GROUND + 30), (WHEEL_X + 300, GROUND + 8)]


def peels(frame, n_gone):
    for k, (x, y) in enumerate(PEELS):
        if k < n_gone: continue
        paste_scaled(frame, item('peel'), x, y, 0.75)


def dizzy(frame, t):
    cx, cy = BX + 190, GROUND - 250
    d = ImageDraw.Draw(frame)
    for k in range(4):
        a = t * 4 + k * math.pi / 2
        x, y = cx + 110 * math.cos(a), cy + 30 * math.sin(a)
        d.polygon(star_pts(x, y, 26, n=5, inner=0.45), fill=(255, 215, 60), outline=OL, width=4)


def battery(frame, lvl, t, x=WHEEL_X + 200, y=GROUND - 250):
    d = ImageDraw.Draw(frame)
    w, h = 170, 80
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], 14, fill=(250, 250, 250), outline=OL, width=7)
    d.rounded_rectangle([x + w / 2, y - 18, x + w / 2 + 18, y + 18], 5, fill=OL)
    col = (235, 60, 60) if lvl < 0.3 else ((255, 200, 50) if lvl < 0.7 else (90, 200, 90))
    if lvl < 0.3 and int(t * 4) % 2: return
    fw = max(14, (w - 24) * lvl)
    d.rounded_rectangle([x - w / 2 + 12, y - h / 2 + 12, x - w / 2 + 12 + fw, y + h / 2 - 12], 8, fill=col)


_seg0 = R.scene_seg


def scene_seg2(fi, t, cache):
    ti = t + 6 if t >= 18 else t
    kind = R.FRIENDS[fi]['kind']
    frame = _seg0(fi, t, cache)
    if ti >= 45: return frame
    if kind == 'banana':
        if ti < 26:
            peels(frame, 0)
            if ti < 9.5: dizzy(frame, ti)
        else:
            ta = ti - 26
            peels(frame, sum(1 for k in range(3) if ta >= 1.5 + k))
            if ta < 6: paste_scaled(frame, item('bin'), 1780, GROUND - 70, 1.1)
    if kind == 'orange':
        if ti < 26:
            battery(frame, 0.08, ti)
            if ti < 9.5 and int(ti * 2) % 2 == 0:
                paste_scaled(frame, text_img('ỌC ỌC!', 62, (255, 255, 255), OL, 7), WHEEL_X + 200, GROUND - 150, 1)
        else:
            ta = ti - 26
            lvl = 0.08 + 0.92 * clamp((ta - 1.5) / 3.5)
            if ta < 9: battery(frame, lvl, ti)
    return frame


R.scene_seg = scene_seg2


def count_items(frame, ta, name, x0=1250, y=330, until=6.0, sc=1.05):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((until - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 200; yy = y + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(name), x, yy, p * sc)
        paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, yy - 125, p)
        if ta - tk < 0.6:
            R.stars_burst(frame, x, yy, (ta - tk) / 0.6 * 0.9, n=6, r0=50, r1=130)


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=84):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, C.fit_text(s, sz, col, 900, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def action(frame, kind, ta, fx):
    if kind == 'banana':
        count_items(frame, ta, 'peel', 1150, 360)
        snd_text(frame, 'SẠCH ĐƯỜNG RỒI!', 1400, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'VỎ CHUỐI: BỎ VÀO THÙNG RÁC!', 1250, 175, ta, 8.4, (255, 255, 255), 68)
        return True
    if kind == 'orange':
        count_items(frame, ta, 'juice', 1150, 360)
        snd_text(frame, 'ĐẦY NĂNG LƯỢNG!', 1400, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'MỆT LÀ DỪNG, ĐỪNG CỐ LÁI!', 1250, 175, ta, 8.4, (255, 255, 255), 68)
        return True
    return False


def quiz_icon(o):
    return C.fit_img(C.pic(o['kind']), 200, 190)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return f['qt'][0], f['qt'][1], ORANGE


def quiz_voice(f):
    return f['qv']


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=True, quiz_voice=quiz_voice,
    hook='XEM ĐẾN CUỐI NHÉ!', vq='Trái cây nào cứu Bíp?', teaser='TẬP 44: TRÁI CÂY NÀO CỨU BÍP?',
    title1='TRÁI CÂY', title2='SIÊU NHÂN!',
    subtitle='Trượt vỏ chuối, đói meo… trái cây nào ra tay?',
    preview_title='TRÁI CÂY NÀO LÀ SIÊU NHÂN?',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Đi thôi!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Xem đến cuối nhé! Trái cây nào sẽ cứu Bíp đây?'),
                 (4.6, 'N', 'Trái cây siêu nhân!'), (6.0, 'N', 'Cứu Bíp nào!'),
                 (7.7, 'B', 'Bíp bíp!')],
    review_voice=lambda f: cap(f['short']) + '!',
    parade_title='CẢM ƠN TRÁI CÂY SIÊU NHÂN!', parade_voice='Cảm ơn trái cây siêu nhân!',
    parade_line=lambda f: {'banana': 'Quả chuối: cây cỏ khổng lồ đấy!',
                           'orange': 'Quả cam: nổi hay chìm là nhờ vỏ!'}.get(f['kind'], cap(f['short']) + '!'),
    grid_title='TRÁI CÂY SIÊU NHÂN!', grid_voice='Các bạn trái cây đây rồi!', grid_label='tag',
    out='/home/claude/work/B', short=True,
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('TRÁI CÂY SIÊU NHÂN', 'Trượt vỏ chuối • Đói meo hết sức', 'TẬP 44', ['banana', 'orange', 'watermelon'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

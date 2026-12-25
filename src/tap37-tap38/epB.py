"""Tập 38: Mẹo đi đường – Ngồi ô tô đúng cách (dây an toàn khi phanh gấp; mở cửa bằng tay xa)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

BX = 330
BIP = R.VEH['car']
CHEEK = (255, 150, 170)
SILVER = (225, 230, 240)


def face(c, x, y, s, blink):
    eyes(c, [(x - 30 * s, y), (x + 30 * s, y)], 16 * s, blink)
    c.arc(x, y + 22 * s, 20 * s, 25, 155, OL, 6)
    c.el(x - 52 * s, y + 24 * s, 13 * s, 8 * s, CHEEK, None)
    c.el(x + 52 * s, y + 24 * s, 13 * s, 8 * s, CHEEK, None)


def limbs(c, col, shoe, arm_y=230, arm_x=140):
    for dx in (-45, 45):
        c.rr(210 + dx - 12, 330, 210 + dx + 12, 392, 10, shade(col, 0.75), OL, 4)
        c.el(210 + dx + (9 if dx > 0 else -9), 396, 28, 13, shoe, OL, 4)
    for side in (-1, 1):
        sx = 210 + side * arm_x
        hx, hy = sx + side * 48, arm_y - 85
        c.ln([(sx, arm_y), (hx, hy)], OL, 18); c.ln([(sx, arm_y), (hx, hy)], col, 10)
        c.el(hx, hy, 15, 15, col, OL, 4)


def body_vest(c, blink):
    col = (200, 235, 40)
    limbs(c, (90, 90, 110), (60, 60, 75), 200, 125)
    c.poly([(95, 80), (165, 70), (210, 150), (255, 70), (325, 80), (345, 345), (75, 345)], col, OL, 7)
    c.poly([(95, 80), (120, 78), (130, 180), (82, 200)], shade(col, 0.88), None)
    c.poly([(325, 80), (300, 78), (290, 180), (338, 200)], shade(col, 0.88), None)
    for y in (250, 300):
        c.rr(80, y - 14, 340, y + 14, 6, SILVER, OL, 4)
    for x in (145, 275):
        c.rr(x - 13, 85, x + 13, 236, 6, SILVER, OL, 4)
    c.poly([(95, 80), (165, 70), (210, 150), (255, 70), (325, 80), (345, 345), (75, 345)], None, OL, 7)
    face(c, 210, 192, 0.62, blink)


def body_helmet(c, blink):
    col = (230, 60, 70)
    limbs(c, (90, 90, 110), (60, 60, 75), 250, 140)
    c.ln([(110, 260), (160, 330)], OL, 8); c.ln([(310, 260), (260, 330)], OL, 8)
    c.pie(210, 270, 185, 180, 360, col)
    c.arc(210, 270, 185, 180, 360, OL, 7)
    c.rr(15, 255, 405, 290, 14, shade(col, 0.8), OL, 6)
    c.ln([(210, 90), (210, 250)], shade(col, 1.2), 14)
    c.el(110, 150, 30, 18, (255, 140, 140), None)
    face(c, 210, 200, 0.75, blink)


def body_vest(c, blink):
    col = (200, 235, 40)
    limbs(c, (90, 90, 110), (60, 60, 75), 200, 125)
    c.poly([(95, 80), (165, 70), (210, 150), (255, 70), (325, 80), (345, 345), (75, 345)], col, OL, 7)
    c.poly([(95, 80), (120, 78), (130, 180), (82, 200)], shade(col, 0.88), None)
    c.poly([(325, 80), (300, 78), (290, 180), (338, 200)], shade(col, 0.88), None)
    for y in (250, 300):
        c.rr(80, y - 14, 340, y + 14, 6, SILVER, OL, 4)
    for x in (145, 275):
        c.rr(x - 13, 85, x + 13, 236, 6, SILVER, OL, 4)
    c.poly([(95, 80), (165, 70), (210, 150), (255, 70), (325, 80), (345, 345), (75, 345)], None, OL, 7)
    face(c, 210, 192, 0.62, blink)


def body_belt(c, blink):
    limbs(c, (90, 90, 110), (60, 60, 75), 230, 120)
    c.ln([(70, 20), (350, 395)], OL, 74); c.ln([(70, 20), (350, 395)], (80, 90, 120), 60)
    for k in range(5):
        x = 95 + k * 55; y = 54 + k * 74
        c.ln([(x - 22, y + 16), (x + 22, y - 16)], (110, 120, 150), 5)
    c.rr(95, 110, 325, 310, 46, SILVER, OL, 7)
    c.rr(118, 132, 302, 288, 34, (200, 208, 222), None)
    c.rr(160, 255, 260, 292, 12, (230, 60, 60), OL, 5)
    c.ln([(120, 150), (160, 128)], (255, 255, 255), 9)
    face(c, 210, 195, 0.72, blink)


def body_door(c, blink):
    col = (70, 140, 220)
    limbs(c, (90, 90, 110), (60, 60, 75), 250, 150)
    c.poly([(70, 50), (290, 50), (350, 150), (350, 345), (70, 345)], col, OL, 7)
    c.poly([(95, 72), (280, 72), (322, 158), (95, 158)], GLASS, OL, 5)
    c.ln([(120, 140), (165, 85)], (235, 248, 255), 10)
    c.rr(250, 200, 322, 224, 10, SILVER, OL, 4)
    c.ln([(80, 300), (340, 300)], shade(col, 0.8), 6)
    face(c, 205, 245, 0.7, blink)


BODIES = dict(belt=body_belt, door=body_door, helmet=body_helmet, vest=body_vest)


def mk(kind):
    def d(c, blink, light):
        BODIES[kind](c, blink)
    return 420, 410, [], d


for k in BODIES:
    BUILDERS[k] = (lambda k=k: mk(k))
    R.VEH[k] = Veh(k)


def F(kind, name, short, rgb, land, roof, pitch, l0='', alarm='', hero='', hero_v='', act='', fl='', bye='',
      qt=('', ''), qv=('', ''), tag=None):
    return dict(kind=kind, name=name, short=short, job=short, tag=tag or name, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l0, alarm=alarm, hero=hero, hero_v=hero_v, act=act, fl=fl, bye=bye, qt=qt, qv=qv)


FRIENDS = [
    F('belt', 'DÂY AN TOÀN', 'dây an toàn', (90, 110, 160), 'NGÃ TƯ', (110, 120, 170), 0.92,
      'Két! Phanh gấp, tớ chúi đầu rồi!', 'PHANH GẤP!', 'DÂY AN TOÀN ĐẾN!', 'Dây an toàn đến rồi!',
      'Kéo dây qua vai, qua hông, cài nghe tách: một, hai, ba!',
      'Bé dưới mười tuổi, dưới mét ba lăm, không ngồi ghế trước!',
      'Tớ ôm chặt cả nhà mà chẳng ai ghen!',
      ('AI GIỮ TA', 'KHI PHANH GẤP?'),
      ('Đố cả nhà: ai giữ ta khi phanh gấp?', 'Đúng rồi! Dây an toàn! Cả nhà giỏi quá!'), 'LÊN XE LÀ CÀI'),
    F('door', 'CỬA XE', 'cửa xe', (60, 130, 215), 'TRƯỜNG HỌC', (230, 150, 60), 1.02,
      'Ối! Mở cửa suýt va xe máy!', 'SUÝT VA!', 'CỬA XE ĐẾN!', 'Bạn cửa xe đến rồi!',
      'Mở cửa bằng tay xa: người tự quay lại, thấy ngay xe phía sau!',
      'Mẹo tay xa này nổi tiếng ở Hà Lan! Nhìn gương rồi hẵng mở nhé!',
      'Mở hé trước, nhìn kỹ rồi mới bước nhé!',
      ('AI DẠY', 'MẸO MỞ CỬA?'),
      ('Đố cả nhà: ai dạy mẹo mở cửa xe?', 'Đúng rồi! Bạn cửa xe! Cả nhà giỏi quá!'), 'MỞ BẰNG TAY XA'),
    F('helmet', 'MŨ BẢO HIỂM', 'mũ bảo hiểm', (230, 60, 70), 'CỬA HÀNG', (230, 70, 80), 1.0),
    F('vest', 'ÁO PHẢN QUANG', 'áo phản quang', (150, 190, 20), 'ĐƯỜNG LÀNG', (120, 170, 60), 1.12),
]
FBY = {f['kind']: f for f in FRIENDS}


def cap(s): return s[0].upper() + s[1:]


# ---------------- props ----------------
_sc = {}
def scooter():
    if 's' in _sc: return _sc['s']
    c = Cv(380, 300, 2)
    c.el(70, 245, 42, 42, (50, 45, 60), OL, 5); c.el(70, 245, 18, 18, (200, 200, 215), OL, 4)
    c.el(300, 245, 42, 42, (50, 45, 60), OL, 5); c.el(300, 245, 18, 18, (200, 200, 215), OL, 4)
    c.poly([(40, 200), (180, 200), (210, 230), (330, 230), (300, 120), (275, 120), (290, 195), (60, 170)], (60, 170, 130), OL, 5)
    c.rr(70, 150, 190, 175, 10, (60, 55, 70), OL, 4)
    c.ln([(285, 120), (255, 60)], OL, 8); c.ln([(240, 60), (275, 55)], OL, 8)
    c.ln([(130, 150), (170, 70)], (60, 90, 170), 30)
    c.ln([(165, 80), (250, 70)], (60, 90, 170), 14)
    c.ln([(130, 150), (180, 210)], (60, 60, 80), 16)
    c.el(170, 45, 32, 32, (255, 215, 175), OL, 4)
    c.pie(170, 45, 36, 180, 360, (240, 200, 40)); c.arc(170, 45, 36, 180, 360, OL, 5)
    im = c.img(); _sc['s'] = im
    return im


def skid(frame, t):
    d = ImageDraw.Draw(frame)
    for k in range(2):
        y = GROUND - 2 + k * 10
        d.line([(BX - 260, y), (BX + 60, y)], fill=(40, 40, 48), width=7)
    if int(t * 4) % 2 == 0:
        paste_scaled(frame, text_img('KÉT!', 80, (255, 255, 255), OL, 8), BX - 120, GROUND - 190, 1.0)


_seg0 = R.scene_seg


def scene_seg2(fi, t, cache):
    kind = R.FRIENDS[fi]['kind']
    frame = _seg0(fi, t, cache)
    ti = t + 6 if t >= 18 else t
    if kind == 'belt' and ti < 3.0:
        skid(frame, ti)
    if kind == 'door' and 0.2 < ti < 3.2:
        p = (ti - 0.2) / 3.0
        x = -300 + 2400 * p
        paste_scaled(frame, scooter(), x, GROUND - 60, 0.85)
        if 0.6 < ti < 2.8:
            paste_scaled(frame, text_img('VÚT!', 70, (255, 255, 255), OL, 8), x - 180, GROUND - 230, 1.0)
    return frame


R.scene_seg = scene_seg2


# ---------------- actions ----------------
_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'buckle':
        c.rr(20, 60, 85, 100, 10, (80, 90, 120), OL, 4)
        c.rr(70, 45, 145, 115, 16, SILVER, OL, 5)
        c.rr(95, 92, 130, 108, 5, (230, 60, 60), OL, 3)
        for (x, y) in [(30, 30), (140, 30)]:
            c.poly(star_pts(x, y, 14), (255, 245, 150), OL, 3)
    elif name == 'mirror':
        c.rr(70, 95, 88, 150, 5, (110, 115, 130), OL, 4)
        c.el(80, 70, 62, 46, (120, 125, 140), OL, 5)
        c.el(80, 70, 50, 35, (185, 228, 255), OL, 4)
    elif name == 'look':
        c.el(80, 80, 66, 42, (255, 255, 255), OL, 6)
        c.el(80, 80, 28, 28, (70, 130, 200), OL, 5)
        c.el(80, 80, 12, 12, OL, None)
        c.el(70, 70, 6, 6, (255, 255, 255), None)
    elif name == 'opendoor':
        c.poly([(30, 30), (110, 30), (130, 65), (130, 140), (30, 140)], (70, 140, 220), OL, 5)
        c.poly([(40, 40), (105, 40), (120, 68), (40, 68)], GLASS, OL, 4)
        c.ln([(140, 40), (150, 140)], (60, 200, 90), 8)
        c.poly([(150, 70), (135, 95), (160, 95)], (60, 200, 90), None)
    im = c.img(); _items[name] = im
    return im


def steps(frame, ta, names, labels, x0=1460, y=390, until=6.0):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((until - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 170; yy = y + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(names[k]), x, yy, p * 1.1)
        paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, yy - 125, p)
        if labels:
            paste_scaled(frame, C.fit_text(labels[k], 36, (255, 255, 255), 165, 5), x, yy + 105, p)
        if ta - tk < 0.6:
            R.stars_burst(frame, x, yy, (ta - tk) / 0.6 * 0.9, n=6, r0=50, r1=130)


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=84):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, C.fit_text(s, sz, col, 900, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def inset(frame, ta, kind):
    if ta < 6.3 or ta > 10.8: return
    p = back_out((ta - 6.3) / 0.4) * clamp((10.8 - ta) / 0.4)
    c = Cv(340, 340, 2)
    c.el(170, 170, 160, 160, (255, 250, 235), OL, 7)
    if kind == 'belt':
        c.rr(80, 60, 190, 290, 30, (150, 100, 70), OL, 6)
        c.rr(80, 240, 280, 300, 24, (150, 100, 70), OL, 6)
        c.rr(150, 205, 250, 250, 18, (90, 160, 230), OL, 5)
        c.rr(140, 140, 225, 240, 30, (240, 120, 80), OL, 5)
        c.el(185, 110, 40, 40, (255, 215, 175), OL, 5)
        c.pie(185, 100, 42, 180, 360, (70, 50, 40)); c.arc(185, 100, 42, 180, 360, OL, 5)
        eyes(c, [(170, 115), (202, 115)], 8, 0)
        c.ln([(155, 145), (240, 245)], OL, 20); c.ln([(155, 145), (240, 245)], (230, 60, 60), 12)
        c.ln([(130, 225), (250, 225)], OL, 18); c.ln([(130, 225), (250, 225)], (230, 60, 60), 10)
        lab = 'BÉ NGỒI GHẾ SAU'
    else:
        c.rr(60, 70, 120, 280, 14, (70, 140, 220), OL, 6)
        c.el(105, 180, 10, 16, SILVER, OL, 3)
        c.el(220, 120, 40, 40, (255, 215, 175), OL, 5)
        c.pie(220, 110, 42, 180, 360, (70, 50, 40)); c.arc(220, 110, 42, 180, 360, OL, 5)
        eyes(c, [(200, 125), (230, 125)], 8, 0)
        c.rr(180, 165, 270, 280, 30, (240, 120, 80), OL, 5)
        c.ln([(250, 190), (180, 175), (118, 182)], OL, 20); c.ln([(250, 190), (180, 175), (118, 182)], (255, 215, 175), 12)
        c.arc(170, 160, 110, 200, 300, (60, 200, 90), 9)
        lab = 'TAY XA MỞ CỬA'
    paste_scaled(frame, c.img(), 1690, 365, p * 0.8)
    paste_scaled(frame, C.fit_text(lab, 44, (255, 215, 60), 360, 6), 1690, 522, p)


def action(frame, kind, ta, fx):
    if kind == 'belt':
        steps(frame, ta, ['buckle', 'buckle', 'buckle'], None)
        inset(frame, ta, kind)
        snd_text(frame, 'TÁCH!', 1450, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'LÊN XE LÀ CÀI DÂY!', 1300, 175, ta, 8.4, (255, 255, 255), 76)
        return True
    if kind == 'door':
        steps(frame, ta, ['mirror', 'look', 'opendoor'], ['NHÌN GƯƠNG', 'QUAY ĐẦU', 'MỞ HÉ'])
        inset(frame, ta, kind)
        snd_text(frame, 'NHÌN RỒI MỚI MỞ!', 1350, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'MỞ CỬA BẰNG TAY XA!', 1300, 175, ta, 8.4, (255, 255, 255), 76)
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
    hook='XEM ĐẾN CUỐI NHÉ!', vq='Ngồi ô tô sai chỗ nào?', teaser='TẬP 38: NGỒI Ô TÔ SAI CHỖ NÀO?',
    title1='MẸO ĐI ĐƯỜNG', title2='NGỒI Ô TÔ ĐÚNG CÁCH',
    subtitle='Dây an toàn và mẹo mở cửa tay xa',
    preview_title='MẸO ĐI ĐƯỜNG AN TOÀN!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Đi thôi!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Xem đến cuối nhé! Ngồi ô tô sai chỗ nào?'),
                 (4.6, 'N', 'Mẹo đi đường!'), (6.0, 'N', 'Ngồi ô tô đúng cách!'),
                 (7.7, 'B', 'Bíp bíp!')],
    review_voice=lambda f: cap(f['short']) + '!',
    parade_title='NHỚ MẸO ĐI ĐƯỜNG NHÉ!', parade_voice='Nhớ mẹo đi đường nhé!',
    parade_line=lambda f: {'belt': 'Dây an toàn: lên xe là cài!',
                           'door': 'Cửa xe: mở bằng tay xa!'}.get(f['kind'], cap(f['short']) + '!'),
    grid_title='CÁC BẠN AN TOÀN!', grid_voice='Các bạn an toàn đây rồi!', grid_label='tag',
    out='/home/claude/work/B', short=True,
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('MẸO ĐI ĐƯỜNG', 'Phanh gấp • Mở cửa xe • Mẹo tay xa', 'TẬP 38', ['belt', 'door', 'helmet'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

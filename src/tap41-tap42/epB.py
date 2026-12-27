"""Tập 42: Rau củ siêu nhân (trời tối om, đèn mờ -> cà rốt; nắng nóng bốc khói -> dưa chuột)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out, ease_in_out

BX = 330
BIP = R.VEH['car']
CHEEK = (255, 150, 170)
LEAF = (80, 175, 70); DLEAF = (50, 130, 55)
CARROT = (255, 140, 30); TOMATO = (235, 55, 50); CORN = (255, 210, 50); CUKE = (70, 160, 70)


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


def draw_char(c, k, blink=0, hero=True):
    if k == 'carrot':
        if hero: cape(c, 130, 270, 130, (60, 120, 230))
        for ang in (-120, -90, -60):
            leafy(c, 200, 110, ang, 100, 22)
        c.poly([(110, 105), (290, 105), (300, 140), (215, 390), (185, 390), (100, 140)], CARROT, OL, 6)
        for (y, x0, x1) in [(230, 130, 165), (290, 230, 255), (340, 185, 205)]:
            c.ln([(x0, y), (x1, y)], shade(CARROT, 0.75), 5)
        c.rr(125, 135, 275, 175, 18, (40, 40, 60), OL, 4)       # hero mask
        face(c, 200, 160, blink, 16, 36, 22, cheek=False)
        c.el(200, 245, 40, 30, (255, 230, 80), OL, 4)
        c.poly(star_pts(200, 245, 24, n=5, inner=0.45), (230, 60, 60), None)
    elif k == 'cucumber':
        if hero: cape(c, 110, 290, 150, (230, 60, 70))
        c.rr(110, 40, 290, 385, 85, CUKE, OL, 6)
        rnd = random.Random(3)
        for _ in range(14):
            c.el(rnd.uniform(140, 260), rnd.uniform(70, 360), 5, 5, (140, 210, 120), None)
        c.rr(180, 20, 220, 50, 8, (240, 210, 60), OL, 3)
        c.el(200, 175, 62, 52, (200, 240, 170), None)
        face(c, 200, 165, blink, 16, 32, 20, cheek=False)
        c.el(200, 285, 40, 30, (255, 230, 80), OL, 4)
        c.poly(star_pts(200, 285, 24, n=5, inner=0.45), (60, 150, 230), None)
    elif k == 'tomato':
        c.el(200, 235, 155, 140, TOMATO, OL, 6)
        c.el(140, 170, 26, 16, (255, 140, 130), None)
        c.poly(star_pts(200, 112, 62, n=6, inner=0.35), LEAF, OL, 4)
        c.rr(192, 60, 208, 110, 5, DLEAF, OL, 3)
        face(c, 200, 240, blink)
    elif k == 'corn':
        c.el(200, 200, 88, 170, CORN, OL, 6)
        for r in range(9):
            for q in range(-2, 3):
                x = 200 + q * 30 + (15 if r % 2 else 0); y = 70 + r * 30
                if ((x - 200) / 80) ** 2 + ((y - 200) / 160) ** 2 < 0.8:
                    c.el(x, y, 11, 11, (255, 230, 110), shade(CORN, 0.8), 2)
        c.poly([(200, 390), (60, 230), (90, 150), (175, 330)], LEAF, OL, 5)
        c.poly([(200, 390), (340, 230), (310, 150), (225, 330)], LEAF, OL, 5)
        c.el(200, 205, 62, 52, CORN, None)
        face(c, 200, 195, blink, 16, 30, 20, cheek=False)


def make_char(k):
    def builder():
        def d(c, blink, light):
            draw_char(c, k, blink)
        return 400, 400, [], d
    return builder


def F(kind, name, short, rgb, land, roof, pitch, l0='', alarm='', hero='', hero_v='', act='', fl='', bye='',
      qt=('', ''), qv=('', ''), tag=None):
    return dict(kind=kind, name=name, short=short, job=short, tag=tag or name, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l0, alarm=alarm, hero=hero, hero_v=hero_v, act=act, fl=fl, bye=bye, qt=qt, qv=qv)


FRIENDS = [
    F('carrot', 'CÀ RỐT', 'cà rốt', (245, 130, 30), 'VƯỜN RAU', (240, 140, 40), 1.1,
      'Ối! Tối om rồi, chẳng thấy đường đâu!', 'TỐI OM RỒI!', 'CÀ RỐT ĐẾN!', 'Cà rốt siêu nhân đến rồi!',
      'Cà rốt cùng Bíp lau sạch đèn pha, bật đèn: một, hai, ba!',
      'Ăn cà rốt nhìn được trong đêm? Tin đồn thời chiến tranh đấy!',
      'Cà rốt tốt cho mắt, nhưng đi đêm phải bật đèn!',
      ('RAU CỦ NÀO', 'GIÚP BÍP SÁNG MẮT?'),
      ('Đố cả nhà: rau củ nào giúp Bíp sáng mắt?', 'Đúng rồi! Cà rốt! Cả nhà giỏi quá!'), 'SÁNG MẮT'),
    F('cucumber', 'DƯA CHUỘT', 'dưa chuột', (70, 160, 70), 'NHÀ BÀ', (90, 170, 80), 1.0,
      'Ối! Nắng nóng quá, tớ bốc khói rồi!', 'NÓNG QUÁ RỒI!', 'DƯA CHUỘT ĐẾN!', 'Dưa chuột siêu nhân đến rồi!',
      'Dưa chuột mát lạnh giúp Bíp hạ nhiệt: một, hai, ba!',
      'Dưa chuột có tới chín mươi lăm phần trăm là nước đấy!',
      'Trời nóng nhớ uống nước, đừng đợi khát nhé!',
      ('RAU CỦ NÀO', 'GIÚP BÍP HẠ NHIỆT?'),
      ('Đố cả nhà: rau củ nào giúp Bíp hạ nhiệt?', 'Đúng rồi! Dưa chuột! Cả nhà giỏi quá!'), 'MÁT LẠNH'),
    F('tomato', 'CÀ CHUA', 'cà chua', (235, 55, 50), 'VƯỜN RAU', (235, 70, 60), 1.15),
    F('corn', 'BẮP NGÔ', 'bắp ngô', (240, 190, 40), 'CÁNH ĐỒNG', (240, 200, 60), 0.95),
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
    if name == 'bulb':
        c.el(80, 65, 48, 48, (255, 240, 120), OL, 5)
        c.rr(58, 100, 102, 135, 8, (170, 170, 185), OL, 4)
        c.ln([(64, 112), (96, 112)], OL, 3); c.ln([(64, 123), (96, 123)], OL, 3)
        c.el(64, 50, 10, 16, (255, 255, 230), None)
    elif name == 'water':
        c.poly([(80, 18), (44, 88), (116, 88)], (90, 180, 245), OL, 5)
        c.el(80, 100, 40, 40, (90, 180, 245), OL, 5)
        c.poly([(80, 22), (48, 88), (112, 88)], (90, 180, 245), None)
        c.el(80, 100, 35, 35, (90, 180, 245), None)
        c.el(65, 95, 9, 16, (220, 245, 255), None)
    elif name == 'moon':
        c.el(80, 80, 62, 62, (255, 240, 170), OL, 5)
        c.el(108, 62, 52, 52, (0, 0, 0, 0), None)
    elif name == 'sun':
        for a in range(12):
            r = math.radians(a * 30)
            c.ln([(80 + 52 * math.cos(r), 80 + 52 * math.sin(r)), (80 + 76 * math.cos(r), 80 + 76 * math.sin(r))], (255, 140, 40), 9)
        c.el(80, 80, 50, 50, (255, 120, 40), OL, 5)
        eyes(c, [(64, 74), (96, 74)], 8, 0)
        c.arc(80, 92, 14, 25, 155, OL, 4)
    im = c.img(); _items[name] = im
    return im


def night(frame, a, t):
    if a <= 0: return
    ov = Image.new('RGBA', frame.size, (15, 20, 60, int(150 * a)))
    frame.paste(ov, (0, 0), ov)
    d = ImageDraw.Draw(frame, 'RGBA')
    rnd = random.Random(9)
    for k in range(24):
        x, y = rnd.uniform(40, W - 40), rnd.uniform(30, 420)
        r = 3 + 2 * abs(math.sin(t * 3 + k))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 210, int(230 * a)))
    m = item('moon')
    paste_scaled(frame, m, 1810, 340, 1.0 * a)


def beams(frame, a):
    if a <= 0: return
    ov = Image.new('RGBA', frame.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    hx, hy = BX + 342, GROUND - 210 + 122
    d.polygon([(hx, hy - 8), (hx + 900, hy - 160), (hx + 900, hy + 120), (hx, hy + 10)], fill=(255, 245, 170, int(120 * a)))
    frame.paste(ov, (0, 0), ov)


def heat(frame, a, t):
    if a <= 0: return
    ov = Image.new('RGBA', frame.size, (255, 120, 30, int(55 * a)))
    frame.paste(ov, (0, 0), ov)
    paste_scaled(frame, item('sun'), 1790, 370, 1.5 + 0.06 * math.sin(t * 5))
    d = ImageDraw.Draw(frame, 'RGBA')
    for k in range(5):
        ph = (t * 0.9 + k / 5) % 1
        x = BX + 120 + k * 30; y = GROUND - 200 - 160 * ph
        r = 18 + 30 * ph
        d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 235, 240, int(210 * (1 - ph) * a)))
    for k in range(4):
        x0 = 900 + k * 220
        pts = [(x0 + 12 * math.sin(t * 6 + j + k), GROUND - 40 - j * 30) for j in range(6)]
        d.line(pts, fill=(255, 255, 255, int(120 * a)), width=5)


_seg0 = R.scene_seg


def scene_seg2(fi, t, cache):
    ti = t + 6 if t >= 18 else t
    kind = R.FRIENDS[fi]['kind']
    frame = _seg0(fi, t, cache)
    if ti >= 45: return frame
    if kind == 'carrot':
        a = 1.0 if ti < 29 else clamp(1 - (ti - 29) / 1.5)
        night(frame, a, ti)
        if 29 <= ti < 33: beams(frame, 1.0 - clamp((ti - 31.5) / 1.5))
    if kind == 'cucumber':
        a = 1.0 if ti < 28 else clamp(1 - (ti - 28) / 3.0)
        heat(frame, a, ti)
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
    if kind == 'carrot':
        if 2.5 <= ta < 3.0: beams(frame, (ta - 2.5) / 0.5)
        elif ta < 2.5 and int(ta * 3) % 2 == 0: beams(frame, 0.25)
        count_items(frame, ta, 'bulb', 1150, 360)
        snd_text(frame, 'SÁNG ĐÈN RỒI!', 1400, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'ĐI ĐÊM: BẬT ĐÈN, ĐI CHẬM!', 1300, 175, ta, 8.4, (255, 255, 255), 72)
        return True
    if kind == 'cucumber':
        count_items(frame, ta, 'water', 1150, 360)
        snd_text(frame, 'MÁT RƯỢI RỒI!', 1400, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'TRỜI NÓNG: KHÔNG ĐỂ BÉ TRONG XE!', 1250, 175, ta, 8.4, (255, 255, 255), 64)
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
    hook='XEM ĐẾN CUỐI NHÉ!', vq='Rau củ nào cứu Bíp?', teaser='TẬP 42: RAU CỦ NÀO CỨU BÍP?',
    title1='RAU CỦ', title2='SIÊU NHÂN!',
    subtitle='Tối om, nóng bốc khói… rau củ nào ra tay?',
    preview_title='RAU CỦ NÀO LÀ SIÊU NHÂN?',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Đi thôi!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Xem đến cuối nhé! Rau củ nào sẽ cứu Bíp đây?'),
                 (4.6, 'N', 'Rau củ siêu nhân!'), (6.0, 'N', 'Cứu Bíp nào!'),
                 (7.7, 'B', 'Bíp bíp!')],
    review_voice=lambda f: cap(f['short']) + '!',
    parade_title='CẢM ƠN RAU CỦ SIÊU NHÂN!', parade_voice='Cảm ơn rau củ siêu nhân!',
    parade_line=lambda f: {'carrot': 'Cà rốt: tốt cho đôi mắt!',
                           'cucumber': 'Dưa chuột: mát lạnh cả ngày!'}.get(f['kind'], cap(f['short']) + '!'),
    grid_title='RAU CỦ SIÊU NHÂN!', grid_voice='Các bạn rau củ đây rồi!', grid_label='tag',
    out='/home/claude/work/B', short=True,
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('RAU CỦ SIÊU NHÂN', 'Tối om • Nóng bốc khói • Ai cứu Bíp?', 'TẬP 42', ['carrot', 'cucumber', 'tomato'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

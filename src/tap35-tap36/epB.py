"""Tập 36: Mẹo đi đường – Điểm mù xe tải và áo phản quang."""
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


def body_mirror(c, blink):
    limbs(c, (120, 125, 140), (60, 60, 75), 200, 150)
    c.rr(198, 270, 222, 335, 8, (110, 115, 130), OL, 4)
    c.el(210, 160, 168, 128, (120, 125, 140), OL, 7)
    c.el(210, 160, 145, 106, (185, 228, 255), OL, 5)
    c.ln([(110, 140), (160, 80)], (235, 248, 255), 14)
    c.ln([(130, 180), (200, 90)], (235, 248, 255), 8)
    face(c, 230, 170, 0.75, blink)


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


def body_horn(c, blink):
    col = (255, 160, 40)
    limbs(c, (90, 90, 110), (60, 60, 75), 230, 130)
    c.poly([(60, 150), (60, 250), (330, 345), (330, 60)], col, OL, 7)
    c.rr(30, 140, 75, 260, 12, shade(col, 0.8), OL, 5)
    c.el(330, 202, 50, 145, shade(col, 1.15), OL, 7)
    c.el(330, 202, 26, 100, (120, 70, 30), OL, 4)
    face(c, 190, 200, 0.7, blink)


BODIES = dict(vest=body_vest, mirror=body_mirror, helmet=body_helmet, horn=body_horn)


def mk(kind):
    def d(c, blink, light):
        BODIES[kind](c, blink)
    return 420, 410, [], d


for k in BODIES:
    BUILDERS[k] = (lambda k=k: mk(k))
    R.VEH[k] = Veh(k)


def F(kind, name, short, rgb, land, roof, pitch, l0='', alarm='', hero='', hero_v='', act='', fl='', bye='',
      qt=('', ''), qv=('', '')):
    return dict(kind=kind, name=name, short=short, job=short, tag=name, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l0, alarm=alarm, hero=hero, hero_v=hero_v, act=act, fl=fl, bye=bye, qt=qt, qv=qv)


FRIENDS = [
    F('vest', 'ÁO PHẢN QUANG', 'áo phản quang', (150, 190, 20), 'ĐƯỜNG LÀNG', (120, 170, 60), 1.12,
      'Ôi! Tối quá, tớ chẳng thấy ai cả!', 'TỐI QUÁ!', 'ÁO PHẢN QUANG ĐẾN!', 'Áo phản quang đến rồi!',
      'Đèn xe chiếu vào, áo phản quang sáng rực: một vạch, hai vạch, ba vạch!',
      'Tài xế thấy áo phản quang từ rất xa! Đi tối nhớ mặc nhé!',
      'Sáng thế này, chơi trốn tìm là thua chắc!',
      ('CÁI GÌ', 'SÁNG KHI ĐÈN CHIẾU?'),
      ('Đố cả nhà: cái gì sáng rực khi đèn chiếu vào?', 'Đúng rồi! Áo phản quang! Cả nhà giỏi quá!')),
    F('mirror', 'GƯƠNG CHIẾU HẬU', 'gương chiếu hậu', (70, 140, 220), 'NGÃ TƯ', (80, 140, 220), 0.95,
      'Ôi! Xe tải rẽ mà không thấy tớ!', 'ĐIỂM MÙ!', 'GƯƠNG CHIẾU HẬU ĐẾN!', 'Gương chiếu hậu đến rồi!',
      'Không thấy mặt bác tài trong gương, thì bác tài cũng không thấy bạn!',
      'Xe càng to, điểm mù càng rộng! Đừng đi sát hông xe tải nhé!',
      'Nhìn gương trước khi rẽ nhé! Hẹn gặp lại!',
      ('AI GIÚP', 'NHÌN RA PHÍA SAU?'),
      ('Đố cả nhà: ai giúp tài xế nhìn ra phía sau?', 'Đúng rồi! Gương chiếu hậu! Cả nhà giỏi quá!')),
    F('helmet', 'MŨ BẢO HIỂM', 'mũ bảo hiểm', (230, 60, 70), 'CỬA HÀNG', (230, 70, 80), 1.0),
    F('horn', 'CÒI XE', 'còi xe', (240, 140, 30), 'KHU PHỐ', (240, 150, 40), 1.05),
]
FBY = {f['kind']: f for f in FRIENDS}


def cap(s): return s[0].upper() + s[1:]


# ---------------- night world for the reflective-vest segment ----------------
STATE = {'night': False}
_w0 = R.world
_nv = {}


def world2(off, t, lm=None, lmx=0):
    f = _w0(off, t, lm, lmx)
    if not STATE['night']: return f
    if 'n' not in _nv:
        _nv['n'] = Image.new('RGB', f.size, (20, 28, 70))
    f = Image.blend(f, _nv['n'], 0.58)
    d = ImageDraw.Draw(f)
    rnd = random.Random(7)
    for k in range(40):
        x = rnd.uniform(0, W); y = rnd.uniform(20, 420); r = rnd.uniform(2, 5)
        a = 0.6 + 0.4 * math.sin(t * 3 + k)
        g = int(200 + 55 * a)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(g, g, int(g * 0.85)))
    d.ellipse([1640, 70, 1760, 190], fill=(250, 240, 200))
    d.ellipse([1675, 60, 1790, 175], fill=(60, 66, 110))
    return f


R.world = world2


# ---------------- truck prop ----------------
_truck = {}
def truck():
    if 't' in _truck: return _truck['t']
    c = Cv(600, 360, 2)
    c.rr(10, 20, 400, 280, 16, (200, 210, 225), OL, 6)
    for k in range(5):
        c.ln([(60 + k * 72, 40), (60 + k * 72, 260)], (170, 180, 200), 5)
    c.rr(10, 20, 400, 280, 16, None, OL, 6)
    c.rr(400, 280, 560, 300, 4, (80, 80, 95), OL, 4)
    c.rr(405, 100, 560, 290, 24, (60, 120, 200), OL, 6)
    c.rr(430, 118, 545, 185, 14, GLASS, OL, 4)
    c.el(500, 150, 20, 22, (255, 215, 175), OL, 3)
    c.pie(500, 142, 22, 180, 360, (70, 50, 40))
    c.rr(392, 120, 404, 190, 4, (90, 90, 100), OL, 3)
    c.el(380, 150, 16, 26, (185, 228, 255), OL, 4)
    c.el(560, 255, 9, 12, (255, 245, 160), OL, 3)
    for x in (90, 300, 490):
        c.el(x, 310, 44, 44, (50, 45, 60), OL, 5)
        c.el(x, 310, 22, 22, (200, 200, 215), OL, 4)
    im = c.img(); _truck['t'] = im
    return im


def draw_truck(frame, p, ta=0, zones=False):
    im = truck()
    x = 1330 + 700 * (1 - p)
    if zones:
        a = int(120 + 70 * math.sin(ta * 8))
        ov = Image.new('RGBA', frame.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        d.rectangle([x - 260, GROUND - 6, x + 20, GROUND + 70], fill=(235, 40, 50, a))
        d.rectangle([x + 20, GROUND + 22, x + 560, GROUND + 80], fill=(235, 40, 50, a))
        frame.paste(ov, (0, 0), ov)
    frame.paste(im, (int(x), GROUND + 2 - im.height + 40), im)
    if zones:
        paste_scaled(frame, text_img('ĐIỂM MÙ', 52, (255, 255, 255), OL, 6), x - 120, GROUND + 35, 1.0)


_seg0 = R.scene_seg


def scene_seg2(fi, t, cache):
    kind = R.FRIENDS[fi]['kind']
    STATE['night'] = (kind == 'vest')
    try:
        frame = _seg0(fi, t, cache)
    finally:
        STATE['night'] = False
    ti = t + 6 if t >= 18 else t
    if kind == 'mirror' and ti < 6:
        draw_truck(frame, 1.0 if ti < 5 else clamp(1 - (ti - 5) / 1.0), ti, zones=True)
    return frame


R.scene_seg = scene_seg2


# ---------------- actions ----------------
_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'stripe':
        c.rr(15, 55, 145, 105, 10, SILVER, OL, 5)
        c.ln([(40, 65), (70, 65)], (255, 255, 255), 6)
        for (x, y) in [(30, 35), (135, 40), (125, 125)]:
            c.poly(star_pts(x, y, 16), (255, 245, 150), OL, 3)
    im = c.img(); _items[name] = im
    return im


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=84):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, C.fit_text(s, sz, col, 900, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def count_items(frame, ta, name, x0=1450, y=390, until=6.0, sc=1.15):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((until - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 170; yy = y + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(name), x, yy, p * sc)
        paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, yy - 125, p)
        if ta - tk < 0.6:
            R.stars_burst(frame, x, yy, (ta - tk) / 0.6 * 0.9, n=6, r0=50, r1=130)


def beam_and_glow(frame, ta, fx):
    a = clamp(ta / 0.6) * clamp((11 - ta) / 0.6)
    if a <= 0: return
    ov = Image.new('RGBA', frame.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    x0, y0 = BX + BIP.L - 10, GROUND - 85
    d.polygon([(x0, y0 - 18), (x0, y0 + 18), (1560, GROUND + 40), (1560, GROUND - 420)], fill=(255, 240, 150, int(70 * a)))
    top = GROUND - 410
    g = 0.5 + 0.5 * math.sin(ta * 7)
    for y in (250, 300):
        d.rounded_rectangle([fx + 70, top + y - 26, fx + 350, top + y + 26], 14, fill=(255, 255, 230, int((120 + 80 * g) * a)))
    for x in (145, 275):
        d.rounded_rectangle([fx + x - 24, top + 75, fx + x + 24, top + 246], 12, fill=(255, 255, 230, int((90 + 60 * g) * a)))
    frame.paste(ov, (0, 0), ov)
    if ta > 1.2:
        rnd = random.Random(int(ta * 6))
        dd = ImageDraw.Draw(frame)
        for k in range(5):
            x = fx + rnd.uniform(80, 340); y = top + rnd.choice([250, 300, 160])
            dd.polygon(star_pts(x, y, rnd.uniform(10, 20)), fill=(255, 255, 255))


def mirror_inset(frame, ta):
    if ta < 1.4 or ta > 10.5: return
    p = back_out((ta - 1.4) / 0.4) * clamp((10.5 - ta) / 0.4)
    c = Cv(320, 320, 2)
    c.el(160, 160, 150, 150, (120, 125, 140), OL, 7)
    c.el(160, 160, 128, 128, (185, 228, 255), OL, 5)
    if ta > 2.4:
        c.el(160, 175, 70, 70, (255, 215, 175), OL, 5)
        c.pie(160, 160, 74, 180, 360, (70, 50, 40)); c.arc(160, 160, 74, 180, 360, OL, 5)
        eyes(c, [(135, 180), (185, 180)], 11, 0)
        c.arc(160, 205, 18, 25, 155, OL, 5)
    im = c.img()
    paste_scaled(frame, im, 1600, 410, p)
    if ta > 2.6:
        paste_scaled(frame, text_img('THẤY BÁC TÀI LÀ AN TOÀN', 40, (120, 255, 120), OL, 6), 1600, 590, back_out((ta - 2.6) / 0.3) * p)


def action(frame, kind, ta, fx):
    if kind == 'vest':
        beam_and_glow(frame, ta, fx)
        count_items(frame, ta, 'stripe', 1460, 390)
        snd_text(frame, 'SÁNG RỰC!', 1450, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'ĐI TỐI MẶC ÁO PHẢN QUANG!', 1300, 175, ta, 8.4, (255, 255, 255), 72)
        return True
    if kind == 'mirror':
        p = clamp(ta / 0.6) if ta < 10.5 else clamp(1 - (ta - 10.5) / 0.6)
        if p > 0: draw_truck(frame, p, ta, zones=(ta < 10.5))
        mirror_inset(frame, ta)
        snd_text(frame, 'NHÌN GƯƠNG!', 1450, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'TRÁNH XA HÔNG XE TO!', 1300, 175, ta, 8.4, (255, 255, 255), 72)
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
    hook='XEM ĐẾN CUỐI NHÉ!', vq='Điểm mù là gì?', teaser='TẬP 36: ĐIỂM MÙ LÀ GÌ?',
    title1='MẸO ĐI ĐƯỜNG', title2='ĐIỂM MÙ LÀ GÌ?',
    subtitle='Áo phản quang và gương chiếu hậu',
    preview_title='MẸO ĐI ĐƯỜNG AN TOÀN!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Đi thôi!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Xem đến cuối nhé! Điểm mù là gì mà đáng sợ thế?'),
                 (4.6, 'N', 'Mẹo đi đường!'), (6.0, 'N', 'Điểm mù là gì?'),
                 (7.7, 'B', 'Bíp bíp!')],
    review_voice=lambda f: cap(f['short']) + '!',
    parade_title='NHỚ MẸO ĐI ĐƯỜNG NHÉ!', parade_voice='Nhớ mẹo đi đường nhé!',
    parade_line=lambda f: {'vest': 'Áo phản quang: đi tối sáng rực!',
                           'mirror': 'Gương chiếu hậu: nhìn gương rồi mới rẽ!'}.get(f['kind'], cap(f['short']) + '!'),
    grid_title='CÁC BẠN AN TOÀN!', grid_voice='Các bạn an toàn đây rồi!', grid_label='tag',
    out='/home/claude/work/B', short=True,
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('MẸO ĐI ĐƯỜNG', 'Điểm mù xe tải • Áo phản quang', 'TẬP 36', ['vest', 'mirror', 'helmet'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

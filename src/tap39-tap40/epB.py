"""Tập 40: Vườn rau cầu cứu – Côn trùng có ích (rệp phá rau -> bọ rùa; hoa bí không ra quả -> ong mật)."""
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
WHITE_ = (255, 255, 255)
WING = (215, 238, 255)
BLK = (55, 50, 65)


def face(c, x, y, s, blink):
    eyes(c, [(x - 30 * s, y), (x + 30 * s, y)], 16 * s, blink)
    c.arc(x, y + 22 * s, 20 * s, 25, 155, OL, 6)
    c.el(x - 52 * s, y + 24 * s, 13 * s, 8 * s, CHEEK, None)
    c.el(x + 52 * s, y + 24 * s, 13 * s, 8 * s, CHEEK, None)


def legs(c, x, ybot, col=BLK, shoe=(235, 70, 70)):
    for dx in (-36, 36):
        c.rr(x + dx - 11, ybot - 70, x + dx + 11, ybot - 8, 10, col, OL, 4)
        c.el(x + dx + (8 if dx > 0 else -8), ybot - 4, 26, 13, shoe, OL, 4)


def antennae(c, x, y, spread=40, h=80, col=BLK):
    for side in (-1, 1):
        tx, ty = x + side * spread, y - h
        c.ln([(x + side * 12, y), (x + side * spread * 0.6, y - h * 0.6), (tx, ty)], col, 7)
        c.el(tx, ty, 12, 12, col, OL, 3)


def arms(c, x, y, half, col=BLK):
    for side in (-1, 1):
        sx = x + side * half
        hx, hy = (sx + side * 55, y - 60) if side == 1 else (sx + side * 45, y + 45)
        c.ln([(sx, y), (hx, hy)], OL, 16); c.ln([(sx, y), (hx, hy)], col, 9)
        c.el(hx, hy, 12, 12, col, OL, 4)


# ---------------- mascots ----------------
def m_butterfly():
    def d(c, blink, light):
        legs(c, 210, 400)
        for side in (-1, 1):
            c.el(210 + side * 110, 145, 105, 95, (250, 120, 180), OL, 6)
            c.el(210 + side * 95, 265, 80, 70, (255, 190, 60), OL, 6)
            c.el(210 + side * 125, 135, 32, 32, (255, 240, 120), OL, 4)
            c.el(210 + side * 95, 270, 22, 22, (120, 200, 255), OL, 4)
        c.rr(180, 130, 240, 335, 30, (150, 95, 210), OL, 6)
        antennae(c, 210, 60, 55, 55)
        c.el(210, 95, 66, 58, (150, 95, 210), OL, 6)
        c.el(210, 98, 50, 40, (255, 250, 235), None)
        face(c, 210, 95, 0.62, blink)
    return 420, 410, [], d


def m_bee():
    def d(c, blink, light):
        legs(c, 210, 400)
        for side in (-1, 1):
            c.el(210 + side * 70, 95, 70, 52, WING, OL, 5)
        antennae(c, 210, 130, 50, 70)
        c.el(210, 240, 140, 115, (255, 205, 40), OL, 7)
        for x in (120, 300):
            c.el(x, 240, 18, 80, BLK, None)
        c.el(210, 240, 140, 115, None, OL, 7)
        c.rr(130, 185, 290, 295, 50, (255, 245, 210), OL, 5)
        face(c, 210, 232, 0.85, blink)
        arms(c, 210, 260, 140, BLK)
    return 420, 410, [], d


def m_ant():
    col = (190, 80, 50)
    def d(c, blink, light):
        for k, x in enumerate((130, 200, 270)):
            c.ln([(200, 260), (x - 40 + k * 10, 330), (x - 55 + k * 20, 395)], OL, 12)
            c.ln([(200, 260), (x - 40 + k * 10, 330), (x - 55 + k * 20, 395)], col, 6)
        c.el(95, 270, 85, 70, col, OL, 6)
        c.el(200, 260, 48, 42, col, OL, 6)
        antennae(c, 300, 140, 45, 80, col)
        c.el(300, 190, 90, 82, col, OL, 6)
        c.el(300, 200, 68, 52, (255, 235, 210), None)
        face(c, 300, 195, 0.75, blink)
    return 420, 410, [], d


def m_lady():
    def d(c, blink, light):
        legs(c, 210, 400)
        c.el(210, 250, 165, 125, (235, 50, 55), OL, 7)
        c.ln([(210, 140), (210, 372)], OL, 7)
        for (dx, dy, r) in [(-95, -40, 24), (95, -40, 24), (-70, 40, 28), (70, 40, 28), (-130, 50, 16), (130, 50, 16)]:
            c.el(210 + dx, 250 + dy, r, r, BLK, None)
        antennae(c, 210, 60, 50, 55)
        c.el(210, 120, 95, 72, BLK, OL, 6)
        c.el(210, 125, 72, 50, (255, 245, 225), None)
        face(c, 210, 122, 0.75, blink)
    return 420, 410, [], d



B = dict(lady=m_lady, bee=m_bee, butterfly=m_butterfly, ant=m_ant)
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)


def F(kind, name, short, rgb, land, roof, pitch, l0='', alarm='', hero='', hero_v='', act='', fl='', bye='',
      qt=('', ''), qv=('', ''), tag=None):
    return dict(kind=kind, name=name, short=short, job=short, tag=tag or name, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l0, alarm=alarm, hero=hero, hero_v=hero_v, act=act, fl=fl, bye=bye, qt=qt, qv=qv)


FRIENDS = [
    F('lady', 'BỌ RÙA', 'bọ rùa', (230, 50, 55), 'VƯỜN RAU', (90, 170, 80), 1.12,
      'Ối! Rệp bám kín cây rau rồi!', 'RỆP PHÁ RAU!', 'BỌ RÙA ĐẾN!', 'Bọ rùa đến rồi!',
      'Bọ rùa xơi rệp ngon lành: một con, hai con, ba con!',
      'Cả đời một chú bọ rùa ăn được hàng nghìn con rệp đấy!',
      'Diệt rệp không cần thuốc, chỉ cần tớ!',
      ('AI ĂN RỆP', 'CỨU VƯỜN RAU?'),
      ('Đố cả nhà: ai ăn rệp cứu vườn rau?', 'Đúng rồi! Bọ rùa! Cả nhà giỏi quá!'), 'ĂN RỆP CỨU RAU'),
    F('bee', 'ONG MẬT', 'ong mật', (235, 170, 20), 'GIÀN BÍ', (250, 180, 40), 1.06,
      'Ối! Hoa bí nở mà chẳng ra quả!', 'KHÔNG RA QUẢ!', 'ONG MẬT ĐẾN!', 'Ong mật đến rồi!',
      'Ong mang phấn hoa đực sang hoa cái: một, hai, ba!',
      'Cứ ba miếng ta ăn, có một miếng nhờ ong thụ phấn!',
      'Tớ làm mật, lại làm cả mai mối cho hoa!',
      ('AI GIÚP HOA', 'BÍ RA QUẢ?'),
      ('Đố cả nhà: ai giúp hoa bí ra quả?', 'Đúng rồi! Ong mật! Cả nhà giỏi quá!'), 'THỤ PHẤN CHO HOA'),
    F('butterfly', 'CON BƯỚM', 'con bướm', (235, 100, 170), 'VƯỜN HOA', (240, 110, 170), 1.16),
    F('ant', 'CON KIẾN', 'con kiến', (190, 80, 50), 'SÂN NHÀ', (200, 90, 60), 1.2),
]
FBY = {f['kind']: f for f in FRIENDS}


def cap(s): return s[0].upper() + s[1:]


# ---------------- garden props ----------------
def cabbage(frame, x, aphids):
    d = ImageDraw.Draw(frame)
    g = GROUND
    for (dx, dy, rx, ry, col) in [(-95, -70, 80, 60, (90, 170, 80)), (95, -70, 80, 60, (90, 170, 80)),
                                  (0, -120, 95, 75, (120, 195, 95)), (-50, -170, 60, 50, (150, 215, 120)),
                                  (55, -170, 60, 50, (150, 215, 120))]:
        d.ellipse([x + dx - rx, g + dy - ry, x + dx + rx, g + dy + ry], fill=col, outline=OL, width=5)
    for dx in (-60, 0, 60):
        d.line([(x + dx * 0.3, g - 20), (x + dx, g - 150)], fill=(200, 235, 170), width=5)
    rnd = random.Random(5)
    for k in range(int(26 * aphids)):
        ax = x + rnd.uniform(-150, 150); ay = g + rnd.uniform(-210, -40)
        d.ellipse([ax - 9, ay - 7, ax + 9, ay + 7], fill=(60, 140, 40), outline=OL, width=2)


def vine(frame, x, grow, t):
    d = ImageDraw.Draw(frame)
    g = GROUND
    d.line([(x - 220, g - 10), (x - 100, g - 60), (x + 20, g - 20), (x + 160, g - 70), (x + 240, g - 15)],
           fill=(70, 150, 60), width=10)
    for k, lx in enumerate((-200, -40, 120)):
        d.ellipse([x + lx - 50, g - 120, x + lx + 50, g - 40], fill=(90, 170, 80), outline=OL, width=4)
    for k, fx_ in enumerate((-120, 40, 200)):
        cy = g - 120
        r = 34 + 3 * math.sin(t * 3 + k)
        for a in range(5):
            ra = math.radians(a * 72 + 90)
            px, py = fx_ + x + 26 * math.cos(ra), cy - 26 * math.sin(ra)
            d.ellipse([px - 22, py - 22, px + 22, py + 22], fill=(255, 200, 40), outline=OL, width=3)
        d.ellipse([x + fx_ - 14, cy - 14, x + fx_ + 14, cy + 14], fill=(240, 140, 30), outline=OL, width=3)
        if grow > 0:
            s = 50 * grow
            d.ellipse([x + fx_ - s, g - 30 - s * 0.8, x + fx_ + s, g - 30 + s * 0.4], fill=(240, 150, 40), outline=OL, width=4)


_seg0 = R.scene_seg


def scene_seg2(fi, t, cache):
    kind = R.FRIENDS[fi]['kind']
    frame = _seg0(fi, t, cache)
    ti = t + 6 if t >= 18 else t
    if ti >= 45: return frame
    if kind == 'lady':
        ap = 1.0 if ti < 27 else clamp(1 - (ti - 27) / 4.0)
        cabbage(frame, 1640, ap)
    if kind == 'bee':
        gr = 0 if ti < 29 else clamp((ti - 29) / 3.0)
        vine(frame, 1590, gr, ti)
    return frame


R.scene_seg = scene_seg2


# ---------------- actions ----------------
_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'aphid':
        c.el(80, 85, 50, 40, (90, 170, 60), OL, 5)
        c.el(118, 70, 22, 20, (70, 150, 50), OL, 4)
        c.ln([(40, 60), (120, 120)], (230, 60, 60), 12); c.ln([(40, 120), (120, 60)], (230, 60, 60), 12)
    elif name == 'pollen':
        for a in range(5):
            ra = math.radians(a * 72 + 90)
            c.el(80 + 34 * math.cos(ra), 80 - 34 * math.sin(ra), 28, 28, (255, 200, 40), OL, 4)
        c.el(80, 80, 20, 20, (240, 140, 30), OL, 4)
        for k in range(5):
            c.el(30 + k * 25, 145 - (k % 2) * 10, 6, 6, (255, 230, 90), None)
    im = c.img(); _items[name] = im
    return im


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
    if kind == 'lady':
        count_items(frame, ta, 'aphid')
        snd_text(frame, 'VƯỜN RAU SẠCH RỆP!', 1350, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'ĐỪNG XỊT THUỐC VÀO BỌ RÙA!', 1280, 175, ta, 8.4, (255, 255, 255), 70)
        return True
    if kind == 'bee':
        count_items(frame, ta, 'pollen')
        snd_text(frame, 'RA QUẢ BÍ RỒI!', 1400, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'GẶP ONG: ĐỨNG YÊN, ĐỪNG ĐẬP!', 1260, 175, ta, 8.4, (255, 255, 255), 66)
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
    hook='CÓ BIẾN RỒI!', vq='Ai cứu vườn rau của Bíp?', teaser='TẬP 40: AI CỨU VƯỜN RAU?',
    title1='VƯỜN RAU CẦU CỨU', title2='CÔN TRÙNG CÓ ÍCH!',
    subtitle='Rệp phá rau, hoa bí không ra quả… ai giúp đây?',
    preview_title='CÔN TRÙNG NÀO CÓ ÍCH?',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Đi thôi!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Có biến rồi! Ai sẽ cứu vườn rau đây?'),
                 (4.6, 'N', 'Vườn rau cầu cứu!'), (6.0, 'N', 'Côn trùng có ích!'),
                 (7.7, 'B', 'Bíp bíp!')],
    review_voice=lambda f: cap(f['short']) + '!',
    parade_title='CẢM ƠN CÁC BẠN CÔN TRÙNG!', parade_voice='Cảm ơn các bạn côn trùng!',
    parade_line=lambda f: {'lady': 'Bọ rùa: chuyên gia diệt rệp!',
                           'bee': 'Ong mật: giúp hoa ra quả!'}.get(f['kind'], cap(f['short']) + '!'),
    grid_title='CÔN TRÙNG CÓ ÍCH!', grid_voice='Các bạn côn trùng đây rồi!', grid_label='tag',
    out='/home/claude/work/B', short=True,
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('VƯỜN RAU CẦU CỨU', 'Rệp phá rau • Hoa không ra quả • Ai giúp?', 'TẬP 40', ['lady', 'bee', 'butterfly'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

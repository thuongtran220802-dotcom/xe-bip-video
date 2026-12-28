"""Tập 43: Xe Bíp nhỏ – Đường gập ghềnh! (sụp ổ gà -> xe lu; cát sỏi đầy đường -> xe quét đường)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out, ease_in_out

BX = 330
BIP = R.VEH['car']
FX = 930
WHEEL_X = BX + 275          # Bíp's front wheel (screen x)


def headlight(c, x, y):
    c.el(x, y, 9, 12, (255, 245, 160), OL, 3)


def cab(c, x0, y0, x1, y1, col, blink):
    c.rr(x0, y0, x1, y1, 26, col)
    c.rr(x0 + 22, y0 + 18, x1 - 18, y0 + 78, 16, GLASS, OL, 4)
    c.ln([(x0 + 40, y0 + 66), (x0 + 70, y0 + 28)], (235, 248, 255), 7)
    c.rr(x0, y0, x1, y1, 26, None, OL, 5)
    cx = (x0 + x1) / 2 + 8
    eyes(c, [(cx - 22, y0 + 48), (cx + 20, y0 + 48)], 15, blink)
    smile(c, cx, y0 + 108, 12)
    headlight(c, x1 - 4, y1 - 45)


def v_roller():        # xe lu
    col = (250, 190, 30)
    def d(c, blink, light):
        c.rr(40, 185, 470, 300, 20, col, OL, 6)
        c.rr(40, 230, 470, 246, 4, (60, 60, 75), None)
        c.rr(40, 185, 470, 300, 20, None, OL, 6)
        c.rr(430, 150, 640, 196, 12, shade(col, 0.85), OL, 5)
        c.rr(600, 150, 640, 280, 10, shade(col, 0.85), OL, 5)
        c.el(560, 278, 82, 82, (150, 155, 170), OL, 7)
        c.el(560, 278, 60, 60, (175, 180, 195), None)
        c.el(560, 278, 26, 26, col, OL, 5)
        c.el(535, 250, 16, 10, (225, 230, 240), None)
        cab(c, 140, 30, 380, 200, col, blink)
        c.rr(120, 8, 400, 34, 10, (230, 80, 50), OL, 5)
        c.rr(50, 160, 110, 190, 6, (90, 90, 105), OL, 4)
        c.rr(70, 110, 90, 165, 5, (90, 90, 105), OL, 4)
    return 660, 360, [(150, 305, 55)], d


def v_sweeper():       # xe quét đường
    col = (40, 170, 120); body = (240, 245, 245)
    def d(c, blink, light):
        c.rr(30, 105, 470, 292, 30, body, OL, 6)
        c.rr(30, 190, 470, 212, 4, col, None)
        c.rr(30, 105, 470, 292, 30, None, OL, 6)
        c.rr(60, 130, 200, 175, 10, (110, 200, 240), OL, 4)
        c.ln([(80, 165), (110, 140)], (225, 245, 255), 5)
        c.rr(250, 125, 440, 170, 10, col, OL, 4)
        c.rr(440, 300, 650, 316, 5, (90, 95, 110), OL, 4)
        for x in (470, 530, 590, 640):
            c.el(x, 318, 7, 7, (90, 180, 245), OL, 3)
        for a in range(0, 360, 30):
            r = math.radians(a)
            c.ln([(390, 330), (390 + 34 * math.cos(r), 330 + 22 * math.sin(r))], (240, 170, 40), 6)
        c.el(390, 330, 14, 10, (120, 120, 135), OL, 4)
        cab(c, 470, 70, 660, 292, col, blink)
        c.rr(520, 50, 560, 72, 6, (255, 170, 40), OL, 4)
    return 680, 360, [(140, 315, 42), (560, 315, 42)], d


B = dict(roller=v_roller, sweeper=v_sweeper)
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)


def F(kind, name, short, rgb, land, roof, pitch, l0='', alarm='', hero='', hero_v='', act='', fl='', bye='',
      qt=('', ''), qv=('', ''), tag=None):
    return dict(kind=kind, name=name, short=short, job=short, tag=tag or name, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l0, alarm=alarm, hero=hero, hero_v=hero_v, act=act, fl=fl, bye=bye, qt=qt, qv=qv)


FRIENDS = [
    F('roller', 'XE LU', 'xe lu', (240, 180, 30), 'CÔNG TRƯỜNG', (245, 190, 40), 0.82,
      'Ối! Sụp ổ gà rồi, kẹt bánh!', 'SỤP Ổ GÀ!', 'XE LU ĐẾN!', 'Xe lu đến rồi!',
      'Đổ đá, rải nhựa, xe lu lăn phẳng: một, hai, ba!',
      'Xe lu nặng bằng hai chú voi, mà chạy chậm như người đi bộ!',
      'Thấy ổ gà thì đi chậm, đừng phi!',
      ('AI LÀM ĐƯỜNG', 'PHẲNG LÌ?'),
      ('Đố cả nhà: ai lăn đường phẳng lì?', 'Đúng rồi! Xe lu! Cả nhà giỏi quá!'), 'LĂN ĐƯỜNG'),
    F('sweeper', 'XE QUÉT ĐƯỜNG', 'xe quét đường', (40, 170, 120), 'KHU PHỐ', (60, 175, 130), 0.95,
      'Ối! Cát sỏi đầy đường, trơn quá!', 'ĐƯỜNG TRƠN RỒI!', 'XE QUÉT ĐƯỜNG ĐẾN!', 'Xe quét đường đến rồi!',
      'Xe quét phun nước, chổi quay vù vù: một, hai, ba!',
      'Xe quét phun nước trước khi quét, để bụi không bay vào mũi!',
      'Xe chở cát nhớ phủ bạt nhé!',
      ('AI DỌN SẠCH', 'CÁT SỎI?'),
      ('Đố cả nhà: ai dọn sạch cát sỏi?', 'Đúng rồi! Xe quét đường! Cả nhà giỏi quá!'), 'QUÉT ĐƯỜNG'),
    F('dump', 'XE BEN', 'xe ben', (225, 150, 20), 'CÔNG TRƯỜNG', (230, 160, 40), 0.9),
    F('fire', 'XE CỨU HỎA', 'xe cứu hỏa', (230, 50, 50), 'TRẠM CỨU HỎA', (225, 60, 55), 0.86),
    F('police', 'XE CẢNH SÁT', 'xe cảnh sát', (50, 100, 210), 'ĐỒN CẢNH SÁT', (60, 110, 210), 0.9),
]
FBY = {f['kind']: f for f in FRIENDS}


def cap(s): return s[0].upper() + s[1:]


# ---------------- props ----------------
_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'rock':
        c.poly([(30, 100), (45, 50), (95, 30), (135, 60), (140, 110), (90, 130), (45, 125)], (150, 150, 165), OL, 5)
        c.poly([(55, 70), (90, 48), (110, 62), (80, 80)], (200, 200, 215), None)
    elif name == 'water':
        c.poly([(80, 18), (44, 88), (116, 88)], (90, 180, 245), OL, 5)
        c.el(80, 100, 40, 40, (90, 180, 245), OL, 5)
        c.poly([(80, 22), (48, 88), (112, 88)], (90, 180, 245), None)
        c.el(80, 100, 35, 35, (90, 180, 245), None)
        c.el(65, 95, 9, 16, (220, 245, 255), None)
    im = c.img(); _items[name] = im
    return im


def pothole(frame, a=1.0, patch=0.0):
    ov = Image.new('RGBA', frame.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    x, y = WHEEL_X, GROUND + 4
    if a > 0:
        al = int(255 * a)
        d.ellipse([x - 120, y - 22, x + 120, y + 42], fill=(70, 55, 50, al), outline=(40, 30, 35, al), width=6)
        d.ellipse([x - 95, y - 8, x + 95, y + 34], fill=(35, 28, 30, al))
        for (dx, dy, ex, ey) in [(-125, 5, -175, -10), (-170, -8, -200, 12), (122, 8, 180, -6), (175, -4, 205, 16)]:
            d.line([(x + dx, y + dy), (x + ex, y + ey)], fill=(40, 30, 35, al), width=5)
        rnd = random.Random(4)
        for _ in range(14):
            px = x + rnd.uniform(-170, 170); py = y + rnd.uniform(-14, 30)
            if abs(px - x) < 125: continue
            d.ellipse([px - 9, py - 6, px + 9, py + 6], fill=(140, 130, 125, al), outline=(40, 30, 35, al), width=3)
    if patch > 0:
        al = int(255 * patch)
        d.ellipse([x - 125, y - 20, x + 125, y + 40], fill=(60, 62, 72, al), outline=(40, 40, 50, al), width=4)
        d.ellipse([x - 70, y - 8, x - 10, y + 4], fill=(110, 112, 125, int(al * 0.8)))
    frame.paste(ov, (0, 0), ov)


def sand(frame, a, t):
    if a <= 0: return
    ov = Image.new('RGBA', frame.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    al = int(255 * a)
    rnd = random.Random(7)
    for (mx, w) in [(200, 150), (760, 170), (1330, 160), (1760, 140)]:
        d.pieslice([mx - w, GROUND - 40, mx + w, GROUND + 70], 180, 360, fill=(230, 195, 120, al), outline=(150, 110, 60, al), width=5)
    for _ in range(140):
        px = rnd.uniform(0, W); py = rnd.uniform(GROUND - 6, GROUND + 90)
        r = rnd.uniform(4, 11)
        col = rnd.choice([(225, 190, 115), (200, 170, 110), (160, 155, 150)])
        d.ellipse([px - r, py - r * 0.7, px + r, py + r * 0.7], fill=col + (al,), outline=(120, 95, 60, al), width=2)
    frame.paste(ov, (0, 0), ov)


def skid(frame, t):
    d = ImageDraw.Draw(frame, 'RGBA')
    for k, wx in enumerate((BX + 85, BX + 275)):
        ph = (t * 2.2 + k * 0.5) % 1
        for j in range(3):
            r = 30 + 22 * j + 18 * ph
            d.arc([wx - r, GROUND - 25 - r * 0.5, wx + r, GROUND - 25 + r * 0.5], 200, 340,
                  fill=(255, 255, 255, int(200 * (1 - ph))), width=5)


def brush_spin(frame, ta, fx):
    d = ImageDraw.Draw(frame, 'RGBA')
    cx, cy = fx + 390, GROUND - 360 + 330
    for a in range(0, 360, 30):
        r = math.radians(a + ta * 720)
        d.line([(cx, cy), (cx + 40 * math.cos(r), cy + 24 * math.sin(r))], fill=(255, 190, 60, 255), width=7)
    rnd = random.Random(int(ta * 20))
    for _ in range(26):
        px = fx + 470 + rnd.uniform(0, 260); py = GROUND - 40 + rnd.uniform(0, 50)
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(140, 205, 255, 220))


_seg0 = R.scene_seg


def scene_seg2(fi, t, cache):
    ti = t + 6 if t >= 18 else t
    kind = R.FRIENDS[fi]['kind']
    frame = _seg0(fi, t, cache)
    if ti >= 45: return frame
    if kind == 'roller':
        if ti < 26:
            pothole(frame, 1.0)
            if ti < 6 and int(ti * 3) % 2 == 0:
                paste_scaled(frame, text_img('Ổ GÀ!', 64, (255, 255, 255), OL, 7), WHEEL_X + 210, GROUND - 120, 1)
        else:
            ta = ti - 26
            if ta < 4.5:
                pothole(frame, 1.0 - clamp((ta - 3.5) / 1.0), clamp((ta - 3.5) / 1.0))
            else:
                pothole(frame, 0.0, 1.0)
    if kind == 'sweeper':
        a = 1.0 if ti < 26 else clamp(1 - (ti - 26.5) / 4.5)
        sand(frame, a, ti)
        if ti < 9.5:
            skid(frame, ti)
    return frame


R.scene_seg = scene_seg2


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=84):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, C.fit_text(s, sz, col, 900, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def count_items(frame, ta, name, x0=1300, y=420, until=6.0, sc=1.15):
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


def action(frame, kind, ta, fx):
    if kind == 'roller':
        count_items(frame, ta, 'rock', 1250, 380)
        if 3.5 <= ta < 5.0:
            R.stars_burst(frame, WHEEL_X, GROUND - 10, (ta - 3.5) / 1.5, n=10, r0=60, r1=200)
        snd_text(frame, 'PHẲNG LÌ RỒI!', 1400, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'THẤY Ổ GÀ: ĐI CHẬM LẠI!', 1300, 175, ta, 8.4, (255, 255, 255), 72)
        return True
    if kind == 'sweeper':
        if ta < 6.5:
            brush_spin(frame, ta, fx)
        count_items(frame, ta, 'water', 1250, 380)
        snd_text(frame, 'SẠCH BONG RỒI!', 1400, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'XE CHỞ CÁT: PHỦ BẠT KÍN!', 1300, 175, ta, 8.4, (255, 255, 255), 72)
        return True
    return False


def quiz_icon(o):
    return C.fit_img(C.pic(o['kind']), 215, 150)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return f['qt'][0], f['qt'][1], ORANGE


def quiz_voice(f):
    return f['qv']


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=True, quiz_voice=quiz_voice,
    hook='CÓ BIẾN RỒI!', vq='Ổ gà to tướng! Ai cứu Bíp?', teaser='TẬP 43: AI SẼ ĐẾN CỨU BÍP?',
    title1='XE BÍP NHỎ', title2='SỤP Ổ GÀ RỒI!',
    subtitle='Sụp ổ gà, đường đầy cát sỏi… ai đến cứu?',
    preview_title='HÔM NAY AI ĐẾN CỨU BÍP?',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Đi thôi!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Có biến rồi! Đường gập ghềnh, ai cứu Bíp đây?'),
                 (4.6, 'N', 'Xe Bíp nhỏ!'), (6.0, 'N', 'Sụp ổ gà rồi!'),
                 (7.7, 'B', 'Bíp bíp!')],
    review_voice=lambda f: cap(f['short']) + '!',
    parade_title='CẢM ƠN CÁC BẠN CỨU TINH!', parade_voice='Cảm ơn các bạn cứu tinh!',
    parade_line=lambda f: {'roller': 'Xe lu: ổ gà hay ổ đà điểu cũng phẳng!',
                           'sweeper': 'Xe quét đường: sạch bong kin kít!'}.get(f['kind'], cap(f['short']) + '!'),
    grid_title='CÁC BẠN CỨU TINH!', grid_voice='Các bạn cứu tinh đây rồi!', grid_label='tag',
    out='/home/claude/work/A', short=True,
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Sụp ổ gà • Đường đầy cát sỏi', 'TẬP 43', ['roller', 'sweeper'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

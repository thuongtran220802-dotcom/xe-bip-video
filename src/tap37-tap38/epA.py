"""Tập 37: Xe Bíp nhỏ – Cứu tinh bất ngờ (phố ngập -> ca nô cứu hộ; lạc trong sương mù -> trực thăng)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

BX = 330
BIP = R.VEH['car']


def headlight(c, x, y):
    c.el(x, y, 8, 11, (255, 245, 160), OL, 3)


def cabin(c, x0, y0, x1, y1, col, blink):
    c.rr(x0, y0, x1, y1, 28, col)
    c.rr(x0 + 22, y0 + 16, x1 - 16, y0 + 70, 16, GLASS, OL, 4)
    c.rr(x0, y0, x1, y1, 28, None, OL, 5)
    cx = (x0 + x1) / 2 + 10
    eyes(c, [(cx - 22, y0 + 43), (cx + 20, y0 + 43)], 15, blink)
    smile(c, cx, y0 + 92, 11)
    headlight(c, x1 - 6, y0 + 105)


def front(c, x0, y0, x1, col, blink, bottom):
    c.rr(x0, y0 + 80, x1 + 40, bottom, 18, col, OL, 5)
    cabin(c, x0, y0, x1, bottom, col, blink)
    headlight(c, x1 + 34, bottom - 40)



def v_boat():          # ca nô cứu hộ
    col = (235, 70, 60)
    def d(c, blink, light):
        c.ln([(300, 60), (300, 150)], OL, 6)
        lightbar(c, 250, 40, 350, 62, light)
        c.poly([(10, 190), (750, 190), (660, 318), (80, 318)], (250, 250, 252), OL, 6)
        c.poly([(40, 262), (705, 262), (680, 300), (62, 300)], col, None)
        c.poly([(10, 190), (750, 190), (660, 318), (80, 318)], None, OL, 6)
        c.rr(20, 178, 740, 200, 8, shade(col, 0.85), OL, 5)
        for k in range(2):
            x = 150 + k * 170
            c.el(x, 232, 30, 30, (255, 150, 40), OL, 5)
            c.el(x, 232, 14, 14, (250, 250, 252), OL, 4)
            for a in (45, 135, 225, 315):
                ra = math.radians(a)
                c.ln([(x + 15 * math.cos(ra), 232 + 15 * math.sin(ra)), (x + 29 * math.cos(ra), 232 + 29 * math.sin(ra))], (250, 250, 252), 6)
        c.rr(430, 70, 640, 182, 22, col, OL, 6)
        c.poly([(560, 80), (700, 175), (560, 175)], GLASS, OL, 5)
        c.rr(450, 88, 545, 150, 14, GLASS, OL, 4)
        eyes(c, [(478, 118), (518, 118)], 15, blink)
        smile(c, 498, 150, 10)
        c.el(745, 205, 9, 11, (255, 245, 160), OL, 3)
    return 760, 330, [], d


def v_heli():          # trực thăng cứu hộ
    col = (235, 75, 65)
    def d(c, blink, light):
        c.rr(150, 30, 720, 44, 7, (90, 90, 105), OL, 4)
        c.el(435, 37, 22, 12, (120, 120, 135), OL, 4)
        c.rr(425, 44, 445, 92, 5, (90, 90, 105), OL, 4)
        c.poly([(40, 150), (320, 130), (320, 185), (40, 172)], col, OL, 5)
        c.el(40, 150, 34, 34, None, (110, 110, 125), 6)
        c.ln([(40, 116), (40, 184)], (90, 90, 105), 7)
        c.rr(20, 110, 70, 150, 10, shade(col, 0.85), OL, 4)
        c.el(470, 170, 210, 92, col, OL, 6)
        c.rr(300, 185, 640, 205, 6, (255, 255, 255), None)
        c.el(560, 150, 115, 66, GLASS, OL, 5)
        c.ln([(500, 120), (540, 100)], (235, 248, 255), 10)
        eyes(c, [(560, 160), (606, 160)], 16, blink)
        smile(c, 583, 192, 11)
        c.rr(370, 150, 410, 200, 6, (255, 255, 255), OL, 3)
        c.rr(382, 158, 398, 192, 2, (235, 60, 60), None)
        c.rr(366, 167, 414, 183, 2, (235, 60, 60), None)
        c.el(600, 262, 26, 14, (255, 245, 160) if light else (240, 220, 120), OL, 4)
        for x in (360, 590):
            c.ln([(x, 250), (x - 10, 290)], OL, 7)
        c.rr(300, 284, 680, 298, 7, (90, 90, 105), OL, 4)
        for x in (468, 528):
            c.ln([(x, 296), (x, 505)], (170, 120, 70), 6)
        for y in range(325, 505, 38):
            c.ln([(468, y), (528, y)], (170, 120, 70), 7)
    return 760, 520, [], d


B = dict(boat=v_boat, heli=v_heli)
EMERGENCY.add('boat')
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)


def F(kind, name, short, rgb, land, roof, pitch, l0='', alarm='', hero='', hero_v='', act='', fl='', bye='',
      qt=('', ''), qv=('', ''), tag=None):
    return dict(kind=kind, name=name, short=short, job=short, tag=tag or name, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l0, alarm=alarm, hero=hero, hero_v=hero_v, act=act, fl=fl, bye=bye, qt=qt, qv=qv)


FRIENDS = [
    F('boat', 'CA NÔ CỨU HỘ', 'ca nô cứu hộ', (225, 60, 55), 'PHỐ NGẬP', (80, 150, 220), 0.9,
      'Ối! Phố biến thành sông rồi!', 'NGẬP RỒI!', 'CA NÔ CỨU HỘ ĐẾN!', 'Ca nô cứu hộ đến rồi!',
      'Ca nô quăng dây, kéo Bíp ra chỗ cao: một, hai, ba!',
      'Nước ngập quá nửa bánh xe thì đừng cố đi, dễ chết máy lắm!',
      'Đi ca nô giữa phố, khỏi lo kẹt xe!',
      ('AI CỨU BÍP', 'KHI PHỐ NGẬP?'),
      ('Đố cả nhà: ai cứu Bíp khi phố ngập?', 'Đúng rồi! Ca nô cứu hộ! Cả nhà giỏi quá!'), 'VƯỢT PHỐ NGẬP'),
    F('heli', 'TRỰC THĂNG', 'trực thăng', (225, 70, 60), 'ĐÈO MÂY', (120, 160, 120), 0.84,
      'Ôi! Sương mù, tớ lạc đường rồi!', 'LẠC ĐƯỜNG!', 'TRỰC THĂNG ĐẾN!', 'Trực thăng đến rồi!',
      'Trực thăng bay cao nhìn xa, soi đèn tìm Bíp: một, hai, ba!',
      'Tớ đứng yên được giữa trời! Lạc đường thì đứng yên chờ nhé!',
      'Điện thoại mất sóng, nhưng tớ thì không!',
      ('AI BAY ĐẾN', 'TÌM BÍP BỊ LẠC?'),
      ('Đố cả nhà: ai bay đi tìm Bíp?', 'Đúng rồi! Trực thăng! Cả nhà giỏi quá!'), 'TÌM BẠN BỊ LẠC'),
    F('fire', 'XE CỨU HỎA', 'xe cứu hỏa', (230, 50, 50), 'TRẠM CỨU HỎA', (225, 60, 55), 0.86),
    F('amb', 'XE CỨU THƯƠNG', 'xe cứu thương', (230, 70, 95), 'BỆNH VIỆN', (240, 100, 120), 1.05),
    F('police', 'XE CẢNH SÁT', 'xe cảnh sát', (50, 100, 210), 'ĐỒN CẢNH SÁT', (60, 110, 210), 0.9),
]
FBY = {f['kind']: f for f in FRIENDS}


def cap(s): return s[0].upper() + s[1:]


# ---------------- props ----------------
_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'ring':
        c.el(80, 80, 62, 62, (255, 140, 40), OL, 6)
        c.el(80, 80, 30, 30, (120, 190, 240), OL, 5)
        for a in (45, 135, 225, 315):
            ra = math.radians(a)
            c.ln([(80 + 32 * math.cos(ra), 80 + 32 * math.sin(ra)), (80 + 60 * math.cos(ra), 80 + 60 * math.sin(ra))], (255, 255, 255), 14)
        c.el(80, 80, 62, 62, None, OL, 6)
    elif name == 'pin':
        c.el(80, 62, 46, 46, (235, 60, 60), OL, 6)
        c.poly([(42, 85), (118, 85), (80, 150)], (235, 60, 60), None)
        c.ln([(42, 85), (80, 150), (118, 85)], OL, 6)
        c.el(80, 62, 18, 18, (255, 255, 255), OL, 4)
    im = c.img(); _items[name] = im
    return im


STATE = {'fog': 0.0}
_w0 = R.world
_fogim = {}


def world2(off, t, lm=None, lmx=0):
    f = _w0(off, t, lm, lmx)
    a = STATE['fog']
    if a <= 0: return f
    if 'f' not in _fogim:
        _fogim['f'] = Image.new('RGB', f.size, (226, 232, 240))
    return Image.blend(f, _fogim['f'], a)


R.world = world2


def water(frame, lvl, t):
    if lvl <= 0: return
    top = GROUND - 78 * lvl
    ov = Image.new('RGBA', frame.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    pts = [(x, top + 7 * math.sin(x / 55 + t * 4)) for x in range(0, W + 20, 20)]
    d.polygon(pts + [(W, H), (0, H)], fill=(70, 150, 225, 165))
    d.line(pts, fill=(220, 240, 255, 230), width=7)
    for k in range(7):
        x = (k * 290 + t * 60) % W
        y = top + 40 + (k % 3) * 25
        d.arc([x - 50, y - 10, x + 50, y + 10], 200, 340, fill=(220, 240, 255, 200), width=4)
    frame.paste(ov, (0, 0), ov)


def rain(frame, t, a=1.0):
    d = ImageDraw.Draw(frame)
    rnd = random.Random(3)
    for k in range(70):
        x0 = rnd.uniform(0, W + 200); sp = rnd.uniform(900, 1300); ph = rnd.uniform(0, 1)
        y = ((t * sp / H + ph) % 1) * (H + 100) - 60
        x = x0 - 0.25 * y
        d.line([(x, y), (x - 10, y + 38)], fill=(200, 225, 255), width=4)


_seg0 = R.scene_seg


def scene_seg2(fi, t, cache):
    ti = t + 6 if t >= 18 else t          # internal scene time (same shift as render.scene_seg)
    kind = R.FRIENDS[fi]['kind']
    if kind == 'heli' and ti < 45:
        STATE['fog'] = 0.62 if ti < 26 else 0.62 * clamp(1 - (ti - 26) / 4.0)
    try:
        frame = _seg0(fi, t, cache)
    finally:
        STATE['fog'] = 0.0
    if ti >= 45: return frame
    if kind == 'boat':
        lvl = 1.0 if ti < 32 else clamp(1 - (ti - 32) / 3.5)
        water(frame, lvl, ti)
        if ti < 30: rain(frame, ti)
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


def beam(frame, ta, fx):
    a = clamp(ta / 0.5) * clamp((8 - ta) / 0.6)
    if a <= 0: return
    ov = Image.new('RGBA', frame.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    lx, ly = fx + 600, GROUND - 520 + 262
    sw = 60 * math.sin(ta * 2.2)
    d.polygon([(lx - 20, ly), (lx + 20, ly), (BX + 560 + sw, GROUND + 10), (BX + 40 + sw, GROUND + 10)],
              fill=(255, 245, 170, int(85 * a)))
    frame.paste(ov, (0, 0), ov)


def action(frame, kind, ta, fx):
    if kind == 'boat':
        if ta < 10:
            d = ImageDraw.Draw(frame)
            hx, hy = fx + 30, GROUND - 330 + 200
            bx, by = BX + BIP.L - 6, GROUND - 90
            pts = [(hx, hy), ((hx + bx) / 2, max(hy, by) + 25), (bx, by)]
            d.line(pts, fill=OL, width=12, joint='curve')
            d.line(pts, fill=(240, 200, 120), width=6, joint='curve')
        count_items(frame, ta, 'ring', 1250, 380)
        snd_text(frame, 'LÊN CHỖ CAO!', 1450, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'NGẬP SÂU: ĐỪNG CỐ ĐI!', 1300, 175, ta, 8.4, (255, 255, 255), 76)
        return True
    if kind == 'heli':
        beam(frame, ta, fx)
        count_items(frame, ta, 'pin', 1250, 300, sc=1.0)
        snd_text(frame, 'THẤY BÍP RỒI!', 640, 300, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'LẠC ĐƯỜNG: ĐỨNG YÊN CHỜ!', 520, 520, ta, 8.4, (255, 255, 255), 60)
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
    hook='CÓ BIẾN RỒI!', vq='Ai sẽ đến cứu Bíp?', teaser='TẬP 37: AI SẼ ĐẾN CỨU BÍP?',
    title1='XE BÍP NHỎ', title2='CỨU TINH BẤT NGỜ!',
    subtitle='Phố ngập, lạc sương mù… ai đến cứu Bíp?',
    preview_title='HÔM NAY AI ĐẾN CỨU BÍP?',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Đi thôi!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Có biến rồi! Ai sẽ đến cứu Bíp đây?'),
                 (4.6, 'N', 'Xe Bíp nhỏ!'), (6.0, 'N', 'Cứu tinh bất ngờ!'),
                 (7.7, 'B', 'Bíp bíp!')],
    review_voice=lambda f: cap(f['short']) + '!',
    parade_title='CẢM ƠN CÁC BẠN CỨU TINH!', parade_voice='Cảm ơn các bạn cứu tinh!',
    parade_line=lambda f: {'boat': 'Ca nô cứu hộ: phố ngập cũng tới!',
                           'heli': 'Trực thăng: bay cao tìm bạn lạc!'}.get(f['kind'], cap(f['short']) + '!'),
    grid_title='CÁC BẠN CỨU TINH!', grid_voice='Các bạn cứu tinh đây rồi!', grid_label='tag',
    out='/home/claude/work/A', short=True,
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Phố ngập • Lạc sương mù • Ai đến cứu?', 'TẬP 37', ['boat', 'heli'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

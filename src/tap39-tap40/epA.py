"""Tập 39: Xe Bíp nhỏ – Hết đường rồi! (sạt lở đèo -> tàu hỏa; GPS dẫn vào ruộng, sa lầy -> máy cày)."""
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



def v_train():         # tàu hỏa
    col = (40, 110, 200); yel = (255, 205, 50)
    def d(c, blink, light):
        c.rr(40, 70, 700, 300, 26, col, OL, 6)
        c.rr(40, 230, 700, 262, 8, yel, None)
        c.rr(40, 70, 700, 300, 26, None, OL, 6)
        for k in range(3):
            x = 80 + k * 140
            c.rr(x, 105, x + 105, 185, 14, GLASS, OL, 4)
            c.ln([(x + 18, 170), (x + 48, 120)], (235, 248, 255), 8)
        c.poly([(520, 70), (690, 70), (760, 190), (760, 300), (520, 300)], col, OL, 6)
        c.poly([(560, 92), (680, 92), (735, 185), (560, 185)], GLASS, OL, 5)
        eyes(c, [(615, 140), (660, 140)], 16, blink)
        smile(c, 640, 172, 11)
        c.rr(700, 230, 765, 262, 8, yel, OL, 4)
        c.el(742, 212, 12, 12, (255, 245, 160), OL, 3)
        c.rr(250, 40, 290, 72, 6, (90, 90, 105), OL, 4)
        c.rr(30, 298, 740, 318, 6, (70, 70, 85), OL, 4)
    return 770, 340, [(130, 315, 34), (300, 315, 34), (470, 315, 34), (640, 315, 34)], d


def v_tractor():       # máy cày
    col = (60, 165, 80)
    def d(c, blink, light):
        c.rr(250, 210, 600, 330, 20, col, OL, 6)
        for k in range(4):
            c.ln([(470 + k * 30, 230), (470 + k * 30, 310)], shade(col, 0.75), 6)
        c.rr(560, 140, 585, 215, 6, (90, 90, 105), OL, 4)
        c.el(572, 130, 18, 10, (120, 120, 130), OL, 3)
        c.rr(60, 60, 330, 280, 24, col, OL, 6)
        c.rr(85, 82, 305, 190, 16, GLASS, OL, 5)
        c.ln([(110, 170), (150, 105)], (235, 248, 255), 9)
        c.rr(45, 40, 345, 70, 10, (240, 200, 50), OL, 5)
        eyes(c, [(175, 130), (220, 130)], 16, blink)
        smile(c, 198, 162, 11)
        c.el(598, 265, 12, 14, (255, 245, 160), OL, 3)
        c.pie(170, 345, 128, 180, 360, shade(col, 0.8)); c.arc(170, 345, 128, 180, 360, OL, 6)
    return 620, 450, [(170, 345, 105), (500, 395, 55)], d


B = dict(train=v_train, tractor=v_tractor)
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)


def F(kind, name, short, rgb, land, roof, pitch, l0='', alarm='', hero='', hero_v='', act='', fl='', bye='',
      qt=('', ''), qv=('', ''), tag=None):
    return dict(kind=kind, name=name, short=short, job=short, tag=tag or name, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l0, alarm=alarm, hero=hero, hero_v=hero_v, act=act, fl=fl, bye=bye, qt=qt, qv=qv)


FRIENDS = [
    F('train', 'TÀU HỎA', 'tàu hỏa', (40, 110, 200), 'ĐÈO NÚI', (120, 160, 120), 0.86,
      'Ối! Sạt lở, hết đường đi rồi!', 'SẠT LỞ RỒI!', 'TÀU HỎA ĐẾN!', 'Tàu hỏa đến rồi!',
      'Bíp lên toa, tàu chạy qua hầm núi: một, hai, ba!',
      'Đường tàu Bắc Nam dài hơn một nghìn bảy trăm cây số!',
      'Ô tô đi tàu, chuyện lạ có thật!',
      ('AI CHỞ BÍP', 'QUA ĐÈO SẠT LỞ?'),
      ('Đố cả nhà: ai chở Bíp qua đèo?', 'Đúng rồi! Tàu hỏa! Cả nhà giỏi quá!'), 'QUA ĐÈO SẠT LỞ'),
    F('tractor', 'MÁY CÀY', 'máy cày', (60, 165, 80), 'CÁNH ĐỒNG', (210, 170, 60), 0.8,
      'Bản đồ bảo rẽ, ai ngờ vào ruộng!', 'SA LẦY RỒI!', 'MÁY CÀY ĐẾN!', 'Máy cày đến rồi!',
      'Máy cày buộc dây, kéo Bíp lên bờ: một, hai, ba!',
      'Bánh sau máy cày to gấp đôi, có gai bám bùn không trượt!',
      'Lần sau nhìn đường, đừng chỉ nhìn bản đồ!',
      ('AI KÉO BÍP', 'RA KHỎI RUỘNG?'),
      ('Đố cả nhà: ai kéo Bíp khỏi ruộng?', 'Đúng rồi! Máy cày! Cả nhà giỏi quá!'), 'KÉO XE SA LẦY'),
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
    if name == 'wagon':
        c.rr(15, 45, 145, 115, 12, (40, 110, 200), OL, 5)
        c.rr(15, 92, 145, 104, 3, (255, 205, 50), None)
        c.rr(30, 58, 70, 85, 6, GLASS, OL, 3); c.rr(90, 58, 130, 85, 6, GLASS, OL, 3)
        for x in (45, 115):
            c.el(x, 128, 16, 16, (70, 70, 85), OL, 4)
    elif name == 'pull':
        c.el(80, 80, 62, 62, (255, 215, 60), OL, 6)
        c.ln([(30, 80), (130, 80)], OL, 14); c.ln([(30, 80), (130, 80)], (240, 200, 120), 7)
        c.poly([(130, 80), (100, 55), (100, 105)], (60, 165, 80), OL, 4)
    im = c.img(); _items[name] = im
    return im


def rocks(frame, a, t):
    if a <= 0: return
    ov = Image.new('RGBA', frame.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    rnd = random.Random(7)
    al = int(255 * a)
    d.polygon([(1380, GROUND), (1560, GROUND - 190), (1700, GROUND - 260), (1860, GROUND - 170), (1980, GROUND)],
              fill=(150, 105, 70, al), outline=OL + (al,), width=6)
    for k in range(9):
        x = rnd.uniform(1430, 1900); y = rnd.uniform(GROUND - 170, GROUND - 25); r = rnd.uniform(22, 48)
        d.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.8], fill=(130, 125, 125, al), outline=OL + (al,), width=4)
    if t < 3:
        for k in range(4):
            ph = (t * 1.3 + k * 0.27) % 1
            x = 1500 + k * 110; y = 250 + ph * (GROUND - 330)
            d.ellipse([x - 20, y - 16, x + 20, y + 16], fill=(130, 125, 125, al), outline=OL + (al,), width=4)
    frame.paste(ov, (0, 0), ov)


def rails(frame, x0):
    if x0 - 40 >= W: return
    d = ImageDraw.Draw(frame)
    for x in range(int(x0) - 40, W + 40, 70):
        d.rectangle([x, GROUND + 4, x + 34, GROUND + 26], fill=(120, 85, 55), outline=OL, width=3)
    d.rectangle([x0 - 40, GROUND + 6, W, GROUND + 13], fill=(175, 180, 195), outline=OL, width=2)


def mud(frame, lvl, t):
    if lvl <= 0: return
    ov = Image.new('RGBA', frame.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    top = GROUND - 70 * lvl
    d.ellipse([BX - 130, top - 20, BX + BIP.L + 130, GROUND + 70], fill=(120, 85, 50, 235), outline=OL + (255,), width=5)
    for k in range(6):
        x = BX - 60 + k * (BIP.L + 120) / 5; y = top - 5 + 6 * math.sin(t * 5 + k)
        d.ellipse([x - 22, y - 12, x + 22, y + 12], fill=(150, 110, 70, 235))
    # rice seedlings
    for k in range(10):
        x = BX - 110 + k * (BIP.L + 220) / 9
        for dx in (-10, 0, 10):
            d.line([(x, top + 30), (x + dx, top - 10)], fill=(90, 190, 80, 255), width=5)
    frame.paste(ov, (0, 0), ov)


def splash(frame, t):
    d = ImageDraw.Draw(frame)
    for k in range(6):
        ph = (t * 1.6 + k / 6) % 1
        x = BX + 40 + k * 70 + 30 * ph; y = GROUND - 60 - 120 * math.sin(math.pi * ph)
        d.ellipse([x - 12, y - 10, x + 12, y + 10], fill=(140, 100, 60), outline=OL, width=3)


_seg0 = R.scene_seg


def scene_seg2(fi, t, cache):
    ti = t + 6 if t >= 18 else t          # internal scene time (same shift as render.scene_seg)
    kind = R.FRIENDS[fi]['kind']
    frame = _seg0(fi, t, cache)
    if ti >= 45: return frame
    if kind == 'train':
        if ti < 7.5:
            rocks(frame, 1.0 if ti < 6 else clamp(1 - (ti - 6) / 1.5), ti)
        if ti >= 6:
            fx = 2120 + (930 - 2120) * ease_out(min(1, (ti - 6) / 3.5))
            rails(frame, min(fx, BX - 200) if ti >= 26 else fx)
    if kind == 'tractor':
        lvl = 1.0 if ti < 32 else clamp(1 - (ti - 32) / 3.0)
        mud(frame, lvl, ti)
        if ti < 3: splash(frame, ti)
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
    if kind == 'train':
        count_items(frame, ta, 'wagon', 1250, 380)
        snd_text(frame, 'TU TU! LÊN TOA NÀO!', 1350, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'MƯA LỚN: TRÁNH ĐI ĐÈO!', 1300, 175, ta, 8.4, (255, 255, 255), 76)
        return True
    if kind == 'tractor':
        if ta < 9:
            d = ImageDraw.Draw(frame)
            hx, hy = fx + 40, GROUND - 120
            bx, by = BX + BIP.L - 6, GROUND - 90
            pts = [(hx, hy), ((hx + bx) / 2, max(hy, by) + 20), (bx, by)]
            d.line(pts, fill=OL, width=12, joint='curve')
            d.line(pts, fill=(240, 200, 120), width=6, joint='curve')
        count_items(frame, ta, 'pull', 1300, 360)
        snd_text(frame, 'LÊN BỜ RỒI!', 1450, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'ĐƯỜNG LẠ: ĐI CHẬM, NHÌN KỸ!', 1250, 175, ta, 8.4, (255, 255, 255), 70)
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
    hook='CÓ BIẾN RỒI!', vq='Hết đường rồi, ai cứu Bíp?', teaser='TẬP 39: AI SẼ ĐẾN CỨU BÍP?',
    title1='XE BÍP NHỎ', title2='HẾT ĐƯỜNG RỒI!',
    subtitle='Sạt lở đèo, sa lầy ruộng… ai đến cứu Bíp?',
    preview_title='HÔM NAY AI ĐẾN CỨU BÍP?',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Đi thôi!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Có biến rồi! Hết đường rồi, ai cứu Bíp đây?'),
                 (4.6, 'N', 'Xe Bíp nhỏ!'), (6.0, 'N', 'Hết đường rồi!'),
                 (7.7, 'B', 'Bíp bíp!')],
    review_voice=lambda f: cap(f['short']) + '!',
    parade_title='CẢM ƠN CÁC BẠN CỨU TINH!', parade_voice='Cảm ơn các bạn cứu tinh!',
    parade_line=lambda f: {'train': 'Tàu hỏa: sạt lở cũng chở qua!',
                           'tractor': 'Máy cày: sa lầy cũng kéo lên!'}.get(f['kind'], cap(f['short']) + '!'),
    grid_title='CÁC BẠN CỨU TINH!', grid_voice='Các bạn cứu tinh đây rồi!', grid_label='tag',
    out='/home/claude/work/A', short=True,
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Sạt lở đèo • Sa lầy ruộng • Ai đến cứu?', 'TẬP 39', ['train', 'tractor'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

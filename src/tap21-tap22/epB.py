"""Tập 22: Bé học rau củ cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

CHEEK = (255, 150, 170)
LEAF = (80, 175, 70); DLEAF = (50, 130, 55)
CARROT = (255, 140, 30); TOMATO = (235, 55, 50); CORN = (255, 210, 50); PUMP = (250, 140, 40)
CABB = (150, 215, 110); POTATO = (205, 155, 95); CUKE = (70, 160, 70); PEP = (230, 45, 50)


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


def draw_char(c, k, blink=0, col=None, withface=True):
    if k == 'carrot':
        for ang in (-120, -90, -60):
            leafy(c, 200, 110, ang, 100, 22)
        c.poly([(110, 105), (290, 105), (300, 140), (215, 390), (185, 390), (100, 140)], CARROT, OL, 6)
        for (y, x0, x1) in [(200, 130, 170), (260, 235, 265), (320, 180, 205)]:
            c.ln([(x0, y), (x1, y)], shade(CARROT, 0.75), 5)
        if withface: face(c, 200, 160, blink, 18, 36, 22)
    elif k == 'tomato':
        c.el(200, 235, 155, 140, TOMATO, OL, 6)
        c.el(140, 170, 26, 16, (255, 140, 130), None)
        c.poly(star_pts(200, 112, 62, n=6, inner=0.35), LEAF, OL, 4)
        c.rr(192, 60, 208, 110, 5, DLEAF, OL, 3)
        if withface: face(c, 200, 240, blink)
    elif k == 'corn':
        c.el(200, 200, 88, 170, CORN, OL, 6)
        for r in range(9):
            for q in range(-2, 3):
                x = 200 + q * 30 + (15 if r % 2 else 0); y = 70 + r * 30
                if ((x - 200) / 80) ** 2 + ((y - 200) / 160) ** 2 < 0.8:
                    c.el(x, y, 11, 11, (255, 230, 110), shade(CORN, 0.8), 2)
        c.poly([(200, 390), (60, 230), (90, 150), (175, 330)], LEAF, OL, 5)
        c.poly([(200, 390), (340, 230), (310, 150), (225, 330)], LEAF, OL, 5)
        if withface:
            c.el(200, 205, 62, 52, CORN, None)
            face(c, 200, 195, blink, 16, 30, 20, cheek=False)
    elif k == 'pumpkin':
        c.rr(185, 70, 215, 125, 8, (130, 90, 50), OL, 4)
        leafy(c, 215, 95, -20, 90, 26)
        for (x, rx) in [(110, 90), (290, 90)]:
            c.el(x, 245, rx, 125, PUMP, OL, 5)
        c.el(200, 245, 100, 135, PUMP, OL, 6)
        c.arc(200, 245, 135, 250, 290, shade(PUMP, 0.8), 0) if False else None
        if withface: face(c, 200, 240, blink)
    elif k == 'cabbage':
        c.el(200, 240, 165, 150, CABB, OL, 6)
        for (dx, a0, a1) in [(-80, 200, 340), (80, 200, 340), (0, 190, 350)]:
            c.arc(200 + dx * 0.6, 260, 120, a0, a1, DLEAF, 5)
        c.el(200, 110, 80, 40, (190, 235, 150), OL, 5)
        c.ln([(200, 95), (200, 150)], DLEAF, 4)
        if withface: face(c, 200, 250, blink)
    elif k == 'potato':
        c.poly([(40, 230), (80, 140), (190, 105), (320, 120), (370, 210), (345, 320), (220, 360), (90, 335)], POTATO, OL, 6)
        rnd = random.Random(4)
        for _ in range(9):
            c.el(rnd.uniform(90, 330), rnd.uniform(150, 320), 6, 4, shade(POTATO, 0.7), None)
        if withface: face(c, 205, 225, blink)
    elif k == 'cucumber':
        c.rr(30, 150, 370, 300, 75, CUKE, OL, 6)
        rnd = random.Random(3)
        for _ in range(14):
            c.el(rnd.uniform(70, 340), rnd.uniform(170, 285), 5, 5, (140, 210, 120), None)
        c.rr(350, 200, 385, 245, 8, (240, 210, 60), OL, 3)
        if withface: face(c, 200, 215, blink, 18, 36, 22)
    elif k == 'pepper':
        cc = col or PEP
        c.rr(188, 40, 212, 105, 6, DLEAF, OL, 4)
        c.poly(star_pts(200, 110, 52, n=5, inner=0.45), LEAF, OL, 4)
        c.el(125, 250, 80, 125, cc, OL, 5); c.el(275, 250, 80, 125, cc, OL, 5)
        c.el(200, 245, 95, 135, cc, OL, 6)
        c.el(160, 190, 14, 30, (255, 255, 255), None) if cc != (255, 255, 255) else None
        if withface: face(c, 200, 245, blink)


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
    F('carrot', 'BẠN CÀ RỐT', 'bạn Cà Rốt', 'màu cam, giúp mắt sáng', 'MÀU CAM!', (245, 130, 30), 'VƯỜN RAU', (90, 170, 80), 1.1,
      'Bíp bíp! Đến vườn rau rồi!', 'Ai màu cam có lá xanh kia nhỉ?',
      'Bạn Cà Rốt màu cam. Nhổ cà rốt nào: một củ, hai củ, ba củ!',
      'Ăn cà rốt giúp mắt bé sáng đó!', 'Rộp rộp! Hẹn gặp lại!'),
    F('tomato', 'BẠN CÀ CHUA', 'bạn Cà Chua', 'màu đỏ, tròn căng mọng', 'MÀU ĐỎ!', (230, 50, 50), 'NHÀ KÍNH', (120, 200, 220), 1.15,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai tròn tròn đỏ mọng kia?',
      'Bạn Cà Chua màu đỏ. Hái cà chua nào: một quả, hai quả, ba quả!',
      'Rửa sạch rồi mới ăn nhé!', 'Tạm biệt! Hẹn gặp lại!'),
    F('corn', 'BẠN BẮP NGÔ', 'bạn Bắp Ngô', 'có nhiều hạt vàng', 'HẠT VÀNG!', (230, 170, 20), 'RUỘNG NGÔ', (240, 180, 40), 0.98,
      'Bíp bíp! Ồ, ruộng ngô cao quá!', 'Ai có nhiều hạt vàng óng kia?',
      'Bạn Bắp Ngô có nhiều hạt vàng. Bẻ ngô nào: một bắp, hai bắp, ba bắp!',
      'Ngô luộc thơm ngon lắm đó!', 'Tạm biệt! Hẹn gặp lại!'),
    F('pumpkin', 'BẠN BÍ NGÔ', 'bạn Bí Ngô', 'to tròn, nấu canh ngon', 'TO TRÒN!', (240, 130, 30), 'NÔNG TRẠI', (220, 90, 60), 0.86,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai to tròn màu cam kia nhỉ?',
      'Bạn Bí Ngô to tròn. Lăn bí ngô nào: một quả, hai quả, ba quả!',
      'Canh bí đỏ giúp bé mau lớn đó!', 'Lăn lăn! Hẹn gặp lại!'),
    F('cabbage', 'BẠN BẮP CẢI', 'bạn Bắp Cải', 'có nhiều lá cuộn tròn', 'LÁ CUỘN TRÒN!', (90, 170, 70), 'CHỢ QUÊ', (230, 120, 60), 0.94,
      'Bíp bíp! Ồ, chợ quê đông vui quá!', 'Ai có nhiều lá xanh cuộn tròn kia?',
      'Bạn Bắp Cải có nhiều lá cuộn tròn. Bóc lá nào: một lá, hai lá, ba lá!',
      'Ăn rau xanh mỗi ngày nhé!', 'Tạm biệt! Hẹn gặp lại!'),
    F('potato', 'BẠN KHOAI TÂY', 'bạn Khoai Tây', 'nằm dưới đất, màu nâu', 'MÀU NÂU!', (170, 115, 60), 'VƯỜN KHOAI', (150, 110, 70), 0.9,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai màu nâu nằm dưới đất kia?',
      'Bạn Khoai Tây nằm dưới đất. Đào khoai nào: một củ, hai củ, ba củ!',
      'Khoai tây nghiền mềm mềm, ngon lắm!', 'Tạm biệt! Hẹn gặp lại!'),
    F('cucumber', 'BẠN DƯA CHUỘT', 'bạn Dưa Chuột', 'dài dài, màu xanh mát', 'XANH MÁT!', (60, 150, 60), 'BẾP NHÀ BÉ', (240, 140, 170), 1.05,
      'Bíp bíp! Ồ, đến bếp rồi!', 'Ai dài dài màu xanh kia nhỉ?',
      'Bạn Dưa Chuột dài dài, xanh mát. Cắt dưa nào: một lát, hai lát, ba lát!',
      'Tớ giòn giòn, mát mát, rộp rộp!', 'Rộp rộp! Hẹn gặp lại!'),
    F('pepper', 'BẠN ỚT CHUÔNG', 'bạn Ớt Chuông', 'không cay, giòn ngọt', 'KHÔNG CAY!', (220, 50, 50), 'SIÊU THỊ', (70, 150, 230), 1.18,
      'Bíp bíp! Đến siêu thị rồi!', 'Ơ, ai đỏ bóng có cuống xanh kia?',
      'Bạn Ớt Chuông không cay đâu! Có màu đỏ, màu vàng, màu xanh!',
      'Tớ giòn ngọt, bé ăn thử nhé!', 'Tạm biệt! Hẹn gặp lại!'),
]


def cap(s): return s[0].upper() + s[1:]


for f in FRIENDS:
    f['job'] = f['wx']
    BUILDERS[f['kind']] = make_char(f['kind'])
    R.VEH[f['kind']] = Veh(f['kind'])

_mini = {}
def mini(k, sz=200, col=None, withface=True):
    key = (k, sz, col, withface)
    if key not in _mini:
        c = Cv(400, 400, 2); draw_char(c, k, 0, col, withface)
        im = c.img(); im = im.crop(im.getbbox())
        _mini[key] = C.fit_img(im, sz, sz)
    return _mini[key]


_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'slice':
        c.el(80, 80, 62, 62, CUKE, OL, 5); c.el(80, 80, 50, 50, (200, 240, 170), None)
        for a in range(8):
            ang = math.radians(a * 45)
            c.el(80 + 26 * math.cos(ang), 80 + 26 * math.sin(ang), 5, 8, (240, 250, 220), None)
    elif name == 'cleaf':
        c.el(80, 80, 66, 52, CABB, OL, 5)
        c.ln([(30, 95), (130, 70)], DLEAF, 4)
        for x in (60, 90):
            c.ln([(x, 87), (x + 15, 50)], DLEAF, 3)
    im = c.img(); _items[name] = im
    return im


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=84):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, text_img(s, sz, col, OL, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def count_imgs(frame, ta, imgs, x0=1420, y=600, until=6.0):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((until - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 200; yy = y + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, imgs[k], x, yy, p)
        paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, yy - 150, p)
        if ta - tk < 0.6:
            R.stars_burst(frame, x, yy, (ta - tk) / 0.6 * 0.9, n=6, r0=50, r1=130)


FBY = {f['kind']: f for f in FRIENDS}
SAY = {'carrot': ('MẮT SÁNG!', 'RỘP RỘP!'), 'tomato': ('ĐỎ MỌNG!', 'RỬA SẠCH!'), 'corn': ('VÀNG ÓNG!', 'THƠM NGON!'),
       'pumpkin': ('TO QUÁ!', 'CANH BÍ ĐỎ!'), 'cabbage': ('RAU XANH!', 'MỖI NGÀY!'), 'potato': ('DƯỚI ĐẤT!', 'MỀM MỀM!'),
       'cucumber': ('RỘP RỘP!', 'MÁT QUÁ!'), 'pepper': ('KHÔNG CAY!', 'GIÒN NGỌT!')}


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    if kind == 'cucumber':
        imgs = [item('slice')] * 3
    elif kind == 'cabbage':
        imgs = [item('cleaf').rotate(a, resample=Image.BICUBIC, expand=True) for a in (-15, 0, 15)]
        imgs = [C.fit_img(i, 170, 170) for i in imgs]
    elif kind == 'pepper':
        imgs = [mini('pepper', 170, cc, False) for cc in (PEP, (255, 205, 40), (80, 175, 70))]
    else:
        imgs = [mini(kind, 170, None, False)] * 3
    count_imgs(frame, ta, imgs)
    a, b = SAY[kind]
    snd_text(frame, a, 1500, 300, ta, 6.3, (255, 215, 60))
    snd_text(frame, b, 1500, 470, ta, 8.4, (255, 255, 255))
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
    teaser='TẬP 22: BÉ HỌC RAU CỦ!', title1='BÉ HỌC', title2='RAU CỦ',
    subtitle='Cùng xe Bíp: cà rốt, cà chua, bắp ngô, bí ngô…',
    preview_title='HÔM NAY HỌC RAU CỦ!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay mình đi tìm các bạn rau củ. Đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Tám bạn rau củ đang chờ bé đó!'),
                 (4.6, 'N', 'Bé học rau củ!'), (5.9, 'N', 'Cà rốt, cà chua, bắp ngô, bí ngô!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Ăn rau củ giúp bé khỏe mạnh! Mình cùng gặp các bạn rau củ nhé!'),
                 (22, 'B', 'Hôm nay mình đi tìm các bạn rau củ. Đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['wx'] + '!',
    parade_title='CÁC BẠN RAU CỦ DIỄU HÀNH!', parade_voice='Các bạn rau củ cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['wx'] + '!',
    grid_title='TẤT CẢ CÁC BẠN RAU CỦ!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='name',
    out='/home/claude/work/B22',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('BÉ HỌC RAU CỦ', 'Cà rốt • Cà chua • Bắp ngô • Bí ngô', 'TẬP 22', ['carrot', 'tomato', 'pumpkin'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

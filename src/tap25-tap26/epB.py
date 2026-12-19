"""Tập 26: Bé học màu sắc cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

CHEEK = (255, 150, 170)
COL = dict(red=(235, 55, 60), orange=(255, 140, 30), yellow=(255, 210, 40), green=(80, 185, 75),
           blue=(50, 125, 230), purple=(150, 85, 205), pink=(255, 130, 185), brown=(150, 98, 55))


def face(c, x, y, blink, er=20, gap=40, mr=28, cheek=True):
    eyes(c, [(x - gap, y), (x + gap, y)], er, blink)
    c.arc(x, y + 22, mr, 25, 155, OL, 6)
    if cheek:
        c.el(x - gap - 26, y + 28, 16, 9, CHEEK, None); c.el(x + gap + 26, y + 28, 16, 9, CHEEK, None)


def drop(c, col, blink, withface=True):
    # paint drop: circle centre (200,250) r=140, tip (200,40)
    c.poly([(200, 40), (95.6, 156.7), (304.4, 156.7)], col, None)
    c.el(200, 250, 140, 140, col, None)
    c.arc(200, 250, 140, -41.8, 221.8, OL, 6)
    c.ln([(95.6, 156.7), (200, 40), (304.4, 156.7)], OL, 6)
    c.el(140, 185, 24, 16, (255, 255, 255), None)
    c.el(118, 215, 8, 8, (255, 255, 255), None)
    if withface:
        face(c, 200, 255, blink, 20, 42, 26, cheek=(col != COL['pink']))


def make_char(k):
    def builder():
        def d(c, blink, light):
            drop(c, COL[k], blink)
            # tiny paintbrush hand prop
            c.ln([(330, 330), (385, 260)], OL, 14); c.ln([(330, 330), (385, 260)], (215, 170, 110), 8)
            c.el(390, 252, 14, 14, COL[k], OL, 4)
        return 420, 400, [], d
    return builder


def F(kind, name, short, wx, tag, rgb, land, roof, pitch, l0, l1, act, fl, bye):
    return dict(kind=kind, name=name, short=short, wx=wx, tag=tag, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l1, act=act, fl=fl, bye=bye)


FRIENDS = [
    F('red', 'MÀU ĐỎ', 'bạn Màu Đỏ', 'có quả táo, quả dâu, trái tim', 'TÁO • DÂU • TRÁI TIM', COL['red'],
      'VƯỜN TÁO', (230, 70, 70), 1.08,
      'Bíp bíp! Ồ, vườn táo đây rồi!', 'Ai tròn tròn màu đỏ kia nhỉ?',
      'Màu đỏ có ở đâu? Quả táo, quả dâu, trái tim! Đỏ, đỏ, đỏ!',
      'Đèn đỏ là dừng lại, bé nhớ nhé!', 'Tạm biệt! Hẹn gặp lại!'),
    F('orange', 'MÀU CAM', 'bạn Màu Cam', 'có quả cam, cà rốt, chú cá vàng', 'CAM • CÀ RỐT • CÁ VÀNG', COL['orange'],
      'VƯỜN CAM', (245, 140, 40), 1.0,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai giống màu của tớ thế kia?',
      'Màu cam có ở đâu? Quả cam, củ cà rốt, chú cá vàng! Cam, cam, cam!',
      'Tớ với Bíp cùng màu cam đó!', 'Tạm biệt! Hẹn gặp lại!'),
    F('yellow', 'MÀU VÀNG', 'bạn Màu Vàng', 'có ông mặt trời, quả chuối, ngôi sao', 'MẶT TRỜI • CHUỐI • NGÔI SAO', (240, 180, 10),
      'CÁNH ĐỒNG', (245, 190, 40), 1.14,
      'Bíp bíp! Ồ, nắng vàng quá!', 'Ai sáng rực màu vàng kia nhỉ?',
      'Màu vàng có ở đâu? Ông mặt trời, quả chuối, ngôi sao! Vàng, vàng, vàng!',
      'Đèn vàng là đi chậm lại nhé!', 'Tạm biệt! Hẹn gặp lại!'),
    F('green', 'MÀU XANH LÁ', 'bạn Màu Xanh Lá', 'có chiếc lá, cái cây, chú sâu', 'LÁ • CÂY • CHÚ SÂU', COL['green'],
      'CÔNG VIÊN', (80, 170, 80), 0.94,
      'Bíp bíp! Ồ, nhiều cây xanh quá!', 'Ai màu xanh như chiếc lá kia?',
      'Màu xanh lá có ở đâu? Chiếc lá, cái cây, chú sâu! Xanh, xanh, xanh!',
      'Đèn xanh thì mới được đi nhé!', 'Tạm biệt! Hẹn gặp lại!'),
    F('blue', 'MÀU XANH DƯƠNG', 'bạn Màu Xanh Dương', 'có giọt nước, quả bóng, chiếc ô', 'GIỌT NƯỚC • QUẢ BÓNG • CHIẾC Ô', COL['blue'],
      'BỜ HỒ', (60, 130, 230), 0.9,
      'Bíp bíp! Ồ, hồ nước xanh quá!', 'Ai màu xanh như bầu trời kia?',
      'Màu xanh dương có ở đâu? Giọt nước, quả bóng, chiếc ô! Xanh, xanh, xanh!',
      'Bầu trời cũng màu xanh dương đó!', 'Tạm biệt! Hẹn gặp lại!'),
    F('purple', 'MÀU TÍM', 'bạn Màu Tím', 'có chùm nho, bông hoa, bóng bay', 'NHO • BÔNG HOA • BÓNG BAY', COL['purple'],
      'VƯỜN NHO', (150, 90, 200), 1.04,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai màu tím xinh xinh kia?',
      'Màu tím có ở đâu? Chùm nho, bông hoa, quả bóng bay! Tím, tím, tím!',
      'Ăn nho xong, bé nhớ rửa tay nhé!', 'Tạm biệt! Hẹn gặp lại!'),
    F('pink', 'MÀU HỒNG', 'bạn Màu Hồng', 'có chú heo, kẹo bông, chiếc nơ', 'CHÚ HEO • KẸO BÔNG • CHIẾC NƠ', (240, 100, 165),
      'TIỆM KẸO', (255, 120, 180), 1.18,
      'Bíp bíp! Ồ, tiệm kẹo xinh quá!', 'Ai màu hồng dễ thương kia nhỉ?',
      'Màu hồng có ở đâu? Chú heo, kẹo bông, chiếc nơ! Hồng, hồng, hồng!',
      'Ăn kẹo xong, bé nhớ đánh răng nhé!', 'Tạm biệt! Hẹn gặp lại!'),
    F('brown', 'MÀU NÂU', 'bạn Màu Nâu', 'có gấu bông, khúc gỗ, hạt dẻ', 'GẤU BÔNG • KHÚC GỖ • HẠT DẺ', COL['brown'],
      'KHU RỪNG', (150, 100, 60), 0.86,
      'Bíp bíp! Ồ, khu rừng đây rồi!', 'Ai màu nâu như thân cây kia?',
      'Màu nâu có ở đâu? Gấu bông, khúc gỗ, hạt dẻ! Nâu, nâu, nâu!',
      'Bé ôm gấu bông đi ngủ thật ngoan nhé!', 'Tạm biệt! Hẹn gặp lại!'),
]


def cap(s): return s[0].upper() + s[1:]


for f in FRIENDS:
    f['job'] = f['wx']
    BUILDERS[f['kind']] = make_char(f['kind'])
    R.VEH[f['kind']] = Veh(f['kind'])

_mini = {}
def mini(k, sz=200):
    key = (k, sz)
    if key not in _mini:
        _mini[key] = C.fit_img(C.pic(k), sz, sz)
    return _mini[key]


_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    R_, O_, Y_, G_, B_, P_, K_, N_ = (COL[k] for k in ('red', 'orange', 'yellow', 'green', 'blue', 'purple', 'pink', 'brown'))
    def frt(col, leaf=True):
        c.el(80, 88, 52, 52, col, OL, 5); c.el(60, 68, 12, 9, (255, 255, 255), None)
        if leaf:
            c.ln([(80, 36), (84, 22)], (110, 70, 40), 6); c.el(98, 26, 14, 8, G_, OL, 3)
    if name == 'apple': frt(R_)
    elif name == 'straw':
        c.poly([(30, 55), (130, 55), (80, 150)], R_, OL, 5)
        c.el(80, 60, 50, 22, R_, None)
        for (x, y) in [(60, 80), (95, 80), (78, 105), (70, 125), (105, 100)]:
            c.el(x, y, 3, 4, (255, 230, 120), None)
        c.poly([(50, 50), (80, 30), (110, 50), (80, 60)], G_, OL, 3)
    elif name == 'heart':
        c.el(55, 65, 35, 35, R_, None); c.el(105, 65, 35, 35, R_, None)
        c.poly([(22, 75), (138, 75), (80, 140)], R_, None)
        c.arc(55, 65, 35, 140, 320, OL, 5); c.arc(105, 65, 35, 220, 40, OL, 5)
        c.ln([(25, 82), (80, 140), (135, 82)], OL, 5)
    elif name == 'orange': frt(O_)
    elif name == 'carrot':
        c.poly([(55, 40), (105, 40), (80, 150)], O_, OL, 5)
        for k in range(3): c.ln([(65 + k * 5, 60 + k * 25), (85 + k * 3, 60 + k * 25)], shade(O_, 0.75), 4)
        for dx in (-18, 0, 18): c.el(80 + dx, 25, 8, 18, G_, OL, 3)
    elif name == 'fish':
        c.poly([(40, 80), (10, 50), (10, 110)], O_, OL, 4)
        c.el(85, 80, 55, 35, O_, OL, 5); c.el(110, 72, 8, 8, (255, 255, 255), OL, 2)
    elif name == 'sun':
        for a in range(8):
            ang = math.radians(a * 45)
            c.ln([(80 + 50 * math.cos(ang), 80 + 50 * math.sin(ang)), (80 + 74 * math.cos(ang), 80 + 74 * math.sin(ang))], Y_, 9)
        c.el(80, 80, 44, 44, Y_, OL, 5)
        c.el(66, 75, 5, 6, OL, None); c.el(94, 75, 5, 6, OL, None); c.arc(80, 88, 12, 20, 160, OL, 4)
    elif name == 'banana':
        pts = [(80 + 75 * math.cos(math.radians(a)), 20 + 110 * math.sin(math.radians(a))) for a in range(20, 161, 5)]
        pts += [(80 + 62 * math.cos(math.radians(a)), 5 + 85 * math.sin(math.radians(a))) for a in range(160, 19, -5)]
        c.poly(pts, Y_, OL, 5)
        c.rr(136, 52, 150, 70, 3, (110, 80, 40), None)
    elif name == 'star':
        c.poly(star_pts(80, 84, 66), Y_, OL, 5)
    elif name == 'leaf':
        c.el(80, 80, 40, 66, G_, OL, 5); c.ln([(80, 20), (80, 150)], shade(G_, 0.7), 5)
    elif name == 'tree':
        c.rr(68, 90, 92, 150, 4, N_, OL, 4)
        c.el(80, 65, 58, 52, G_, OL, 5)
    elif name == 'worm':
        for k in range(4): c.el(30 + k * 30, 95 - (k % 2) * 10, 24, 24, G_, OL, 4)
        c.el(132, 70, 26, 26, G_, OL, 4); c.el(140, 65, 5, 6, OL, None)
    elif name == 'drop':
        c.poly([(80, 15), (40, 90), (120, 90)], B_, None); c.el(80, 100, 45, 45, B_, None)
        c.arc(80, 100, 45, -30, 210, OL, 5); c.ln([(41, 78), (80, 15), (119, 78)], OL, 5)
    elif name == 'ball':
        c.el(80, 80, 62, 62, B_, OL, 5); c.arc(80, 80, 62, 200, 340, (255, 255, 255), 8)
    elif name == 'umbrella':
        c.pie(80, 85, 70, 180, 360, B_); c.arc(80, 85, 70, 180, 360, OL, 5); c.ln([(10, 85), (150, 85)], OL, 5)
        c.ln([(80, 85), (80, 140)], OL, 6); c.arc(68, 140, 12, 0, 180, OL, 6)
    elif name == 'grape':
        for (x, y) in [(50, 50), (80, 50), (110, 50), (65, 78), (95, 78), (80, 106)]:
            c.el(x, y, 20, 20, P_, OL, 4)
        c.el(80, 22, 12, 7, G_, OL, 3)
    elif name == 'flower':
        for a in range(5):
            ang = math.radians(a * 72 - 90)
            c.el(80 + 36 * math.cos(ang), 70 + 36 * math.sin(ang), 26, 26, P_, OL, 4)
        c.el(80, 70, 20, 20, Y_, OL, 4); c.ln([(80, 100), (80, 155)], G_, 7)
    elif name == 'balloon':
        c.el(80, 65, 46, 56, P_, OL, 5); c.poly([(72, 122), (88, 122), (80, 112)], P_, OL, 3)
        c.ln([(80, 125), (75, 140), (85, 155)], OL, 3); c.el(62, 45, 9, 14, (255, 255, 255), None)
    elif name == 'pig':
        c.el(45, 40, 18, 18, K_, OL, 4); c.el(115, 40, 18, 18, K_, OL, 4)
        c.el(80, 85, 62, 56, K_, OL, 5)
        c.el(80, 100, 24, 17, shade(K_, 0.85), OL, 4); c.el(72, 100, 4, 5, OL, None); c.el(88, 100, 4, 5, OL, None)
        c.el(60, 70, 5, 6, OL, None); c.el(100, 70, 5, 6, OL, None)
    elif name == 'candy':
        c.ln([(80, 90), (80, 155)], (240, 240, 240), 8)
        blobs = [(55, 60, 32), (105, 60, 32), (80, 40, 34), (80, 80, 32)]
        for (x, y, r) in blobs:
            c.el(x, y, r + 3, r + 3, OL, None)
        for (x, y, r) in blobs:
            c.el(x, y, r - 2, r - 2, K_, None)
    elif name == 'bow':
        c.poly([(80, 80), (20, 40), (20, 120)], K_, OL, 5); c.poly([(80, 80), (140, 40), (140, 120)], K_, OL, 5)
        c.el(80, 80, 18, 18, shade(K_, 0.85), OL, 4)
    elif name == 'bear':
        c.el(40, 40, 22, 22, N_, OL, 4); c.el(120, 40, 22, 22, N_, OL, 4)
        c.el(80, 85, 60, 56, N_, OL, 5); c.el(80, 103, 24, 17, (230, 200, 160), OL, 3)
        c.el(80, 96, 7, 5, OL, None); c.el(60, 72, 5, 6, OL, None); c.el(100, 72, 5, 6, OL, None)
    elif name == 'log':
        c.rr(15, 50, 130, 120, 10, N_, OL, 5)
        c.el(130, 85, 22, 36, (215, 170, 110), OL, 5); c.el(130, 85, 10, 16, None, shade(N_, 0.9), 3)
    elif name == 'nut':
        c.el(80, 95, 50, 48, N_, OL, 5); c.pie(80, 70, 52, 180, 360, shade(N_, 0.7))
        c.arc(80, 70, 52, 180, 360, OL, 5); c.ln([(28, 70), (132, 70)], OL, 5); c.ln([(80, 18), (80, 6)], OL, 6)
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
ITEMS = {'red': ['apple', 'straw', 'heart'], 'orange': ['orange', 'carrot', 'fish'], 'yellow': ['sun', 'banana', 'star'],
         'green': ['leaf', 'tree', 'worm'], 'blue': ['drop', 'ball', 'umbrella'], 'purple': ['grape', 'flower', 'balloon'],
         'pink': ['pig', 'candy', 'bow'], 'brown': ['bear', 'log', 'nut']}
SAY = {'red': ('ĐỎ ĐỎ ĐỎ!', 'ĐÈN ĐỎ: DỪNG!'), 'orange': ('CAM CAM CAM!', 'GIỐNG BÍP!'), 'yellow': ('VÀNG VÀNG VÀNG!', 'ĐÈN VÀNG: CHẬM!'),
       'green': ('XANH XANH XANH!', 'ĐÈN XANH: ĐI!'), 'blue': ('XANH DƯƠNG!', 'BẦU TRỜI XANH!'), 'purple': ('TÍM TÍM TÍM!', 'RỬA TAY NHÉ!'),
       'pink': ('HỒNG HỒNG HỒNG!', 'ĐÁNH RĂNG NHÉ!'), 'brown': ('NÂU NÂU NÂU!', 'NGỦ NGOAN NHÉ!')}


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    imgs = [C.fit_img(item(n), 170, 170) for n in ITEMS[kind]]
    count_imgs(frame, ta, imgs)
    a, b = SAY[kind]
    snd_text(frame, a, 1500, 300, ta, 6.3, FBY[kind]['rgb'])
    snd_text(frame, b, 1500, 300, ta, 8.4, (255, 255, 255))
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
    teaser='TẬP 26: BÉ HỌC MÀU SẮC!', title1='BÉ HỌC', title2='MÀU SẮC',
    subtitle='Cùng xe Bíp: đỏ, cam, vàng, xanh lá, xanh dương…',
    preview_title='HÔM NAY HỌC MÀU SẮC!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp màu cam đây!'),
                   (22, 26.8, 'Mình đi tìm tám bạn màu sắc nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Tám bạn màu sắc đang chờ bé đó!'),
                 (4.6, 'N', 'Bé học màu sắc!'), (6.0, 'N', 'Đỏ, cam, vàng, xanh lá, xanh dương!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp màu cam đây!'),
                 (17.2, 'N', 'Thế giới thật nhiều màu! Mình cùng làm quen các bạn màu sắc nhé!'),
                 (22, 'B', 'Mình đi tìm tám bạn màu sắc nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['wx'] + '!',
    parade_title='CÁC BẠN MÀU SẮC DIỄU HÀNH!', parade_voice='Các bạn màu sắc cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + '!',
    grid_title='TẤT CẢ CÁC BẠN MÀU SẮC!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='name',
    out='/home/claude/work/B26',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('BÉ HỌC MÀU SẮC', 'Đỏ • Cam • Vàng • Xanh lá • Xanh dương • Tím', 'TẬP 26', ['red', 'blue', 'yellow'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

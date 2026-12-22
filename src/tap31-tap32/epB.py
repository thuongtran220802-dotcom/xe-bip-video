"""Tập 32: Bé học côn trùng cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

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


def m_dragon():
    col = (40, 170, 190)
    def d(c, blink, light):
        legs(c, 260, 400)
        for dx in (-70, 30):
            c.el(220 + dx, 150, 95, 30, WING, OL, 5)
            c.el(220 + dx, 290, 85, 26, WING, OL, 5)
        c.rr(15, 205, 300, 245, 20, col, OL, 6)
        for k in range(5):
            c.ln([(50 + k * 45, 208), (50 + k * 45, 242)], shade(col, 0.7), 5)
        antennae(c, 345, 160, 30, 40)
        c.el(345, 215, 70, 62, col, OL, 6)
        c.el(345, 222, 52, 40, (230, 250, 250), None)
        face(c, 345, 215, 0.62, blink)
    return 420, 410, [], d


def m_hopper():
    col = (110, 190, 70)
    def d(c, blink, light):
        legs(c, 220, 400)
        c.ln([(140, 250), (190, 110), (90, 390)], OL, 30); c.ln([(140, 250), (190, 110), (90, 390)], shade(col, 0.85), 20)
        c.el(190, 250, 150, 70, col, OL, 6)
        for k in range(4):
            c.arc(110 + k * 40, 250, 40, 300, 60, shade(col, 0.75), 5)
        c.el(190, 250, 150, 70, None, OL, 6)
        antennae(c, 330, 150, 55, 120, shade(col, 0.6))
        c.el(330, 205, 75, 68, col, OL, 6)
        c.el(332, 212, 56, 44, (240, 255, 225), None)
        face(c, 330, 208, 0.65, blink)
    return 420, 410, [], d


def m_firefly():
    def d(c, blink, light):
        c.el(210, 315, 130, 100, (255, 245, 170), None)
        for side in (-1, 1):
            c.ln([(210 + side * 50, 230), (210 + side * 110, 300), (210 + side * 95, 395)], OL, 10)
            c.el(210 + side * 85, 200, 50, 85, WING, OL, 5)
        c.el(210, 315, 85, 72, (255, 230, 80), OL, 6)
        c.el(190, 295, 22, 16, WHITE_, None)
        c.el(210, 210, 80, 85, (100, 90, 150), OL, 6)
        antennae(c, 210, 55, 45, 50)
        c.el(210, 110, 80, 68, (240, 120, 80), OL, 6)
        c.el(210, 115, 60, 46, (255, 240, 225), None)
        face(c, 210, 112, 0.7, blink)
    return 420, 410, [], d


def m_cicada():
    col = (150, 115, 70)
    def d(c, blink, light):
        legs(c, 210, 400)
        for side in (-1, 1):
            c.el(210 + side * 95, 250, 75, 140, WING, OL, 5)
            c.ln([(210 + side * 60, 140), (210 + side * 120, 370)], (160, 190, 220), 4)
        c.el(210, 255, 85, 115, col, OL, 6)
        for k in range(3):
            c.arc(210, 260 + k * 30, 70 - k * 10, 20, 160, shade(col, 0.7), 5)
        c.el(210, 130, 110, 62, shade(col, 0.85), OL, 6)
        c.el(210, 138, 80, 44, (255, 240, 215), None)
        face(c, 210, 134, 0.72, blink)
    return 420, 410, [], d


def F(kind, name, short, wx, tag, rgb, land, roof, pitch, l0, l1, act, fl, bye):
    return dict(kind=kind, name=name, short=short, wx=wx, tag=tag, rgb=rgb, land=land, roof=roof,
                pitch=pitch, l0=l0, l1=l1, act=act, fl=fl, bye=bye)


FRIENDS = [
    F('butterfly', 'CON BƯỚM', 'bạn Bướm', 'bay từ hoa này sang hoa khác', 'BAY QUA VƯỜN HOA', (235, 100, 170),
      'VƯỜN HOA', (240, 110, 170), 1.16,
      'Bíp bíp! Ồ, vườn hoa đẹp quá!', 'Ai có đôi cánh nhiều màu kia nhỉ?',
      'Bạn Bướm bay từ hoa này sang hoa khác: một bông hoa, hai bông hoa, ba bông hoa!',
      'Bé ngắm bướm bằng mắt thôi, không bắt bướm làm đau cánh nhé!', 'Bay bay! Hẹn gặp lại!'),
    F('bee', 'CON ONG', 'bạn Ong', 'làm ra mật ngọt', 'LÀM MẬT NGỌT', (235, 170, 20),
      'VƯỜN CÂY', (250, 180, 40), 1.08,
      'Bíp bíp! Ồ, tiếng gì vo ve thế nhỉ?', 'Ai có áo sọc vàng đen kia nhỉ?',
      'Bạn Ong chăm chỉ làm mật ngọt: một giọt mật, hai giọt mật, ba giọt mật!',
      'Ong có thể đốt đau đó! Bé không chọc vào tổ ong nhé!', 'Vo ve vo ve! Hẹn gặp lại!'),
    F('ant', 'CON KIẾN', 'bạn Kiến', 'chăm chỉ tha mồi về tổ', 'THA MỒI VỀ TỔ', (190, 80, 50),
      'SÂN NHÀ', (200, 90, 60), 1.2,
      'Bíp bíp! Ồ, một hàng dài trên sân kìa!', 'Ai nhỏ xíu mà khỏe ghê kia nhỉ?',
      'Bạn Kiến chăm chỉ tha mồi về tổ: một hạt gạo, hai hạt gạo, ba hạt gạo!',
      'Bé ăn xong nhớ dọn vụn bánh, kẻo kiến bò vào nhà nhé!', 'Chăm chỉ nào! Hẹn gặp lại!'),
    F('lady', 'BỌ RÙA', 'bạn Bọ Rùa', 'có lưng đỏ chấm đen', 'LƯNG ĐỎ CHẤM ĐEN', (230, 50, 55),
      'VƯỜN RAU', (90, 170, 80), 1.12,
      'Bíp bíp! Đến vườn rau rồi!', 'Ai tròn tròn, đỏ đỏ trên lá kia nhỉ?',
      'Bạn Bọ Rùa có chấm đen trên lưng: một chấm, hai chấm, ba chấm!',
      'Bọ rùa giúp cây rau khỏe mạnh! Bé nhẹ tay với bạn ấy nhé!', 'Chấm chấm xinh xinh! Hẹn gặp lại!'),
    F('dragon', 'CHUỒN CHUỒN', 'bạn Chuồn Chuồn', 'bay thấp báo trời sắp mưa', 'BÁO TRỜI SẮP MƯA', (40, 160, 180),
      'BỜ HỒ', (60, 150, 210), 1.0,
      'Bíp bíp! Ra đến bờ hồ rồi!', 'Ai có bốn cánh mỏng bay vù vù kia?',
      'Chuồn chuồn bay thấp là trời sắp mưa: một giọt, hai giọt, ba giọt mưa!',
      'Bé không chơi gần ao hồ một mình nhé!', 'Vù vù! Hẹn gặp lại!'),
    F('hopper', 'CHÂU CHẤU', 'bạn Châu Chấu', 'nhảy thật xa trên đồng cỏ', 'NHẢY THẬT XA', (90, 170, 60),
      'ĐỒNG CỎ', (110, 180, 70), 0.96,
      'Bíp bíp! Ồ, đồng cỏ xanh mướt!', 'Ai có đôi chân dài nhảy tanh tách kia?',
      'Bạn Châu Chấu nhảy thật xa: nhảy một, nhảy hai, nhảy ba!',
      'Bé cũng nhảy như châu chấu nào! Tập thể dục cho khỏe nhé!', 'Tanh tách! Hẹn gặp lại!'),
    F('firefly', 'ĐOM ĐÓM', 'bạn Đom Đóm', 'phát sáng lấp lánh ban đêm', 'SÁNG LẤP LÁNH', (240, 180, 20),
      'NHÀ CỦA BÉ', (120, 100, 200), 1.04,
      'Bíp bíp! Ồ, trời sắp tối rồi!', 'Ai có cái đèn nhỏ ở đuôi kia nhỉ?',
      'Bạn Đom Đóm bật đèn lấp lánh: một đốm sáng, hai đốm sáng, ba đốm sáng!',
      'Trời tối rồi, bé đánh răng và đi ngủ sớm nhé!', 'Lấp la lấp lánh! Hẹn gặp lại!'),
    F('cicada', 'VE SẦU', 'bạn Ve Sầu', 'hát ve ve gọi mùa hè', 'HÁT VE VE', (140, 105, 60),
      'HÀNG CÂY', (90, 160, 80), 0.9,
      'Bíp bíp! Ồ, trời nắng quá!', 'Ai đang hát ve ve trên cây kia?',
      'Bạn Ve Sầu hát gọi mùa hè: một nốt nhạc, hai nốt nhạc, ba nốt nhạc!',
      'Trời nắng, bé đội mũ và uống đủ nước nhé!', 'Ve ve ve! Hẹn gặp lại!'),
]


def cap(s): return s[0].upper() + s[1:]


MK = dict(butterfly=m_butterfly, bee=m_bee, ant=m_ant, lady=m_lady, dragon=m_dragon, hopper=m_hopper,
          firefly=m_firefly, cicada=m_cicada)
for f in FRIENDS:
    f['job'] = f['wx']
    BUILDERS[f['kind']] = MK[f['kind']]
    R.VEH[f['kind']] = Veh(f['kind'])


_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name.startswith('flower'):
        col = [(250, 110, 150), (255, 200, 40), (160, 110, 230)][int(name[6])]
        c.ln([(80, 90), (80, 155)], (80, 160, 70), 8)
        for a in range(6):
            aa = math.radians(a * 60)
            c.el(80 + 36 * math.cos(aa), 70 + 36 * math.sin(aa), 26, 26, col, OL, 4)
        c.el(80, 70, 22, 22, (255, 230, 90), OL, 4)
    elif name == 'honey':
        c.poly([(80, 20), (45, 85), (115, 85)], (245, 170, 30), None)
        c.el(80, 100, 40, 40, (245, 170, 30), None)
        c.arc(80, 100, 40, -40, 220, OL, 5)
        c.ln([(48, 78), (80, 20), (112, 78)], OL, 5)
        c.el(66, 94, 8, 12, (255, 240, 180), None)
    elif name == 'grain':
        c.el(80, 80, 32, 55, (255, 250, 235), OL, 5)
        c.arc(80, 80, 20, 240, 300, (220, 210, 190), 4)
    elif name == 'spot':
        c.el(80, 80, 50, 50, BLK, OL, 5); c.el(65, 64, 12, 9, (120, 115, 130), None)
    elif name == 'rain':
        c.poly([(80, 20), (45, 85), (115, 85)], (90, 180, 240), None)
        c.el(80, 100, 40, 40, (90, 180, 240), None)
        c.arc(80, 100, 40, -40, 220, OL, 5)
        c.ln([(48, 78), (80, 20), (112, 78)], OL, 5)
        c.el(66, 94, 8, 12, WHITE_, None)
    elif name == 'leaf':
        c.el(80, 80, 40, 66, (110, 190, 70), OL, 5)
        c.ln([(80, 20), (80, 150)], (70, 140, 50), 5)
    elif name == 'glow':
        c.el(80, 80, 70, 70, (255, 245, 170), None)
        c.poly(star_pts(80, 80, 55), (255, 215, 40), OL, 5)
    elif name == 'note':
        c.el(60, 120, 30, 22, (150, 95, 210), OL, 5)
        c.ln([(87, 118), (87, 25)], OL, 9)
        c.poly([(87, 25), (130, 45), (130, 70), (87, 50)], (150, 95, 210), OL, 4)
    im = c.img(); _items[name] = im
    return im


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=84):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, C.fit_text(s, sz, col, 760, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def count_imgs(frame, ta, imgs, x0=1330, y=600, until=6.0):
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
ITEMS = {'butterfly': ['flower0', 'flower1', 'flower2'], 'bee': ['honey'] * 3, 'ant': ['grain'] * 3,
         'lady': ['spot'] * 3, 'dragon': ['rain'] * 3, 'hopper': ['leaf'] * 3, 'firefly': ['glow'] * 3,
         'cicada': ['note'] * 3}
SAY = {'butterfly': ('BAY BAY!', 'NGẮM THÔI NHÉ!'), 'bee': ('VO VE!', 'KHÔNG CHỌC TỔ ONG!'),
       'ant': ('KHỎE GHÊ!', 'DỌN VỤN BÁNH!'), 'lady': ('CHẤM CHẤM!', 'NHẸ TAY NHÉ!'),
       'dragon': ('SẮP MƯA RỒI!', 'XA AO HỒ!'), 'hopper': ('TANH TÁCH!', 'NHẢY NÀO!'),
       'firefly': ('LẤP LÁNH!', 'NGỦ SỚM NHÉ!'), 'cicada': ('VE VE VE!', 'ĐỘI MŨ NHÉ!')}


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    imgs = [C.fit_img(item(n), 170, 170) for n in ITEMS[kind]]
    count_imgs(frame, ta, imgs)
    a, b = SAY[kind]
    snd_text(frame, a, 1530, 300, ta, 6.3, FBY[kind]['rgb'])
    snd_text(frame, b, 1530, 300, ta, 8.4, (255, 215, 60))
    return True


def quiz_icon(o):
    return C.fit_img(C.pic(o['kind']), 210, 190)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'ĐÂU LÀ', f['name'] + '?', ORANGE


def quiz_voice(f):
    return ('Đố các bạn: đâu là ' + f['name'].lower() + '?',
            'Đúng rồi! Đây là ' + f['short'] + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=False, quiz_voice=quiz_voice,
    teaser='TẬP 32: BÉ HỌC CÔN TRÙNG!', title1='BÉ HỌC', title2='CÔN TRÙNG',
    subtitle='Bướm, ong, kiến, bọ rùa và các bạn nhỏ!',
    preview_title='HÔM NAY GẶP CÁC BẠN CÔN TRÙNG!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp màu cam đây!'),
                   (22, 26.8, 'Mình đi tìm tám bạn côn trùng nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Trong vườn có rất nhiều bạn nhỏ xíu đó!'),
                 (4.6, 'N', 'Bé học côn trùng!'), (6.0, 'N', 'Cùng xe Bíp nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp màu cam đây!'),
                 (17.2, 'N', 'Côn trùng là những bạn nhỏ xíu sống quanh nhà mình! Mình cùng đi tìm nhé!'),
                 (22, 'B', 'Mình đi tìm tám bạn côn trùng nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['wx'] + '!',
    parade_title='CÁC BẠN CÔN TRÙNG DIỄU HÀNH!', parade_voice='Các bạn côn trùng cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['wx'] + '!',
    grid_title='TẤT CẢ CÁC BẠN CÔN TRÙNG!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/B32',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('BÉ HỌC CÔN TRÙNG', 'Bướm • Ong • Bọ rùa • Kiến • Đom đóm', 'TẬP 32', ['butterfly', 'bee', 'lady'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

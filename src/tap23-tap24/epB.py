"""Tập 24: Bé học đồ dùng học tập cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

CHEEK = (255, 150, 170)
WOOD = (245, 205, 140); LEAD = (70, 70, 85); PINK = (255, 150, 170)
CRAY = [(235, 60, 60), (60, 140, 235), (80, 185, 80), (255, 200, 40), (170, 100, 220)]


def face(c, x, y, blink, er=20, gap=40, mr=28, cheek=True):
    eyes(c, [(x - gap, y), (x + gap, y)], er, blink)
    c.arc(x, y + 22, mr, 25, 155, OL, 6)
    if cheek:
        c.el(x - gap - 26, y + 28, 16, 9, CHEEK, None); c.el(x + gap + 26, y + 28, 16, 9, CHEEK, None)


def pencil(c, x0, y0, x1, y1, col, tip=True):
    """vertical pencil, tip at bottom"""
    w = x1 - x0; m = (x0 + x1) / 2
    c.rr(x0, y0, x1, y0 + 0.12 * (y1 - y0), 10, PINK, OL, 5)
    c.rr(x0, y0 + 0.12 * (y1 - y0), x1, y0 + 0.18 * (y1 - y0), 2, (200, 200, 210), OL, 4)
    yb = y1 - 0.2 * (y1 - y0)
    c.rr(x0, y0 + 0.18 * (y1 - y0), x1, yb, 2, col, OL, 5)
    c.rr(m - w * 0.12, y0 + 0.18 * (y1 - y0), m + w * 0.12, yb, 2, shade(col, 0.85), None)
    c.rr(x0, y0 + 0.18 * (y1 - y0), x1, yb, 2, None, OL, 5)
    c.poly([(x0, yb), (x1, yb), (m, y1)], WOOD, OL, 5)
    if tip:
        c.poly([(m - w * 0.17, y1 - 0.06 * (y1 - y0)), (m + w * 0.17, y1 - 0.06 * (y1 - y0)), (m, y1)], LEAD, OL, 3)


def draw_char(c, k, blink=0, col=None, withface=True):
    if k == 'pencil':
        pencil(c, 135, 20, 265, 395, col or (255, 200, 40))
        if withface: face(c, 200, 190, blink, 16, 28, 18, cheek=False)
    elif k == 'ruler':
        c.rr(20, 140, 380, 260, 14, (120, 200, 240), OL, 6)
        for i in range(15):
            x = 45 + i * 22.5
            c.ln([(x, 140), (x, 140 + (40 if i % 5 == 0 else 22))], OL, 4)
        if withface: face(c, 200, 205, blink, 15, 32, 18, cheek=False)
    elif k == 'eraser':
        c.poly([(60, 170), (300, 120), (360, 160), (360, 300), (120, 350), (60, 310)], (255, 160, 185), OL, 6)
        c.poly([(60, 170), (300, 120), (360, 160), (120, 210)], (255, 200, 215), OL, 5)
        c.poly([(120, 210), (360, 160), (360, 300), (120, 350)], (90, 160, 235), OL, 5)
        c.ln([(120, 210), (120, 350)], OL, 5)
        if withface: face(c, 240, 260, blink, 15, 30, 18, cheek=False)
    elif k == 'bag':
        c.arc(200, 110, 70, 180, 360, OL, 18); c.arc(200, 110, 70, 180, 360, (230, 70, 70), 10)
        c.rr(50, 100, 350, 385, 50, (230, 70, 70), OL, 6)
        c.rr(50, 100, 350, 210, 50, (200, 50, 55), OL, 6)
        c.rr(180, 190, 220, 230, 8, (255, 205, 50), OL, 4)
        c.rr(100, 290, 300, 365, 20, (250, 120, 110), OL, 5)
        if withface: face(c, 200, 255, blink, 17, 38, 20)
    elif k == 'scissors':
        c.poly([(200, 230), (330, 40), (350, 55), (215, 245)], (200, 205, 215), OL, 5)
        c.poly([(200, 230), (70, 40), (50, 55), (185, 245)], (220, 225, 235), OL, 5)
        c.el(200, 238, 12, 12, (150, 150, 160), OL, 3)
        for (x, cc) in [(130, (60, 140, 235)), (270, (60, 140, 235))]:
            c.el(x, 315, 70, 60, cc, OL, 6)
            c.el(x, 318, 36, 30, (255, 250, 240), OL, 4)
        if withface:
            eyes(c, [(115, 318), (255, 318)], 14, blink)
            c.arc(200, 272, 18, 25, 155, OL, 5)
    elif k == 'crayon':
        for i, cc in enumerate(CRAY[:4]):
            x = 70 + i * 70
            c.rr(x, 90 - (i % 2) * 20, x + 58, 140, 6, cc, OL, 4)
            c.poly([(x + 6, 90 - (i % 2) * 20), (x + 52, 90 - (i % 2) * 20), (x + 29, 40 - (i % 2) * 20)], cc, OL, 4)
        c.rr(40, 130, 360, 380, 26, (255, 205, 50), OL, 6)
        c.rr(40, 300, 360, 330, 2, (240, 120, 40), None)
        c.rr(40, 130, 360, 380, 26, None, OL, 6)
        if withface: face(c, 200, 225, blink)
    elif k == 'notebook':
        c.rr(60, 40, 345, 380, 18, (90, 180, 110), OL, 6)
        c.rr(80, 40, 100, 380, 2, (60, 140, 80), None)
        c.rr(130, 80, 315, 150, 12, (255, 250, 235), OL, 4)
        for i in range(3):
            c.ln([(150, 100 + i * 18), (295, 100 + i * 18)], (150, 170, 220), 3)
        c.rr(60, 40, 345, 380, 18, None, OL, 6)
        if withface: face(c, 215, 255, blink, 18, 38, 22)
    elif k == 'sharpener':
        c.rr(80, 120, 330, 330, 30, (170, 110, 225), OL, 6)
        c.el(205, 140, 60, 18, shade((170, 110, 225), 0.7), OL, 4)
        c.el(205, 140, 22, 7, OL, None)
        c.rr(90, 300, 320, 330, 10, shade((170, 110, 225), 0.8), None)
        c.rr(80, 120, 330, 330, 30, None, OL, 6)
        c.ln([(270, 175), (300, 300)], (210, 210, 220), 10)
        if withface: face(c, 190, 220, blink, 17, 36, 20)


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
    F('pencil', 'BẠN BÚT CHÌ', 'bạn Bút Chì', 'dùng để viết và vẽ', 'VIẾT VÀ VẼ!', (240, 170, 20), 'LỚP HỌC', (240, 120, 60), 1.1,
      'Bíp bíp! Đến trường rồi!', 'Ai dài dài có đầu nhọn kia nhỉ?',
      'Bạn Bút Chì dùng để viết và vẽ. Vẽ nào: một ngôi sao, hai ngôi sao, ba ngôi sao!',
      'Cầm bút chì cẩn thận, đừng chọc vào bạn nhé!', 'Tạm biệt! Hẹn gặp lại!'),
    F('ruler', 'BẠN THƯỚC KẺ', 'bạn Thước Kẻ', 'giúp kẻ đường thẳng', 'KẺ THẲNG TẮP!', (60, 160, 230), 'BÀN HỌC', (90, 160, 230), 0.95,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai dài thẳng có nhiều vạch kia?',
      'Bạn Thước Kẻ giúp kẻ đường thẳng: một đường, hai đường, ba đường!',
      'Thước dùng để kẻ, không dùng để đánh bạn nhé!', 'Thẳng tắp! Hẹn gặp lại!'),
    F('eraser', 'BẠN CỤC TẨY', 'bạn Cục Tẩy', 'giúp xóa chỗ viết sai', 'XÓA CHỖ SAI!', (240, 100, 140), 'GÓC HỌC TẬP', (240, 120, 160), 1.16,
      'Bíp bíp! Ồ, góc học tập xinh quá!', 'Ai nhỏ xíu màu hồng màu xanh kia?',
      'Bạn Cục Tẩy giúp xóa chỗ viết sai. Xóa nào: một, hai, ba! Sạch rồi!',
      'Viết sai không sao, mình sửa lại là được!', 'Tạm biệt! Hẹn gặp lại!'),
    F('bag', 'BẠN CẶP SÁCH', 'bạn Cặp Sách', 'đựng sách vở đi học', 'ĐỰNG SÁCH VỞ!', (225, 60, 60), 'CỔNG TRƯỜNG', (225, 70, 70), 0.9,
      'Bíp bíp! Đến cổng trường rồi!', 'Ai có quai đeo màu đỏ kia nhỉ?',
      'Bạn Cặp Sách đựng sách vở. Cất vào nào: một quyển, hai quyển, ba quyển!',
      'Tối trước, bé tự xếp cặp sách nhé!', 'Đi học thôi! Hẹn gặp lại!'),
    F('scissors', 'BẠN CÁI KÉO', 'bạn Cái Kéo', 'dùng để cắt giấy', 'CẮT GIẤY!', (60, 130, 230), 'LỚP THỦ CÔNG', (70, 140, 230), 1.02,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai có hai cái vòng tròn kia?',
      'Bạn Cái Kéo cắt giấy thủ công: một trái tim, hai trái tim, ba trái tim!',
      'Dùng kéo phải có người lớn bên cạnh, không chạy khi cầm kéo nhé!', 'Xoẹt xoẹt! Hẹn gặp lại!'),
    F('crayon', 'BẠN BÚT MÀU', 'bạn Bút Màu', 'giúp tô màu thật đẹp', 'TÔ MÀU ĐẸP!', (240, 170, 20), 'LỚP VẼ', (250, 190, 50), 1.12,
      'Bíp bíp! Ồ, lớp vẽ nhiều màu quá!', 'Ai có nhiều cây bút đủ màu kia?',
      'Bạn Bút Màu giúp tô màu: màu đỏ, màu xanh, màu vàng!',
      'Tô xong, bé cất bút màu vào hộp nhé!', 'Tạm biệt! Hẹn gặp lại!'),
    F('notebook', 'BẠN QUYỂN VỞ', 'bạn Quyển Vở', 'để bé viết bài', 'VIẾT BÀI!', (70, 160, 90), 'THƯ VIỆN', (80, 170, 100), 0.98,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai có bìa xanh và nhãn trắng kia?',
      'Bạn Quyển Vở để bé viết bài. Viết chữ nào: chữ a, chữ ă, chữ â!',
      'Giữ vở sạch sẽ, không xé giấy nhé!', 'Tạm biệt! Hẹn gặp lại!'),
    F('sharpener', 'BẠN GỌT BÚT CHÌ', 'bạn Gọt Bút Chì', 'giúp bút chì nhọn lại', 'GỌT BÚT NHỌN!', (160, 100, 220), 'PHÒNG HỌC', (160, 100, 220), 1.06,
      'Bíp bíp! Ồ, phòng học đây rồi!', 'Ai nhỏ xíu màu tím có cái lỗ kia?',
      'Bạn Gọt Bút Chì gọt bút cho nhọn: một cây, hai cây, ba cây bút!',
      'Gọt bút xong, bé bỏ vỏ bút vào thùng rác nhé!', 'Xoay xoay! Hẹn gặp lại!'),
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
    if name == 'star':
        c.poly(star_pts(80, 84, 66), (255, 205, 50), OL, 5)
    elif name == 'line':
        c.ln([(15, 80), (145, 80)], OL, 12); c.ln([(15, 80), (145, 80)], (60, 160, 230), 6)
    elif name == 'spark':
        c.poly(star_pts(80, 80, 60, n=4, inner=0.3), (255, 255, 255), OL, 4)
    elif name.startswith('book'):
        cc = [(230, 60, 70), (70, 160, 240), (90, 190, 90)][int(name[4:])]
        c.rr(25, 25, 135, 140, 8, cc, OL, 5)
        c.rr(40, 25, 50, 140, 2, shade(cc, 0.7), None)
        c.rr(25, 25, 135, 140, 8, None, OL, 5)
    elif name == 'heart':
        c.el(55, 65, 35, 35, (240, 80, 110), None); c.el(105, 65, 35, 35, (240, 80, 110), None)
        c.poly([(22, 75), (138, 75), (80, 140)], (240, 80, 110), None)
        c.arc(55, 65, 35, 140, 320, OL, 5); c.arc(105, 65, 35, 220, 40, OL, 5)
        c.ln([(25, 82), (80, 140), (135, 82)], OL, 5)
    elif name.startswith('blob'):
        cc = CRAY[int(name[4:])]
        c.el(80, 80, 65, 55, cc, OL, 5)
        c.el(55, 60, 14, 10, (255, 255, 255), None)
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
SAY = {'pencil': ('VIẾT VÀ VẼ!', 'CẨN THẬN NHÉ!'), 'ruler': ('THẲNG TẮP!', 'ĐỂ KẺ THÔI!'), 'eraser': ('XÓA XÓA!', 'SẠCH RỒI!'),
       'bag': ('ĐI HỌC THÔI!', 'TỰ XẾP CẶP!'), 'scissors': ('XOẸT XOẸT!', 'CÓ NGƯỜI LỚN!'), 'crayon': ('ĐỦ MÀU!', 'ĐẸP QUÁ!'),
       'notebook': ('A Ă Â!', 'VỞ SẠCH ĐẸP!'), 'sharpener': ('XOAY XOAY!', 'NHỌN RỒI!')}


def letter(s, col):
    key = ('L', s)
    if key not in _items:
        _items[key] = text_img(s, 150, col, OL, 12)
    return _items[key]


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    if kind == 'pencil': imgs = [C.fit_img(item('star'), 170, 170)] * 3
    elif kind == 'ruler': imgs = [C.fit_img(item('line'), 170, 170)] * 3
    elif kind == 'eraser': imgs = [C.fit_img(item('spark'), 150, 150)] * 3
    elif kind == 'bag': imgs = [C.fit_img(item('book%d' % i), 170, 170) for i in range(3)]
    elif kind == 'scissors': imgs = [C.fit_img(item('heart'), 170, 170)] * 3
    elif kind == 'crayon': imgs = [C.fit_img(item('blob%d' % i), 170, 170) for i in (0, 1, 3)]
    elif kind == 'notebook': imgs = [letter(s, cc) for s, cc in (('a', (235, 60, 60)), ('ă', (60, 140, 235)), ('â', (80, 185, 80)))]
    else: imgs = [mini('pencil', 170, cc, False) for cc in ((255, 200, 40), (235, 60, 60), (80, 185, 80))]
    count_imgs(frame, ta, imgs)
    a, b = SAY[kind]
    snd_text(frame, a, 1500, 300, ta, 6.3, (255, 215, 60))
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
    teaser='TẬP 24: BÉ HỌC ĐỒ DÙNG HỌC TẬP!', title1='BÉ HỌC', title2='ĐỒ DÙNG HỌC TẬP',
    subtitle='Cùng xe Bíp: bút chì, thước kẻ, cục tẩy, cặp sách…',
    preview_title='HÔM NAY HỌC ĐỒ DÙNG HỌC TẬP!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay mình đến trường tìm các bạn đồ dùng học tập!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Tám bạn đồ dùng học tập đang chờ bé đó!'),
                 (4.6, 'N', 'Bé học đồ dùng học tập!'), (6.2, 'N', 'Bút chì, thước kẻ, cục tẩy, cặp sách!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Đi học thật vui! Mình cùng làm quen các bạn đồ dùng học tập nhé!'),
                 (22, 'B', 'Hôm nay mình đến trường tìm các bạn đồ dùng học tập!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['wx'] + '!',
    parade_title='CÁC BẠN ĐỒ DÙNG HỌC TẬP DIỄU HÀNH!', parade_voice='Các bạn đồ dùng học tập cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['wx'] + '!',
    grid_title='TẤT CẢ CÁC BẠN ĐỒ DÙNG HỌC TẬP!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='name',
    out='/home/claude/work/B24',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('BÉ HỌC ĐỒ DÙNG HỌC TẬP', 'Bút chì • Thước kẻ • Cục tẩy • Cặp sách', 'TẬP 24', ['pencil', 'bag', 'crayon'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

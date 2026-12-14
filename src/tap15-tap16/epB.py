"""Tập 16: Bé học cảm xúc cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

CHEEK = (255, 150, 170); MOUTH = (200, 60, 80); TEAR = (120, 190, 255)


def heart_pts(x, y, s):
    pts = []
    for i in range(40):
        a = 2 * math.pi * i / 40
        hx = 16 * math.sin(a) ** 3
        hy = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
        pts.append((x + hx * s / 16, y + hy * s / 16))
    return pts


def body(c, col):
    c.el(130, 384, 46, 18, shade(col, 0.7), OL, 5)
    c.el(270, 384, 46, 18, shade(col, 0.7), OL, 5)
    c.el(40, 250, 30, 44, col, OL, 5)
    c.el(360, 250, 30, 44, col, OL, 5)
    c.el(200, 215, 165, 160, col, OL, 6)
    c.el(150, 130, 40, 22, shade(col, 1.15), None)


def cheeks(c):
    c.el(118, 250, 24, 13, CHEEK, None); c.el(282, 250, 24, 13, CHEEK, None)


def draw_char(c, k, blink=0):
    E = [(160, 200), (240, 200)]
    if k == 'vui':
        body(c, (255, 210, 50)); cheeks(c)
        eyes(c, E, 24, blink)
        c.pie(200, 240, 62, 0, 180, MOUTH)
        c.arc(200, 240, 62, 0, 180, OL, 6); c.ln([(138, 240), (262, 240)], OL, 6)
        c.el(200, 280, 26, 12, (255, 140, 150), None)
    elif k == 'buon':
        body(c, (100, 160, 235))
        eyes(c, [(160, 205), (240, 205)], 22, blink)
        c.ln([(132, 166), (180, 156)], OL, 6); c.ln([(268, 166), (220, 156)], OL, 6)
        c.arc(200, 300, 42, 210, 330, OL, 7)
        c.el(140, 250, 12, 18, TEAR, OL, 3)
    elif k == 'gian':
        body(c, (240, 80, 70))
        eyes(c, [(160, 210), (240, 210)], 21, blink)
        c.ln([(128, 160), (185, 186)], OL, 10); c.ln([(272, 160), (215, 186)], OL, 10)
        c.rr(160, 262, 240, 286, 10, (255, 255, 255), OL, 5)
        c.ln([(180, 264), (180, 284)], OL, 3); c.ln([(200, 264), (200, 284)], OL, 3); c.ln([(220, 264), (220, 284)], OL, 3)
    elif k == 'so':
        body(c, (165, 120, 225))
        eyes(c, [(160, 195), (240, 195)], 28, blink)
        c.ln([(140, 270), (160, 258), (180, 272), (200, 258), (220, 272), (240, 258), (260, 270)], OL, 6)
        c.el(310, 150, 12, 18, TEAR, OL, 3)
    elif k == 'ngac':
        body(c, (255, 150, 50))
        eyes(c, [(160, 195), (240, 195)], 28, blink)
        c.arc(160, 160, 32, 210, 330, OL, 6); c.arc(240, 160, 32, 210, 330, OL, 6)
        c.el(200, 275, 28, 36, MOUTH, OL, 6)
    elif k == 'yeu':
        body(c, (255, 130, 180)); cheeks(c)
        for (x, y) in E:
            c.poly(heart_pts(x, y + 4, 30), (230, 40, 80), OL, 4)
        c.arc(200, 236, 46, 25, 155, OL, 7)
    elif k == 'binh':
        body(c, (90, 195, 120)); cheeks(c)
        for (x, y) in E:
            c.arc(x, y + 6, 22, 200, 340, OL, 6)
        c.arc(200, 236, 36, 30, 150, OL, 6)
        c.poly([(300, 70), (330, 40), (360, 70), (330, 100)], (180, 240, 190), OL, 4)
    elif k == 'tuhao':
        body(c, (70, 190, 220)); cheeks(c)
        c.poly([(140, 92), (150, 40), (180, 70), (200, 30), (220, 70), (250, 40), (260, 92)], (255, 210, 50), OL, 5)
        for (x, y) in E:
            c.arc(x, y + 14, 22, 200, 340, OL, 7)
        c.pie(200, 238, 52, 0, 180, MOUTH)
        c.arc(200, 238, 52, 0, 180, OL, 6); c.ln([(148, 238), (252, 238)], OL, 6)


def make_char(k):
    def builder():
        def d(c, blink, light):
            draw_char(c, k, blink)
        return 400, 400, [], d
    return builder


def F(kind, name, short, emo, tag, rgb, land, roof, pitch, l0, l1, act, fl, bye):
    return dict(kind=kind, name=name, short=short, emo=emo, tag=tag, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l1, act=act, fl=fl, bye=bye)


FRIENDS = [
    F('vui', 'BẠN VUI VẺ', 'bạn Vui Vẻ', 'vui', 'VUI', (235, 175, 10), 'SÂN CHƠI', (255, 190, 40), 1.14,
      'Bíp bíp! Sân chơi đông vui quá!', 'Ơ, ai đang cười tươi thế kia?',
      'Khi vui, bé cười thật tươi: ha ha ha! Bé vỗ tay: một, hai, ba!',
      'Tớ vui quá! Mình cùng cười nào!', 'Ha ha! Tạm biệt! Hẹn gặp lại!'),
    F('buon', 'BẠN BUỒN', 'bạn Buồn', 'buồn', 'BUỒN', (60, 130, 220), 'CÔNG VIÊN', (90, 150, 230), 0.92,
      'Bíp bíp! Đi tiếp nào!', 'Ơ, ai đang khóc kia nhỉ?',
      'Khi buồn, bé có thể khóc, rồi tìm mẹ ôm một cái. Đỡ buồn rồi!',
      'Được ôm một cái, tớ thấy đỡ buồn rồi!', 'Cảm ơn Bíp! Tạm biệt! Hẹn gặp lại!'),
    F('gian', 'BẠN GIẬN DỮ', 'bạn Giận Dữ', 'giận', 'GIẬN', (225, 60, 50), 'NHÀ ĐỒ CHƠI', (230, 80, 70), 0.86,
      'Bíp bíp! Nhà đồ chơi đây rồi!', 'Ơ, ai đang nhăn mặt thế kia?',
      'Khi giận, bé hít thật sâu và đếm: một, hai, ba. Bình tĩnh lại nào!',
      'Hít vào, thở ra. Tớ hết giận rồi!', 'Tạm biệt! Hẹn gặp lại!'),
    F('so', 'BẠN SỢ HÃI', 'bạn Sợ Hãi', 'sợ', 'SỢ', (140, 90, 210), 'NHÀ CỦA BÉ', (150, 110, 220), 1.06,
      'Bíp bíp! Trời tối rồi!', 'Ơ, ai đang run run kia nhỉ?',
      'Khi sợ, bé nắm tay bố mẹ và bật đèn lên. Hết sợ rồi!',
      'Có đèn sáng rồi, tớ không sợ nữa!', 'Tạm biệt! Hẹn gặp lại!'),
    F('ngac', 'BẠN NGẠC NHIÊN', 'bạn Ngạc Nhiên', 'ngạc nhiên', 'NGẠC NHIÊN', (245, 130, 20), 'TIỆM QUÀ', (255, 150, 50), 1.2,
      'Bíp bíp! Tiệm quà đẹp quá!', 'Ơ, ai đang há miệng tròn xoe kia?',
      'Ồ! Hộp quà mở ra! Bé ngạc nhiên quá!',
      'Ồ! Bất ngờ quá đi!', 'Ồ ồ! Tạm biệt! Hẹn gặp lại!'),
    F('yeu', 'BẠN YÊU THƯƠNG', 'bạn Yêu Thương', 'yêu thương', 'YÊU THƯƠNG', (240, 90, 150), 'NHÀ ÔNG BÀ', (240, 120, 170), 1.1,
      'Bíp bíp! Đến nhà ông bà rồi!', 'Ơ, ai có đôi mắt trái tim kia?',
      'Bé yêu thương ông bà, bố mẹ: một trái tim, hai trái tim, ba trái tim!',
      'Tớ thương các bạn nhiều lắm!', 'Thương lắm! Tạm biệt! Hẹn gặp lại!'),
    F('binh', 'BẠN BÌNH TĨNH', 'bạn Bình Tĩnh', 'bình tĩnh', 'BÌNH TĨNH', (60, 170, 90), 'VƯỜN HOA', (80, 180, 100), 0.96,
      'Bíp bíp! Vườn hoa yên tĩnh quá!', 'Ơ, ai đang nhắm mắt mỉm cười kia?',
      'Khi bình tĩnh, bé thở thật chậm và nghe nhạc nhẹ. Dễ chịu quá!',
      'Thở chậm thôi, mọi thứ đều ổn!', 'Tạm biệt! Hẹn gặp lại!'),
    F('tuhao', 'BẠN TỰ HÀO', 'bạn Tự Hào', 'tự hào', 'TỰ HÀO', (40, 160, 200), 'LỚP HỌC', (60, 170, 220), 1.0,
      'Bíp bíp! Đến lớp học rồi!', 'Ơ, ai đội vương miện vàng kia nhỉ?',
      'Bé tự xếp xong tháp gỗ. Bé thấy tự hào quá! Giỏi lắm!',
      'Tớ tự làm được rồi! Tớ tự hào lắm!', 'Giỏi lắm! Tạm biệt! Hẹn gặp lại!'),
]


def cap(s): return s[0].upper() + s[1:]


for f in FRIENDS:
    f['job'] = 'đang ' + f['emo']
    BUILDERS[f['kind']] = make_char(f['kind'])
    R.VEH[f['kind']] = Veh(f['kind'])

_mini = {}
def mini(k, sz=200):
    key = (k, sz)
    if key not in _mini:
        c = Cv(400, 400, 2); draw_char(c, k)
        im = c.img(); im = im.crop(im.getbbox())
        _mini[key] = C.fit_img(im, sz, sz)
    return _mini[key]


_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'heart':
        c.poly(heart_pts(80, 84, 60), (240, 60, 100), OL, 5)
        c.el(55, 62, 10, 7, (255, 200, 210), None)
    elif name == 'hand':
        c.el(80, 90, 44, 40, (255, 214, 170), OL, 5)
        for k in range(4):
            c.rr(44 + k * 20, 30, 60 + k * 20, 80, 8, (255, 214, 170), OL, 4)
    elif name == 'cloud':
        for (dx, dy, r) in [(0, 0, 34), (30, -14, 40), (62, 0, 34)]:
            c.el(46 + dx, 80 + dy, r * 1.15, r, (150, 160, 185), OL, 4)
        for (dx, dy, r) in [(0, 0, 34), (30, -14, 40), (62, 0, 34)]:
            c.el(46 + dx, 80 + dy, r * 1.15 - 4, r - 4, (150, 160, 185), None)
    elif name == 'sun':
        for i in range(10):
            a = math.radians(i * 36)
            c.ln([(80 + 50 * math.cos(a), 80 + 50 * math.sin(a)), (80 + 72 * math.cos(a), 80 + 72 * math.sin(a))], (255, 200, 40), 8)
        c.el(80, 80, 44, 44, (255, 215, 60), OL, 5)
        eyes(c, [(66, 74), (94, 74)], 7, 0); c.arc(80, 86, 14, 25, 155, OL, 4)
    elif name == 'drop':
        c.poly([(80, 50), (96, 90), (64, 90)], TEAR, None)
        c.el(80, 96, 18, 18, TEAR, OL, 3)
    elif name == 'steam':
        for (dx, dy, r) in [(0, 0, 30), (26, -18, 26), (50, 2, 28)]:
            c.el(55 + dx, 90 + dy, r, r, (245, 245, 250), OL, 4)
    elif name == 'lamp':
        c.poly([(40, 70), (120, 70), (100, 20), (60, 20)], (255, 220, 90), OL, 5)
        c.rr(74, 70, 86, 140, 4, (150, 110, 70), OL, 3)
        c.rr(45, 136, 115, 152, 6, (150, 110, 70), OL, 3)
    elif name == 'gift':
        c.rr(25, 65, 135, 150, 8, (240, 70, 90), OL, 5)
        c.rr(15, 45, 145, 72, 8, (255, 110, 130), OL, 5)
        c.rr(70, 45, 90, 150, 0, (255, 215, 60), None)
        c.el(62, 34, 20, 14, (255, 215, 60), OL, 4); c.el(98, 34, 20, 14, (255, 215, 60), OL, 4)
    elif name == 'teddy':
        c.el(45, 40, 18, 18, (190, 130, 80), OL, 4); c.el(115, 40, 18, 18, (190, 130, 80), OL, 4)
        c.el(80, 110, 44, 40, (190, 130, 80), OL, 5)
        c.el(80, 62, 40, 36, (190, 130, 80), OL, 5)
        eyes(c, [(66, 58), (94, 58)], 6, 0)
        c.el(80, 76, 12, 9, (240, 200, 160), OL, 3)
    elif name == 'note':
        c.el(55, 120, 22, 17, (90, 150, 240), OL, 4)
        c.ln([(75, 118), (75, 30)], OL, 6)
        c.poly([(75, 30), (120, 46), (120, 64), (75, 50)], OL, None)
    elif name == 'medal':
        c.poly([(50, 10), (75, 10), (90, 70), (70, 70)], (240, 70, 90), None)
        c.poly([(110, 10), (85, 10), (70, 70), (90, 70)], (60, 140, 230), None)
        c.el(80, 105, 44, 44, (255, 205, 40), OL, 5)
        c.poly(star_pts(80, 105, 26), (255, 240, 150), OL, 3)
    elif name.startswith('block'):
        col = [(240, 80, 80), (60, 150, 240), (255, 205, 40), (90, 190, 90)][int(name[5:])]
        c.rr(25, 40, 135, 140, 12, col, OL, 5)
        c.el(80, 90, 20, 20, (255, 255, 255), None)
    elif name == 'clap':
        c.el(80, 80, 50, 50, (255, 240, 150), None)
        c.poly(star_pts(80, 80, 60, n=8, inner=0.5), (255, 215, 60), OL, 4)
    im = c.img(); _items[name] = im
    return im


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255)):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, text_img(s, 84, col, OL, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def count_items(frame, ta, names, x0=1300, y=400, until=6.0):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((until - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 200; yy = y + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(names[k]), x, yy, p * 1.25)
        paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, yy - 130, p)


FBY = {f['kind']: f for f in FRIENDS}


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    d = ImageDraw.Draw(frame)
    top = GROUND - 400
    cx = fx + 200
    if kind == 'vui':
        count_items(frame, ta, ['clap', 'clap', 'clap'])
        R.confetti(frame, ta, n=50, seed=11)
        snd_text(frame, 'HA HA HA!', cx, top - 30, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'VUI QUÁ!', 1600, 420, ta, 8.5, (255, 255, 255))
        return True
    if kind == 'buon':
        if ta < 6:
            paste_scaled(frame, item('cloud'), cx, top - 40 + 6 * math.sin(ta * 2), 2.0)
            for k in range(8):
                p = ((ta * 1.2) + k / 8) % 1
                paste_scaled(frame, item('drop'), cx - 90 + (k * 47) % 180, top + 20 + 200 * p, 0.45 * clamp((1 - p) * 5))
        else:
            paste_scaled(frame, item('sun'), cx, top - 60, 1.6 * back_out((ta - 6) / 0.5))
            for k in range(3):
                p = ((ta * 0.4) + k / 3) % 1
                paste_scaled(frame, item('heart'), cx + 260 + 40 * k, top + 200 - 260 * p, 0.6 * clamp((1 - p) * 4))
            snd_text(frame, 'ÔM MỘT CÁI!', 1620, 420, ta, 6.2, (255, 150, 190))
        return True
    if kind == 'gian':
        if ta < 5:
            for k in range(3):
                p = ((ta * 0.9) + k / 3) % 1
                paste_scaled(frame, item('steam'), cx - 140 + 140 * k, top + 20 - 160 * p, 0.8 * clamp((1 - p) * 4))
            snd_text(frame, 'HỪ HỪ!', cx, top - 60, ta, 0.8, (255, 120, 100))
        for k in range(3):
            tk = 5.2 + 1.5 * k
            if ta >= tk:
                paste_scaled(frame, text_img(str(k + 1), 130, (255, 215, 60), OL, 12), 1350 + 190 * k, 380,
                             back_out((ta - tk) / 0.4))
        if ta > 5:
            br = 0.8 + 0.25 * math.sin((ta - 5) * 1.4)
            d.ellipse([1600 - 80 * br, 620 - 80 * br, 1600 + 80 * br, 620 + 80 * br], outline=(255, 255, 255), width=8)
            snd_text(frame, 'HÍT VÀO… THỞ RA!', 1550, 230, ta, 5.0, (150, 230, 255))
        return True
    if kind == 'so':
        lit = clamp((ta - 5.5) / 0.6)
        a = (0.6 * clamp(ta / 1.0)) * (1 - lit) * clamp((12 - ta) / 0.5)
        if a > 0:
            ov = Image.new('RGB', (W, H), (20, 20, 60))
            frame.paste(Image.blend(frame, ov, a))
        paste_scaled(frame, item('lamp'), 1650, 905, 1.8, 'bottom')
        if lit > 0:
            dd = ImageDraw.Draw(frame)
            for r in (220, 170, 120):
                pass
            R.stars_burst(frame, 1650, 640, ta - 5.5, col=(255, 240, 150))
        hx = cx + 120 + 10 * math.sin(ta * 3)
        if ta > 2:
            paste_scaled(frame, item('hand'), hx, top + 260, 1.0 * back_out((ta - 2) / 0.5))
        if ta < 5.5:
            snd_text(frame, 'RUN RUN…', cx, top - 40, ta, 0.8, (200, 180, 255))
        snd_text(frame, 'BẬT ĐÈN!', 1650, 420, ta, 5.6, (255, 230, 120))
        return True
    if kind == 'ngac':
        gx, gy = 1600, 760
        if ta < 4:
            sh = 6 * math.sin(ta * 30) if ta > 2.5 else 0
            paste_scaled(frame, item('gift'), gx + sh, gy, 2.0)
        else:
            paste_scaled(frame, item('gift'), gx, gy + 40, 2.0)
            paste_scaled(frame, item('teddy'), gx, gy - 140 * clamp((ta - 4) / 0.5), 1.8 * back_out((ta - 4) / 0.5))
            R.stars_burst(frame, gx, gy - 120, ta - 4)
            R.confetti(frame, ta - 4, n=40, seed=21)
            snd_text(frame, 'Ồ! BẤT NGỜ QUÁ!', gx - 100, 330, ta, 4.2, (255, 215, 60))
        return True
    if kind == 'yeu':
        count_items(frame, ta, ['heart', 'heart', 'heart'], until=12.5)
        for k in range(5):
            p = ((ta * 0.3) + k / 5) % 1
            paste_scaled(frame, item('heart'), cx - 160 + 80 * k, top + 60 - 220 * p, 0.35 * clamp(min(p * 6, (1 - p) * 4)))
        return True
    if kind == 'binh':
        for k in range(5):
            p = ((ta * 0.25) + k / 5) % 1
            paste_scaled(frame, item('note'), 1250 + k * 130 + 40 * math.sin(ta + k), 800 - 500 * p,
                         0.9 * clamp(min(p * 6, (1 - p) * 4)))
        br = 0.8 + 0.25 * math.sin(ta * 1.3)
        snd_text(frame, 'THỞ THẬT CHẬM…', 1550, 260, ta, 1.0, (180, 255, 200))
        snd_text(frame, 'DỄ CHỊU QUÁ!', 1550, 260, ta, 7.0, (255, 255, 255))
        return True
    if kind == 'tuhao':
        bx, by = 1600, 900
        for k in range(4):
            tk = 0.8 + 1.1 * k
            if ta < tk: continue
            p = clamp((ta - tk) / 0.5)
            y = by - 100 * k - 260 * (1 - ease_out(p))
            paste_scaled(frame, item('block%d' % k), bx, y, 1.0, 'bottom')
        if ta > 5.5:
            paste_scaled(frame, item('medal'), cx, top - 40, 1.4 * back_out((ta - 5.5) / 0.5))
            R.stars_burst(frame, bx, 600, ta - 5.5)
            snd_text(frame, 'GIỎI LẮM!', 1500, 300, ta, 5.6, (255, 215, 60))
        return True
    return False


def quiz_icon(o):
    return mini(o['kind'], 200)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'BẠN NÀO ĐANG', f['tag'] + '?', ORANGE


def quiz_voice(f):
    return ('Đố các bạn: bạn nào đang ' + f['emo'] + '?',
            'Đúng rồi! ' + cap(f['short']) + ' đang ' + f['emo'] + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=False, quiz_voice=quiz_voice,
    teaser='TẬP 16: BÉ HỌC CẢM XÚC!', title1='BÉ HỌC', title2='CẢM XÚC',
    subtitle='Cùng xe Bíp: vui, buồn, giận, sợ và yêu thương',
    preview_title='HÔM NAY HỌC CẢM XÚC!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay mình học về cảm xúc. Đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Tám người bạn cảm xúc đang chờ bé đó!'),
                 (4.6, 'N', 'Bé học cảm xúc!'), (5.9, 'N', 'Cùng xe Bíp: vui, buồn, giận, sợ và yêu thương!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay mình gặp bạn Vui Vẻ, bạn Buồn, bạn Giận Dữ và nhiều bạn nữa!'),
                 (22, 'B', 'Hôm nay mình học về cảm xúc. Đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' đang ' + f['emo'] + '!',
    parade_title='CÁC BẠN CẢM XÚC DIỄU HÀNH!', parade_voice='Các bạn cảm xúc cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' đang ' + f['emo'] + '!',
    grid_title='MỖI CẢM XÚC ĐỀU LÀ BẠN!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/B16',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('BÉ HỌC CẢM XÚC', 'Vui • Buồn • Giận • Sợ • Yêu thương', 'TẬP 16', ['vui', 'buon', 'yeu'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

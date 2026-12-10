"""Tập 8: Bé học hình khối cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

CYAN = (60, 190, 205); TEAL = (40, 160, 150); CREAM = (255, 245, 225)


def heart_pts(cx, cy, s):
    pts = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        pts.append((cx + x * s / 16, cy - y * s / 16 - s * 0.1))
    return pts


def shape(c, k, cx, cy, s, col, w=6):
    if k == 'circle': c.el(cx, cy, s, s, col, OL, w)
    elif k == 'square': c.rr(cx - s * 0.9, cy - s * 0.9, cx + s * 0.9, cy + s * 0.9, s * 0.08, col, OL, w)
    elif k == 'tri': c.poly([(cx, cy - s * 1.05), (cx + s * 1.08, cy + s * 0.85), (cx - s * 1.08, cy + s * 0.85)], col, OL, w)
    elif k == 'rect': c.rr(cx - s * 0.62, cy - s * 1.02, cx + s * 0.62, cy + s * 1.02, s * 0.07, col, OL, w)
    elif k == 'star': c.poly(star_pts(cx, cy + s * 0.08, s * 1.12, inner=0.5), col, OL, w)
    elif k == 'heart': c.poly(heart_pts(cx, cy + s * 0.1, s * 1.05), col, OL, w)
    elif k == 'oval': c.el(cx, cy, s * 0.72, s * 1.02, col, OL, w)
    elif k == 'diamond': c.poly([(cx, cy - s * 1.1), (cx + s * 0.82, cy), (cx, cy + s * 1.1), (cx - s * 0.82, cy)], col, OL, w)


EYE_DY = dict(circle=-20, square=-20, tri=25, rect=-30, star=5, heart=-15, oval=-25, diamond=-5)


def make_char(k, col):
    def builder():
        def d(c, blink, light):
            cx, cy, s = 170, 168, 150
            c.el(cx - 52, 346, 36, 15, shade(col, 0.6), OL, 4)
            c.el(cx + 52, 346, 36, 15, shade(col, 0.6), OL, 4)
            c.ln([(cx - 52, 300), (cx - 52, 336)], OL, 7); c.ln([(cx + 52, 300), (cx + 52, 336)], OL, 7)
            shape(c, k, cx, cy, s, col)
            ey = cy + EYE_DY[k]
            c.el(cx - 50, ey + 36, 14, 9, (255, 150, 170), None)
            c.el(cx + 50, ey + 36, 14, 9, (255, 150, 170), None)
            eyes(c, [(cx - 26, ey), (cx + 26, ey)], 17, blink)
            c.arc(cx, ey + 18, 18, 25, 155, OL, 5)
        return 340, 362, [], d
    return builder


FRIENDS = [
    dict(kind='circle', name='HÌNH TRÒN', short='hình tròn', rgb=RED, tag='KHÔNG CÓ GÓC', say='không có góc nào',
         land='CÔNG VIÊN', roof=(60, 150, 70), pitch=1.12,
         l0='Bíp bíp! Đi tìm bạn hình khối nào!', l1='Ơ, ai tròn xoe thế kia?',
         act='Hình tròn có ở khắp nơi: mặt trời, quả bóng, bánh xe!',
         fl='Tớ không có góc nào, tớ lăn được đó!', bye='Tớ lăn đi đây! Hẹn gặp lại!',
         ex=[('sun', 'MẶT TRỜI'), ('ball', 'QUẢ BÓNG'), ('wheel', 'BÁNH XE')]),
    dict(kind='square', name='HÌNH VUÔNG', short='hình vuông', rgb=BLUE, tag='4 CẠNH BẰNG NHAU', say='bốn cạnh bằng nhau',
         land='TIỆM QUÀ', roof=BLUE, pitch=0.92,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai vuông vức thế kia nhỉ?',
         act='Hình vuông đây: hộp quà, cửa sổ, viên xúc xắc!',
         fl='Tớ có bốn cạnh dài bằng nhau!', bye='Tớ đi đây! Hẹn gặp lại!',
         ex=[('gift', 'HỘP QUÀ'), ('window', 'CỬA SỔ'), ('dice', 'XÚC XẮC')]),
    dict(kind='tri', name='HÌNH TAM GIÁC', short='hình tam giác', rgb=GREEN, tag='3 CẠNH, 3 GÓC', say='ba cạnh, ba góc',
         land='LÀNG QUÊ', roof=(215, 85, 70), pitch=1.04,
         l0='Bíp bíp! Đường đẹp quá!', l1='Ơ, ai nhọn nhọn đằng kia?',
         act='Hình tam giác đây: mái nhà, nón lá, miếng dưa hấu!',
         fl='Tớ có ba cạnh và ba góc!', bye='Tớ đi chơi đây! Hẹn gặp lại!',
         ex=[('roof', 'MÁI NHÀ'), ('hat', 'NÓN LÁ'), ('melon', 'DƯA HẤU')]),
    dict(kind='rect', name='HÌNH CHỮ NHẬT', short='hình chữ nhật', rgb=PURPLE, tag='2 CẠNH DÀI, 2 CẠNH NGẮN',
         say='hai cạnh dài, hai cạnh ngắn', land='THƯ VIỆN', roof=PURPLE, pitch=0.86,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai cao cao thế kia nhỉ?',
         act='Hình chữ nhật đây: cánh cửa, quyển sách, cái tivi!',
         fl='Tớ có hai cạnh dài và hai cạnh ngắn!', bye='Tớ đi đọc sách đây! Hẹn gặp lại!',
         ex=[('door', 'CÁNH CỬA'), ('book', 'QUYỂN SÁCH'), ('tv', 'CÁI TIVI')]),
    dict(kind='star', name='HÌNH NGÔI SAO', short='hình ngôi sao', rgb=YELLOW, tag='5 CÁNH', say='năm cánh',
         land='NHÀ THIẾU NHI', roof=(240, 150, 40), pitch=1.18,
         l0='Bíp bíp! Mình đi tiếp thôi!', l1='Ơ, ai lấp lánh thế kia?',
         act='Hình ngôi sao đây: ngôi sao, sao biển, miếng khế!',
         fl='Tớ có năm cánh, lấp lánh lấp lánh!', bye='Tớ bay lên trời đây! Hẹn gặp lại!',
         ex=[('starx', 'NGÔI SAO'), ('starfish', 'SAO BIỂN'), ('khe', 'MIẾNG KHẾ')]),
    dict(kind='heart', name='HÌNH TRÁI TIM', short='hình trái tim', rgb=PINK, tag='YÊU THƯƠNG', say='yêu thương',
         land='TIỆM BÁNH', roof=(255, 110, 170), pitch=1.08,
         l0='Bíp bíp! Vui quá đi!', l1='Ai dễ thương thế kia nhỉ?',
         act='Hình trái tim đây: bóng bay, bánh quy, tấm thiệp!',
         fl='Trái tim là để yêu thương mọi người!', bye='Tớ đi tặng quà đây! Hẹn gặp lại!',
         ex=[('hballoon', 'BÓNG BAY'), ('cookie', 'BÁNH QUY'), ('card', 'TẤM THIỆP')]),
    dict(kind='oval', name='HÌNH BẦU DỤC', short='hình bầu dục', rgb=ORANGE, tag='GIỐNG QUẢ TRỨNG', say='giống quả trứng',
         land='CHỢ QUÊ', roof=(150, 98, 55), pitch=0.97,
         l0='Bíp bíp! Đến chợ rồi!', l1='Ơ, ai giống quả trứng thế kia?',
         act='Hình bầu dục đây: quả trứng, quả dưa hấu, cái gương!',
         fl='Tớ giống hình tròn nhưng dài hơn một chút!', bye='Tớ đi chợ đây! Hẹn gặp lại!',
         ex=[('egg', 'QUẢ TRỨNG'), ('wmelon', 'DƯA HẤU'), ('mirror', 'CÁI GƯƠNG')]),
    dict(kind='diamond', name='HÌNH THOI', short='hình thoi', rgb=CYAN, tag='GIỐNG CON DIỀU', say='giống con diều',
         land='BÃI THẢ DIỀU', roof=(60, 150, 200), pitch=0.9,
         l0='Bíp bíp! Gió mát quá!', l1='Ai có bốn góc nghiêng nghiêng thế?',
         act='Hình thoi đây: con diều, viên đá quý, biển báo!',
         fl='Con diều hình thoi bay cao lắm đó!', bye='Tớ đi thả diều đây! Hẹn gặp lại!',
         ex=[('kite', 'CON DIỀU'), ('gem', 'ĐÁ QUÝ'), ('sign', 'BIỂN BÁO')]),
]

for f in FRIENDS:
    BUILDERS[f['kind']] = make_char(f['kind'], f['rgb'])
    R.VEH[f['kind']] = Veh(f['kind'])


# ---------------- example icons ----------------
def icon(name):
    c = Cv(240, 240, 2)
    cx, cy = 120, 120
    if name == 'sun':
        for i in range(12):
            a = math.radians(i * 30)
            c.poly([(cx + 70 * math.cos(a - 0.15), cy + 70 * math.sin(a - 0.15)), (cx + 112 * math.cos(a), cy + 112 * math.sin(a)),
                    (cx + 70 * math.cos(a + 0.15), cy + 70 * math.sin(a + 0.15))], (255, 190, 40), OL, 3)
        c.el(cx, cy, 72, 72, YELLOW, OL, 5)
    elif name == 'ball':
        c.el(cx, cy, 95, 95, (255, 255, 255), OL, 5)
        c.pie(cx, cy, 92, 200, 260, RED); c.pie(cx, cy, 92, 320, 20, BLUE); c.pie(cx, cy, 92, 80, 140, YELLOW)
        c.el(cx, cy, 95, 95, None, OL, 5)
        c.el(cx, cy, 16, 16, (255, 255, 255), OL, 3)
    elif name == 'wheel':
        im = wheel_frames(38)[0]
        return im.resize((200, 200), Image.LANCZOS)
    elif name == 'gift':
        c.rr(30, 50, 210, 220, 8, RED, OL, 5)
        c.rr(105, 50, 135, 220, 0, YELLOW, OL, 3); c.rr(30, 115, 210, 145, 0, YELLOW, OL, 3)
        c.el(95, 38, 28, 16, YELLOW, OL, 4); c.el(145, 38, 28, 16, YELLOW, OL, 4)
    elif name == 'window':
        c.rr(25, 25, 215, 215, 8, (150, 98, 55), OL, 5)
        c.rr(45, 45, 195, 195, 4, GLASS, OL, 4)
        c.ln([(120, 45), (120, 195)], (150, 98, 55), 12); c.ln([(45, 120), (195, 120)], (150, 98, 55), 12)
    elif name == 'dice':
        c.rr(30, 30, 210, 210, 28, (255, 255, 255), OL, 5)
        for (x, y) in [(75, 75), (165, 75), (120, 120), (75, 165), (165, 165)]:
            c.el(x, y, 15, 15, RED, None)
    elif name == 'roof':
        c.rr(55, 120, 185, 225, 4, (255, 225, 150), OL, 5)
        c.poly([(120, 20), (225, 125), (15, 125)], RED, OL, 5)
        c.rr(100, 160, 140, 225, 4, (150, 98, 55), OL, 4)
    elif name == 'hat':
        c.poly([(120, 40), (232, 170), (8, 170)], (240, 215, 150), OL, 5)
        for k in range(1, 4):
            c.ln([(120 - 28 * k, 40 + 32 * k), (120 + 28 * k, 40 + 32 * k)], (200, 170, 100), 3)
        c.arc(120, 168, 60, 20, 160, RED, 5)
    elif name == 'melon':
        c.poly([(120, 30), (215, 200), (25, 200)], (240, 70, 80), OL, 5)
        c.poly([(25, 200), (215, 200), (205, 222), (35, 222)], GREEN, OL, 5)
        for (x, y) in [(120, 100), (95, 150), (145, 150), (120, 170)]:
            c.el(x, y, 6, 9, OL, None)
    elif name == 'door':
        c.rr(60, 15, 180, 228, 8, (170, 105, 55), OL, 5)
        c.rr(80, 40, 160, 110, 6, shade((170, 105, 55), 0.85), OL, 3)
        c.rr(80, 130, 160, 205, 6, shade((170, 105, 55), 0.85), OL, 3)
        c.el(150, 125, 9, 9, YELLOW, OL, 3)
    elif name == 'book':
        c.rr(40, 25, 200, 220, 8, BLUE, OL, 5)
        c.rr(40, 25, 66, 220, 4, shade(BLUE, 0.7), OL, 4)
        c.rr(90, 70, 180, 110, 6, (255, 255, 255), OL, 3)
    elif name == 'tv':
        c.ln([(120, 60), (80, 15)], OL, 5); c.ln([(120, 60), (160, 15)], OL, 5)
        c.rr(15, 60, 225, 205, 16, (90, 90, 100), OL, 5)
        c.rr(35, 78, 185, 188, 10, GLASS, OL, 4)
        c.el(205, 100, 8, 8, RED, None); c.el(205, 130, 8, 8, YELLOW, None)
    elif name == 'starx':
        c.poly(star_pts(cx, cy + 8, 110, inner=0.48), YELLOW, OL, 5)
    elif name == 'starfish':
        c.poly(star_pts(cx, cy + 8, 108, inner=0.42), (255, 140, 90), OL, 5)
        for i in range(5):
            a = math.radians(-90 + i * 72)
            for r in (30, 55, 78):
                c.el(cx + r * math.cos(a), cy + 8 + r * math.sin(a), 6, 6, (255, 220, 190), None)
    elif name == 'khe':
        c.poly(star_pts(cx, cy + 8, 108, inner=0.55), (200, 220, 70), OL, 5)
        c.poly(star_pts(cx, cy + 8, 70, inner=0.55), (240, 245, 150), None)
        c.poly(star_pts(cx, cy + 8, 22, inner=0.5), (150, 170, 50), None)
    elif name == 'hballoon':
        c.ln([(120, 175), (110, 235)], (90, 80, 100), 4)
        c.poly(heart_pts(cx, cy - 20, 100), RED, OL, 5)
        c.el(85, 70, 14, 10, (255, 200, 200), None)
    elif name == 'cookie':
        c.poly(heart_pts(cx, cy, 108), (205, 150, 90), OL, 5)
        c.poly(heart_pts(cx, cy, 80), (255, 170, 200), None)
        for (x, y) in [(95, 95), (140, 90), (120, 135), (90, 125), (150, 125)]:
            c.el(x, y, 5, 5, (255, 255, 255), None)
    elif name == 'card':
        c.rr(35, 25, 205, 215, 14, (255, 250, 240), OL, 5)
        c.poly(heart_pts(cx, cy, 70), PINK, OL, 4)
    elif name == 'egg':
        c.el(cx, cy + 8, 72, 100, (255, 248, 230), OL, 5)
    elif name == 'wmelon':
        c.el(cx, cy, 110, 78, (70, 170, 70), OL, 5)
        for k in range(-2, 3):
            c.arc(cx + k * 40, cy, 75, 250, 290, (35, 110, 45), 8)
    elif name == 'mirror':
        c.rr(108, 170, 132, 235, 8, (150, 98, 55), OL, 4)
        c.el(cx, 95, 75, 92, (240, 180, 70), OL, 5)
        c.el(cx, 95, 58, 74, GLASS, OL, 3)
        c.el(100, 70, 12, 22, (255, 255, 255), None)
    elif name == 'kite':
        c.ln([(120, 200), (90, 235), (130, 238)], OL, 3)
        c.poly([(120, 10), (195, 95), (120, 205), (45, 95)], RED, OL, 5)
        c.poly([(120, 10), (195, 95), (120, 95)], YELLOW, None)
        c.poly([(120, 95), (120, 205), (45, 95)], YELLOW, None)
        c.poly([(120, 10), (195, 95), (120, 205), (45, 95)], None, OL, 5)
        c.ln([(120, 10), (120, 205)], OL, 3); c.ln([(45, 95), (195, 95)], OL, 3)
    elif name == 'gem':
        c.poly([(120, 15), (210, 120), (120, 225), (30, 120)], (120, 220, 240), OL, 5)
        c.poly([(120, 15), (160, 120), (120, 225), (80, 120)], (180, 240, 255), OL, 3)
    elif name == 'sign':
        c.ln([(120, 150), (120, 235)], (120, 120, 130), 10)
        c.poly([(120, 10), (218, 110), (120, 210), (22, 110)], YELLOW, OL, 6)
        c.poly([(120, 32), (196, 110), (120, 188), (44, 110)], None, OL, 5)
        c.rr(112, 70, 128, 125, 4, OL, None); c.el(120, 145, 9, 9, OL, None)
    return c.img()


_ic = {}
def icon_card(name, label):
    if name not in _ic:
        im = icon(name).resize((210, 210), Image.LANCZOS)
        t = text_img(label, 44, (255, 255, 255), OL, 6)
        out = Image.new('RGBA', (max(260, t.width + 10), 280), (0, 0, 0, 0))
        out.paste(im, ((out.width - 210) // 2, 0), im)
        out.paste(t, ((out.width - t.width) // 2, 215), t)
        _ic[name] = out
    return _ic[name]


_mini = {}
def mini(k, col):
    if k not in _mini:
        c = Cv(120, 120, 2); shape(c, k, 60, 60, 46, col, 4); _mini[k] = c.img()
    return _mini[k]


FBY = {f['kind']: f for f in FRIENDS}


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    f = FBY[kind]
    v = R.VEH[kind]; top = GROUND - v.Hh
    if ta < 6.6:
        for j, (nm, lab) in enumerate(f['ex']):
            tk = 1.8 + 1.1 * j
            if ta < tk: continue
            sc = back_out((ta - tk) / 0.4) * (1 if ta < 6.2 else clamp((6.6 - ta) / 0.4))
            sc *= 1 + 0.05 * math.sin((ta - tk) * 6)
            paste_scaled(frame, icon_card(nm, lab), 720 + j * 330, 390, sc)
    else:
        tl = ta - 6.6
        p = back_out(tl / 0.6)
        for j in range(8):
            a = j * math.pi / 4 + tl * 1.2
            r = 250 * p
            paste_scaled(frame, mini(kind, f['rgb']), fx + 170 + r * math.cos(a), top + 175 + r * 0.75 * math.sin(a),
                         p * (1 if tl < 5 else clamp((5.4 - tl) / 0.4)))
    return True


def quiz_icon(o):
    c = Cv(220, 220, 2); shape(c, o['kind'], 110, 110, 82, o['rgb'], 5)
    return c.img()


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'ĐÂU LÀ', f['name'] + '?', f['rgb']


def quiz_voice(f):
    return 'Đố các bạn: đâu là ' + f['short'] + '?', 'Đúng rồi! Đây là ' + f['short'] + '! Các bạn giỏi quá!'


def cap(s): return s[0].upper() + s[1:]


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=False, quiz_voice=quiz_voice,
    teaser='TẬP 8: BÉ HỌC HÌNH KHỐI!', title1='BÉ HỌC', title2='HÌNH KHỐI',
    subtitle='Cùng xe Bíp tìm 8 bạn hình khối',
    preview_title='HÔM NAY BÉ HỌC HÌNH KHỐI!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ đi tìm các bạn hình khối. Đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Tám bạn hình khối đang chờ bé đó!'),
                 (4.6, 'N', 'Bé học hình khối!'), (5.9, 'N', 'Cùng xe Bíp tìm tám bạn hình khối nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay mình học hình tròn, tam giác, ngôi sao và nhiều hình nữa!'),
                 (22, 'B', 'Hôm nay tớ đi tìm các bạn hình khối. Đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ': ' + f['say'] + '!',
    parade_title='CÁC BẠN HÌNH KHỐI DIỄU HÀNH!', parade_voice='Các bạn hình khối cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ': ' + f['say'] + '!',
    grid_title='TẤT CẢ CÁC BẠN HÌNH KHỐI!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='name',
    out='/home/claude/work/B',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('BÉ HỌC HÌNH KHỐI', 'Tròn • Vuông • Tam giác • Ngôi sao • Trái tim', 'TẬP 8', ['circle', 'star', 'heart'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

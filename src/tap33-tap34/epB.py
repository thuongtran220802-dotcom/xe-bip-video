"""Tập 34: Bé học chữ cái cùng xe Bíp (A Ă Â B C D Đ E)."""
import sys, os, math, random, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

CHEEK = (255, 150, 170)
WHITE_ = (255, 255, 255)
BLK = (55, 50, 65)


def face(c, x, y, s, blink):
    eyes(c, [(x - 30 * s, y), (x + 30 * s, y)], 16 * s, blink)
    c.arc(x, y + 22 * s, 20 * s, 25, 155, OL, 6)
    c.el(x - 52 * s, y + 24 * s, 13 * s, 8 * s, CHEEK, None)
    c.el(x + 52 * s, y + 24 * s, 13 * s, 8 * s, CHEEK, None)


def mk_letter(letter, col, acc):
    def d(c, blink, light):
        # legs + shoes
        for dx in (-45, 45):
            c.rr(210 + dx - 12, 330, 210 + dx + 12, 392, 10, shade(col, 0.75), OL, 4)
            c.el(210 + dx + (9 if dx > 0 else -9), 396, 28, 13, acc, OL, 4)
        # arms waving
        for side in (-1, 1):
            sx = 210 + side * 140
            hx, hy = sx + side * 50, 150
            c.ln([(sx, 240), (hx, hy)], OL, 18); c.ln([(sx, 240), (hx, hy)], col, 10)
            c.el(hx, hy, 15, 15, col, OL, 4)
        # ears
        c.el(120, 95, 30, 30, acc, OL, 5); c.el(300, 95, 30, 30, acc, OL, 5)
        # body
        c.el(210, 225, 150, 145, col, OL, 7)
        c.el(210, 150, 62, 30, shade(col, 1.15) if False else (255, 250, 238), None)
        face(c, 210, 140, 0.62, blink)
        # belly card with letter
        c.rr(110, 190, 310, 350, 40, WHITE_, OL, 6)
        k = c.ss
        f = font(int(150 * k))
        c.d.text((210 * k, 278 * k), letter, font=f, fill=col, anchor='mm', stroke_width=int(7 * k), stroke_fill=OL)
    return 420, 410, [], d


def F(kind, letter, sayl, word, col, acc, land, roof, pitch, l0, l1, cnt, fl, bye, tip):
    name = 'CHỮ ' + letter
    return dict(kind=kind, letter=letter, sayl=sayl, word=word, name=name, short='chữ ' + letter,
                wx='có trong từ ' + word, tag=letter + ' – ' + word.upper(), rgb=col, acc=acc, land=land,
                roof=roof, pitch=pitch, l0=l0, l1=l1,
                act='Chữ ' + letter + ' có trong từ ' + word + ': ' + cnt + '!', fl=fl, bye=bye, tip=tip)


FRIENDS = [
    F('la', 'A', 'a', 'áo', (230, 60, 70), (255, 200, 60), 'TIỆM QUẦN ÁO', (230, 70, 80), 1.12,
      'Bíp bíp! Ồ, tiệm quần áo đẹp quá!', 'Ai có chữ to trên bụng kia nhỉ?',
      'một cái áo, hai cái áo, ba cái áo', 'Bé đọc theo nào: A! A! A!', 'A a a! Hẹn gặp lại!', 'A – ÁO!'),
    F('law', 'Ă', 'á', 'trăng', (240, 140, 30), (120, 90, 200), 'SÂN NHÀ', (240, 150, 40), 1.06,
      'Bíp bíp! Ồ, trời tối rồi!', 'Ai đang ngắm trăng kia nhỉ?',
      'một ông trăng, hai ông trăng, ba ông trăng', 'Chữ Ă có cái mũ cong như cái chén úp ngược đó!',
      'Ă ă ă! Hẹn gặp lại!', 'Ă – TRĂNG!'),
    F('laa', 'Â', 'ớ', 'ấm', (240, 190, 20), (230, 80, 80), 'NHÀ CỦA BÀ', (240, 190, 40), 1.0,
      'Bíp bíp! Đến nhà bà rồi!', 'Ai đang pha trà cùng bà kia nhỉ?',
      'một cái ấm, hai cái ấm, ba cái ấm', 'Chữ Â có cái mũ nhọn như mái nhà đó!',
      'Â â â! Hẹn gặp lại!', 'Â – ẤM!'),
    F('lb', 'B', 'bờ', 'bóng', (60, 170, 80), (255, 140, 30), 'SÂN BÓNG', (70, 175, 85), 0.94,
      'Bíp bíp! Ồ, sân bóng rộng quá!', 'Ai đang đá bóng kia nhỉ?',
      'một quả bóng, hai quả bóng, ba quả bóng', 'Bé đọc theo nào: Bờ! Bờ! Bóng!', 'Bờ bờ! Hẹn gặp lại!', 'B – BÓNG!'),
    F('lc', 'C', 'cờ', 'cá', (40, 140, 220), (255, 210, 60), 'HỒ CÁ', (50, 140, 220), 1.15,
      'Bíp bíp! Ra đến hồ cá rồi!', 'Ai đang cho cá ăn kia nhỉ?',
      'một con cá, hai con cá, ba con cá', 'Chữ C cong cong như mặt trăng khuyết đó!', 'Cờ cờ! Hẹn gặp lại!', 'C – CÁ!'),
    F('ld', 'D', 'dờ', 'dừa', (130, 90, 200), (110, 200, 90), 'VƯỜN DỪA', (140, 100, 210), 0.9,
      'Bíp bíp! Ồ, vườn dừa cao vút!', 'Ai đang đứng dưới cây dừa kia nhỉ?',
      'một quả dừa, hai quả dừa, ba quả dừa', 'Bé đọc theo nào: Dờ! Dờ! Dừa!', 'Dờ dờ! Hẹn gặp lại!', 'D – DỪA!'),
    F('ldd', 'Đ', 'đờ', 'đèn', (225, 70, 150), (255, 200, 60), 'PHỐ ĐÈN LỒNG', (230, 80, 150), 1.08,
      'Bíp bíp! Ồ, phố đèn lồng lung linh!', 'Ai đang treo đèn lồng kia nhỉ?',
      'một cái đèn, hai cái đèn, ba cái đèn', 'Chữ Đ giống chữ D, có thêm một gạch ngang đó!',
      'Đờ đờ! Hẹn gặp lại!', 'Đ – ĐÈN!'),
    F('le', 'E', 'e', 'xe', (30, 170, 170), (255, 140, 30), 'BÃI ĐỖ XE', (40, 170, 170), 1.02,
      'Bíp bíp! Đến bãi đỗ xe rồi!', 'Ai đứng cạnh những chiếc xe kia nhỉ?',
      'một chiếc xe, hai chiếc xe, ba chiếc xe', 'Chữ E có trong tên của Bíp: xe Bíp đó!', 'E e e! Hẹn gặp lại!', 'E – XE!'),
]
FBY = {f['kind']: f for f in FRIENDS}


def cap(s): return s[0].upper() + s[1:]


for f in FRIENDS:
    f['job'] = f['wx']
    BUILDERS[f['kind']] = (lambda L=f['letter'], c=f['rgb'], a=f['acc']: mk_letter(L, c, a))
    v = Veh(f['kind'])
    for key in list(v.spr):            # letters must never be mirrored
        if key[2] == 1: v.spr[key] = v.spr[(key[0], key[1], 0)]
    R.VEH[f['kind']] = v


_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'shirt':
        c.poly([(50, 30), (20, 55), (35, 80), (50, 70), (50, 140), (110, 140), (110, 70), (125, 80), (140, 55), (110, 30), (95, 40), (65, 40)],
               (230, 70, 80), OL, 5)
        c.el(80, 95, 7, 7, WHITE_, None); c.el(80, 118, 7, 7, WHITE_, None)
    elif name == 'moon':
        c.el(80, 80, 62, 62, (255, 220, 70), OL, 5)
        c.el(70, 72, 8, 8, OL, None); c.el(100, 72, 8, 8, OL, None)
        c.arc(85, 92, 18, 30, 150, OL, 5)
        c.el(55, 105, 9, 7, (245, 190, 60), None)
    elif name == 'pot':
        c.ln([(122, 70), (150, 50)], OL, 16); c.ln([(122, 70), (150, 50)], (245, 190, 40), 9)
        c.arc(40, 95, 26, 90, 270, OL, 9)
        c.el(80, 100, 52, 45, (245, 190, 40), OL, 5)
        c.el(80, 55, 26, 10, (230, 80, 80), OL, 4); c.el(80, 44, 8, 8, (230, 80, 80), OL, 3)
        c.ln([(40, 100), (120, 100)], (255, 240, 180), 6)
    elif name == 'ball':
        c.el(80, 80, 62, 62, WHITE_, OL, 5)
        c.poly([(80, 55), (102, 72), (94, 98), (66, 98), (58, 72)], BLK, None)
        for a in range(5):
            aa = math.radians(-90 + a * 72)
            c.el(80 + 58 * math.cos(aa), 80 + 58 * math.sin(aa), 12, 12, BLK, None)
        c.el(80, 80, 62, 62, None, OL, 5)
    elif name == 'fish':
        c.poly([(40, 80), (12, 50), (12, 110)], (255, 150, 40), OL, 5)
        c.el(88, 80, 58, 38, (255, 150, 40), OL, 5)
        c.el(115, 72, 8, 8, OL, None)
        c.arc(80, 80, 20, 300, 60, (255, 200, 90), 5)
    elif name == 'coco':
        c.el(80, 88, 58, 56, (110, 170, 70), OL, 5)
        c.el(80, 88, 34, 32, (250, 248, 235), OL, 4)
        c.el(60, 60, 10, 7, (170, 220, 120), None)
    elif name == 'lamp':
        c.ln([(80, 10), (80, 30)], OL, 5)
        c.rr(58, 28, 102, 40, 4, (250, 190, 40), OL, 4)
        c.el(80, 82, 55, 46, (235, 60, 60), OL, 5)
        for dx in (-25, 0, 25): c.arc(80 + dx * 0.2, 82, 46 - abs(dx), 250, 290, (255, 150, 120), 4)
        c.rr(58, 124, 102, 136, 4, (250, 190, 40), OL, 4)
        c.ln([(80, 136), (80, 156)], (250, 190, 40), 6)
    im = c.img(); _items[name] = im
    return im


ITEMS = {'la': 'shirt', 'law': 'moon', 'laa': 'pot', 'lb': 'ball', 'lc': 'fish', 'ld': 'coco', 'ldd': 'lamp'}


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=90):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, C.fit_text(s, sz, col, 760, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def count_imgs(frame, ta, imgs, x0=1330, y=560, until=6.0):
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


def big_letter(frame, f, ta):
    if not (6.0 <= ta < 12): return
    tl = ta - 6.0
    p = back_out(tl / 0.4) * clamp((6 - tl) / 0.4)
    paste_scaled(frame, text_img(f['letter'], 300, f['rgb'], OL, 18), 1560, 300 + 10 * math.sin(tl * 5), p)


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    f = FBY[kind]
    if kind == 'le':
        imgs = [C.fit_img(C.pic(k), 180, 120) for k in ('car', 'bus', 'fire')]
    else:
        imgs = [C.fit_img(item(ITEMS[kind]), 170, 170)] * 3
    count_imgs(frame, ta, imgs)
    big_letter(frame, f, ta)
    snd_text(frame, f['tip'], 1560, 560, ta, 6.6, (255, 255, 255), 100)
    snd_text(frame, 'BÉ ĐỌC THEO NÀO!', 1560, 560, ta, 9.0, (255, 215, 60))
    return True


def quiz_icon(o):
    return C.fit_img(C.pic(o['kind']), 210, 200)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'ĐÂU LÀ', f['name'] + '?', ORANGE


def quiz_voice(f):
    return ('Đố các bạn: đâu là chữ ' + f['letter'] + '?',
            'Đúng rồi! Đây là chữ ' + f['letter'] + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=False, quiz_voice=quiz_voice,
    teaser='TẬP 34: BÉ HỌC CHỮ CÁI!', title1='BÉ HỌC', title2='CHỮ CÁI',
    subtitle='A, Ă, Â, B, C, D, Đ, E cùng xe Bíp!',
    preview_title='HÔM NAY GẶP CÁC BẠN CHỮ CÁI!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp màu cam đây!'),
                   (22, 26.8, 'Mình đi tìm tám bạn chữ cái nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Các bạn chữ cái đang chờ bé đó!'),
                 (4.6, 'N', 'Bé học chữ cái!'), (6.0, 'N', 'Cùng xe Bíp nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp màu cam đây!'),
                 (17.2, 'N', 'Hôm nay mình học tám chữ cái đầu tiên! Bé nhìn và đọc theo nhé!'),
                 (22, 'B', 'Mình đi tìm tám bạn chữ cái nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: 'Chữ ' + f['letter'] + ': ' + f['word'] + '!',
    parade_title='CÁC BẠN CHỮ CÁI DIỄU HÀNH!', parade_voice='Các bạn chữ cái cùng diễu hành nào!',
    parade_line=lambda f: 'Chữ ' + f['letter'] + ': ' + f['word'] + '!',
    grid_title='TẤT CẢ CÁC BẠN CHỮ CÁI!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/B34',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('BÉ HỌC CHỮ CÁI', 'A • Ă • Â • B • C • D • Đ • E', 'TẬP 34', ['la', 'lb', 'lc'])

# spoken letter names (phonics) for the voice track
SAYL = {f['letter']: f['sayl'] for f in FRIENDS}
_orig_vl = C.voice_lines
_rx = re.compile(r'([Cc]hữ) ([AĂÂBCDĐE])(?![0-9A-Za-zÀ-ỹ])')


def voice_lines():
    return [(t, r, _rx.sub(lambda m: m.group(1) + ' ' + SAYL[m.group(2)], s)) for (t, r, s) in _orig_vl()]


C.voice_lines = voice_lines

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()

"""Short format (~1:30): intro 9 s + 2 rescue segments x 34 s + goodbye 16 s  (= 93 s, + 1.5 s cover).
Time-remaps the long-format scenes: every short-scene time u maps to an original scene time t.
  seg   u 0–3    -> t 0–3     SỰ CỐ (Bíp kêu cứu, chữ cảnh báo)
        u 3–6.5  -> t 6–9.5   CỨU TINH lao tới
        u 6.5–7.5-> t 18–20   (quay đầu, nhanh x2)
        u 7.5–23 -> t 20–35.5 HÀNH ĐỘNG -> HOAN HÔ -> lời dặn -> chào
        u 23–34  -> t 39–50   CÂU ĐỐ 3-2-1 + đáp án
  final u 0–9    -> t 7–16    2 bạn diễu hành
        u 9–16   -> t 57–64   Bíp chào tạm biệt
CFG: friends = the 2 featured friends FIRST, then extra friends used only as quiz distractors."""

SEG = [(0, 3, 0, 1), (3, 6.5, 6, 1), (6.5, 7.5, 18, 2), (7.5, 23, 20, 1), (23, 34, 39, 1)]
FIN = [(0, 9, 7, 1), (9, 16, 57, 1)]
DUR = dict(intro=9.0, seg=34.0, final=16.0)


def n2o(P, u):
    for (u0, u1, t0, sp) in P:
        if u < u1: return t0 + (max(u, u0) - u0) * sp
    u0, u1, t0, sp = P[-1]
    return t0 + (u1 - u0) * sp


def o2n(P, t):
    for (u0, u1, t0, sp) in P:
        if t0 <= t < t0 + (u1 - u0) * sp: return u0 + (t - t0) / sp
    return None


def cap(s): return s[0].upper() + s[1:]


def install(R, C):
    CFG = C.CFG
    F = CFG['friends']
    SCENES = [('intro', DUR['intro'], None), ('seg', DUR['seg'], 0), ('seg', DUR['seg'], 1), ('final', DUR['final'], None)]
    STARTS = []; s = 0.0
    for sc in SCENES: STARTS.append(s); s += sc[1]
    R.SCENES, R.STARTS, R.TOTAL = SCENES, STARTS, s
    R.SEG_N2O = lambda u: n2o(SEG, u)
    R.SEG_O2N = lambda t: o2n(SEG, t)
    R.FIN_O2N = lambda t: o2n(FIN, t)
    CFG['parade'] = F[:2]
    _seg = R.scene_seg
    R.scene_seg = lambda fi, u, cache: _seg(fi, n2o(SEG, u), cache)
    _fin = C.final
    C.final = lambda u, cache: _fin(n2o(FIN, u), cache)

    def voice_lines():
        L = []
        for si, (kind, dur, arg) in enumerate(R.SCENES):
            S = R.STARTS[si]
            if kind == 'intro':
                loc = [x for x in CFG['intro_voice'] if x[0] < dur - 0.8]
            elif kind == 'seg':
                f = F[arg]; k = f['kind']
                q, a = CFG['quiz_voice'](f)
                hero = f.get('hero_v') or cap(f.get('hero', 'Tớ đến đây!').lower())
                loc = [(0.3, 'B', f['l0']), (3.3, 'N', hero), (7.7, 'N', f['act']), (13.5, k, f['fl']),
                       (19.6, k, f['bye']), (23.2, 'N', q), (26, 'N', 'Ba!'), (27.34, 'N', 'Hai!'),
                       (28.68, 'N', 'Một!'), (30.3, 'N', a)]
            else:
                loc = [(0.5, 'N', CFG['parade_line'](F[0])), (5.0, 'N', CFG['parade_line'](F[1])),
                       (9.3, 'B', 'Cảm ơn các bạn đã đi cùng tớ hôm nay!'), (12.9, 'B', 'Hẹn gặp lại các bạn nhé! Bíp bíp!')]
            for (t, r, s_) in loc: L.append((S + t, r, s_))
        L.sort()
        return L
    C.voice_lines = voice_lines

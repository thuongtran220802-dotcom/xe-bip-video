import os, sys, importlib, json
EPN = os.environ['EP']
e = importlib.import_module(EPN)
import common as C, render as R
names = {'N': 'Người dẫn', 'B': 'Bíp'}
for f in e.FRIENDS: names[f['kind']] = f['name'].capitalize() if False else f['short'][0].upper() + f['short'][1:]
L = (e._orig_vl() if hasattr(e, "_orig_vl") else C.voice_lines())
def ts(t): return '%d:%04.1f' % (int(t // 60), t % 60)
secs = []
for si, (kind, dur, arg) in enumerate(R.SCENES):
    S = R.STARTS[si]; E = S + dur
    if kind == 'intro': title = 'Mở đầu'
    elif kind == 'seg': title = ('Tình huống ' + str(arg + 1) + ': ' if len(R.SCENES) <= 5 else 'Gặp ') + e.FRIENDS[arg]['short']
    elif kind == 'review': title = 'Ôn bài %d' % (arg + 1)
    else: title = 'Diễu hành và tạm biệt' if len(R.SCENES) > 5 else 'Tạm biệt'
    rows = [(t, r, s) for (t, r, s) in L if S <= t < E]
    md = '### %s (%s–%s)\n\n| Thời gian | Vai | Lời thoại |\n| --- | --- | --- |\n' % (title, ts(S), ts(E))
    md += '\n'.join('| %s | %s | %s |' % (ts(t), names.get(r, r), s.replace('|', '/')) for (t, r, s) in rows)
    secs.append(md)
groups = [[x] for x in secs] if len(secs) <= 5 else [secs[0:1], secs[1:6], secs[6:11], secs[11:]]
json.dump(['\n\n'.join(g) for g in groups], open(f'/home/claude/work/{EPN}_script.json', 'w'), ensure_ascii=False)
print(len(L))

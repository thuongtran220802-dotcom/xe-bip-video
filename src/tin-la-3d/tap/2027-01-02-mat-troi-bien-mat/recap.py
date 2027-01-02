# chia lại dòng phụ đề mà không đọc lại giọng
import re,json,sys
BR=json.load(open('br.json'))
s=open('data.js').read();m=re.search(r'CAP=(\[.*?\]);\n',s,re.S);C=json.loads(m.group(1));K=json.load(open('t.json'))['S'];out=[]
for k,(a,b) in K.items():
    w=[x for c in C if a-.01<=c['a']<b for x in c['w']];e=max(c['b'] for c in C if a-.01<=c['a']<b);g=[0]+BR[k]+[len(w)]
    for i in range(len(g)-1):
        q=w[g[i]:g[i+1]];out.append({'a':q[0][1],'b':round(w[g[i+1]][1] if g[i+1]<len(w) else e,3),'w':q})
s=s[:m.start(1)]+json.dumps(out,ensure_ascii=False)+s[m.end(1):];open('data.js','w').write(s)
for c in out:print(' '.join(x[0] for x in c['w']),end=' | ')

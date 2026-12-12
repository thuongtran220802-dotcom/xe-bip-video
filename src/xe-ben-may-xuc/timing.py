import json
from script import SCENES
meta=json.load(open("meta.json"))
def build():
    out=[];t0=0
    for sc,m in zip(SCENES,meta):
        sp=sum(m); n=len(m)
        D=max(sc["min"]*0.86,sp+n*0.8+2.0)
        gap=max(0.7,(D-2.0-sp)/n)
        lt=[];c=1.0
        for d in m: lt.append(c); c+=d+gap
        out.append(dict(id=sc["id"],D=D,lt=lt,ld=m,start=t0)); t0+=D
    return out,t0
if __name__=="__main__":
    o,t=build(); print(t/60)
    json.dump(o,open("timing.json","w"))

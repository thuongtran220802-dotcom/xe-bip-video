import math
from engine import *
from script import SCENES, ROOT
import scenes
BY={s["id"]:s for s in SCENES}
def frame(sid,t,T,lt,ld,start=0,total=1):
    sc=BY[sid]
    cur=0; k=0
    for i in range(len(lt)):
        if t>=lt[i]-0.1 or i==0:
            k=i
            if sc["lines"][i]["vis"] is not None: cur=i
    vis=sc["lines"][cur]["vis"] or ("q",)
    p=max(0,t-(lt[cur]-0.1)) if cur else t
    im,d=bg(sc["theme"],t)
    getattr(scenes,"v_"+vis[0])(d,Ctx(t,p,k-cur+1,start+t),*vis[1:])
    header(d,sc["label"],(start+t)/total)
    talk=lt[k]<=t<=lt[k]+ld[k]
    host(d,t,talk)
    if lt[k]-0.1<=t<=lt[k]+ld[k]+0.4: caption(d,sc["lines"][k]["tx"])
    return im

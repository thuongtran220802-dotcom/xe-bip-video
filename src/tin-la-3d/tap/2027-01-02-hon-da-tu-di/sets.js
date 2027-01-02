import {THREE,clamp,lerp,seg,eo,eio,back,rng,M,G,B,Grp,Vox,sky,glow,stars,lights,person,host} from './kit.js';
import {outroScene} from './outro.js';import {S as K,END,CAP} from './data.js';
import {kk,amp,blink,PI,f3,look,mix,cam,pan,arms,idle,walk,still,cheer,tex,card,pix,studio,confetti,dog} from './base.js';
import {bang2,khoi,chu,IC,DG,Q,wpos,sun,world,khoahoc,dan,ho,da,vet,bui,namcham,ufo,alien,canhquat,maygio,bang,matbang,nut,embe,oc,ghe,du,nhom,denpin,vali,nonphep,duaphep,bangden,dongcat,chim} from './props.js';
export {kk};
export const wt=k=>CAP.filter(c=>c.a>=K[k][0]-.01&&c.a<K[k][1]).flatMap(c=>c.w.map(w=>w[1]));
export const KEY=['h1','h2','h3','a1','a2','a25','a3','b1','b2','c1','c2','d1','d2','e1','e2','e3','g1','z1'];
const CT={h1:[5],h2:[3],h3:[5,9],a1:[3],a2:[5,12],a25:[7,12],a3:[4,9],b1:[2,8,11],b2:[9],c1:[6,11],c2:[6,11],d1:[2,8],d2:[3,6,10],e1:[4,8],e2:[7],e3:[7],g1:[5],z1:[]};
export const cu=k=>CT[k].map(i=>f3(wt(k)[i]-.05));
export const SH=[0,...KEY.slice(1).map(k=>f3(K[k][0]-.12)),END];
const multi=(L,cuts)=>{const R={k:0,cuts,get s(){return L[R.k].s},get c(){return L[R.k].c},up(u,T,d){let k=0;while(k<cuts.length&&T>=cuts[k])k++;R.k=k;const a=k?cuts[k-1]:T-u,b=k<cuts.length?cuts[k]:T-u+d;L[k].up(T-a,T,clamp((T-a)/(b-a)));}};return R;};
const spin=(s,T,v=.4)=>s.userData.ry.rotation.z=T*v;
const at=(h,x,y,z,ry=0,k=1)=>{h.position.set(x,y,z);h.rotation.set(0,ry,0);h.scale.setScalar(k);return h;};
const point=(h,T,s=1)=>s>0?arms(h,[0,0,-.4],[-1.55+Math.sin(T*12)*.08,0,.35]):arms(h,[-1.55+Math.sin(T*12)*.08,0,-.35],[0,0,.4]);
const up1=(h,T)=>arms(h,[0,0,-.4],[-2.75+Math.sin(T*11)*.12,0,.25]);
const hoang=(h,T)=>arms(h,[-2.5+Math.sin(T*16)*.12,.2,-.25],[-2.5-Math.sin(T*16)*.12,-.2,.25]);
const say=(h,T,m='happy')=>{idle(h,T);h.face(m,amp(T),blink(T));};
const qms=(s,n,k=.3)=>[...Array(n)].map((_,i)=>pix(s,IC.q,k,[0xffe14a,0xffffff,0x8af0ff][i%3],0,0,0,k*1.1,{glow:.35}));
const popq=(L,u,T,X,Y,z,t0=.1,k=1)=>L.forEach((g,i)=>{const e=back(seg(u,t0+i*.1,t0+.22+i*.1),2);g.scale.setScalar(e*k+.001);g.position.set(X[i],Y[i]+Math.sin(T*4+i*2)*.14,z);g.rotation.y=Math.sin(T*3+i)*.45;});
const SAO=['..X..','.XXX.','XXXXX','.XXX.','..X..'];
const sao5=(s,n=5,c=0xffe14a,k=.13)=>{const L=[...Array(n)].map((_,i)=>pix(s,SAO,k,i&1?0xffffff:c,0,0,0,k,{glow:.8}));return(T,X,Y,z=1.2,on=1)=>L.forEach((g,i)=>{const e=Math.max(0,Math.sin(T*5+i*1.7))*on;g.position.set(X[i],Y[i],z);g.scale.setScalar(e*1.1+.001);g.rotation.z=Math.sin(T*2+i)*.4;});};
const nam=(s,str,c,y=4.6,k=.5)=>{const d=chu(s,str,k,c,{glow:.2});return(u,T,z=-1,x=0)=>{d.d.forEach((g,i)=>{const e=back(seg(u,.02+i*.07,.22+i*.07),1.8);g.position.y=lerp(11,0,Math.min(1.03,e))+Math.sin(T*6+i)*.08;g.rotation.y=Math.sin(T*2+i)*.15;});d.position.set(x,y,z);};};
const P=(q=1,z=15,y=3.6,o={})=>[[1.5*q,(o.cy??2.9),z+1.2],[-.1*q,(o.cy??2.9)+.6,z],[0,y-.15,o.lz??0],[0,y+.1,o.lz??0],.05*q,-.02*q];
const shot=(s,c,p,fn,e=eo)=>({s,c,up(u,T,k){fn(u,T,k);pan(c,e(k),...p);}});
const STU=(a,b,r,f0,f1)=>studio(a,b,f0,f1,{ray:r,hg:0xa880b0});
const MAU=[0x8e88a0,0xa08a80,0x7f92a8,0x9a8f78,0x8a7f98];
/* ===== 0: hòn đá tự đi ===== */
function s0(){const W=ho({seed:3}),s=W.s,c=cam(50),d=da(s),h=host(s),v=vet(s,t=>[1.1+Math.sin((1-t)*6.6)*-3.3*Math.min(1,(1-t)*1.5),lerp(-27,.2,t)],56,2.3),b=bui(s,12),bd=bang2(d.b,'300 KÝ+',2.0,.72,'#ff3a5a','#ffffff',{bd:0xffffff,post:.7});bd.position.set(.1,4.35,-.1);
 const A=shot(s,c,[[1.3,6.6,14.9],[-.1,7.6,13.9],[0,2.7,-2.6],[0,2.5,-3.2],.05,-.02],(u,T,k)=>{const f=clamp(u/1.35),x=lerp(1.9,1.0,f),z=lerp(-2.4,1.0,f);at(d,x,0,z,-.16,1.06);d.slide(T,'joy',.4);bd.rotation.z=Math.sin(T*12)*.06;v(1-.055*(1-f)*2);b(T,x+.3,z-1.6,.25,1.1);at(h,-1.85,0,1.6,.4,.98);idle(h,T);h.face('shock',amp(T));hoang(h,T);});
 const X=ho({seed:8,p:'chieu'}),c2=cam(54),d2=da(X.s),v2=vet(X.s,t=>[Math.sin(t*5.2)*2.0*(1-t),lerp(-25,1.5,t)],46,2.5),b2=bui(X.s,12);
 const Bk=shot(X.s,c2,[[-1.6,1.5,13],[.3,2.0,11.6],[0,2.9,0],[0,3.1,0],-.08,.03],(u,T,k)=>{const z=lerp(-.6,2.0,k);at(d2,0,0,z,Math.sin(T*2)*.08,1.05);d2.slide(T,'joy',.5);v2(.985);b2(T,0,z-1.8,(Math.floor(T*6)&1?1:-1)*.5,1.2);});
 return multi([A,Bk],cu('h1'));}
/* ===== 1: không ai đẩy, vệt dài hàng trăm mét ===== */
function s1(){const W=ho({seed:12}),c=cam(50),d=da(W.s,{arm:1}),h=host(W.s),v=vet(W.s,t=>[lerp(-9,1.2,t),lerp(-3.2,0,t*t)],22,2.4),q=qms(W.s,2,.28);
 const A=shot(W.s,c,P(-1,14.6,3.5),(u,T,k)=>{at(d,lerp(.4,1.5,k),0,0,-.05,1.0);d.slide(T,'happy',.1);d.arms([0,0,-1.1],[0,0,1.1]);v(1);at(h,-2.0,0,2.4,1.0,.94);idle(h,T);h.face('shock',amp(T));h.head.rotation.y=Math.sin(T*7)*.5;arms(h,[-1.5,.3,-.3],[-1.5,-.3,.3]);popq(q,u,T,[-2.6,2.5],[5.2,5.4],-.4,.1);});
 const X=ho({seed:16,p:'chieu'}),c2=cam(50),d2=da(X.s),v2=vet(X.s,t=>[Math.sin(t*7.2)*3.0*(1-t*.55)-.4,lerp(-30,-1,t)],70,1.9),h2=host(X.s);
 const Bk=shot(X.s,c2,[[1.2,7.6,13.6],[-.2,9.6,13.2],[0,2.6,-6],[0,2.2,-7],.05,-.02],(u,T,k)=>{at(d2,-.1,0,-.6,Math.PI*.96,.86);d2.slide(T);v2(.2+.8*eo(k));at(h2,-2.2,0,1.2,2.7,.74);idle(h2,T);point(h2,T);});
 return multi([A,Bk],cu('h2'));}
/* ===== 2: bắt đầu từ cái hồ cạn ở Thung lũng Chết ===== */
function s2(){const s=STU('#ffb03a','#f0603a',0xffe8a0,0xfff0d0,0xffe0b0),c=cam(50),h=host(s);
 const A=shot(s,c,P(1,14,3.5),(u,T,k)=>{spin(s,T,.4);at(h,0,0,2.2,Math.sin(T*1.6)*.15,1.14);say(h,T);arms(h,[-1.4-Math.sin(T*4)*.15,.5,0],[-1.4+Math.sin(T*4)*.15,-.5,0]);},eio);
 const W=ho({seed:21}),c2=cam(52),sn=sun(W.s,2.3,8.4,-16,.62),h2=host(W.s),d=da(W.s,{c:MAU[1]}),dr=B(W.s,.2,.36,.16,0xa0e8ff,0,-9,0,{rad:.08,cast:false});
 const Bk=shot(W.s,c2,[[-1.4,4.4,16],[.1,3.2,14.6],[0,3.3,0],[0,3.6,0],-.05,.02],(u,T,k)=>{sn.rotation.z=Math.sin(T)*.08;at(h2,-1.5,0,2.2,.2,.98);idle(h2,T);h2.face('hurt',amp(T));arms(h2,[0,0,-.3],[-2.3,-.7,0]);h2.body.rotation.x=.1;dr.position.set(-.6,3.9-((T*1.3)%1)*1.4,3.2);at(d,1.9,0,-.6,-.3,.72);d.live(T,'happy');});
 const X=ho({seed:25,p:'chieu'}),c3=cam(50),bg=Grp(X.s),d3=da(X.s),h3=host(X.s);{const b=bang2(bg,['THUNG LŨNG','CHẾT'],4.2,2.1,'#8a5434','#ffe9b8',{bd:0x5a3420});b.position.y=3.75;for(const x of[-1.5,1.5])B(bg,.3,3.2,.26,0x5a3420,x,1.4,-.06,{rad:.06});}
 const Cc=shot(X.s,c3,P(1,14.8,3.6),(u,T,k)=>{const e=back(seg(u,0,.28),1.9);bg.position.set(.3,lerp(-5,0,Math.min(1.02,e)),-1.0);bg.rotation.z=.03;at(d3,2.0,0,1.8,-.3,.62);d3.live(T,'joy',.3);at(h3,-1.75,0,2.5,.3,.84);say(h3,T,'joy');point(h3,T);});
 return multi([A,Bk,Cc],cu('h3'));}
/* ===== 3: từ 1948 vò đầu bứt tai ===== */
function s3(){const s=STU('#3ac0c8','#1a5ab0',0xa8fff4,0xd4fffa,0xbcf0f0),c=cam(50),n=nam(s,'1948',[0xffffff,0xffe14a,0xffffff,0xffe14a],5.1,.5),d=da(s),p=khoahoc(s,2),p2=khoahoc(s,0);
 const A=shot(s,c,P(1,15,3.5),(u,T,k)=>{spin(s,T,.5);n(u,T,-1.8);at(d,0,0,1.0,0,.86);d.live(T,'happy',.1);[p,p2].forEach((q,i)=>{at(q,i?2.55:-2.55,0,1.4,i?-.5:.5,.9);idle(q,T+i);q.face('happy',.2);arms(q,[-1.1,.5,0],[-2.0,-.7,0]);q.body.rotation.x=.12;});});
 const s2=STU('#ff6a8a','#8a2ab8',0xffb0d0,0xffd8e6,0xffc4da),c2=cam(50),bd=bangden(s2),L=[0,1,2].map(i=>khoahoc(s2,i+3)),q=qms(s2,3,.26);
 const Bk=shot(s2,c2,P(-1,14.8,3.5),(u,T,k)=>{spin(s2,T,.4);bd.position.set(0,4.1,-2.0);L.forEach((p,i)=>{at(p,(i-1)*2.35,0,i===1?2.2:1.2,-(i-1)*.15,.94);idle(p,T*1.4+i);p.face('hurt',.5);const w=Math.sin(T*22+i*2)*.16;arms(p,[-2.5+w,.35,-.1],[-2.5-w,-.35,.1]);p.head.rotation.z=Math.sin(T*14+i)*.13;});popq(q,u,T,[-2.9,0.1,2.9],[5.0,4.2,5.2],1.0,.12);q[1].visible=false;});
 return multi([A,Bk],cu('a1'));}
/* ===== 4: nam châm, người ngoài hành tinh, sinh viên ===== */
function s4(){const s=STU('#ffcf3a','#ff7a2a',0xfff4b0,0xfff2cc,0xffe6a6),c=cam(50),n=namcham(s,1.15),d=da(s),z=[0,1,2].map(i=>{const g=pix(s,['..XX','.XX.','XXXX','.XX.','XX..'],.17,0x3ad0ff,0,0,0,.2,{glow:.8});return g;}),p=khoahoc(s,4);
 const A=shot(s,c,P(1,15,3.6),(u,T,k)=>{spin(s,T,.5);const e=eio(clamp(k*1.1)),j=Math.sin(T*50)*.03;n.position.set(-1.25,3.2+Math.sin(T*3)*.1,0);n.rotation.set(0,.2,PI/2-.0);at(d,lerp(3.4,1.55,e)+j,0,.4,-.25,.8);d.slide(T,'shock',.4);d.b.rotation.z=.14;z.forEach((g,i)=>{const t=(T*2.2+i/3)%1;g.position.set(lerp(1.0,-.6,t),2.4+(i-1)*.75,.8);g.scale.setScalar(Math.sin(t*PI)+.001);});at(p,-2.5,0,2.0,.5,.72);idle(p,T);p.face('joy',.4);up1(p,T);});
 const W=ho({seed:31});W.dark(1);const c2=cam(50),f=ufo(W.s,1.0),d2=da(W.s),h=host(W.s),a=alien(W.s,.8);
 const Bk=shot(W.s,c2,P(-1,15,3.7),(u,T,k)=>{f.position.set(lerp(3.5,.9,eo(clamp(k*2))),5.5+Math.sin(T*3)*.12,-1.2);f.tick(T);f.scale.setScalar(.92);at(d2,.9,lerp(0,1.1,eio(clamp(k*1.3-.2)))+Math.sin(T*6)*.1,-1.2,Math.sin(T*3)*.4,.66);d2.live(T,'shock',.5);at(h,-2.1,0,2.2,.5,.86);idle(h,T);h.face('shock',.5);hoang(h,T);at(a,2.5,0,2.0,-.4,.86);a.live(T);});
 const X=ho({seed:35});X.dark(.85);const c3=cam(50),d3=da(X.s),v=vet(X.s,t=>[lerp(-9,.9,t),.3],22,2.0),S=[0,1].map(i=>{const q=dan(X.s,[3,0][i]);B(q.head,1.86,.3,1.66,[0xff4a5a,0x3a8aff][i],0,1.62,0,{rad:.1});B(q.head,1.1,.12,.7,[0xff4a5a,0x3a8aff][i],0,1.52,1.0,{rad:.05});B(q.body,1.1,1.1,.5,[0x22b86a,0xffb02e][i],0,1.45,-.62,{rad:.14});return q;}),b=bui(X.s,8);
 const Cc=shot(X.s,c3,P(1,14.8,3.4),(u,T,k)=>{const x=lerp(.3,1.3,k);at(d3,x+.3,0,.2,-.15,.96);d3.slide(T,'hurt',.3);v(1);b(T,x-1.0,.2,-.6,.9);S.forEach((q,i)=>{at(q,x-2.05-i*1.35,0,i?1.9:.9,i?.9:1.1,.92);walk(q,T*9+i,.8);q.body.rotation.x=.34;q.face('joy',.4);arms(q,[-1.75,.1,0],[-1.75,-.1,0]);});});
 return multi([A,Bk,Cc],cu('a2'));}
/* ===== 5: lái máy bay tới thổi thử ===== */
function s5(){const W=ho({seed:41}),c=cam(50),j=canhquat(W.s,.8),p=khoahoc(j.b,2);p.scale.setScalar(.62);p.position.set(-.3,-.1,0);p.rotation.y=PI/2;p.legL.visible=p.legR.visible=false;B(p.head,1.84,.5,1.66,0x8a5434,0,1.5,0,{rad:.16});B(p.head,1.5,.36,.2,M(0x8ae8ff,{e:0x3ac8ff,ei:.3}),0,1.1,.8,{rad:.08});const bb=bui(W.s,12);
 const A=shot(W.s,c,P(1,15,3.6),(u,T,k)=>{const e=eo(k);j.position.set(lerp(-5,.1,e),lerp(5.6,1.35,eio(k)),.2);j.rotation.set(0,-.55,lerp(-.16,0,k));j.tick(T);p.face('joy',.5);arms(p,[0,0,-.3],[-2.6+Math.sin(T*12)*.3,0,.2]);bb(T,j.position.x-1,.6,-1,1,k>.6?1:0);});
 const X=ho({seed:44}),c2=cam(50),j2=canhquat(X.s,.74),d=da(X.s,{arm:1}),q=khoahoc(X.s,2),b2=bui(X.s,16),ln=[...Array(7)].map((_,i)=>B(X.s,1.6,.1,.1,M(0xffffff,{op:.85}),0,0,0,{rad:.04,cast:false}));
 const Bk=shot(X.s,c2,P(-1,15,3.5),(u,T,k)=>{j2.position.set(-2.6,1.3,-.4);j2.rotation.set(0,-.25,0);j2.tick(T*1.3);at(d,1.75,0,.8,-.3,.9);d.live(T,'hurt',.4);d.b.rotation.z=-.07+Math.sin(T*40)*.02;d.arms([-1.5,0,.9],[-1.5,0,1.5]);ln.forEach((m,i)=>{const t=(T*2.6+i*.143)%1;m.position.set(lerp(-1.0,3.8,t),.8+(i%4)*.75,1+(i%3)*.4);m.scale.x=Math.sin(t*PI)+.001;});b2(T*1.4,-.6,.9,2.0,1.1);at(q,.3,0,-4.2,0,.9);idle(q,T);q.face('joy',.5);cheer(q,T);});
 const s3=STU('#5a8af8','#3a2ab0',0xa8c8ff,0xd8e4ff,0xc4d4ff),c3=cam(48),d3=da(s3,{arm:1}),p3=khoahoc(s3,2);
 const Cc=shot(s3,c3,P(1,14.4,3.5),(u,T,k)=>{spin(s3,T,.3);at(d3,1.15,0,.4,-.15,1.0);d3.live(T,'happy',.3);d3.arms([0,0,-.9],[0,0,.9]);d3.b.rotation.z=Math.sin(T*5)*.06;at(p3,-1.9,0,2.0,.4,.98);idle(p3,T);p3.face('hurt',.3);p3.body.rotation.x=.22;p3.head.rotation.x=.2;arms(p3,[-.4,0,-.05],[-.4,0,.05]);});
 return multi([A,Bk,Cc],cu('a25'));}
/* ===== 6: chưa ai thấy tận mắt ===== */
function s6(){const s=STU('#8a5af8','#d03a9a',0xd0b0ff,0xead8ff,0xdcc6f8),c=cam(48),h=host(s);
 const A=shot(s,c,P(1,13.6,3.5),(u,T,k)=>{spin(s,T,.4);at(h,0,0,2.4,.1,1.14);say(h,T);h.body.rotation.x=.1;arms(h,[0,0,-.3],[-2.25,-.75,0]);});
 const W=ho({seed:51,p:'chieu'}),c2=cam(50),h2=host(W.s),nm=nhom(h2.head),p=khoahoc(W.s,3),n2=nhom(p.head),tt=Grp(W.s);nm.position.set(0,.84,.9);n2.position.set(0,.84,.9);{const l=[];for(let i=0;i<6;i++)l.push([0,.25+i*.5,0,i&1?0xff8a3a:0xffa04a,4.0-i*.64,.52,2.8]);l.push([0,.7,1.42,0x5a3020,1.0,1.4,.06]);Vox(tt,l,1,{rad:.06});}
 const Bk=shot(W.s,c2,P(-1,14.6,3.5),(u,T,k)=>{tt.position.set(1.6,0,-3.4);at(h2,-1.15,0,2.2,Math.sin(T*2)*.35,1.02);at(p,1.5,0,1.6,Math.sin(T*2+2)*.4,.92);for(const q of[h2,p]){idle(q,T);q.face('happy',q===h2?amp(T):0);arms(q,[-2.35,.62,0],[-2.35,-.62,0]);}});
 const X=ho({seed:54}),c3=cam(48),d=da(X.s,{arm:1}),nt=['..XX','..X.','..X.','XXX.','XX..'],N=[0,1,2].map(i=>pix(X.s,nt,.16,[0xff5a8a,0xffe14a,0x5ad8ff][i],0,0,0,.16,{glow:.5}));
 const Cc=shot(X.s,c3,P(1,13.8,3.3),(u,T,k)=>{at(d,0,0,.9,0,1.24);d.live(T,'happy',.0);d.b.rotation.y=Math.sin(T*3)*.25;d.arms([.5,0,-.15],[.5,0,.15]);N.forEach((g,i)=>{const t=(T*.9+i/3)%1;g.position.set([-2.2,2.3,2.0][i],3.6+t*2.4,1);g.scale.setScalar(Math.sin(t*PI)+.001);g.rotation.z=Math.sin(T*4+i)*.3;});});
 return multi([A,Bk,Cc],cu('a3'));}
/* ===== 7: 2011, 15 hòn đá gắn định vị, ngồi chờ ===== */
function s7(){const s=STU('#3ad07a','#0f7a9a',0xb0ffcc,0xdcffe8,0xc6f6d8),c=cam(50),n=nam(s,'2011',[0xffe14a,0xffffff,0xffe14a,0xffffff],5.1,.5),h=host(s);
 const A=shot(s,c,P(1,14.8,3.5),(u,T,k)=>{spin(s,T,.5);n(u,T,-1.6);at(h,0,0,2.3,Math.sin(T*2)*.15,.96);say(h,T);up1(h,T);});
 const W=ho({seed:61}),c2=cam(50),L=[...Array(15)].map((_,i)=>da(W.s,{seed:i+1,c:MAU[i%5]})),p=khoahoc(W.s,0);
 const Bk=shot(W.s,c2,[[-1.4,5.4,16.4],[.2,6.0,15.2],[0,2.9,0],[0,3.1,-.5],-.05,.02],(u,T,k)=>{L.forEach((d,i)=>{const r=(i/5)|0,x=(i%5-2)*1.5,e=back(seg(u,i*.03,.2+i*.03),1.8);at(d,x+(r&1?.3:-.2),lerp(6,0,Math.min(1,e)),2.9-r*2.1,0,.4);d.live(T+i*.6,i%3?'happy':'joy',.1);});at(p,-2.9,0,-3.9,.4,1.0);idle(p,T);p.face('joy',.4);up1(p,T);});
 const s3=STU('#ff8a3a','#c83a6a',0xffd0a0,0xffe6d0,0xffd4b8),c3=cam(46),d3=da(s3,{gps:1}),wv=[0,1,2].map(i=>{const m=new THREE.Mesh(new THREE.TorusGeometry(1,.07,8,30,PI),new THREE.MeshBasicMaterial({color:0xffe14a,transparent:true,toneMapped:false}));s3.add(m);return m;});
 const Cc=shot(s3,c3,P(1,14,3.5),(u,T,k)=>{spin(s3,T,.5);at(d3,0,0,.8,-.12,1.16);d3.live(T,'joy',.4);d3.gp.position.y=2.98+Math.max(0,1-u/.18)*2.4;wv.forEach((m,i)=>{const t=(T*1.3+i/3)%1;m.position.set(.1,4.9,.9);m.scale.setScalar(.3+t*1.7);m.material.opacity=1-t;});});
 const X=ho({seed:66,p:'chieu'}),c4=cam(50),gh=[0,1].map(i=>ghe(X.s,[0xff5a5a,0x3a8aff][i])),Pp=[0,1].map(i=>khoahoc(X.s,[1,3][i])),dd=du(X.s,[0xff5a5a,0xffffff],.98),d4=da(X.s,{gps:1,c:MAU[2]}),dc=dongcat(X.s,.5);
 const Dd=shot(X.s,c4,P(-1,15,3.5),(u,T,k)=>{dd.position.set(-.95,0,.4);Pp.forEach((p,i)=>{const x=-2.0+i*2.0;gh[i].position.set(x,0,1.6);gh[i].rotation.y=.25;at(p,x,.22,1.7,.3,.9);p.legL.rotation.x=p.legR.rotation.x=-1.45;p.face('happy',0,i===1||blink(T));p.head.rotation.z=i?Math.sin(T*2)*.18:0;arms(p,i?[-.2,0,-.1]:[-2.1,.7,0],i?[-.2,0,.1]:[-.3,0,.1]);});at(d4,2.5,0,.3,-.5,.56);d4.live(T,'happy');dc.position.set(2.1,0,3.0);dc.rotation.y=.3;dc.a.scale.y=1-k*.5;dc.c.scale.y=.4+k*.7;});
 return multi([A,Bk,Cc,Dd],cu('b1'));}
/* ===== 8: thí nghiệm chán nhất lịch sử ===== */
function s8(){const s=STU('#5ac0ff','#4a5ae0',0xb8e8ff,0xdcf4ff,0xc8e6ff),c=cam(50),p=khoahoc(s,2),b=bang2(s,['THÍ NGHIỆM','ĐÁ ĐI BỘ'],3.9,1.9,'#fff6e0','#2a2250',{bd:0x8a5434}),d=da(s,{gps:1});
 const A=shot(s,c,P(1,14.8,3.5),(u,T,k)=>{spin(s,T,.4);at(p,-1.7,0,2.1,.3,1.02);idle(p,T);p.face('happy',.5*Math.abs(Math.sin(T*9)),blink(T));up1(p,T);b.position.set(.7,5.2,-1.2);b.rotation.z=-.03;at(d,1.7,0,1.2,-.3,.84);d.live(T,'happy');});
 const W=ho({seed:72,p:'chieu'}),c2=cam(48),d2=da(W.s,{gps:1}),o=oc(W.s,.5),p2=khoahoc(W.s,2),Z=[0,1,2].map(i=>pix(W.s,['XXXX','..X.','.X..','XXXX'],.13+i*.05,0xffffff,0,0,0,.14,{glow:.5}));
 const Bk=shot(W.s,c2,P(-1,14,3.4),(u,T,k)=>{at(d2,.95,0,.2,-.1,1.05);d2.face('happy',0,true);d2.b.rotation.set(0,0,0);d2.b.scale.set(1,1+Math.sin(T*2.4)*.03,1);at(p2,-2.1,0,1.2,.5,.96);p2.face('happy',0,true);p2.head.rotation.z=.3;p2.head.rotation.x=.2;p2.body.rotation.x=.1;arms(p2,[0,0,-.1],[0,0,.1]);Z.forEach((g,i)=>{const t=(T*.55+i/3)%1;g.position.set(-1.0+t*1.6,4.5+t*1.9,1.2);g.scale.setScalar(Math.sin(t*PI)*1.1+.001);});o.position.set(lerp(.9,1.9,k),3.25,.3);});
 return multi([A,Bk],cu('b2'));}
/* ===== 9: hai năm sau, nước đóng băng ===== */
function s9(){const W=ho({seed:81,p:'sang'}),c=cam(50),p=khoahoc(W.s,0),q=khoahoc(W.s,2);for(const[x,cc]of[[p,0xff6a3a],[q,0x3a9af0]]){B(x.body,1.16,1.2,.6,cc,0,1.45,-.66,{rad:.16});B(x.head,1.84,.5,1.64,cc,0,1.56,0,{rad:.18});B(x.head,.4,.4,.4,0xffffff,0,1.95,0,{rad:.12});}
 const A=shot(W.s,c,P(1,15,3.5),(u,T,k)=>{[p,q].forEach((x,i)=>{at(x,lerp(-2.6,0,k)+(i?1.5:-.9),0,1.9-i*.8,.6,1.0);walk(x,T*11+i);x.face('joy',.3);arms(x,[Math.sin(T*11+i)*.7,0,-.1],[-Math.sin(T*11+i)*.7,0,.1]);});});
 const X=ho({seed:85,p:'sang',bun:1}),c2=cam(50),ic=matbang(X.s),L=[[1.9,-.4,.78,0],[-2.3,-2.8,.6,2],[.3,-5.4,.6,1],[3.4,-5.8,.6,3],[-3.6,-7.4,.66,4]].map(a=>{const d=da(X.s,{seed:a[3]+2,c:MAU[a[3]],gps:a[3]===0});d.userData.a=a;return d;}),h=host(X.s),st=sao5(X.s,5,0xffffff);
 const Bk=shot(X.s,c2,[[-1.3,3.4,15.4],[.1,4.2,14.4],[0,3.1,0],[0,3.4,0],-.05,.02],(u,T,k)=>{L.forEach((d,i)=>{const a=d.userData.a;at(d,a[0],0,a[1],-.15,a[2]);d.live(T,'shock',.2);d.b.position.x=Math.sin(T*46+i)*.03;});at(h,-1.5,.06,2.6,.4,1.0);idle(h,T);h.face('shock',amp(T));hoang(h,T);st(T,[-3.0,3.0,.4,-2.0,2.4],[1.0,2.8,.6,4.9,.5],2.6);});
 const s3=STU('#7ae0ff','#3a7af0',0xd0f8ff,0xe4faff,0xd0f0ff),c3=cam(46),h3=host(s3),pn=Grp(s3);{const l=[];for(const x of[-1.5,0,1.5])l.push([x,0,0,0xffffff,.24,3.4,.3]);for(const y of[-1.6,0,1.6])l.push([0,y,0,0xffffff,3.24,.24,.3]);Vox(pn,l,1,{rad:.06});B(pn,3.0,3.2,.07,M(0xa8ecff,{op:.5,r:.05,e:0x5ad0f8,ei:.2}),0,0,0,{rad:.02,cast:false});for(const[x,y]of[[-.9,.9],[.6,-.7],[.9,1.0]])B(pn,.1,.8,.04,M(0xffffff,{op:.9}),x,y,.07,{rz:-.7,cast:false});}
 const Cc=shot(s3,c3,P(1,13.8,3.4),(u,T,k)=>{spin(s3,T,.4);at(h3,0,0,1.0,0,1.06);say(h3,T,'joy');arms(h3,[-1.5,0,-.35],[-1.5,0,.35]);const e=back(seg(u,0,.24),1.7);pn.position.set(0,2.35,2.5);pn.scale.setScalar(.94*e+.001);pn.rotation.set(0,Math.sin(T*3)*.16,Math.sin(T*2)*.03);});
 return multi([A,Bk,Cc],cu('c1'));}
/* ===== 10: băng nứt, hơn 60 hòn đá rủ nhau đi ===== */
function s10(){const W=ho({seed:91,p:'sang',bun:1}),c=cam(50),ic=matbang(W.s),sn=sun(W.s,0,7.2,-24,.9),nt=nut(W.s,0,1.2,10,9),d=da(W.s),pp=[...Array(10)].map((_,i)=>bang(W.s,.8,.5,{seed:i}));
 const A=shot(W.s,c,[[1.2,4.6,14.6],[-.1,5.2,13.6],[0,2.7,0],[0,2.9,0],.05,-.02],(u,T,k)=>{const t0=wt('c2')[2]-(T-u);sn.position.set(4.6,lerp(3.4,6.0,eo(k)),-24);sn.rotation.z=Math.sin(T)*.08;nt(eo(seg(u,t0-.05,t0+.7)));at(d,0,0,.2,Math.sin(T)*.1,.94);d.live(T,u>t0?'shock':'happy',.3);if(u>t0)d.b.position.x=Math.sin(T*50)*.04;pp.forEach((g,i)=>{const q=seg(u,t0+.03*i,t0+.55+.03*i),a=i/10*6.283;g.visible=q>0&&q<1;g.position.set(Math.cos(a)*(1.9+q*2.2),q*3.6*(1-q)*1.5+.2,1.0+Math.sin(a)*(1.5+q*1.2));g.rotation.set(T*6+i,T*4,i);g.scale.setScalar(.8*(1-q*.4));});});
 const army=(seed,ry)=>{const X=ho({seed,p:'sang',bun:1}),r=rng(seed),L=[],V=[];for(let j=0;j<8;j++)for(let i=0;i<5+(j&1);i++){const x=(i-(4+(j&1))/2)*(1.75+j*.16)+(r()-.5)*.3,z=2.6-j*2.15+(r()-.5)*.5;const d=da(X.s,{seed:(i+j*3)%7+1,c:MAU[(i*2+j)%5]});d.userData.a=[x,z,.36+r()*.1,r()*9];L.push(d);}const ic=[...Array(9)].map((_,i)=>{const g=bang(X.s,2.6+r()*1.2,1.8+r(),{seed:i,op:.6});g.userData.a=[(r()-.5)*9,1-i*1.9];return g;});return{X,L,ic};};
 const m=army(95),c2=cam(52),sh=Vox(m.X.s,m.L.map(d=>[d.userData.a[0],.03,d.userData.a[1]-2.4,0x8a6448,.9,.06,4.2]),1,{cast:false,rad:.05});
 const Bk=shot(m.X.s,c2,[[-1.5,4.2,15.4],[.2,5.2,14.6],[0,2.9,0],[0,2.9,-1],-.06,.02],(u,T,k)=>{const dz=lerp(-1.4,1.0,k);sh.position.z=dz;m.L.forEach(d=>{const a=d.userData.a;at(d,a[0],0,a[1]+dz,0,a[2]);d.slide(T+a[3],'joy',.4);});m.ic.forEach((g,i)=>{g.position.set(g.userData.a[0],.16,g.userData.a[1]+dz);});});
 const n=ho({seed:99,p:'sang',bun:1}),c3=cam(48),L3=[0,1,2].map(i=>da(n.s,{arm:1,seed:i+2,c:MAU[i*2%5]})),v=[0,1,2].map(i=>vet(n.s,t=>[lerp(-10,0,t)+[1.9,-.6,1.2][i],[-2.6,.1,2.7][i]-lerp(.8,0,t)],22,1.5,{c:0x6e4c34,c2:0x644430,e:0xb89068})),h=host(n.s);
 const Cc=shot(n.s,c3,P(1,14.4,3.4),(u,T,k)=>{const dx=lerp(-1.0,.6,k);L3.forEach((d,i)=>{at(d,[1.9,-.6,1.2][i]+dx,0,[-2.6,.1,2.7][i],.45,[.8,.84,.74][i]);d.slide(T+i,'joy',.5);});v.forEach(q=>q(.96+.04*k));at(h,-2.5,0,-2.0,.5,1.0);idle(h,T);h.face('joy',amp(T));cheer(h,T,.8);});
 return multi([A,Bk,Cc],cu('c2'));}
/* ===== 11: khoan đã, gió bão? không hề ===== */
function s11(){const s=STU('#ff3a4a','#8a1a5a',0xff9aa4,0xffc4c8,0xffb0b8),c=cam(50),h=host(s);
 const A=shot(s,c,[[.8,2.8,14],[-.2,3.0,11.2],[0,3.2,3],[0,3.1,3],.09,-.02],(u,T,k)=>{spin(s,T,-.5);at(h,0,0,3.4);idle(h,T);const e=back(seg(u,0,.2),2.2);arms(h,[lerp(0,-1.55,e),0,-.25],[lerp(0,-1.55,e),0,.25]);h.face('shock',amp(T));});
 const W=ho({seed:111,p:'bao'}),c2=cam(50),h2=host(W.s),cot=Grp(W.s),mg=maygio(W.s,.8,0x8a8aa8),r=rng(3),rc=[...Array(16)].map((_,i)=>[B(W.s,.3+r()*.4,.2+r()*.3,.1,[0xd8b890,0x9a7a5a,0x6aa84a][i%3],0,0,0,{rad:.05,cast:false}),r(),r()]),ln=[...Array(9)].map((_,i)=>B(W.s,2.6,.1,.1,M(0xffffff,{op:.6}),0,0,0,{rad:.04,cast:false}));B(cot,.4,7,.4,0xff4a5a,0,3.2,0,{rad:.1});for(let i=0;i<4;i++)B(cot,.44,.7,.44,0xffffff,0,.8+i*1.7,0,{rad:.08});
 const Bk=shot(W.s,c2,P(-1,14.8,3.6),(u,T,k)=>{const sh=Math.sin(T*40)*.03;cot.position.set(-1.25,0,1.8);cot.rotation.z=-.09+sh;h2.position.set(2.75,2.5+Math.sin(T*13)*.2,2.1);h2.rotation.set(0,-.1,1.2+Math.sin(T*15)*.1);h2.scale.setScalar(.92);h2.face('shock',.8);still(h2);h2.head.rotation.z=.3;arms(h2,[-.2,0,-2.9],[-.2,0,2.9]);h2.legL.rotation.x=Math.sin(T*18)*.5;h2.legR.rotation.x=-Math.sin(T*18)*.5;mg.position.set(-2.5,5.5,-1.0);mg.tick(T,1,2);rc.forEach(([m,a,b],i)=>{const t=(T*1.5+a)%1;m.position.set(lerp(-5.5,5.5,t),b*6.4,a*4-.5);m.rotation.set(T*9+i,T*7,0);});ln.forEach((m,i)=>{const t=(T*2.2+i*.11)%1;m.position.set(lerp(-6,6,t),.4+(i*1.37%1)*6,1.5+(i%3)*.5);m.scale.x=Math.sin(t*PI)+.001;});});
 const X=ho({seed:115,p:'sang'}),c3=cam(50),h3=host(X.s),mg2=maygio(X.s,.66),cc=Grp(X.s);B(cc,.14,2.6,.14,0xffffff,0,-.6,0,{rad:.04});const bl=Grp(cc,0,.8,.14);for(let i=0;i<4;i++){const q=Grp(bl);q.rotation.z=i*PI/2;B(q,.5,1.1,.14,[0xff4a6a,0xffd23f,0x3a9af0,0x3ad07a][i],.22,.62,0,{rad:.1});}B(bl,.3,.3,.24,0xffffff,0,0,.06,{rad:.1});
 const Cc=shot(X.s,c3,P(1,14.4,3.5),(u,T,k)=>{at(h3,.5,0,2.2,-.1,1.08);say(h3,T,'joy');arms(h3,[0,0,-.3],[-1.9,0,.3]);cc.position.set(2.25,3.6,3.0);cc.scale.setScalar(.84);bl.rotation.z=-T*3;mg2.position.set(-2.2,5.0,-.6);mg2.tick(T,1,1);});
 return multi([A,Bk,Cc],cu('d1'));}
/* ===== 12: gió đẩy băng, băng đẩy đá, đá trượt, em bé bò ===== */
function s12(){const W=ho({seed:121,p:'sang',bun:1}),c=cam(50),mg=maygio(W.s,1.0),ib=bang(W.s,5.0,4.2,{seed:4});
 const A=shot(W.s,c,P(1,14.8,3.4),(u,T,k)=>{mg.position.set(-1.5,4.4+Math.sin(T*4)*.1,-.8);mg.tick(T,1,1.4);ib.position.set(lerp(-.6,1.3,k),.25,1.2);ib.rotation.y=.2;});
 const X=ho({seed:124,p:'sang',bun:1}),c2=cam(48),d=da(X.s,{arm:1}),i2=bang(X.s,3.8,4.6,{seed:7}),b=bui(X.s,8);
 const Bk=shot(X.s,c2,P(-1,14.2,3.3),(u,T,k)=>{const x=lerp(-.3,1.3,k);i2.position.set(x-3.0,.45,.9);i2.rotation.set(0,.1,0);at(d,x+.3,0,.7,-.05,1.12);d.slide(T,'shock',.4);d.b.rotation.z=-.08;});
 const Y=ho({seed:128,p:'chieu',bun:1}),c3=cam(48),d3=da(Y.s,{arm:1}),v=vet(Y.s,t=>[lerp(-3.4,0,t)+Math.sin(t*4)*-.9*(1-t),lerp(-24,0,t)],44,2.6,{c:0x6e4c34,c2:0x644430,e:0xc8a078}),sp=[...Array(10)].map((_,i)=>B(Y.s,.3,.3,.3,0x7a5438,0,0,0,{rad:.1,cast:false}));
 const Cc=shot(Y.s,c3,[[1.3,2.2,14.4],[-.1,2.6,13],[0,3.0,0],[0,3.2,0],.07,-.03],(u,T,k)=>{const z=lerp(-1.6,1.4,k);at(d3,Math.sin(T*3)*.15,0,z,Math.sin(T*3)*.14,1.14);d3.slide(T,'joy',.6);v(.97+.03*k);sp.forEach((m,i)=>{const t=(T*2+i*.1)%1,q=i&1?1:-1;m.position.set(q*(1.4+t*1.6),.2+t*2.2-t*t*2.4,z+.8-t);m.scale.setScalar(1-t*.7);});});
 const Z=ho({seed:131}),c4=cam(50),d4=da(Z.s,{arm:1}),eb=embe(Z.s,1.0),v4=vet(Z.s,t=>[lerp(-9,1.4,t),-.6],20,2.0);
 const Dd=shot(Z.s,c4,P(-1,14.4,3.1),(u,T,k)=>{const x=lerp(-.5,.5,k);at(d4,1.75+x*.7,0,-.4,.1,.8);d4.slide(T,'shock',.3);d4.b.rotation.y=-.3;v4(1);at(eb,-1.75+x*.9,0,1.8,.6,.95);eb.go(T);});
 return multi([A,Bk,Cc,Dd],cu('d2'));}
/* ===== 13: băng tan, chỉ còn vệt đường, đá có phép ===== */
function s13(){const W=ho({seed:141,p:'sang',bun:1}),c=cam(50),ic=matbang(W.s),d=da(W.s),sn=sun(W.s,2.2,7.9,-18,.66),L=[...Array(8)].map((_,i)=>{const g=Grp(W.s);g.sc=B(g,.5,.6,.5,M(0xffffff,{op:.6}),0,0,0,{rad:.2,cast:false});return g;});
 const A=shot(W.s,c,[[1.2,4.0,15],[-.1,4.4,14],[0,3.0,0],[0,3.2,0],.05,-.02],(u,T,k)=>{ic.op(1-eio(clamp(k*1.1)));sn.rotation.z=Math.sin(T)*.08;at(d,-.5,0,.6,.1,.98);d.live(T,'joy',.2);L.forEach((g,i)=>{const t=(T*.8+i/8)%1;g.position.set((i%4-1.5)*2+Math.sin(T*3+i)*.3,.3+t*4,-1+(i>>2)*3);g.scale.setScalar(Math.sin(t*PI)*1.1+.001);});});
 const X=ho({seed:145,p:'chieu'}),c2=cam(50),d2=da(X.s),v=vet(X.s,t=>[Math.sin(t*6.6)*2.6*(1-t*.6)-.2,lerp(-29,-.6,t)],66,1.9);
 const Bk=shot(X.s,c2,[[-1.2,6.6,14],[.1,8.4,13.6],[0,2.6,-5],[0,2.3,-6],-.04,.01],(u,T,k)=>{v(1);at(d2,-.1,0,.2,0,.9);d2.live(T,'happy',0);});
 const Y=ho({seed:149});Y.dark(.9);const c3=cam(48),d3=da(Y.s,{arm:1}),n=nonphep(d3.b,.92),w=duaphep(d3.A[1]),st=sao5(Y.s,8,0xffe14a),h=host(Y.s);n.position.set(.15,3.2,-.1);w.position.set(0,-1.5,.5);w.rotation.x=PI*.62;
 const Cc=shot(Y.s,c3,P(1,14.2,3.5),(u,T,k)=>{at(d3,.6,Math.abs(Math.sin(T*4))*.25,.2,-.1,.98);d3.live(T,'joy',.4);d3.arms([0,0,-.9],[-1.9+Math.sin(T*9)*.35,0,.5]);n.rotation.z=Math.sin(T*4)*.07;w.s.rotation.y=T*4;st(T,[-2.9,2.9,-.9,2.7,-.2,2.9,-3.0,1.6],[5.2,5.6,5.8,3.6,1.0,1.2,3.4,6.3],1.8);at(h,-2.1,0,2.3,.5,.8);idle(h,T);h.face('shock',amp(T));hoang(h,T);});
 return multi([A,Bk,Cc],cu('e1'));}
/* ===== 14: nằm im cả chục năm ===== */
function s14(){const W=ho({seed:151,p:'chieu'}),c=cam(48),d=da(W.s,{c:MAU[3]}),cm=chim(d.b),tb=Grp(d.b),ld=Grp(W.s),yr=['1 NĂM','4 NĂM','7 NĂM','10 NĂM'].map((t,i)=>{const b=bang2(ld,t,2.5,1.2,'#fff6e0',['#3a7af0','#22b86a','#ff8a2a','#ff3a5a'][i],{bd:0xffffff});return b;});cm.position.set(.5,3.2,-.1);{const l=[];for(let i=0;i<5;i++){l.push([-1.2+i*.28,2.3+i*.16,1.0-i*.02,0xffffff,.04,1.0-i*.12,.03]);l.push([-1.0+i*.05,2.0+i*.24,1.02,0xffffff,1.0-i*.1,.04,.03]);}Vox(tb,l,1,{cast:false,rad:.01,glow:.3});}
 const A=shot(W.s,c,P(1,14,3.5),(u,T,k)=>{W.dark(.5-.5*Math.cos(T*9));at(d,.3,0,.6,-.1,1.12);d.face('happy',0,true);d.b.scale.set(1,1+Math.sin(T*3)*.025,1);cm.live(T);const i=Math.min(3,Math.floor(k*4));yr.forEach((b,j)=>{b.visible=j===i;});ld.position.set(-1.9,4.9,1.4);ld.rotation.z=.05;ld.scale.setScalar(.8*(1+.16*Math.exp(-((k*4)%1)*8)));});
 const X=ho({seed:155,p:'sang'}),c2=cam(48),d2=da(X.s,{arm:1,c:MAU[3]}),v=vet(X.s,t=>[lerp(-3.2,0,t),lerp(-1.8,0,t)],9,2.3),b=bui(X.s,12),cm2=chim(X.s);
 const Bk=shot(X.s,c2,P(-1,14.2,3.4),(u,T,k)=>{const f=eo(seg(u,.2,1.1)),x=lerp(-1.1,.9,f);at(d2,x,0,lerp(-.4,.8,f),.15,1.08);d2.slide(T,'joy',.5);if(u<.25){d2.b.scale.y=1+Math.sin(u/.25*PI)*.18;}d2.arms([0,0,-2.5+Math.sin(T*12)*.2],[0,0,2.5-Math.sin(T*12)*.2]);v(f);b(T,x-1.3,.2,-.8,1.1,f>0?1:0);at(cm2,lerp(-.6,-2.6,f),3.3+f*2.2,.4,-.6,1);cm2.live(T*3);});
 return multi([A,Bk],cu('e2'));}
/* ===== 15: hòn bự nhất chưa bắt được quả tang ===== */
function s15(){const W=ho({seed:161,p:'chieu'}),c=cam(50),d=da(W.s),h=host(W.s),L=[0,1].map(i=>da(W.s,{seed:i+3,c:MAU[i+1]}));
 const A=shot(W.s,c,[[1.4,2.3,15.4],[-.1,2.8,14.2],[0,3.5,0],[0,3.7,0],.06,-.02],(u,T,k)=>{at(d,.9,0,-1.6,-.1,1.72);d.live(T,'happy',0);at(h,-2.2,0,2.3,.5,.8);say(h,T);up1(h,T);L.forEach((q,i)=>{at(q,[2.6,1.1][i],0,[2.4,3.0][i],-.2,.36);q.live(T+i,'joy',.3);});});
 const X=ho({seed:165});X.dark(1);const c2=cam(50),d2=da(X.s,{arm:1}),h2=host(X.s),dp=denpin(h2.armR);dp.position.set(0,-1.0,.5);dp.rotation.x=PI/2+.02;
 const Bk=shot(X.s,c2,P(-1,14.6,3.6),(u,T,k)=>{at(d2,1.25,0,-.2,-.25,1.34);d2.live(T,'shock',.3);d2.arms([0,0,-2.6],[0,0,2.6]);d2.b.position.x=Math.sin(T*44)*.02;at(h2,-2.0,0,2.2,1.15,.96);idle(h2,T);h2.face('angry',amp(T));arms(h2,[0,0,-.4],[-1.6,0,-.05]);});
 return multi([A,Bk],cu('e3'));}
/* ===== 16: hòn đá đi đâu? ===== */
function s16(){const s=STU('#ffb03a','#ff5a7a',0xffe8a8,0xfff0d8,0xffdcc4),c=cam(50),h=host(s),d=da(s,{arm:1}),vl=vali(d.A[1],.62),q=qms(s,2,.28);vl.position.set(0,-2.1,.2);
 const A=shot(s,c,P(1,14.6,3.5),(u,T,k)=>{spin(s,T,.5);at(d,1.3,0,.6,-.25,.96);d.slide(T,'joy',.3);d.arms([0,0,-2.4+Math.sin(T*12)*.2],[0,0,.35]);at(h,-1.75,0,2.2,.4,1.0);say(h,T);point(h,T);popq(q,u,T,[-2.7,2.8],[5.3,5.5],-.6,.1);});
 const s2=STU('#4ac8ff','#5a5af0',0xc0f0ff,0xe0f6ff,0xcceaff),c2=cam(50),h2=host(s2),d2=da(s2,{arm:1}),n=nonphep(d2.b,.0001),R=['ĐI BIỂN?','ĐI CHỢ?','VỀ QUÊ?'].map((t,i)=>bang2(s2,t,2.5,.84,['#3a7af0','#22b86a','#ff4a5a'][i],'#ffffff',{bd:0xffffff}));
 const Bk=shot(s2,c2,P(-1,14.8,3.5),(u,T,k)=>{spin(s2,T,.4);at(d2,1.55,0,.9,-.2,.86);d2.live(T,'joy',.3);d2.arms([0,0,-2.3+Math.sin(T*11)*.2],[0,0,2.3-Math.sin(T*11)*.2]);at(h2,-1.55,0,2.0,.2,1.0);idle(h2,T);h2.face('joy',amp(T));arms(h2,[-.2,0,-2.2+Math.sin(T*8)*.12],[-.2,0,2.2-Math.sin(T*8)*.12]);const hi=Math.floor(T*3.2)%3;R.forEach((q,i)=>{const on=i===hi&&u>.4,e=back(seg(u,.04+i*.09,.26+i*.09),1.9);q.position.set([-2.05,.0,2.05][i],[5.1,6.05,5.1][i]+(on?.15:0),[-.2,-.8,-.2][i]);q.scale.setScalar(e*(on?.98:.82)+.001);q.rotation.z=[.06,0,-.06][i];});},eio);
 return multi([A,Bk],cu('g1'));}
const s17=()=>outroScene(amp,s=>{const a=da(s,{arm:1});return(u,T)=>{a.position.set(1.6,.8,.9);a.rotation.y=-.24;a.scale.setScalar(.78);a.live(T,'joy',.3);a.arms([0,0,-2.3+Math.sin(T*12)*.25],[0,0,2.3-Math.sin(T*12)*.25]);a.b.position.y=Math.abs(Math.sin(T*8))*.25;};});
const PALT=['#a0623a','#1a8ad8','#ff7a3a','#5a3ae0','#12a594'];
const KD=['whip','drop','zoom','bars','spin','ink','shake','whip','blocks','iris','zoom','drop','whip','spin','shake','ink','blocks','whip','zoom','bars','drop','iris','spin'];
export const TR=(()=>{const P=[];KEY.forEach((k,i)=>{if(i)P.push([SH[i],1]);cu(k).forEach(t=>P.push([t,0]));});return P.map(([t],i)=>{const k=KD[i%KD.length];return[t,k,i&1?-1:1,...(k==='iris'||k==='ink'?[PALT[i%5]]:[])];});})();
export const BUILD=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15,s16,s17];

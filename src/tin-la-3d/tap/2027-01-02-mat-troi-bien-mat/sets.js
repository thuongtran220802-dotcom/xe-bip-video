import {THREE,clamp,lerp,seg,eo,eio,back,rng,M,G,B,Grp,Vox,sky,glow,stars,lights,person,host} from './kit.js';
import {outroScene} from './outro.js';import {S as K,END,CAP} from './data.js';
import {kk,amp,blink,PI,f3,look,mix,cam,pan,arms,idle,walk,still,cheer,tex,card,pix,studio,confetti,dog} from './base.js';
import {bang2,khoi,chu,IC,DG,Q,wpos,world,troi,trang,nhatthuc,samac,lacda,dongco,hoa,ong,huou,ga,kinh,bamgio,cup,phanluc,thienvan,diacau,duong,vec,saigon,vutru,khoahoc,dan,onggia} from './props.js';
export {kk};
export const wt=k=>CAP.filter(c=>c.a>=K[k][0]-.01&&c.a<K[k][1]).flatMap(c=>c.w.map(w=>w[1]));
export const KEY=['h1','h2','h3','a1','a2','a3','b1','b2','b3','c1','c2','d1','d2','f1','f2','e1','e2','g1','z1'];
const CT={h1:[5],h2:[5],h3:[5],a1:[2],a2:[4,8],a3:[4,7],b1:[5,9,12],b2:[3,8],b3:[5],c1:[5,11],c2:[5],d1:[2,9],d2:[3,11],f1:[7,13,18],f2:[],e1:[3,8],e2:[],g1:[7],z1:[]};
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
const sao5=(s,n=5,c=0xffe14a,k=.16)=>{const L=[...Array(n)].map((_,i)=>pix(s,IC.star,k,i&1?0xffffff:c,0,0,0,k,{glow:.8}));return(T,X,Y,z=1.2,on=1)=>L.forEach((g,i)=>{const e=Math.max(0,Math.sin(T*5+i*1.7))*on;g.position.set(X[i],Y[i],z);g.scale.setScalar(e*1.1+.001);g.rotation.z=Math.sin(T*2+i)*.4;});};
const nam=(s,str,c,y=4.6,k=.5)=>{const d=chu(s,str,k,c,{glow:.2});return(u,T,z=-1,x=0)=>{d.d.forEach((g,i)=>{const e=back(seg(u,.02+i*.07,.22+i*.07),1.8);g.position.y=lerp(11,0,Math.min(1.03,e))+Math.sin(T*6+i)*.08;g.rotation.y=Math.sin(T*2+i)*.15;});d.position.set(x,y,z);};};
/* máy quay: q = hướng đi ngang, z = khoảng cách, y = điểm nhìn */
const P=(q=1,z=15,y=3.6,o={})=>[[1.5*q,(o.cy??2.9),z+1.2],[-.1*q,(o.cy??2.9)+.6,z],[0,y-.15,o.lz??0],[0,y+.1,o.lz??0],.05*q,-.02*q];
const shot=(s,c,p,fn,e=eo)=>({s,c,up(u,T,k){fn(u,T,k);pan(c,e(k),...p);}});
const STU=(a,b,r,f0,f1)=>studio(a,b,f0,f1,{ray:r,hg:0xa880b0});
/* ===== 0: giữa trưa, mặt trời biến mất ===== */
function s0(){const W=samac({seed:3}),s=W.s,c=cam(50),sun=troi(s,{legs:0,arms:0}),mn=trang(s,{legs:0,arms:0}),nt=nhatthuc(s),h=host(s),ld=lacda(s);
 const A=shot(s,c,P(1,14.4,3.75),(u,T,k)=>{const f=eo(seg(u,-.05,.5)),on=u>.5;W.dark(eio(seg(u,.1,.55)));sun.visible=mn.visible=!on;nt.visible=on;const X=1.3,Y=6.35,Z=-12,S=1.55;at(sun,X,Y,Z,0,S);sun.live(T,'shock',.5);at(mn,lerp(X+6,X,f),lerp(Y+1.6,Y,f),Z+4.4,0,1.3);mn.live(T,'joy',.4);if(on){at(nt,X,Y,Z,0,1.55*(1+.25*Math.exp(-(u-.5)*9)));nt.tick(T,'happy',.0,Math.exp(-(u-.5)*5));}
  at(h,-1.6,0,2.6,.4,1.06);idle(h,T);h.face('shock',amp(T));hoang(h,T);at(ld,3.1,0,-2.2,-.9,.86);ld.live(T,1);});
 const W2=samac({seed:9,palms:[[-5.2,-7,.9],[4.9,-5,.72]]}),c2=cam(54),n2=nhatthuc(W2.s),h2=host(W2.s),d=nam(W2.s,'6:23',[0xffe14a,0xffffff,0xffe14a,0xffffff],0,.34);W2.dark(1);
 const Bk=shot(W2.s,c2,[[-1.4,1.7,15],[.2,2.2,13.4],[0,4.2,0],[0,4.5,0],-.08,.02],(u,T,k)=>{at(n2,-.5,7.3,-14,0,2.05+.5*Math.exp(-u*8)+k*.25);n2.tick(T,'joy',.2);at(h2,1.75,0,3.0,-.3+Math.sin(T*3)*.15,.84);idle(h2,T);h2.face('shock',amp(T));hoang(h2,T);d(-1,T,-60);});
 return multi([A,Bk],cu('h1'));}
/* ===== 1: ban ngày tối thui, sao hiện ra ===== */
function s1(){const W=dongco({seed:5}),c=cam(50),a=dan(W.s,0),b=dan(W.s,3),tb=Grp(W.s),g=ga(W.s),sun=troi(W.s,{legs:0,arms:0});{const l=[[0,1.25,0,0xb8743e,3.4,.26,1.8]];for(const x of[-1.4,1.4])for(const z of[-.6,.6])l.push([x,.6,z,0x8a5430,.24,1.2,.24]);l.push([-.7,1.55,.2,0xffffff,.8,.34,.8],[-.7,1.75,.2,0xffe9b0,.6,.2,.6],[.8,1.55,.1,0xff5a6a,.7,.34,.7],[.8,1.75,.1,0x7ad05a,.5,.16,.5]);Vox(tb,l,1,{rad:.1});}
 const A=shot(W.s,c,P(-1,14.6,3.5),(u,T,k)=>{W.dark(eio(seg(u,.12,.62)));at(sun,2.6,7.6,-12,0,lerp(1.2,.001,eio(seg(u,.1,.5))));sun.live(T,'shock');at(tb,0,0,1.7);at(a,-2.0,0,.4,.45,1.06);at(b,2.0,0,.4,-.45,1.06);for(const p of[a,b]){idle(p,T+p.position.x);p.face(u>.3?'shock':'joy',.4);if(u>.3)hoang(p,T);else arms(p,[-1.2,.3,0],[-1.2+Math.sin(T*14)*.3,-.3,0]);}at(g,0,0,3.9,.5,.74);g.live(T,u>.3?1:0);});
 const W2=dongco({seed:11,cay:[[-5.6,-7,1.0],[5.4,-6,.9]]}),c2=cam(56),h=host(W2.s),L=[...Array(13)].map((_,i)=>pix(W2.s,i%3?['..X..','.XXX.','XXXXX','.XXX.','..X..']:['...X...','...X...','..XXX..','XXXXXXX','..XXX..','...X...','...X...'],i%3?.11:.1,[0xffe14a,0xffffff,0x9fe8ff][i%3],0,0,0,.16,{glow:1.1})),r=rng(8),PS=L.map((_,i)=>[(i%5-2)*1.9+(r()-.5)*.9,5.0+(i/5|0)*1.35+r()*.9,-3-r()*2,.7+r()*.7]);W2.dark(1);
 const Bk=shot(W2.s,c2,[[1.3,1.9,15.6],[-.1,2.1,14.4],[0,3.9,0],[0,4.5,0],.07,-.02],(u,T,k)=>{at(h,0,0,2.0,.25+Math.sin(T*1.6)*.2,1.04);say(h,T,'joy');arms(h,[-2.4,.1,-.35],[-2.4,-.1,.35]);L.forEach((q,i)=>{const[x,y,z,k_]=PS[i],e=back(seg(u,.02+i*.045,.2+i*.045),2.4);q.position.set(x,y+Math.sin(T*2+i)*.1,z);q.scale.setScalar(e*k_*(1+.22*Math.sin(T*9+i*2))+.001);q.rotation.z=Math.sin(T*2+i)*.35;});});
 return multi([A,Bk],cu('h2'));}
/* ===== 2: bắt đầu từ sự trùng hợp ===== */
function s2(){const s=STU('#ff7a5a','#c0308a',0xffb89a,0xffe0d0,0xffcdb8),c=cam(50),h=host(s);
 const A=shot(s,c,P(1,14,3.5),(u,T,k)=>{spin(s,T,.4);at(h,0,0,2.2,Math.sin(T*1.6)*.15,1.14);say(h,T);arms(h,[-1.4-Math.sin(T*4)*.15,.5,0],[-1.4+Math.sin(T*4)*.15,-.5,0]);},eio);
 const V=vutru({seed:3}),c2=cam(50),a=troi(V.s),b=trang(V.s),st=sao5(V.s,5),pf=khoi(V.s,12);
 const Bk=shot(V.s,c2,P(-1,15,3.7),(u,T,k)=>{V.tick(T);const e=eo(seg(u,0,.32)),q=Math.max(0,1-Math.abs(u-.36)*6);at(a,lerp(-6,-1.8,e),3.3,0,.3,.8);at(b,lerp(6,1.8,e),3.3,0,-.3,.8);a.live(T,'joy',.5);b.live(T,'joy',.5);a.arms([0,0,-.6],[-1.2,0,2.0+Math.sin(T*9)*.2]);b.arms([-1.2,0,-2.0-Math.sin(T*9)*.2],[0,0,.6]);a.b.position.y+=Math.abs(Math.sin(T*8))*.25;b.b.position.y+=Math.abs(Math.cos(T*8))*.25;pf((u-.3)/.45,0,4.9,.2,.5);st(T,[-2.6,2.7,-.1,-2.4,2.5],[6.4,6.3,6.7,.6,.7],1);});
 return multi([A,Bk],cu('h3'));}
/* ===== 3: mặt trời to gấp 400 lần ===== */
function s3(){const s=STU('#3aa8ff','#2a3ad8',0xa8dcff,0xd8f0ff,0xc0e0ff),c=cam(48),a=troi(s);
 const A=shot(s,c,P(1,14.6,3.6),(u,T,k)=>{spin(s,T,.5);at(a,0,3.0,.4,0,1.16+.1*Math.exp(-u*8));a.live(T,'joy',.5);a.arms([0,0,-1.9+Math.sin(T*9)*.25],[0,0,1.9-Math.sin(T*9)*.25]);a.ry.rotation.z=T*1.2;});
 const V=vutru({seed:6}),c2=cam(50),b=troi(V.s,{legs:0,arms:0}),m=trang(V.s),d=nam(V.s,'X400',[0xffffff,0xffe14a,0xffe14a,0xffe14a],0,.3);
 const Bk=shot(V.s,c2,[[-1.2,3.0,16],[.3,3.5,14.8],[0,3.5,0],[0,3.7,0],-.05,.02],(u,T,k)=>{V.tick(T);const g=eo(seg(u,0,.4));at(b,-1.9,3.7,-7,.15,lerp(1.2,3.1,g));b.live(T,'joy',.2);at(m,2.45,.95,2.2,-.4,.34);m.live(T,'shock',.5);m.arms([0,0,-2.6+Math.sin(T*16)*.3],[0,0,2.6-Math.sin(T*16)*.3]);m.b.position.y+=Math.abs(Math.sin(T*10))*.9;d(-1,T,-80);});
 return multi([A,Bk],cu('a1'));}
/* ===== 4: nhưng ở xa cũng gấp 400 lần ===== */
function s4(){const V=vutru({seed:9}),c=cam(50),a=troi(V.s,{legs:0}),ln=[...Array(14)].map((_,i)=>B(V.s,.22,.22,.22,M(0xffffff,{e:0x8af0ff,ei:.9}),0,0,0,{rad:.07,cast:false}));
 const A=shot(V.s,c,P(1,15,3.6),(u,T,k)=>{V.tick(T);const f=eio(seg(u,.05,.7));at(a,lerp(0,1.9,f),lerp(3.2,5.6,f),lerp(2.0,-16,f),0,1.1);a.live(T,'happy',.2);a.arms([0,0,-.5],[0,0,2.5+Math.sin(T*14)*.35]);ln.forEach((m,i)=>{const t=i/13*f;m.position.set(lerp(-1.6,1.9,t),lerp(.2,5.6,t),lerp(5,-16,t));m.visible=f>.05;m.scale.setScalar(1+t*1.6);});});
 const V2=vutru({seed:12,sky:[[-1,'#0a2a5a'],[-.2,'#1a5a9a'],[.2,'#14407a'],[1,'#081a44']]}),c2=cam(50),e=diacau(V2.s,7,.2),m=trang(V2.s,{legs:0,arms:0}),b=troi(V2.s,{legs:0,arms:0}),dt=[...Array(17)].map((_,i)=>B(V2.s,.16,.16,.16,M(0xffe14a,{e:0xffb02e,ei:.9}),0,0,0,{rad:.05,cast:false})),h=host(V2.s);
 const Bk=shot(V2.s,c2,[[-1.5,3.2,15.6],[.2,3.6,14.6],[0,3.5,0],[0,3.7,0],-.05,.02],(u,T,k)=>{V2.tick(T);at(e,-2.1,.9,1.6,T*.6,.95);at(h,-2.1,2.35,1.6,.4,.46);say(h,T);point(h,T);at(m,-.3,3.2,.6,.2,.27);m.live(T);at(b,2.6,6.0,-4.5,-.2,.82+.08*Math.exp(-u*8));b.live(T,'joy',.2);const g=eo(seg(u,.02,.4));dt.forEach((q,i)=>{const t=i/16;q.visible=t<=g&&t>.09&&!(t>.24&&t<.36)&&t<.84;q.position.set(lerp(-1.6,2.6,t),lerp(1.9,6.0,t),lerp(2.2,-4.5,t));q.scale.setScalar(1+.35*Math.sin(T*12-i));});});
 const W=dongco({seed:15}),c3=cam(50),a3=troi(W.s,{legs:0,arms:0}),m3=trang(W.s,{legs:0,arms:0}),h3=host(W.s),eq=pix(W.s,DG['='],.34,0xffffff,0,0,0,.3,{glow:.5});
 const Cc=shot(W.s,c3,[[1.4,2.2,15.8],[-.1,2.6,14.8],[0,3.5,0],[0,3.75,0],.05,-.02],(u,T,k)=>{const e_=back(seg(u,.05,.28),1.8),f_=back(seg(u,.16,.38),1.8);at(a3,-2.05,5.0,-1.2,.1,.7*e_+.001);a3.live(T,'joy',.3);at(m3,2.05,5.0,-1.2,-.1,.84*f_+.001);m3.live(T,'joy',.3);eq.position.set(0,5.0,-.4);eq.scale.setScalar(back(seg(u,.3,.5),2)*.9+.001);eq.rotation.y=Math.sin(T*3)*.3;at(h3,0,0,2.6,Math.sin(T*2)*.2,.9);say(h3,T);arms(h3,[-.2,0,-2.2+Math.sin(T*8)*.1],[-.2,0,2.2-Math.sin(T*8)*.1]);});
 return multi([A,Bk,Cc],cu('a2'));}
/* ===== 5: mặt trăng chạy ngang, che kín mít ===== */
function s5(){const W=dongco({seed:18,day:[[-1,'#ffe0b0'],[0,'#fff0c8'],[.2,'#ffb0c8'],[1,'#8a5af0']],cay:[[-5.8,-9,1.1],[5.8,-8,1.0]]}),c=cam(50),a=troi(W.s,{legs:0}),m=trang(W.s);
 const A=shot(W.s,c,P(1,15,3.7),(u,T,k)=>{at(a,1.7,4.6,-2.4,-.25,.98);a.live(T,'shock',.5);a.arms([-.4,0,-2.3+Math.sin(T*18)*.3],[-.4,0,2.3-Math.sin(T*18)*.3]);at(m,lerp(-4.6,-1.0,k),2.1,2.2,.5,.8);m.run(T);});
 const W2=samac({seed:21,palms:[[-5.2,-6,.8],[5.4,-5,.7]]}),c2=cam(46),a2=troi(W2.s,{legs:0,arms:0}),m2=trang(W2.s,{legs:0,arms:0});
 const Bk=shot(W2.s,c2,[[-.8,3.3,15],[.1,3.6,13.6],[0,3.7,0],[0,3.8,0],-.04,.01],(u,T,k)=>{const f=eo(clamp(k*1.5));W2.dark(eio(clamp(k*1.25)));at(a2,0,3.6,-1.5,0,1.1);a2.live(T,'hurt',.4);at(m2,lerp(5.2,0,f),lerp(4.4,3.6,f),1.9,0,1.0);m2.live(T,'joy',.4);});
 const W3=samac({seed:25}),c3=cam(50),n=nhatthuc(W3.s),h=host(W3.s),ld=lacda(W3.s);W3.dark(1);
 const Cc=shot(W3.s,c3,[[1.3,2.2,15.6],[-.1,2.6,14.2],[0,3.6,0],[0,3.9,0],.05,-.02],(u,T,k)=>{at(n,0,6.5,-10,0,1.95+.4*Math.exp(-u*7));n.tick(T,'joy',.3,Math.exp(-u*5));at(h,-1.7,0,2.6,.25,.98);say(h,T,'joy');cheer(h,T,.8);h.face('joy',amp(T));at(ld,1.9,0,1.0,-.7,.78);ld.live(T,1);});
 return multi([A,Bk,Cc],cu('a3'));}
/* ===== 6: mùng 2 tháng 8, trăng tới gần ===== */
function s6(){const s=STU('#22c89a','#0a7aa8',0xa0ffe0,0xd4fff0,0xbcf4e4),c=cam(50),n=nam(s,'2/8',[0xffe14a,0xffffff,0xff5a7a],5.1,.56),h=host(s),a=troi(s,{legs:0});
 const A=shot(s,c,P(1,14.8,3.5),(u,T,k)=>{spin(s,T,.5);n(u,T,-1.4);at(h,-1.5,0,2.2,.25,.94);say(h,T);up1(h,T);at(a,1.9,1.9,1.4,-.25,.56);a.live(T,'joy',.3);});
 const V=vutru({seed:14}),c2=cam(54),e=diacau(V.s,9,.2),m=trang(V.s);
 const Bk=shot(V.s,c2,[[-1.2,3.2,15],[.2,3.6,14.2],[0,3.5,0],[0,3.7,0],-.06,.02],(u,T,k)=>{V.tick(T);at(e,-2.3,.9,2.4,T*.5,1);const f=eo(clamp(k*1.15));at(m,lerp(3.4,1.35,f),lerp(7.0,4.3,f),lerp(-16,2.0,f),-.3,.95);m.live(T,'happy',.3);m.arms([-1.3,0,-.3],[-1.3,0,.3]);m.L.forEach((l,i)=>l.rotation.x=Math.sin(T*14+i*PI)*.8);});
 const s3=STU('#8a6aff','#3a2ac0',0xc8b8ff,0xe0d8ff,0xd0c8ff),c3=cam(50),m3=trang(s3),ar=[0,1,2].map(()=>pix(s3,IC.up,.24,0xffe14a,0,0,0,.3,{glow:.5}));
 const Cc=shot(s3,c3,P(1,14.6,3.6),(u,T,k)=>{spin(s3,T,.5);const f=back(seg(u,.04,.34),2.6);at(m3,0,lerp(1.6,3.0,f),.4,0,lerp(.5,1.24,f));m3.live(T,'joy',.5);m3.arms([0,0,-1.4],[0,0,1.4]);m3.b.scale.set(1+.04*Math.sin(T*18),1+.04*Math.cos(T*18),1);ar.forEach((g,i)=>{const q=(T*1.4+i/3)%1;g.position.set([-3.0,3.0,-2.8][i],2+q*3.6,1);g.scale.setScalar(Math.sin(q*PI)+.001);});});
 const W=samac({seed:31}),c4=cam(50),nt=nhatthuc(W.s),h4=host(W.s),bg=bamgio(W.s,'6:23',.62);W.dark(1);
 const Dd=shot(W.s,c4,[[-1.3,2.4,15.4],[.1,2.8,14.2],[0,3.5,0],[0,3.75,0],-.05,.02],(u,T,k)=>{at(nt,1.0,6.4,-10,0,1.9);nt.tick(T,'joy',.3);at(h4,-1.7,0,2.4,.3,.98);say(h4,T,'joy');point(h4,T);bg.position.set(1.75,1.7,2.0);bg.scale.setScalar(.62*back(seg(u,0,.24),2)+.001);bg.rotation.set(0,-.2,Math.sin(T*22)*.06);});
 return multi([A,Bk,Cc,Dd],cu('b1'));}
/* ===== 7: 6 phút 23 giây ===== */
function s7(){const W=samac({seed:35,cot:1,kt:0,palm:0}),c=cam(52),n=nhatthuc(W.s),ld=lacda(W.s);W.dark(1);
 const A=shot(W.s,c,[[1.4,1.9,16],[-.1,2.5,14.6],[0,3.6,0],[0,3.9,0],.06,-.01],(u,T,k)=>{at(n,0,6.2,-11,0,1.9);n.tick(T,'happy');at(ld,-1.75,0,1.6,.5,.9);ld.live(T,1);});
 const s2=STU('#ff5a7a','#8a1ac0',0xffa8c8,0xffd8e4,0xffc4d6),c2=cam(48),bg=bamgio(s2,'6:23',1.1),h=host(s2);
 const Bk=shot(s2,c2,P(-1,14.6,3.5),(u,T,k)=>{spin(s2,T,.7);const e=back(seg(u,0,.26),2);bg.position.set(0,3.9,0);bg.scale.setScalar(1.1*e+.001);bg.rotation.set(0,Math.sin(T*2.4)*.16,Math.sin(T*20)*.02*(1+2*Math.exp(-u*4)));bg.d.d.forEach((g,i)=>g.scale.setScalar(1+.1*Math.max(0,Math.sin(T*9-i))));at(h,-1.95,0,2.8,.35,.76);say(h,T,'joy');point(h,T);});
 const s3=STU('#ffc62e','#ff6a2a',0xfff2a8,0xfff0c8,0xffe29a),c3=cam(50),n3=nhatthuc(s3),cp=cup(s3,1.15),bk=Grp(s3),cf=confetti(s3,56),h3=host(s3);B(bk,3.0,1.2,2.4,0xffffff,0,.6,0,{rad:.14});B(bk,2.4,.1,1.8,0xff4a6a,0,1.22,0,{rad:.05});n3.traverse(o=>{if(o.isSprite)o.material.opacity=0;});
 const Cc=shot(s3,c3,P(1,15,3.6),(u,T,k)=>{spin(s3,T,.6);cf(T);bk.position.set(1.0,0,-.4);at(n3,1.0,3.75+Math.abs(Math.sin(T*7))*.25,-.2,0,.84);n3.tick(T,'joy',.5);const e=back(seg(u,.08,.34),2);cp.position.set(1.95,0,2.4);cp.scale.setScalar(.72*e+.001);cp.rotation.y=Math.sin(T*2)*.3;at(h3,-1.75,0,2.2,.3,1.0);say(h3,T,'joy');cheer(h3,T,.9);h3.face('joy',amp(T));});
 return multi([A,Bk,Cc],cu('b2'));}
/* ===== 8: đợi tới năm 2114 ===== */
function s8(){const s=STU('#4ac8f0','#1a6ad8',0xa8ecff,0xd8f6ff,0xc0ecff),c=cam(50),h=host(s),q=qms(s,2,.34);
 const A=shot(s,c,P(1,14.2,3.5),(u,T,k)=>{spin(s,T,.4);at(h,0,0,2.2,Math.sin(T*2)*.15,1.1);say(h,T);arms(h,[0,0,-.3],[-2.2,-.75,0]);h.head.rotation.z=.14;popq(q,u,T,[-2.6,2.7],[5.4,5.6],0,.1);});
 const W=dongco({seed:37,day:[[-1,'#ffc8a0'],[0,'#ffd8b0'],[.2,'#ff9ab0'],[1,'#7a5ad8']],cay:[[-5.8,-7,1.15],[5.8,-8,1.1]]}),c2=cam(50),o=onggia(W.s),gh=Grp(W.s),tv=thienvan(W.s,.94),d=nam(W.s,'2114',[0xffe14a,0xffffff,0xffe14a,0xffffff],5.5,.46),wb=Grp(W.s);{const l=[[0,1.0,0,0x9a5a30,2.0,.26,1.5],[0,2.1,-.7,0x9a5a30,2.0,2.2,.24]];for(const x of[-.8,.8])for(const z of[-.5,.5])l.push([x,.5,z,0x7a4420,.24,1,.24]);for(const x of[-1.0,1.0])l.push([x,1.55,.1,0x7a4420,.22,.2,1.4]);Vox(gh,l,1,{rad:.08});}
 const Bk=shot(W.s,c2,P(-1,14.8,3.5),(u,T,k)=>{d(u,T,-1.8);gh.position.set(-.8,0,1.4);gh.rotation.x=Math.sin(T*3)*.06;at(o,-.8,.35+Math.sin(T*3)*.03,1.5,.1,.98);o.legL.rotation.x=o.legR.rotation.x=-1.4;o.face('happy',.0,Math.sin(T*2.2)>-.4);o.head.rotation.z=Math.sin(T*2.2)*.12;arms(o,[-.9,.2,0],[-.9,-.2,0]);tv.position.set(2.1,0,1.8);tv.rotation.y=.4;});
 return multi([A,Bk],cu('b3'));}
/* ===== 9: động vật hết hồn, bầy ong im re ===== */
function s9(){const W=dongco({seed:41}),c=cam(50),g=ga(W.s),d=dog(W.s),hu=huou(W.s,.8),b=ong(W.s,.9);
 const A=shot(W.s,c,P(1,15,3.6),(u,T,k)=>{W.dark(eio(seg(u,.1,.6)));at(hu,1.7,0,-1.4,-.3,.82);hu.live(T,1);hu.b.position.y=Math.abs(Math.sin(T*11))*.3;at(d,-1.9,Math.abs(Math.sin(T*12))*.35,1.2,.35,1.0);d.go(T*.3);at(g,.5,0,3.0,-.2,1.0);g.live(T,1);at(b,-1.3,4.9+Math.sin(T*9)*.3,1,.3,.9);b.fly(T);});
 const mk=(sd)=>{const X=dongco({seed:sd,hoa:12,cay:[[-6,-9,1.1],[6,-8,1.0]]}),F=[[-2.1,0,1.0,0xff5a8a,1.5],[.1,0,1.9,0xffd23f,1.25],[2.2,0,.6,0xa05aff,1.55]].map(q=>{const f=hoa(X.s,q[3],q[4]);f.position.set(q[0],q[1],q[2]);return f;}),O=[0,1,2,3].map(()=>ong(X.s,.86));return{X,F,O};};
 const m=mk(44),c2=cam(48);
 const Bk=shot(m.X.s,c2,P(-1,14.2,3.5),(u,T,k)=>{m.X.dark(eio(clamp(k*1.5-.45)));m.F.forEach((f,i)=>f.rotation.z=Math.sin(T*3+i)*.07);m.O.forEach((o,i)=>{const a=T*2.6+i*1.6;at(o,Math.cos(a)*(1.7+i*.22),4.3+Math.sin(a*1.4+i)*1.2,1.4+Math.sin(a)*1.0,Math.sin(a)>0?-.5:.5,.98);o.fly(T+i);});});
 const n=mk(47),c3=cam(46),nt=nhatthuc(n.X.s),zz=[0,1,2].map(i=>bang2(n.X.s,['SUỴT!','…','…'][i],1.9,.8,'#ffffff','#2a2250',{bd:0x8af0ff}));n.X.dark(1);
 const Cc=shot(n.X.s,c3,P(1,13.6,3.4),(u,T,k)=>{at(nt,1.5,7.0,-11,0,1.3);nt.tick(T);n.F.forEach((f,i)=>{const h=[3.55,2.95,3.65][i];at(n.O[i],[-2.1,.1,2.2][i],h-.1+Math.exp(-u*9)*1.5,[1.35,2.3,.95][i],[.2,0,-.2][i],1.1);n.O[i].im(T);f.rotation.z=0;});n.O[3].visible=false;zz.forEach((z,i)=>{z.visible=i===0;z.position.set(-.7,5.1,1.6);z.scale.setScalar(back(seg(u,.14,.36),2)+.001);z.rotation.z=.07;});});
 return multi([A,Bk,Cc],cu('c1'));}
/* ===== 10: hươu cao cổ chạy vòng vòng ===== */
function s10(){const s=STU('#ff9a2a','#e0405a',0xffd89a,0xffe8c8,0xffd6ac),c=cam(48),a=huou(s,1.05),q=qms(s,2,.3);
 const A=shot(s,c,P(-1,14.6,3.7),(u,T,k)=>{spin(s,T,.5);at(a,.2,-1.1,0,-.35+Math.sin(T*2)*.1,1.1);a.live(T,1);a.h.rotation.set(.12,Math.sin(T*3)*.15,Math.sin(T*9)*.06);a.n.rotation.set(.1,0,Math.sin(T*3)*.05);a.b.position.x=Math.sin(T*40)*.03;popq(q,u,T,[-2.3,2.35],[4.6,4.3],1,.08);});
 const W=dongco({seed:51,dry:1,gnd:0xe0c070,day:[[-1,'#ffe0a0'],[0,'#fff0c0'],[1,'#6ac0ff']]}),c2=cam(52),L=[0,1,2,3].map(()=>huou(W.s,.66)),n=nhatthuc(W.s),pf=[0,1,2,3].map(()=>khoi(W.s,6,[0xf0e0b0,0xe0d0a0,0xfff0d0])),h=host(W.s);W.dark(1);
 const Bk=shot(W.s,c2,[[1.2,4.4,16],[-.2,5.0,15],[0,3.2,0],[0,3.5,0],.05,-.02],(u,T,k)=>{at(n,0,7.4,-12,0,1.5);n.tick(T,'joy',.3);L.forEach((g,i)=>{const a=T*2.5+i*PI/2,x=Math.cos(a)*2.55,z=-.4+Math.sin(a)*2.8;at(g,x,0,z,-a,.66);g.go(T+i*.2,16);pf[i](((T*3+i*.25)%1),x+Math.sin(a)*.9,.3,z-Math.cos(a)*.9,.3);});at(h,0,0,-.4,Math.sin(T*5)*.9,.62);idle(h,T);h.face('shock',.5);hoang(h,T);});
 return multi([A,Bk],cu('c2'));}
/* ===== 11: khoan đã, tin đồn sai ===== */
function s11(){const s=STU('#ff3a4a','#8a1a5a',0xff9aa4,0xffc4c8,0xffb0b8),c=cam(50),h=host(s);
 const A=shot(s,c,[[.8,2.8,14],[-.2,3.0,11.2],[0,3.2,3],[0,3.1,3],.09,-.02],(u,T,k)=>{spin(s,T,-.5);at(h,0,0,3.4);idle(h,T);const e=back(seg(u,0,.2),2.2);arms(h,[lerp(0,-1.55,e),0,-.25],[lerp(0,-1.55,e),0,.25]);h.face('shock',amp(T));});
 const V=vutru({seed:17}),c2=cam(50),e=diacau(V.s,15,.17),b1=bang2(V.s,'TỐI HẾT 6 PHÚT?!',3.4,.95,'#2a2250','#ffe14a',{bd:0xffffff}),b2=bang2(V.s,'CHIA SẺ GẤP!',2.6,.8,'#ff4a5a','#ffffff',{bd:0xffffff});
 const Bk=shot(V.s,c2,P(-1,14.8,3.6),(u,T,k)=>{V.tick(T);e.toi(eio(seg(u,.1,.75))*.86);at(e,0,2.8,0,-.4+T*.3,1.0);b1.position.set(-.9,5.5+Math.sin(T*5)*.06,2.4);b1.scale.setScalar(back(seg(u,.12,.34),2)+.001);b1.rotation.z=.07;b2.position.set(1.15,1.75+Math.sin(T*5+1)*.06,3.0);b2.scale.setScalar(back(seg(u,.5,.72),2)+.001);b2.rotation.z=-.07;});
 const s3=STU('#2ab8ff','#1a4ad8',0x9ae4ff,0xd4f2ff,0xbce6ff),c3=cam(50),e3=diacau(s3,15,.16),h3=host(s3),x=Grp(s3);{const m=M(0xff2f45,{e:0xff1030,ei:.45});B(x,4.8,.8,.5,m,0,0,0,{rz:.785,rad:.16});B(x,4.8,.8,.5,m,0,0,0,{rz:-.785,rad:.16});}e3.toi(.8);
 const Cc=shot(s3,c3,P(1,14.6,3.6),(u,T,k)=>{spin(s3,T,.5);at(e3,.7,3.3,-1.2,T*.3,1);const q=back(seg(u,.06,.26),2.4);x.position.set(.7,3.3,1.9);x.scale.setScalar(lerp(2.4,.92,clamp(q))*(u>.05?1:0)+.001);x.rotation.z=Math.sin(T*22)*.05*Math.exp(-u*3);at(h3,-1.85,0,2.8,.35,.84);idle(h3,T);h3.face('angry',amp(T));arms(h3,[-1.4,.5,0],[-1.4,-.5,0]);h3.head.rotation.y=Math.sin(T*14)*.28;});
 return multi([A,Bk,Cc],cu('d1'));}
/* ===== 12: chỉ một dải 260 cây số ===== */
function s12(){const V=vutru({seed:21}),c=cam(50),e=diacau(V.s,17,.165);
 const A=shot(V.s,c,P(1,14.4,3.5),(u,T,k)=>{V.tick(T);e.dai(eo(seg(u,0,.6)),.05);e.position.set(0,2.8,0);e.rotation.set(.38,-.12+k*.1,0);});
 const W=world({gnd:0xe0b070,pos:[5,16,10]}),c2=cam(50),l=[],dl=[],r=rng(7);for(let x=-9;x<=9;x++)for(let z=-16;z<=5;z++){const b=Math.abs(x)<=2;(b?dl:l).push([x*1.0,-.5,z*1.0,b?(r()<.5?0x2a2060:0x231a54):[0xf6d48a,0xf0c978,0xfadd9c][(r()*3)|0],1.02,1,1.02]);}Vox(W.s,l,1,{rad:.06});Vox(W.s,dl,1,{rad:.06,glow:.2});const wl=[-1,1].map(q=>B(W.s,.2,.5,22,M(0xffe14a,{e:0xffb02e,ei:.9}),q*2.55,.2,-5,{rad:.06,cast:false})),n=nam(W.s,'260',[0xff4a6a,0xff7a3a,0xff4a6a],5.2,.42),h=host(W.s),pa=dan(W.s,1),pb=dan(W.s,2),km=bang2(W.s,'CÂY SỐ',2.6,.8,'#ff4a5a','#ffffff',{bd:0xffffff}),ar=[-1,1].map(q=>{const g=pix(W.s,['..X..','.X...','XXXXX','.X...','..X..'],.2,0xffffff,0,0,0,.2,{glow:.5});return g;}),st=[...Array(8)].map((_,i)=>pix(W.s,IC.star,.1,0xffffff,0,0,0,.1,{glow:1}));
 const Bk=shot(W.s,c2,[[-1.2,5.0,15.4],[.1,5.6,14.4],[0,2.9,0],[0,3.1,0],-.05,.02],(u,T,k)=>{n(u,T,-3.0);km.visible=false;at(h,0,0,1.4,Math.sin(T*3)*.3,.9);idle(h,T);h.face('shock',amp(T));hoang(h,T);at(pa,-3.45,0,-1.6,.5,.86);at(pb,3.45,0,-1.6,-.5,.86);for(const p of[pa,pb]){idle(p,T);p.face('joy',.3);}point(pa,T);point(pb,T,-1);ar.forEach((g,i)=>{g.position.set((i?1:-1)*(1.7+Math.sin(T*8)*.15),.5,2.9);g.rotation.z=i?PI:0;});st.forEach((g,i)=>{g.position.set((i%3-1)*1.4,.15,-6+i*1.1);g.rotation.x=-PI/2;g.scale.setScalar(.6+.5*Math.sin(T*6+i));});});
 const V3=vutru({seed:24,sky:[[-1,'#4a0a3a'],[-.2,'#8a1a6a'],[.2,'#5a1260'],[1,'#200a3a']]}),c3=cam(46),e3=diacau(V3.s,19,.19),p1=e3.pin(38,-3.5,0xff4a5a,1.5),p2=e3.pin(20,43,0xffe14a,1.5),t1=bang2(V3.s,'TÂY BAN NHA',2.9,.72,'#ff4a5a','#ffffff',{bd:0xffffff}),t2=bang2(V3.s,'TRUNG ĐÔNG',2.9,.72,'#ffe14a','#2a2250',{bd:0xffffff});
 const Cc=shot(V3.s,c3,[[1.0,3.3,14.4],[-.1,3.5,13.2],[0,3.2,0],[0,3.35,0],.04,-.02],(u,T,k)=>{V3.tick(T);e3.dai(lerp(.12,.8,eio(clamp(k*1.25))),.045);e3.position.set(0,2.2,-1.0);e3.rotation.set(.45,-.36,0);const a=back(seg(u,.06,.28),2),b=back(seg(u,.62,.84),2);p1.scale.setScalar(1.05*a+.001);p2.scale.setScalar(1.05*b+.001);t1.position.set(-1.0,4.75,3.2);t1.scale.setScalar(a*.7+.001);t1.rotation.z=.05;t2.position.set(1.05,1.75,3.6);t2.scale.setScalar(b*.7+.001);t2.rotation.z=-.05;});
 return multi([A,Bk,Cc],cu('d2'));}
/* ===== 13: 7 nhà khoa học đuổi theo bóng trăng ===== */
function s13(){const s=STU('#ffb82e','#e8602a',0xfff0a0,0xfff0cc,0xffe2a4),c=cam(52),P7=[...Array(7)].map((_,i)=>khoahoc(s,i)),KN=P7.map((p,i)=>{const k=kinh(p.head,1,[0xff4a6a,0x3a8aff,0x22b87a][i%3]);k.position.set(0,.84,.84);return k;});
 const A=shot(s,c,P(1,15.4,3.6),(u,T,k)=>{spin(s,T,.5);P7.forEach((p,i)=>{const f=i<4,e=eo(seg(u,i*.03,.2+i*.03));at(p,f?(i-1.5)*1.78:(i-5)*1.9,lerp(5,f?0:1.15,e),f?1.9:-.6,0,.84);idle(p,T+i*.4);p.face('joy',.4);i%2?arms(p,[0,0,-.3],[-2.7+Math.sin(T*10+i)*.2,0,.2]):arms(p,[-1.3,.5,0],[-1.3,-.5,0]);});});
 const st=Grp(s,0,0,-.6);B(st,8,1.15,2.0,0xffffff,0,.57,0,{rad:.1});
 const W=samac({seed:55,kt:0,palms:[[-5.4,-7,.9],[5.6,-8,.9]],day:[[-1,'#ffd8a0'],[0,'#ffe0b0'],[.2,'#ff9a7a'],[1,'#6a4ad8']]}),c2=cam(50),j=phanluc(W.s,{cuaso:1}),L=[0,1,2].map(i=>khoahoc(W.s,i*2+1)),ld=Grp(W.s),d=nam(W.s,'1973',[0xffe14a,0xffffff,0xffe14a,0xffffff],5.6,.42);{const l=[];for(let i=0;i<6;i++)l.push([0,.2+i*.36,-i*.42,i&1?0xffffff:0xffc83a,1.5,.4+.0*i,.5]);Vox(ld,l,1,{rad:.06});const rb=[];for(let x=-9;x<=9;x++)rb.push([x*1.2,.02,-.6,0x5a5a78,1.22,.12,5.0],[x*1.2,.1,-.2,x&1?0xffffff:0x5a5a78,.7,.05,.3]);Vox(W.s,rb,1,{rad:.03});}
 const Bk=shot(W.s,c2,P(-1,15.4,3.4),(u,T,k)=>{d(u,T,-3.4,.5);j.position.set(-.1,3.35,-1.2);j.rotation.y=-.24;j.scale.setScalar(.74);j.tick(T,0);ld.visible=false;L.forEach((p,i)=>{const x=lerp(-1.2,1.1,k)-i*1.45+.9;at(p,x,0,2.6,.75,.68);walk(p,T*13+i);p.face('joy',.4);arms(p,[Math.sin(T*13+i)*.9,0,-.1],[-Math.sin(T*13+i)*.9,0,.1]);});});
 const s3=new THREE.Scene();sky(s3,[[-1,'#ffb84a'],[0,'#ffd88a'],[.15,'#ff8ab0'],[.5,'#5a5af0'],[1,'#2a1a8a']]);lights(s3,{sky:0xffffff,gnd:0xffb070,hi:1.7,sun:0xffffff,si:2.5,pos:[6,14,14],ext:12});const c3=cam(50),j3=phanluc(s3,{cuaso:1}),r=rng(4),cl=[...Array(16)].map((_,i)=>{const g=Grp(s3),l=[];for(let q=0;q<4;q++)l.push([(q-1.5)*.8,Math.sin(q*2)*.2,0,0xffffff,1.1,.8+(q%2)*.4,1.0]);Vox(g,l,1,{rad:.25,cast:false});return[g,r(),-1+r()*8,-3-r()*14];}),rg=[0,1,2].map(()=>{const m=new THREE.Mesh(new THREE.TorusGeometry(1.6,.1,8,30),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.7,toneMapped:false}));m.rotation.y=PI/2;s3.add(m);return m;}),v2=nam(s3,'X2',[0xffffff,0xffe14a],5.7,.44),sl=[...Array(12)].map((_,i)=>B(s3,2.4,.06,.06,M(0xffffff,{e:0xffffff,ei:.8}),0,0,0,{rad:.02,cast:false}));
 const Cc=shot(s3,c3,[[-1.2,2.6,15.4],[.3,3.3,14.6],[0,3.3,0],[0,3.5,0],-.1,.04],(u,T,k)=>{v2(u,T,-2.4,.2);j3.position.set(lerp(-4.5,.1,eo(clamp(k*1.6))),2.5+Math.sin(T*9)*.08,1.2);j3.rotation.set(.18,-.3,.1);j3.scale.setScalar(.76);j3.tick(T);cl.forEach(([g,p,y,z])=>g.position.set(18-((p*36+T*34)%36),y*1.1-1,z));rg.forEach((m,i)=>{const q=(T*1.7+i/3)%1;m.position.set(j3.position.x-1-q*5,2.4-q*.4,1.2+q*1.2);m.scale.setScalar(.4+q*1.3);m.material.opacity=.75*(1-q);});sl.forEach((m,i)=>m.position.set(10-((i*3.1+T*40)%20),-.5+(i*.73%1)*8,2+(i%3)));});
 const W4=samac({seed:61,palm:0}),c4=cam(50),j4=phanluc(W4.s,{cuaso:1}),m4=trang(W4.s),bo=Vox(W4.s,[[0,0,0,0x1a1440,5.2,.1,3.6],[0,0,0,0x1a1440,3.6,.11,4.8]],1,{rad:.05,cast:false});W4.dark(.55);
 const Dd=shot(W4.s,c4,[[1.4,3.4,16],[-.2,4.0,15],[0,3.4,0],[0,3.6,0],.07,-.03],(u,T,k)=>{at(m4,1.3+Math.sin(T*3)*.15,4.3,-.6,.3,.74);m4.run(T,'shock');m4.b.rotation.y=.25;j4.position.set(lerp(-1.5,-.5,k),1.5+Math.sin(T*6)*.12,2.4);j4.rotation.set(.16,-.35,.16);j4.scale.setScalar(.42);j4.tick(T);bo.position.set(1.4+Math.sin(T*3)*.15,.12,-1.2);});
 return multi([A,Bk,Cc,Dd],cu('f1'));}
/* ===== 14: coi một lèo 74 phút ===== */
function s14(){const s=new THREE.Scene();sky(s,[[-1,'#1a1a5a'],[1,'#0a0a30']]);stars(s,160,380,5,{size:8,full:1});lights(s,{sky:0xd8d8ff,gnd:0x8a7ac8,hi:1.5,sun:0xe8ecff,si:2.0,pos:[3,14,10],ext:11});const c=cam(50),n=nhatthuc(s),L=[0,1,2].map(i=>khoahoc(s,i*3)),d=nam(s,'74',[0xffe14a,0xffffff],0,.5);{const l=[];for(let x=-5;x<=5;x++)for(let z=-4;z<=3;z++)l.push([x,-.5,z,(x+z)&1?0x4a6ac8:0x5a7ad8,1.02,1,1.02]);for(let y=0;y<6;y++)for(let x=-6;x<=6;x++){const w=Math.hypot(x*1.0,(y*1.25+.6)-4.9);if(w>2.55)l.push([x,y*1.25+.6,-4.2,(x+y)&1?0xd8def4:0xc8d0ec,1.02,1.27,.6]);}Vox(s,l,1,{rad:.06});const r=[];for(let i=0;i<20;i++){const a=i/20*6.283;r.push([Math.cos(a)*2.5,4.9+Math.sin(a)*2.5,-3.8,i&1?0xffc83a:0xffe08a,.86,.5,.5,Q(0,0,a+PI/2)]);}Vox(s,r,1,{rad:.12});}
 return multi([shot(s,c,P(-1,14.6,3.6),(u,T,k)=>{at(n,0,4.9,-9,0,1.05+.1*Math.exp(-u*7));n.tick(T,'joy',.3);L.forEach((p,i)=>{at(p,(i-1)*2.3,0,i===1?1.9:.9,[.35,0,-.35][i],.94);cheer(p,T+i*.2,.8);p.face('joy',.5);});d(u,T,-60);})],[]);}
/* ===== 15: còn Sài Gòn ===== */
function s15(){const W=saigon({seed:6,ho:0}),c=cam(50),h=host(W.s);
 const A=shot(W.s,c,P(1,14.6,3.6),(u,T,k)=>{at(h,0,0,2.3,Math.sin(T*2)*.15,1.06);say(h,T);arms(h,[0,0,-.3],[-2.2,-.75,0]);h.head.rotation.z=.12;});
 const W2=saigon({seed:8}),c2=cam(50),a=troi(W2.s,{legs:0,arms:0}),b=dan(W2.s,0),b2=dan(W2.s,2);
 const Bk=shot(W2.s,c2,P(-1,15,3.7),(u,T,k)=>{at(a,1.6,lerp(7.2,4.9,eo(k)),-19,0,1.9);a.live(T,'happy',.2);at(b,-2.1,0,1.8,2.6,.92);at(b2,-.3,0,1.6,-2.8,.9);[b,b2].forEach((p,i)=>{idle(p,T+i);p.face('joy',0);arms(p,i?[-1.6,0,-.3]:[0,0,-.3],i?[0,0,.3]:[-1.6,0,.3]);});});
 const s3=STU('#ff8a4a','#d83a7a',0xffd0a0,0xffe0cc,0xffccb4),c3=cam(48),a3=troi(s3,{legs:0}),m3=trang(s3,{legs:0}),vb=Grp(s3),cr=[...Array(6)].map((_,i)=>B(s3,.24,.24,.24,[0xffd83a,0xffb82e][i%2],0,0,0,{rad:.07,cast:false}));
 const Cc=shot(s3,c3,P(1,14.8,3.6),(u,T,k)=>{spin(s3,T,.4);const f=eo(seg(u,0,.25)),n=Math.max(0,Math.sin(T*16));at(a3,-1.15,2.9,-.4,.15,1.02);a3.live(T,'hurt',.4);a3.arms([-.3,0,-2.0+Math.sin(T*16)*.2],[-.3,0,.6]);at(m3,lerp(5,1.15,f)-n*.14,lerp(6.4,4.75,f)-n*.1,1.1,-.6,.6);m3.live(T,'joy',n);m3.arms([-1.3,0,-.2],[-1.3,0,.2]);cr.forEach((q,i)=>{const t=(T*1.6+i/6)%1;q.position.set(.75+Math.sin(i*2)*.5+t*.6,4.0+t*.8-t*t*4.2,1.9);q.rotation.set(T*5+i,T*4,0);q.scale.setScalar(f>.9?1-t*.5:.001);});});
 return multi([A,Bk,Cc],cu('e1'));}
/* ===== 16: đeo kính nhật thực ===== */
function s16(){const s=STU('#1ac8c0','#1a5ad8',0xa0fff4,0xd4fffa,0xbcf2f0),c=cam(48),h=host(s),a=dan(s,0),b=dan(s,2),K3=[[h,0xff4a6a],[a,0x3a8aff],[b,0xffb02e]].map(([p,cc])=>{const k=kinh(p.head,1,cc);k.position.set(0,.84,.84);return k;});
 return multi([shot(s,c,P(1,14,3.5),(u,T,k)=>{spin(s,T,.6);at(h,0,0,2.6,Math.sin(T*2)*.12,1.08);at(a,-2.45,0,.6,.25,.94);at(b,2.45,0,.6,-.25,.94);const t0=wt('e2')[3]-(T-u);K3.forEach((g,i)=>{const e=back(seg(u,t0-.16+i*.07,t0+.1+i*.07),1.5);g.position.y=lerp(5.5,.84,Math.min(1,e));g.visible=e>.01;});[h,a,b].forEach((p,i)=>{idle(p,T+i);p.face('joy',i?.3:amp(T));const on=u>t0+.1;arms(p,on?[-2.3,.75,0]:[0,0,-.4],on?[-2.3,-.75,0]:[0,0,.4]);});})],[]);}
/* ===== 17: bạn làm gì trong 6 phút? ===== */
function s17(){const W=dongco({seed:71}),c=cam(50),n=nhatthuc(W.s),h=host(W.s),ld=lacda(W.s),g=ga(W.s);W.dark(1);
 const A=shot(W.s,c,P(1,14.6,3.6),(u,T,k)=>{at(n,1.3,6.3,-9,0,1.7+.3*Math.exp(-u*7));n.tick(T,'happy',.2);at(h,-1.5,0,2.3,.25,1.06);say(h,T);up1(h,T);at(ld,2.2,0,.2,-.6,.74);ld.live(T,0);at(g,.9,0,3.2,-.3,.76);g.live(T,0);});
 const s2=STU('#a05aff','#e8407a',0xe0b8ff,0xf4e0ff,0xe8ccf8),c2=cam(50),h2=host(s2),nt=nhatthuc(s2),R=['NGỦ TIẾP?','CHỤP HÌNH?','LA LÊN?'].map((t,i)=>bang2(s2,t,2.5,.84,['#3a7af0','#22b86a','#ff4a5a'][i],'#ffffff',{bd:0xffffff})),p1=dan(s2,1),p2=dan(s2,4);
 const Bk=shot(s2,c2,P(-1,14.8,3.5),(u,T,k)=>{spin(s2,T,.4);nt.visible=false;at(h2,0,0,2.4,Math.sin(T*2)*.12,1.0);idle(h2,T);h2.face('joy',amp(T));arms(h2,[-.2,0,-2.2+Math.sin(T*8)*.12],[-.2,0,2.2-Math.sin(T*8)*.12]);at(p1,-2.5,0,.8,.3,.86);idle(p1,T);p1.face('happy',0,true);p1.head.rotation.z=.3;arms(p1,[-2.0,.7,0],[-2.0,-.7,0]);at(p2,2.5,0,.8,-.3,.86);cheer(p2,T);p2.face('shock',.6);const hi=Math.floor(T*3.2)%3;R.forEach((q,i)=>{const on=i===hi&&u>.4,e=back(seg(u,.04+i*.09,.26+i*.09),1.9);q.position.set([-2.05,.0,2.05][i],[5.1,6.05,5.1][i]+(on?.15:0),[-.2,-.8,-.2][i]);q.scale.setScalar(e*(on?.98:.82)+.001);q.rotation.z=[.06,0,-.06][i];});},eio);
 return multi([A,Bk],cu('g1'));}
const s18=()=>outroScene(amp,s=>{const a=trang(s);return(u,T)=>{a.position.set(1.75,2.3,.9);a.rotation.y=-.24;a.scale.setScalar(.66);a.live(T,'joy',.3);a.arms([0,0,-2.3+Math.sin(T*12)*.25],[0,0,2.3-Math.sin(T*12)*.25]);a.b.position.y+=Math.abs(Math.sin(T*8))*.25;};});
const PALT=['#1a1458','#ff8a2a','#7a3af0','#0a8ad8','#ff4a7a'];
const KD=['zoom','iris','whip','spin','drop','shake','blocks','whip','ink','zoom','bars','drop','spin','whip','iris','shake','zoom','blocks','drop','ink','whip','spin','bars'];
export const TR=(()=>{const P=[];KEY.forEach((k,i)=>{if(i)P.push([SH[i],1]);cu(k).forEach(t=>P.push([t,0]));});return P.map(([t],i)=>{const k=KD[i%KD.length];return[t,k,i&1?-1:1,...(k==='iris'||k==='ink'?[PALT[i%5]]:[])];});})();
export const BUILD=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15,s16,s17,s18];

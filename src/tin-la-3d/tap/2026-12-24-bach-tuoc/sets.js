import {THREE,clamp,lerp,seg,eo,eio,back,rng,M,G,B,Grp,Vox,sky,glow,lights,snow,person,host,makeFace} from './kit.js';
import {outroScene} from './outro.js';import {S as K,END,ENV} from './data.js';
const kk=(k,f=0)=>K[k][0]+(K[k][1]-K[k][0])*f,blink=t=>(t%2.7)>2.58,amp=T=>ENV[clamp(Math.round(T*30),0,ENV.length-1)]??0;
const look=(c,p,l,roll=0)=>{c.position.set(...p);c.up.set(Math.sin(roll),Math.cos(roll),0);c.lookAt(...l);};
const arms=(h,l,r)=>{h.armL.rotation.set(...l);h.armR.rotation.set(...r);};
const HP=['.XX.XX.','XXXXXXX','XXXXXXX','.XXXXX.','..XXX..','...X...'];
function heart(p,k,x,y,z,col=0xff3b56){const g=Grp(p,x,y,z),mt=new THREE.MeshStandardMaterial({color:col,emissive:col,emissiveIntensity:.75,roughness:.5});HP.forEach((r,j)=>[...r].forEach((c,i)=>{if(c==='X'){const m=B(g,.2,.2,.3,mt,(i-3)*.19,(2.5-j)*.19,0,{rad:.03,cast:false});}}));const gl=glow(g,col,2.6,0,0,-.1,.55);g.k=k;g.mt=mt;g.gl=gl;return g;}
export function octo(p){const g=Grp(p),C=0xff7a3c,D=0xe85a28,S=0xffd9a8,body=Grp(g,0,2.3,0);
 const skin=new THREE.MeshStandardMaterial({color:C,roughness:.5});const sk2=new THREE.MeshStandardMaterial({color:D,roughness:.5});
 const mantle=Grp(body,0,1.5,-.35);B(mantle,3.5,3.0,3.0,skin,0,1.0,0,{rad:.6});B(mantle,2.7,.9,2.3,skin,0,2.55,-.1,{rad:.35});for(const[a,b,c]of[[-1.1,2.35,1.0],[.9,2.75,.8],[1.35,1.7,1.35],[-1.45,1.2,1.3]])B(mantle,.42,.42,.3,sk2,a,b,c,{rad:.1});
 B(body,2.7,1.5,2.4,skin,0,.35,.1,{rad:.35});const fz=Grp(body,0,.95,1.2);B(fz,2.9,1.9,.5,skin,0,.0,-.1,{rad:.25});const face=makeFace(fz,2.3,2.3,.17,{ey:140,dx:88,my:226});
 const T=[];for(let i=0;i<8;i++){const a=i/8*Math.PI*2+Math.PI/8,r=Grp(body,Math.sin(a)*.95,-.2,Math.cos(a)*.85);r.rotation.y=a;const js=[];let q=r;for(let j=0;j<7;j++){const w=.74-j*.075;const n=Grp(q,0,j?-.62:0,0);const mm=B(n,w,.78,w,j%2?sk2:skin,0,-.32,0,{rad:.16});B(n,w*.5,.3,.12,S,0,-.32,-w/2-.01,{rad:.05});js.push(n);q=n;}T.push({r,js,a,i});}
 const H=[heart(mantle,1,-1.0,.9,1.75),heart(mantle,1,1.0,.9,1.75),heart(mantle,1.5,0,2.05,1.8)];
 Object.assign(g,{body,mantle,face,skin,sk2,H,T,base:[new THREE.Color(C),new THREE.Color(D)]});
 g.pose=(t,m)=>{ // m 0 bò, 1 bơi
  T.forEach(o=>o.js.forEach((n,j)=>{const w=Math.sin(t*4.2+o.i*.9-j*.65);const crawl=j===0?-1.05:j<3?.30:-.18;const swim=j===0?-.22+Math.sin(t*8)*.22:.03+Math.sin(t*8-j*.5)*.09;n.rotation.x=lerp(crawl+w*.13,swim,m);n.rotation.z=lerp(Math.sin(t*3+o.i-j*.5)*.11,Math.sin(t*5+o.i-j*.6)*.05,m);}));};
 g.hearts=(t,on,stop=0)=>{H.forEach((h,i)=>{const big=i===2,b=Math.pow(Math.max(0,Math.sin(t*9.5+i*.7)),5),st=big?stop:0;h.scale.setScalar(Math.max(.001,h.k*back(clamp(on*1.6-i*.28))*(1+(1-st)*b*.28)));h.visible=on>0;h.mt.color.set(0xff3b56).lerp(new THREE.Color(0x77809a),st);h.mt.emissive.copy(h.mt.color);h.mt.emissiveIntensity=lerp(.75,.12,st);h.gl.material.opacity=lerp(.5,0,st);});};
 return g;}
const PAL={day:[0x1380c4,'#0a4a90','#1380c4','#1f9fdc','#7fe6ff'],deep:[0x4a2a9c,'#1c0f55','#4a2a9c','#6a45d0','#d08aff'],dusk:[0xe0708a,'#7a2a6a','#e0708a','#ff9a7a','#ffe09a']};
function sea(seed=1,pal='day',deep=false){const Q=PAL[pal],s=new THREE.Scene();s.fog=new THREE.Fog(Q[0],24,75);sky(s,[[-1,Q[1]],[-.1,Q[2]],[.25,Q[3]],[1,Q[4]]]);lights(s,{sky:0xc8f4ff,gnd:0x3a6aa0,hi:1.55,sun:0xfff4d8,si:2.7,pos:[6,18,12],ext:13});const r=rng(seed);
 const fl=[];if(!deep){for(let x=-16;x<=16;x++)for(let z=-22;z<=8;z++){const h=Math.sin(x*.5+seed)*.25+Math.cos(z*.45)*.25;fl.push([x,-.5+h*(Math.abs(x)>3||z<-3?1.4:.15),z,[0xffe0a0,0xf8d28a,0xf2c678][(r()*3)|0]]);}Vox(s,fl,1.02,{rad:.08});
  const co=[0xff5fa8,0xffc62e,0x9a5cff,0xff6a4a,0x2fd08a];for(let i=0;i<20;i++){const sd=i%2?1:-1,x=sd*(5+r()*8),z=-2-r()*15,c=co[i%5],g=Grp(s,x,0,z);g.scale.setScalar(.9+r()*.9);const n=3+(r()*3|0);for(let j=0;j<n;j++){const a=(j-(n-1)/2)*.75,h=1+r()*2.4;B(g,.5,h,.5,c,a,h/2,0,{rad:.14});B(g,.66,.4,.66,c,a,h,0,{rad:.12});if(j%2)B(g,.7,.34,.4,c,a+.4,h*.6,0,{rad:.1});}}}
 const fi=[];for(let i=0;i<9;i++){const g=Grp(s),c=[0xffe14a,0xff6fae,0x7dffb5][i%3];B(g,1,.62,.34,c,0,0,0,{rad:.12});B(g,.34,.6,.2,c,-.66,0,0,{rad:.06});B(g,.14,.18,.38,0x1a1a3a,.3,.1,0,{rad:.04});fi.push([g,r()*30,3+r()*8,-5-r()*10,1.6+r()*2]);}
 const ry=[];for(let i=0;i<5;i++){const m=new THREE.Mesh(new THREE.PlaneGeometry(2.4,34),new THREE.MeshBasicMaterial({color:0xc8f8ff,transparent:true,opacity:.1,blending:THREE.AdditiveBlending,depthWrite:false,fog:false}));m.position.set(-9+i*4.6,11,-13);m.rotation.z=.3;s.add(m);ry.push(m);}
 const bb=snow(s,70,[20,20,16],seed+4,.15);const bm=s.children[s.children.length-1].material;bm.color.set(0xc4f6ff);bm.transparent=true;bm.opacity=.6;return{s,t(T,eye){fi.forEach(([g,o,y,z,v],i)=>{g.position.set((o+T*v)%30-15,y+Math.sin(T*2+i)*.3,z);g.rotation.y=Math.sin(T*8+i)*.25;});ry.forEach((m,i)=>m.material.opacity=.07+.05*Math.sin(T*1.6+i*1.7));bb(T,[0,8,-7],[0,2.6,0],eye);}};}
const idle=(h,t)=>{h.body.position.y=Math.abs(Math.sin(t*6))*.07;h.head.rotation.z=Math.sin(t*3)*.05;h.tail.rotation.y=Math.sin(t*7)*.35;};
const cam=(f=50)=>new THREE.PerspectiveCamera(f,9/16,.1,900);
// 0 toàn cảnh
function s0(){const W=sea(1),s=W.s,o=octo(s),h=host(s),c=cam();o.position.set(1.15,0,-1.8);h.position.set(-1.95,0,2);
 return{s,c,up(u,T,d){o.pose(T,0);o.hearts(T,seg(T,.12,.5));o.face('joy',0);o.body.position.y=2.3+Math.sin(T*4)*.1;o.rotation.y=-.12;idle(h,T);h.rotation.y=.42;arms(h,[0,0,-.4],[-.3,0,2.2+Math.sin(T*10)*.2]);h.face('shock',amp(T));const k=eo(clamp(u/d));look(c,[lerp(1.8,-.2,k),lerp(3.2,4.1,k),lerp(12,15.6,k)],[lerp(.4,0,k),lerp(4.1,3.7,k),0],lerp(.1,-.02,k));W.t(T,c.position.toArray());}};}
// 1 cận 3 trái tim
function s1(){const W=sea(3),s=W.s,o=octo(s),c=cam(46);
 return{s,c,up(u,T,d){o.pose(T,0);o.hearts(T,1);o.face('shock',.5);o.rotation.y=lerp(-.35,.2,u/d);const k=u/d;look(c,[lerp(-2.4,1.2,k),lerp(6.6,5.4,k),lerp(10.6,8.6,k)],[0,4.6,0],lerp(-.09,.05,k));W.t(T,c.position.toArray());}};}
// 2 góc thấp, Rồng Nhí đứng trước
function s2(){const W=sea(5),s=W.s,o=octo(s),h=host(s),c=cam(56);o.position.set(-1.1,0,-2.6);h.position.set(1.75,0,2.4);
 return{s,c,up(u,T,d){o.pose(T,0);o.hearts(T,1);o.face('happy',.4);o.body.position.y=2.3+Math.abs(Math.sin(T*7))*.2;o.rotation.y=.2;idle(h,T);h.rotation.y=-.35;arms(h,[-.2,0,-2.3-Math.sin(T*10)*.2],[0,0,.5]);h.face('happy',amp(T));const k=u/d;look(c,[lerp(2.6,1.2,k),lerp(1.0,1.5,k),lerp(11.6,12.6,k)],[lerp(.4,.1,k),3.7,0],lerp(.09,.03,k));W.t(T,c.position.toArray());}};}
// 3 bên trong mạch máu xanh
function s3(){const s=new THREE.Scene();s.fog=new THREE.Fog(0x0a2f9a,10,58);sky(s,[[-1,'#0a2f9a'],[1,'#0a2f9a']]);lights(s,{sky:0xd0f0ff,gnd:0x2040c0,hi:1.9,sun:0xffffff,si:1.6,pos:[4,10,14],ext:10});const w=[],r=rng(4);for(let z=0;z<46;z++)for(let i=0;i<22;i++){const a=i/22*6.283+(z%2)*.14,R=6.6+(r()<.3?.35:0);w.push([Math.cos(a)*R,Math.sin(a)*R*1.35,-z*1.7+10,[0x2f6bff,0x2358e8,0x3f86ff,0x1f4cd0][(r()*4)|0],1.95,1.95,1.75]);}const tb=Grp(s);Vox(tb,w,1,{rad:.12,cast:false});
 const cs=[];for(let i=0;i<46;i++){const g=Grp(s),k=.7+r()*.8,cl=[0x8ff0ff,0x4dc4ff,0xb8f6ff][i%3];B(g,1.1*k,1.1*k,.5*k,cl,0,0,0,{rad:.2,e:cl,ei:.25,cast:false});B(g,.55*k,.55*k,.56*k,0x2f8fff,0,0,0,{rad:.12,cast:false});const a=r()*6.283,q=2.2+r()*3.2;cs.push([g,Math.cos(a)*q,Math.sin(a)*q*1.3,r()*60,18+r()*14,r()*6]);}
 const h=host(s),rg=Grp(s);h.scale.setScalar(.92);B(rg,3.3,.62,3.3,0x8ff0ff,0,0,0,{rad:.28,e:0x4dc4ff,ei:.3});B(rg,1.7,.66,1.7,0x2f8fff,0,.03,0,{rad:.2});const c=cam(62);
 return{s,c,up(u,T,d){cs.forEach(([g,x,y,o,v,p])=>{g.position.set(x,y,((o+T*v)%60)-50);g.rotation.set(T*3+p,T*2+p,0);});tb.position.z=(T*20)%3.4;tb.rotation.z=T*.25;const y=-3.3+Math.sin(T*7)*.3;rg.position.set(Math.sin(T*3)*.5,y,1);rg.rotation.z=Math.sin(T*7)*.12;h.position.set(rg.position.x,y+.3,1);h.rotation.set(0,.15*Math.sin(T*4),rg.rotation.z);idle(h,T*1.2);arms(h,[0,0,-2.2-Math.sin(T*12)*.3],[0,0,2.2+Math.sin(T*12)*.3]);h.face('joy',Math.max(.4,amp(T)));const k=u/d;look(c,[lerp(-1.2,1.2,k),lerp(.8,-.4,k),lerp(12.5,10.8,k)],[0,-.4,0],lerp(-.14,.12,k));}};}
// 4 bơi trong vùng biển tím
function s4(){const W=sea(8,'deep'),s=W.s,o=octo(s),h=host(s),c=cam(54);h.position.set(-1.9,0,2);
 return{s,c,up(u,T,d){const k=clamp(u/d),m=eio(seg(k,.25,.55));o.pose(T,m);o.hearts(T,1);o.face(m>.3?'joy':'happy',.4);o.position.set(lerp(1.2,.9,k),m*(1.9+Math.sin(T*8)*.3),-1.8);o.rotation.set(-m*.18,.1,-m*.2+Math.sin(T*4)*.04);idle(h,T);h.rotation.y=.5;h.head.rotation.x=-.22*m;arms(h,[0,0,-.4-m*1.7],[0,0,.5+m*1.6]);h.face('happy',amp(T));look(c,[lerp(-1.6,1.4,k),lerp(3.4,4.8,k),16],[.1,lerp(3.7,4.7,k),0],lerp(-.06,.04,k));W.t(T,c.position.toArray());}};}
// 5 cận trái tim ngừng đập
function s5(){const W=sea(9,'deep'),s=W.s,o=octo(s),c=cam(46);
 return{s,c,up(u,T,d){o.pose(T,1);o.hearts(T,1,seg(u,.02,.16));o.face('shock',.7);o.position.y=1;o.rotation.set(-.05,.12,Math.sin(T*22)*.02);const k=eo(clamp(u/d));look(c,[lerp(.5,-.4,k),6.4,lerp(12.4,9.8,k)],[0,5.75,0],lerp(.05,-.03,k));W.t(T,c.position.toArray());}};}
// 6 bò ngang trên cát, hoàng hôn
function s6(){const W=sea(12,'dusk'),s=W.s,o=octo(s),h=host(s),c=cam(54);
 return{s,c,up(u,T,d){const X=lerp(-5.2,3.6,u/d);o.pose(T*1.7,0);o.hearts(T,1);o.position.set(X+1.3,0,-1.6);o.rotation.y=.55;o.body.position.y=2.3+Math.abs(Math.sin(T*9))*.3;o.body.rotation.z=Math.sin(T*9)*.09;o.face('joy',.5);h.position.set(X-2.1,Math.abs(Math.sin(T*10))*.3,1.6);h.rotation.y=1.0;h.legL.rotation.x=Math.sin(T*14)*.9;h.legR.rotation.x=-Math.sin(T*14)*.9;h.head.rotation.z=Math.sin(T*7)*.05;arms(h,[-Math.sin(T*14)*.9,0,-.25],[Math.sin(T*14)*.9,0,.25]);h.face('happy',amp(T));const cx=X*.86;look(c,[cx-.4,3.0,16.2],[cx,3.6,0],.03*Math.sin(T*3));W.t(T,c.position.toArray());}};}
// 7 kết
function s7(){const W=sea(1),s=W.s,o=octo(s),h=host(s),c=cam();o.position.set(1.2,0,-1.8);h.position.set(-1.75,0,2.4);
 return{s,c,up(u,T,d){o.pose(T,0);o.hearts(T,1);o.face('joy',.4);o.body.position.y=2.3+Math.abs(Math.sin(T*6))*.2;o.body.rotation.z=Math.sin(T*6)*.06;h.position.y=Math.abs(Math.sin(T*8))*.35*seg(u,.1,.3);idle(h,T);h.rotation.y=.12;arms(h,[0,0,-2.1+Math.sin(T*11)*.25],[0,0,2.1-Math.sin(T*11)*.25]);h.face('joy',amp(T));const k=eio(clamp(u/d));look(c,[lerp(1.4,-.3,k),lerp(4.6,3.9,k),lerp(16.8,14.6,k)],[0,lerp(3.8,3.5,k),0],lerp(.05,-.02,k));W.t(T,c.position.toArray());}};}
const f3=v=>Math.round(v*30)/30;
export const SH=[0,kk('h1',.6),K.h2[0]-.09,kk('h2',.55),K.h3[0]-.11,kk('h3',.72),K.f2[0]-.11,kk('f2',.5)-.05,K.z1[0]-.11,END].map(f3);
export const TR=[[SH[1],'zoom'],[SH[2],'whip',1],[SH[3],'ink',1,'#1f6bff'],[SH[4],'spin',1],[SH[5],'shake'],[SH[6],'drop',1],[SH[7],'iris'],[SH[8],'bars',1]];
const s8=()=>outroScene(amp,s=>{const o=octo(s);o.scale.setScalar(.72);o.position.set(1.75,.8,-.6);o.rotation.y=-.15;return(u,T)=>{o.pose(T,0);o.hearts(T,1);o.face('joy',.5);o.body.position.y=2.3+Math.abs(Math.sin(T*8))*.25;};});
export const BUILD=[s0,s1,s2,s3,s4,s5,s6,s7,s8];

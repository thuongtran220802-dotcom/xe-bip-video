import {THREE,clamp,lerp,seg,eo,eio,back,rng,M,G,B,Grp,Vox,sky,glow,stars,host} from './kit.js';
import {V,golem,superHost,arena,debris,bursts,rings,aura,trail,PS,blend,key,apply,pk,hold,snap,lin,ein} from './actors.js';
export const BT=60/144;const T_=b=>b*BT;
/* ===== events in beats ===== */
const ROCK=[0x74789a,0x8488aa,0x62668a,0xff7a1a],SAND=[0xf0c58a,0xd98d5a,0xf6d29c],SPK=[0xffe14a,0xfff6c0,0xff9a2a],BRK=[0xc9604a,0xb5533c,0xe07a5a,0xf0d9b8],CY=[0x5ff2ff,0xffffff,0x2ad0ff],MG=[0xff4df0,0xffa0f8,0xffffff];
export const SKYY=70;const LX=-49;
const punch=[...Array(10)].map((_,i)=>30+i*.5);
const combo=[[95,-3.2,6.2,1.5],[96,-1,4,3.2],[97,1.2,10,1.4],[98,-1.6,4.6,-2.8],[99,-3,7,1],[99.5,-2.8,4,1.8],[100,-2.9,6.6,-1],[100.5,-2.6,3.4,.4]];
const core=[[102,3.0,6.2,.4],[103,3.1,5.8,-.5],[103.5,3.0,6.6,.3],[104,3.2,6,0]];
export const HITS=[1,...punch,56,80,...combo.map(c=>c[0]),...core.map(c=>c[0]),106,116,122];
const EV=[],BU=[],RG=[],SH=[[1,.55],[16,.25],[18,.25],[26,.5],[50,.9],[56,.8],[57.5,.5],[59,.5],[60.5,.5],[62,.7],[66,.18],[68,.24],[70,.32],[72,.42],[80,1.0],[86,.8],[106,.9],[116,.8],[122,1.6]];
const ev=(b,p,n,c,sp,o={})=>EV.push({t:T_(b),p,n,c,sp,sz:.45,...o});const bu=(b,p,s,c,o={})=>BU.push({t:T_(b),p,s,c,...o});
ev(1,[0,3.6,0],70,[...SPK,...CY],9,{sz:.28,g:9,life:1});bu(1,[0,3.6,.6],1.0,0xffc04a,{d:.5});
ev(26,[-1.4,.2,0],34,SAND,8,{up:7,sz:.6});bu(26,[-1.4,.6,1.4],1.2,0xffb060);RG.push({t:T_(26),p:[-1.4,0,0],s:7});
punch.forEach((b,i)=>{const y=5+((i*7)%5-2)*.42,z=((i*3)%4-1.5)*.5;ev(b,[2.7,y,z],9,[...ROCK,...SPK],5,{sz:.26,dir:[-4,1,0]});bu(b,[2.5,y,z+.5],.62,0xffc04a,{d:.22});SH.push([b,.14]);});
ev(50,[-.4,.4,0],90,SAND,13,{up:12,sz:.75,w:4,life:1.8});bu(50,[-.4,1,2],1.9,0xffa040,{d:.5});RG.push({t:T_(50),p:[-.4,0,0],s:20,d:1.1},{t:T_(50.3),p:[-.4,0,0],s:14,d:1});
ev(56,[-4.4,3,0],40,[...SPK,0xffffff],10,{sz:.3,dir:[-6,3,0]});bu(56,[-4.4,3,1],1.6,0xff6a3a,{d:.55});
[[57.5,-16],[59,-27],[60.5,-38]].forEach(([b,x])=>{ev(b,[x,2.4,0],26,BRK,7,{dir:[-13,3,0],up:5,sz:.6,w:2.6,life:1.6});bu(b,[x,2.6,1.4],1.5,0xffd9a0);});
ev(62,[LX,.3,0],46,SAND,7,{up:7,sz:.55,w:2,dir:[-3,2,0]});bu(62,[LX,.8,1],1.7,0xffd9a0);RG.push({t:T_(62),p:[LX,0,0],s:9});
[66,68,70,72].forEach((b,i)=>{const x=-26-i*4.4;ev(b,[x,.2,(i%2?1:-1)*1.4],12,SAND,4,{up:4,sz:.4,w:1.6});});
ev(80,[LX,3.6,0],70,[...CY,...SPK],11,{sz:.32,up:5,g:14});ev(80,[LX,.2,0],40,SAND,9,{up:7,sz:.6,w:3});bu(80,[LX,4.4,1.6],1.7,0x4df0ff,{d:.6});RG.push({t:T_(80),p:[LX,0,0],s:13,c:0x8ff6ff,d:.9});
ev(86,[LX,1.6,0],110,[...CY,0xffd84a],20,{sz:.34,up:7,g:12,life:1.0});bu(86,[LX,2.4,1],2.6,0x4df0ff,{d:.8});RG.push({t:T_(86),p:[LX,0,0],s:18,c:0x8ff6ff,d:1},{t:T_(86.5),p:[LX,0,0],s:12,c:0xffe08a,d:1});
combo.forEach(([b,x,y,z])=>{ev(b,[x,y,z],20,ROCK,8,{sz:.5,up:3});bu(b,[x,y,z],1.15,0x4df0ff,{d:.3});SH.push([b,.38]);});
core.forEach(([b,x,y,z],i)=>{ev(b,[x,y,z],26+i*14,[...MG,...ROCK],8,{sz:.4,dir:[5,1,0]});bu(b,[x+.4,y,z],0.8+i*.2,0xff5cf0,{d:.34});SH.push([b,.4+i*.1]);});
ev(106,[-.4,4,1],80,[...ROCK,...CY],9,{sz:.6,up:16,life:1.8});bu(106,[-.6,5,1.8],2.0,0x4df0ff,{d:.6});RG.push({t:T_(106),p:[0,0,0],s:17,c:0x8ff6ff,d:.9});
ev(116,[0,SKYY+3,.6],90,[...ROCK,...CY,...SPK],14,{sz:.5,g:5,life:1.7,floor:-999});bu(116,[-.4,SKYY+3,1.6],2.3,0x4df0ff,{d:.7});
ev(122,[0,.6,0],320,[...ROCK,...SAND,...SPK,...CY],24,{up:22,sz:1.0,w:6,life:2.5});ev(122,[0,1,0],130,[0xffffff,0xffe9c0,0xffd9a0],17,{up:5,flat:.35,sz:1.7,g:1.5,drag:1.8,life:1.7});bu(122,[0,3,2],6.5,0xffd070,{d:.95});RG.push({t:T_(122),p:[0,0,0],s:30,d:1.4},{t:T_(122.6),p:[0,0,0],s:22,d:1.3,c:0x8ff6ff});
ev(130.5,[1.5,.5,1.6],34,ROCK,6,{up:7,sz:.36,w:1});
export function build(){const s=new THREE.Scene();s.fog=new THREE.Fog(0xff9a78,70,230);
 const s1=sky(s,[[-1,'#ffcf9a'],[-.12,'#ffb27a'],[.06,'#ff8a6a'],[.22,'#e0608e'],[.5,'#6a4fc4'],[1,'#27308a']]);const s2=sky(s,[[-1,'#3a1f78'],[-.05,'#6a35c0'],[.15,'#43289e'],[.5,'#261c74'],[1,'#1a1458']],{R:392});s2.material.transparent=true;s2.renderOrder=-9.6;const st=stars(s,500,300,12);
 const hemi=new THREE.HemisphereLight(0xffe6d8,0x9a5a8a,1.7);const sun=new THREE.DirectionalLight(0xfff0d0,2.9);sun.castShadow=true;Object.assign(sun.shadow.camera,{left:-17,right:17,top:17,bottom:-17,near:1,far:95});sun.shadow.mapSize.set(1536,1536);sun.shadow.bias=-.0006;sun.shadow.normalBias=.04;s.add(hemi,sun,sun.target);const pl=new THREE.PointLight(0xffb060,0,40,1.4);s.add(pl);
 const A=arena(s),H=host(s),S=superHost(s),K=golem(s),k=golem(s,{seed:5});k.visible=false;
 const db=debris(s,EV),bs=bursts(s,BU),rg=rings(s,RG),au=aura(s,90,[0x5ff2ff,0xffffff,0x2ad0ff,0xffd84a]),tr=trail(s,26,0x4df0ff,.3),tw=trail(s,22,0xffffff,.13);
 // corridor walls
 const WX=[[-16,57.5],[-27,59],[-38,60.5]],wb=[],r=rng(8);WX.forEach(([x,b])=>{for(let y=0;y<7;y++)for(let z=-3;z<=3;z++){const d=Math.hypot(y*1.1+.55-2.6,z*1.15);wb.push({x,b,y:y*1.1+.55,z:z*1.15+(y%2)*.5-.25,d,v:[-(6+r()*12)*clamp(1.6-d*.28,.3,2),(3+r()*7)*clamp(1.5-d*.25,.3,2),(z*1.6+(r()-.5)*5)*clamp(1.4-d*.2,.4,2)],w:[r()*8,r()*8],c:BRK[(r()*3)|0]});}});
 const W=Vox(s,wb.map(q=>[q.x,q.y,q.z,q.c,1.05,1.02,1.08]),1,{rad:.08,r:.9});const o=new THREE.Object3D();
 const walls=(b,T)=>{W.visible=b>=54&&b<82;const nf=b>=77.4;if(!W.visible)return;wb.forEach((q,i)=>{const t=q.d>3.1?T-T_(q.x===-16?64:q.x===-27?67.3:71.3)-(q.z>0?.05:0):T-T_(q.b)-q.d*.012;if(t<=0){o.position.set(q.x,q.y,q.z);o.rotation.set(0,0,0);}else{let y=q.y+q.v[1]*t-13*t*t;const x=Math.max(q.x+q.v[0]*Math.min(t,1.1),q.x===-38?-44:-99),z=q.z+q.v[2]*Math.min(t,1.1);o.rotation.set(q.w[0]*Math.min(t,1.2),q.w[1]*Math.min(t,1.2),0);if(y<.5)y=.5;o.position.set(x,y,z);}if(nf&&o.position.z>1.5)o.position.y=-99;o.scale.set(1.05,1.02,1.08);o.updateMatrix();W.setMatrixAt(i,o.matrix);});W.instanceMatrix.needsUpdate=true;};
 // pillar of light + lightning + moon + sky clouds
 const pm=new THREE.MeshBasicMaterial({color:0x7ff6ff,side:THREE.BackSide,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false,fog:false});const pil=[1.5,2.6,4].map((w,i)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,80,w),pm);m.position.set(LX,38,0);m.rotation.y=i*.5;s.add(m);return m;});
 const bolt=[];const r3=rng(23);for(let j=0;j<5;j++){const g=Grp(s,LX+30+r3()*22,0,-34+r3()*68);let x=0;for(let i=0;i<9;i++){const nx=x+(r3()-.5)*5;const m=B(g,.5,6.4,.5,M(0xd8fbff,{e:0x8fe8ff,ei:3}),(x+nx)/2,52-i*6,0,{cast:false,rz:Math.atan2(nx-x,6)});x=nx;}g.visible=false;bolt.push(g);}
 const mo=[],r4=rng(2);for(let x=-7;x<=7;x++)for(let y=-7;y<=7;y++)if(Math.hypot(x,y)<7.3)mo.push([x*3,y*3,r4()*.6,r4()<.22?0xd8d0ff:0xf4f0ff]);const MO=Grp(s,0,SKYY+16,-85);const mv=Vox(MO,mo,3,{glow:.75,cast:false,recv:false});mv.material.fog=false;glow(MO,0xb8b0ff,100,0,0,-3,.5);
 const hc=[],r5=rng(71);for(let i=0;i<46;i++){const a=r5()*6.28,d=11+r5()*34;const x=Math.cos(a)*d,z=-8-Math.abs(Math.sin(a)*d),y=r5()*150;for(let q=0;q<5;q++)hc.push([x+(r5()-.5)*9,y+r5()*2,z+(r5()-.5)*5,r5()<.5?0x8f86d8:0xb0a8ee,4+r5()*4,1.8+r5()*1.6,3+r5()*3]);}const HC=Vox(s,hc,1,{rad:.12,r:1,cast:false,recv:false});
 // confetti
 const cf=[];{const l=[],r6=rng(5);for(let i=0;i<130;i++){cf.push([(r6()-.5)*22,r6()*14,(r6()-.5)*18,2+r6()*2.5,r6()*6,r6()*5]);l.push([0,-99,0,[0xffd02e,0xff4d6d,0x2ee6c5,0x4d8dff,0xffffff][i%5]]);}var CF=Vox(s,l,.3,{cast:false,glow:.35});}
 const conf=t=>{CF.visible=t>0;if(t<=0)return;cf.forEach((q,i)=>{const y=15+q[1]-q[3]*t*2.2;o.position.set(q[0]+Math.sin(t*2+q[4])*.6,((y%16)+16)%16,q[2]);if(y>16)o.position.y=y;o.rotation.set(t*q[5],t*q[4],0);o.scale.set(1,.35,1);o.updateMatrix();CF.setMatrixAt(i,o.matrix);});CF.instanceMatrix.needsUpdate=true;};
 // VS stage
 const VS=new THREE.Scene();{const a=new THREE.HemisphereLight(0xffffff,0x8a70c0,1.7),d=new THREE.DirectionalLight(0xffffff,2.8);d.position.set(6,12,16);VS.add(a,d);}
 const ray=(x,c1,c2)=>{const g=Grp(VS,x,4,-14);const p=new THREE.Mesh(new THREE.PlaneGeometry(120,120),new THREE.MeshBasicMaterial({color:c1,toneMapped:false}));p.position.z=-1;g.add(p);for(let i=0;i<14;i++){const m=new THREE.Mesh(new THREE.CircleGeometry(80,3,i*Math.PI/7,Math.PI/14),new THREE.MeshBasicMaterial({color:c2,toneMapped:false}));g.add(m);}return g;};
 const ra=ray(100,0xd8323f,0xf0563f),rb=ray(-100,0x0f9a96,0x25c2ae);const vK=golem(VS),vH=host(VS);vK.position.set(100,0,0);vH.position.set(-100,0,0);const cA=new THREE.PerspectiveCamera(40,1080/960,.1,300),cB=cA.clone();
 const c=new THREE.PerspectiveCamera(55,9/16,.1,900);const L={p:V(),l:V()};
 const cam=(p,l,f=55,roll=0)=>{L.p.set(...p);L.l.set(...l);L.f=f;L.r=roll;};
 const mix=(a,b,t)=>a.map((v,i)=>lerp(v,b[i],t));
 const warp=T=>{for(const h of HITS){const F=h===56||h===80||h===116?.2:h===106||h===122||h===1?.12:.05,C=F*1.6,h0=T_(h),t=T-h0;if(t>=0&&t<F)return h0;if(t>=F&&t<F+C)return h0+(t-F)/C*(F+C);}return T;};
 const face=(h,a)=>{h.rotation.set(0,a,0,'YXZ');};const R={s,c,H,S,K,info:{}};
 const jab=(i,n)=>[[n-.25,i%2?'pR':'pL'],[n,{...PS[i%2?'pL':'pR'],[i%2?'sL':'sR']:1.5},ein],[n+.2,{...PS[i%2?'pL':'pR'],[i%2?'sL':'sR']:1.15}]];
 const ptrk=[];punch.forEach((n,i)=>ptrk.push(...jab(i,n)));
 R.draw=(T,m,gm,gl)=>{const t=warp(T),b=t/BT,rb0=T/BT;const I=R.info={};
  if(b>=3&&b<10){ // ---- VS
   const u=b-3;ra.rotation.z=T*.25;rb.rotation.z=-T*.25;const pn=u<1.6?0:Math.abs(Math.sin((b%1)*3.14));const p=clamp(1-Math.abs(((b)%2)-1)*2.4);vK.rotation.y=-.22+Math.sin(T*1.6)*.06;vK.set({fl:[lerp(-3.6,-1.5,p),4.4,lerp(2.6,3.7,p)],fr:[lerp(3.6,1.5,p),4.4,lerp(2.6,3.7,p)],jaw:u>3.4?.35+.3*Math.sin(T*30):.1,rx:.1,brow:-.18,hy:.05},T);
   vH.rotation.y=.25+Math.sin(T*2)*.06;pk(vH,[[3,'cheer'],[4.2,'guard',snap],[5.5,'pR',ein],[6,'guard'],[6.5,'pL',ein],[7,'guard'],[8.4,'guard'],[9,'cheer',snap]],b);vH.body.position.y+=Math.abs(Math.sin(T*7.5))*.12;vH.face(b>8.6?'happy':'angry',m*.8,false);if(vH.tail)vH.tail.rotation.y=Math.sin(T*8)*.4;
   const ia=eo(seg(u,0,.7)),ib=eo(seg(u,.35,1.05)),z=1-.05*u/7;cA.position.set(100+lerp(-18,-.4,ia),8.6,21.5*z);cA.lookAt(100+lerp(-18,0,ia),9.3,0);cB.position.set(-100+lerp(8,.3,ib),1.9,8.4*z);cB.lookAt(-100+lerp(8,0,ib),1.5,0);
   gl.setScissorTest(true);gl.setViewport(0,960,1080,960);gl.setScissor(0,960,1080,960);gl.render(VS,cA);gl.setViewport(0,0,1080,960);gl.setScissor(0,0,1080,960);gl.render(VS,cB);gl.setScissorTest(false);gl.setViewport(0,0,1080,1920);I.vs=u;return R;}
  // ---- defaults
  let sm=0,ex=.35,hv=true,sv=false,auk=0,auP=V(),wave=null,hf='happy',hm=m*.0,fill=0,trf=null,twf=null,pillar=0,night=0,foc=[0,0,0],spd=0,kq={},conft=-1;K.visible=true;k.visible=false;K.scale.setScalar(1);K.rotation.set(0,0,0);H.scale.setScalar(1);S.scale.setScalar(1);H.rotation.set(0,0,0);S.rotation.set(0,0,0);
  H.position.set(0,0,0);K.position.set(5,0,0);bolt.forEach(g=>g.visible=false);
  const HX=Math.PI/2;
  if(b<3){ // ---- 0 clash
   const q=ein(seg(b,-.5,1));const vb=b>=1?Math.sin(T*90)*.05*(1-(b-1)/2.4):0;H.position.set(lerp(-4.2,-2.6,q)+vb,1.5,.2);face(H,HX-.62);pk(H,[[0,'fly']],b);H.body.rotation.set(.62,0,0);H.head.rotation.set(-.5,-.05,0);H.armR.rotation.set(-2.2,.0,-.62);H.armR.scale.y=1.5;H.legL.rotation.x=.4+Math.sin(T*20)*.2;hf='angry';hm=.7;K.position.set(9.2,-1.6,-2.4);K.rotation.y=-HX;kq={fr:[2.6,5.2,lerp(4.4,7.7,q)-vb],fl:[-5,5,0],ry:.45,rx:.2,jaw:.6,brow:-.2,hy:-.2};
   {const z=ein(seg(b,0,1));cam([lerp(1.6,.6,z),lerp(3.0,3.4,z),lerp(17,12.4,z)-seg(b,1,3)*.9],[lerp(.4,-.2,z),4.4,0],50,-.08);}spd=b<1?.9:.35;ex=1;foc=[0,0,0];
   if(b>=1){fill=.8*(1-seg(b,1,3))+.2;}
  }else if(b<24){ // ---- 2 arena intro
   const u=b-10;H.position.set(-6.4,0,.6);face(H,HX);pk(H,[[10,'idle'],[15,'idle'],[16.2,'guard'],[21.7,'guard'],[22.2,'crouch',snap]],b);H.head.rotation.x-=.25;hf=b>20&&b<22?'shock':'angry';H.body.position.y+=Math.abs(Math.sin(T*7.54))*.07;
   K.rotation.y=-HX;const p1=[16,18].reduce((a,n)=>Math.max(a,1-clamp(Math.abs(b-n)/.8)),0);const ro=back(seg(b,19.6,20.3))*(1-seg(b,21.8,22.3));kq={fl:[lerp(lerp(-3.8,-1.45,p1*p1),-6,ro),lerp(4.6,8.4,ro),lerp(3,3.4,p1)],fr:[lerp(lerp(3.8,1.45,p1*p1),6,ro),lerp(4.6,8.4,ro),lerp(3,3.4,p1)],jaw:ro*.95+.08,hx:-.4*ro+.15,rx:-.18*ro+.06,brow:-.2+.3*ro,eye:1+.3*ro};if(ro>.5)SHk=.22*ro;
   const q=eio(seg(u,0,5.2)),q2=eio(seg(u,5.2,14));const P=[lerp(-30,-15.4,q)+q2*1.2,lerp(38,2.6,Math.pow(q,.8)),lerp(48,8.2,q)-q2*.8];cam(P,[lerp(0,.4,q),lerp(0,5.6,q),0],lerp(50,60,q)-q2*4);ex=.5+.5*seg(b,20,22);
  }else if(b<29){ // ---- 3 dash
   const hx=key([[24,-9.5],[25.6,-4.6,lin],[26,-3.2,lin],[27,-1.2,lin],[28,.2,lin],[29,2.2]],b),hz=key([[24,0],[25.5,0],[26,3.2,snap],[27.2,2.4],[29,.4]],b),hy=key([[24,0],[27.2,0],[29,3.1,snap]],b);H.position.set(hx,hy,hz);face(H,HX-.5+key([[24,0],[25.5,0],[25.9,-.5],[26.8,.4],[29,.1]],b));const ph=b*7.5;apply(H,{aL:[Math.sin(ph)*1.2,0,-.25],aR:[-Math.sin(ph)*1.2,0,.25],lL:-Math.sin(ph)*1.1,lR:Math.sin(ph)*1.1,b:[.45,0,key([[24,0],[25.5,0],[26,.45],[27,0]],b)],h:[-.3,0,0],y:Math.abs(Math.cos(ph))*.18});if(b>27.2)pk(H,[[27.2,'crouch'],[28,'fly',snap],[29,'pL']],b);hf='angry';hm=.4;
   K.rotation.y=-HX;const f=ein(seg(b,25,26)),f2=eio(seg(b,26.5,27.6));kq={fr:[lerp(lerp(3.6,0,f),5.2,f2),lerp(lerp(8.8,1.2,f),4.4,f2),lerp(lerp(1.4,6.4,f),-2.6,f2)],fl:[-4.4,3.4,1.6],rx:.5*f*(1-f2),ry:-.3*f*(1-f2),jaw:.4,hx:.25,brow:-.15};
   cam([hx-1.2+lerp(0,2.5,seg(b,26,29)),2.4+hy*.5,12.4],[hx+2.6,3.4+hy*.4,0],55,.04);spd=b<25.7||b>27.5?.7:.3;twf=q=>{const bb=q/BT;return V(key([[24,-9.5],[25.6,-4.6,lin],[26,-3.2,lin],[27,-1.2,lin],[28,.2,lin],[29,2.2]],bb),1.3+key([[24,0],[27.2,0],[29,3.1,snap]],bb),key([[24,0],[25.5,0],[26,3.2,snap],[27.2,2.4],[29,.4]],bb));};ex=.7;
  }else if(b<37){ // ---- 4 barrage
   const hv0=Math.sin(T*9)*.12,end=eio(seg(b,35,35.8));H.position.set(lerp(1.0,.0,end),3.1+hv0-end*.2,.7);face(H,HX-.42);if(b<34.8)pk(H,[[29,'pL'],...ptrk],b);else pk(H,[[34.8,'pL'],[35.6,'pant']],b);hf=b<35?'angry':'hurt';hm=b<35?.6:.4+.4*Math.sin(T*14);if(b>=35)hf='joy';
   const jk=punch.reduce((a,n)=>a+(b>=n?Math.exp(-(b-n)*7):0),0);K.rotation.y=-HX;kq={fl:[-4.6,2.6,0],fr:[4.6,2.4,-1.6],rx:-.05*jk,hx:.55,eye:.72,brow:-.34,jaw:0,hy:Math.sin(T*1.3)*.1};
   const q=seg(b,29,37);cam([lerp(-2.6,-.6,q),lerp(5.0,6.0,q),lerp(11.2,12.4,q)],[2.1,6.2,0],55,-.05);spd=b<34.8?.5:0;ex=.9;
  }else if(b<46){ // ---- 5 itchy
   K.rotation.y=-HX;const sc=Math.sin(T*16);const tn=eio(seg(b,41,42))*(1-eio(seg(b,44.4,45.4)));const rs=eio(seg(b,37.6,38.4))*(1-eio(seg(b,40.6,41.2)));K.rotation.y=-HX+tn*3.55;
   kq={fl:[-4.4,2.6,1.2],fr:[lerp(lerp(4.4,1.2,rs),3.0,tn),lerp(lerp(2.6,4.8+sc*.45*rs,rs),4.0+sc*.5,tn),lerp(lerp(1.2,3.6,rs),-3.3,tn)],hx:.5*(1-tn),hy:-.7*tn,eye:lerp(.72,.6,rs),brow:lerp(-.34,-.3,rs),jaw:gm*.9,wk:1+tn*(.6+.6*Math.sin(T*14)),rx:.08};
   H.position.set(-2.6,0,2.2);face(H,HX-.35);pk(H,[[37,'pant'],[41,'idle'],[42.5,'idle']],b);hf='shock';
   if(b<42.9){const q=eio(seg(b,37,40));cam([lerp(-5.6,-5.0,q),lerp(6.2,6.8,q),lerp(8.4,6.8,q)],[3.6,7.7+.3*q,0],58,.03);H.visible=true;if(tn>0){const w=eio(seg(b,41,42));cam([lerp(-5,-6.4,w),lerp(6.8,7.0,w),lerp(6.8,7.6,w)],[lerp(3.6,4.6,w),lerp(8,7.4,w),0],58,.03);}}
   else{const q=seg(b,42.9,46);H.position.set(-6,0,.5);face(H,-.35);H.head.rotation.set(-.12,.25,0);H.armL.rotation.set(0,0,-.35);H.armR.rotation.set(0,0,.35);cam([lerp(-7.2,-6.9,q),2.6,lerp(6.6,5.6,q)],[-5.6,2.75,.4],52,0);I.dark=.42*seg(b,44,45);kq={fl:[-4.4,6,2],fr:[4.4,6,2],jaw:.1,hx:.2};K.rotation.y=-HX;K.position.set(6,0,-3);hm=.3;}
  }else if(b<54){ // ---- 6 slam
   K.rotation.y=-HX;const up=eio(seg(b,46.2,48.6)),dn=ein(seg(b,49.3,50)),rc=eio(seg(b,51.6,53.6));const y=lerp(lerp(3,10.6,up),1.2,dn),z=lerp(lerp(2,1,up),5.4,dn);K.position.set(5,key([[46,0],[48.6,0],[49.4,3.2,snap],[50,0,ein],[54,0]],b),0);kq={fl:[-1.5-1.6*(1-dn)*up-2.2*rc,lerp(y,3,rc),lerp(z,1.8,rc)],fr:[1.5+1.6*(1-dn)*up+2.2*rc,lerp(y,3,rc),lerp(z,1.8,rc)],rx:-.35*up*(1-dn)+.62*dn*(1-rc),hx:-.2*up*(1-dn),jaw:.3+.6*up*(1-rc),brow:-.2,eye:1+.2*dn};
   const j=seg(b,50.35,53.5);H.position.set(lerp(-4.2,-4.6,j),Math.sin(j*Math.PI)*6.4,.9);face(H,HX-.55);pk(H,[[46,'guard'],[49.6,'guard'],[50.3,'crouch',snap],[50.8,'cheer',snap],[53.2,'cheer'],[53.7,'cheer']],b);if(j>0&&j<1)H.rotation.x=-eio(j)*6.283;hf=b<50.4?'shock':'joy';hm=.6;
   if(b>=50){const w=(b-50)*BT;wave=(x,z)=>{const d=Math.hypot(x+.4,z),f=d-w*15;return Math.exp(-f*f*.22)*2.5*Math.exp(-w*.9)-(d<3.4?.7*Math.min(1,w*14)*(1-seg(b,52.5,54)):0);};}
   const q=eio(seg(b,46,50));cam([lerp(-8.6,-5.2,q),lerp(2.2,4.8,q),lerp(15.5,18.5,q)],[lerp(.6,.1,q),lerp(6.6,5.6,q),0],58,lerp(.05,-.03,q));ex=.6;
  }else if(b<62){ // ---- 7 hit + fly
   K.rotation.y=-HX;const sw=ein(seg(b,55.2,56)),fo=eo(seg(b,56,57.2));kq={fr:[lerp(lerp(7,1.6,sw),-3.4,fo),lerp(4.6,3,sw),lerp(lerp(-1.6,8.2,sw),7.6,fo)],fl:[-4.4,3.6,-.4],ry:lerp(lerp(.75,-.35,sw),-.7,fo),rx:.18*sw,jaw:.7,brow:-.2,hx:.1};
   const fx=q=>key([[56,-5.9],[57.5,-16,lin],[59,-27,lin],[60.5,-38,lin],[62,LX,lin]],q),fy=q=>key([[56,.4],[57.5,1.5],[60.5,1.5,lin],[62,.1,ein]],q);
   if(b<56){H.position.set(-5.9,0,.6);face(H,.55);pk(H,[[54,'cheer']],b);H.body.position.y=Math.abs(Math.sin(T*11))*.3;H.armL.rotation.z=-2.6+Math.sin(T*22)*.25;H.armR.rotation.z=2.6-Math.sin(T*22)*.25;hf=b>55.6?'shock':'joy';hm=.5;const q=seg(b,54,56);cam([lerp(-6.6,-6.2,q),lerp(2.8,3,q),lerp(10.6,12.6,q)],[lerp(-4.6,-3.9,q),lerp(4.2,4.6,q),0],58,.05);}
   else{H.position.set(fx(b),fy(b),.3);face(H,HX);pk(H,[[56,'hurt']],b);H.rotation.x=-(b-56)*2.6;hf='hurt';hm=.8;const q=eo(seg(b,56,57));const X=fx(b);cam([lerp(-6.4,X-3.4,q),lerp(3,3.8,q),lerp(12.6,11.6,q)],[lerp(-3.9,X-1.0,q),lerp(4.6,3.3,q),0],58,lerp(.05,-.05,q));spd=b>56.5?1:0;twf=q=>V(fx(q/BT)+.4,fy(q/BT)+1.4,.3);foc=[X,0,0];}
   ex=.2;
  }else if(b<74){ // ---- 8 down
   const u=b-62;H.position.set(LX,0,0);face(H,-HX);pk(H,[[62,'prone']],b);const br=Math.sin(T*3.2)*.04;H.body.rotation.x+=br;H.head.rotation.x+=eio(seg(b,63,64.5))*-.05-br+key([[62,.55],[64,.3],[69,.3],[70,0],[74,.05]],b);H.head.rotation.z=.18;hf=b<69.5?'hurt':'hurt';hm=.15;
   const st=key([[62,-20],[65.2,-20],[66,-25.5],[67.2,-25.5],[68,-30],[69.2,-30],[70,-34.5],[71.2,-34.5],[72,-39],[74,-39.6]],b);K.position.set(st,Math.max(0,Math.sin(seg(b%2,1.2,2)*Math.PI))*.9*(b<72.5&&b>65?1:0),0);K.rotation.y=-HX;const w=Math.sin(b*Math.PI/2);kq={fl:[-4.6,2.9,1.2+w*1.8],fr:[4.6,2.9,1.2-w*1.8],lL:-w*.5,lR:w*.5,jaw:.25,brow:-.25,eye:1.25,hx:.2,rz:w*.05};
   const q=eio(seg(u,0,12));cam([LX-lerp(11,9.2,q),lerp(2.3,1.7,q),lerp(2.6,1.3,q)],[LX+4,lerp(2.6,3.6,q),0],54,.05*Math.sin(T*.6));foc=[LX+6,0,0];ex=0;I.low=1;night=.35*seg(b,66,74);
  }else if(b<82){ // ---- 9 catch
   night=.35+.2*seg(b,76,82);foc=[LX,0,0];ex=.1;K.rotation.y=-HX;
   if(b<77.4){H.position.set(LX,0,0);face(H,-HX);pk(H,[[74,'prone']],b);const o2=back(seg(b,75.9,76.3));H.head.rotation.x+=lerp(.12,-.12,o2);hf=o2>.3?'power':'hurt';hm=o2>.3?.25:0;K.position.set(-39.6,0,0);const f=eio(seg(b,75,77));kq={fr:[2.4,lerp(3,11,f),lerp(2,1,f)],fl:[-4.6,3,1],eye:1.25,jaw:.4,brow:-.25,rx:-.15*f};cam([LX-lerp(9.0,7.6,eio(seg(b,74,77.4))),1.5,.8],[LX+1,1.62,0],46,.06);if(o2>.3)I.eyeglow=o2;}
   else{const f=ein(seg(b,78.9,80)),st=snap(seg(b,79.2,79.8));H.position.set(LX,0,0);face(H,HX);pk(H,[[77.4,'prone'],[79.0,'prone'],[79.7,'catch',snap]],b);if(b<79.2)face(H,-HX);else face(H,HX-.75);const pr=b>=80?Math.sin(T*80)*.04*(1-seg(b,80,82)*.6):0;H.body.position.y+=pr;hf='power';hm=.6;K.position.set(LX+7.0,0,0);kq={fr:[.2,lerp(12.4,4.95,f)+pr*2,lerp(3.4,7.0,f)],fl:[-4.8,3.4,.4],rx:lerp(-.2,.34,f),ry:lerp(.3,-.12,f),jaw:b>80.6?.95:.5,eye:b>80.6?1.6:1.1,brow:b>80.6?.35:-.2,hx:.35};
    const q=eio(seg(b,79.4,81));cam([lerp(LX-1.2,LX+.8,q),lerp(5.2,3.4,q),lerp(16,13.4,q)],[LX+2.2,lerp(6,4.7,q),0],56,lerp(.04,-.04,q));if(b>=80)wave=(x,z)=>-Math.exp(-((x-LX)**2+z*z)*.16)*.75;fill=b>80?.5:0;auk=seg(b,80.4,82)*.8;auP.set(LX,0,0);}
  }else if(b<94){ // ---- 10 transform
   night=lerp(.55,1,seg(b,82,84.5));foc=[LX,0,0];const sup=b>=86;hv=!sup;sv=sup;const fl=eio(seg(b,87,91))*1.5;const h=sup?S:H;h.position.set(LX,fl+(sup?Math.sin(T*3)*.12:0),0);face(h,HX+.0);pk(h,[[82,'catch'],[83.4,'crouch'],[85.2,'crouch'],[86,'power',snap],[90.6,'power'],[91.6,'guard']],b);if(b<86){h.body.position.y+=Math.sin(T*70)*.035*seg(b,83,86);}hf='power';hm=b>84&&b<88?.9:.35;
   if(sup){const o2=back(seg(b,86.8,88.6),1.4);S.wing(o2,Math.sin(T*7)*.5*o2);}
   K.position.set(LX+lerp(7,16,eo(seg(b,82.6,84.5)))+lerp(0,3,eo(seg(b,86,87.4))),0,0);K.rotation.y=-HX;K.visible=b<86;kq={fl:[-3,7.2,3.4],fr:[3,7.2,3.4],rx:-.2,jaw:.8,eye:1.6,brow:.35,hx:-.1};
   auk=lerp(.7,1.5,seg(b,82,86));auP.copy(h.position);pillar=(seg(b,84,85.8)*.5+(b>=86?.5*Math.exp(-(b-86)*.5):0))*(1-seg(b,90,92.5));fill=1.0+Math.sin(T*30)*.2;wave=(x,z)=>{const d=Math.hypot(x-LX,z);return d<11&&d>2?Math.max(0,Math.sin(x*12.9+z*7.7)*1.6+.4)*seg(b,83.5,86)*(1-seg(b,91,93))*(1-d/11):0;};
   const a=lerp(.55,1.45,eio(seg(b,82,91.6)));const D=lerp(lerp(12,9.2,seg(b,82,86)),11.6,eio(seg(b,86,90)));cam([LX+Math.sin(a+.4)*D,lerp(1.3,2.7,seg(b,82,90))+fl*.6,Math.cos(a+.4)*D],[LX,2.6+fl*.8,0],56,Math.sin(T*1.1)*.05);if(b>=91.6){const q=eo(seg(b,91.6,93.6));cam([LX+lerp(6.4,5.4,q),4.7,lerp(1.4,1.0,q)],[LX,4.0,0],50,-.05);}
   [83,84.3,85,87,89,90.5].forEach((n,i)=>{if(b>=n&&b<n+.35&&Math.sin(T*70)>-.3)bolt[i%5].visible=true;});ex=.3;
  }else if(b<110){ // ---- 11 combo
   night=1;hv=false;sv=true;K.position.set(0,0,0);let ly=0;const all=[...combo,...core];const off=(q,i)=>{const n=Math.hypot(q[1],q[3])||1;return i>=combo.length?V(q[1]+.9,q[2]-2.3,2.7+q[3]*.6):V(q[1]*(1+1.9/n)-(Math.abs(q[1])<1.3?0:0),q[2]-2.1,q[3]*(1+1.9/n));};
   const pts=[[94,V(-9,2,3)],...all.map((q,i)=>[q[0]-.12,off(q,i)]),[104.6,V(5.2,3.4,0)],[105.4,V(-.6,0,3.0)],[105.8,V(-.6,.2,2.8)],[106.05,V(-.6,2.6,2.6)],[110,V(-.8,40,2.8)]];
   const hp=q=>{const bb=q/BT;let i=0;while(i<pts.length-1&&bb>=pts[i+1][0])i++;if(i===pts.length-1)return pts[i][1].clone();const u=clamp((bb-pts[i][0])/(pts[i+1][0]-pts[i][0]));const e=i>=pts.length-2?u*(.4+.6*u):eio(clamp((u-.25)/.75));const p=pts[i][1].clone().lerp(pts[i+1][1],e);if(i>0&&i<all.length+1){const r=Math.hypot(p.x,p.z),mr=4.6;const s0=Math.sin(e*3.14);if(r<mr&&s0>.02){p.x+=(p.x/(r||1))*(mr-r)*s0;p.z+=((p.z||.01)/(r||1))*(mr-r)*s0;}}return p;};
   const P=hp(t);S.position.copy(P);const isC=b>=101.3&&b<104.9;const tgt=isC?Math.atan2(2.4-P.x,-.4-P.z):Math.atan2(-P.x,-P.z);face(S,b>=105.2?Math.PI:tgt);let n=0;all.forEach((q,i)=>{if(b>=q[0]-.4)n=i;});const hb=all[n][0];const od=n%3;pk(S,b<94.4?[[94,'guard'],[94.5,'fly',snap]]:b<105.2?[[hb-.5,'fly'],[hb-.12,od===2?'kick':od?'pL':'pR',snap],[hb+.35,od===2?'kick':od?'pL':'pR']]:[[105.2,'crouch'],[105.7,'crouch'],[106,'upper',snap],[110,'upper']],b);S.wing(.8,Math.sin(T*22));hf='power';hm=.7;
   let jx=0,jz=0,jr=0;all.forEach((q,i)=>{if(b>=q[0]){const e=Math.exp(-(b-q[0])*3.2);const n0=Math.hypot(q[1],q[3])||1;jx-=q[1]/n0*e*.9;jz-=q[3]/n0*e*.9;jr+=(i%2?1:-1)*e*.35;}});ly=b>=106?key([[106,0],[110,46]],b,q=>q*(.35+.65*q)):0;K.position.set(jx,ly,jz);K.rotation.set(0,-HX+jr*.6,0,'YXZ');if(b>=106)K.rotation.x=-(b-106)*.35;const dz=seg(b,95,104);kq={fl:[-5.2,6.2+Math.sin(T*9)*.9,-1.4+Math.sin(T*7)*1],fr:[5.4,6.6+Math.cos(T*8)*.9+dz,-2.2+Math.cos(T*6)*1],rx:-.12+jr*.25,rz:jr*.25,hx:-.25-.2*Math.abs(jr),hy:jr*.8,jaw:.9,eye:1.5,brow:.35,wk:b>101?2.2+Math.sin(T*30)*.6:1};
   const an=key([[94,-.95],[100.6,-.35,lin],[101.7,2.0],[104.6,2.2,lin],[105.6,-.35],[110,-.3]],b),D=key([[94,18.5],[101,18],[102,14.5],[104.6,13.6],[105.6,17.6],[110,17.6]],b),cy=key([[94,3.4],[101,6],[104.6,6.2],[105.6,2.6],[110,3.2]],b);{const k=seg(b,101,101.8)*(1-seg(b,104.7,105.5));cam([Math.sin(an)*D,cy,Math.cos(an)*D],[1.7*k,key([[94,4.9],[105.6,4.7]],b)+Math.min(ly,34)*.92,1.7*k],57,Math.sin(b*1.3)*.07);}if(b>106)L.p.y=2.6;
   trf=hp;spd=b>106.2?1:.35;fill=.8;ex=1;auk=0;[95.5,98.4,101,106.1].forEach((n,i)=>{if(b>=n&&b<n+.4&&Math.sin(T*70)>-.3)bolt[i].visible=true;});bolt.forEach(g=>{});
  }else if(b<120){ // ---- 12 sky kick
   night=1;hv=false;sv=true;foc=[0,SKYY,0];const fall=b>=116?key([[116,0],[116.6,2],[120,46]],b,q=>q*(.5+.5*q)):0;K.position.set(-2.6,SKYY+lerp(-5,0,eo(seg(b,110,112.5)))-fall-1.5,-.8);K.rotation.set(-1.15+Math.sin(T*1.5)*.12-(b>=116?.25*eo(seg(b,116,116.5)):0),-HX+.5,.25,'YXZ');kq={fl:[-5.6,5.4+Math.sin(T*5)*.6,-1.4],fr:[5.6,5.4+Math.cos(T*5)*.6,-1.4],lL:.6+Math.sin(T*6)*.3,lR:-.4+Math.cos(T*6)*.3,rx:b>=116?.55:-.1,jaw:.95,eye:1.6,brow:.35,hx:-.3};
   const yy=b<116?key([[110,SKYY+4],[111.4,SKYY+15,snap],[114.6,SKYY+15.6],[116,SKYY+5.2,ein]],b):SKYY+5.2-fall;const xx=key([[110,-7],[111.4,-1.5,snap],[114.6,-1.2],[116,-.2]],b);S.position.set(xx,yy-1.0,.6);face(S,HX-.9);pk(S,[[110,'upper'],[111.4,'power',snap],[113.6,'power'],[114.6,'crouch'],[115.2,'kick',snap],[120,'kick']],b);if(b>111.4&&b<114)S.rotation.y+=eio(seg(b,111.4,113.8))*12.566;if(b>114.8){S.rotation.x=lerp(0,-.45,seg(b,114.8,115.3));S.legR.rotation.x=-.35;S.legR.scale.y=1.35;S.legL.rotation.x=-1.4;}S.wing(b>114.6?.35:1,Math.sin(T*16));hf='power';hm=.9;auP.copy(S.position);auP.y-=.4;auk=1.3;trf=q=>{const bb=q/BT;const f2=bb>=116?key([[116,0],[116.6,2],[120,46]],bb,z=>z*(.5+.5*z)):0;return V(key([[110,-7],[111.4,-1.5,snap],[114.6,-1.2],[116,-.2]],bb),(bb<116?key([[110,SKYY+4],[111.4,SKYY+15,snap],[114.6,SKYY+15.6],[116,SKYY+5.2,ein]],bb):SKYY+5.2-f2)+1.4,.2);};
   const q=eio(seg(b,111,114.4)),q2=eo(seg(b,114.6,116));if(b<116)cam([lerp(-3,1.4,q),SKYY+lerp(7,lerp(16.4,8.6,q2),q),lerp(25,lerp(10.5,21,q2),q)],[lerp(0,-.8,q)*(1-q2),SKYY+lerp(8.6,lerp(16.8,7.0,q2),q),0],56,lerp(.08,-.1,q));else{const d=eo(seg(b,116.4,118));cam([lerp(1.4,3.4,d),SKYY+lerp(8.6,11,d)-fall,lerp(21,22,d)],[0,SKYY+lerp(7.0,4.6,d)-fall,0],56,lerp(-.1,.1,d));spd=1;}
   fill=.9;ex=0;I.vert=b>=116;
  }else if(b<126){ // ---- 13 meteor
   const f=ein(seg(b,119.4,122))*.55+.45*seg(b,120,122);night=1-eo(seg(b,122,124.5));hv=false;sv=b<122.15||b>=124.6;const y=lerp(50,2,f);K.position.set(0,y-1,0);K.visible=b<122.1;K.rotation.set(-1.3,-HX+.5,.25,'YXZ');kq={fl:[-5.6,5.4,-1.4],fr:[5.6,5.4,-1.4],rx:.5,jaw:.95,eye:1.6,brow:.35};S.position.set(0,y+4,.6);face(S,.5);pk(S,[[120,'kick']],b);S.wing(.35,0);if(b<122.1){trf=q=>{const bb=q/BT;const g=ein(seg(bb,119.4,122))*.55+.45*seg(bb,120,122);return V(0,lerp(50,2,g)+4,0);};auk=2.6;auP.set(0,y,0);}
   else{const j=seg(b,124.4,126);S.position.set(-.6,lerp(16,0,ein(j)),1);face(S,0);pk(S,[[124.4,'kick'],[125.4,'cheer']],b);S.wing(1,Math.sin(T*9));}
   if(b>=122){const w=(b-122)*BT;wave=(x,z)=>{const d=Math.hypot(x,z),q=d-w*17;return Math.exp(-q*q*.16)*4*Math.exp(-w*1.1)-(d<6?1.3*Math.min(1,w*16)*(1-d/6):0);};fill=5*Math.exp(-w*2.5);}
   const q=eo(seg(b,122,126));cam([lerp(-4,-1,q),lerp(11,6.0,q),lerp(37,16.6,q)],[0,lerp(lerp(19,14,f),4.8,q),0],60,Math.sin(T*.9)*.03);ex=1;hf='power';I.white=b>=122?Math.exp(-(b-122)*2.6)*.95:0;hm=.5;
  }else{ // ---- 14 epilogue
   K.visible=false;k.visible=true;hv=true;ex=.95;conft=(b-126)*BT+.4;const crater=(x,z)=>{const d=Math.hypot(x,z);return d<6?-1.3*(1-d/6)*(1-seg(b,126,129)):0;};wave=b<129.5?crater:null;const last=seg(b,140.6,143);
   const px=1.75,pz=1.7,pop=back(seg(b,130.5,131.1),2.6);const hop=b>131.2?Math.abs(Math.sin((b-131)*Math.PI))*.5:0;k.scale.setScalar(.155*pop+.0001);k.position.set(px,hop,pz);k.rotation.set(0,-.9+Math.sin(T*5)*.12,0);const an=Math.sin(b*Math.PI*2);k.set({fl:[-4.6,6+an*2.6,2.5],fr:[4.6,6-an*2.6,2.5],jaw:gm*.95+.15,eye:1.35,brow:-.3,hx:-.2,wk:.2},T);
   H.position.set(-1.05,0,1);face(H,lerp(0,.62,eio(seg(b,131.2,132))));pk(H,[[126,'cheer'],[130.6,'cheer'],[131.6,'idle',snap],[134.2,'idle'],[135,'cheer',snap],[139.6,'cheer'],[140.6,'guard']],b);H.body.position.y+=Math.abs(Math.sin(T*7.54))*(b<130.5||b>135?.25:.04);H.head.rotation.x+=b>131.2&&b<134.6?.34:0;hf=b>131.2&&b<134.6?'shock':b>140.6?'angry':'joy';hm=Math.max(m*.9,.25);
   const q=eio(seg(b,130,132.4)),q3=eio(seg(b,134.6,136.4));cam([lerp(lerp(-1.4,.7,q),.2,q3),lerp(lerp(3,2.2,q),2.8,q3),lerp(lerp(13,10.4,q),11.6,q3)],[lerp(lerp(-.6,.5,q),.2,q3),lerp(lerp(3.2,2.5,q),2.75,q3),1],54,0);
   if(last>0){const e=ein(last);H.position.set(lerp(-1.05,-1.55,e),lerp(0,1.2,e),lerp(1,1.7,e));face(H,lerp(.62,HX,last));pk(H,[[140.6,'guard'],[142.6,'fly',ein],[144,'fly']],b);H.body.rotation.x=lerp(H.body.rotation.x,.9,e);k.position.set(lerp(px,1.1,e),lerp(hop,2.5,e),lerp(pz,1.7,e));k.scale.setScalar(lerp(.155,.24,e));k.rotation.y=lerp(-.9,-HX,last);hm=.7;}
  }
  // ---- apply
  K.set(kq,T);H.visible=hv;S.visible=sv;const act=sv?S:H;act.face(hf,hm,!sv&&hf==='happy'&&(T%2.4)>2.3);if(act.tail)act.tail.rotation.y=Math.sin(T*8)*.4;
  s1.material.opacity=1;s2.material.opacity=night;s2.visible=night>0;st.visible=night>.3;st.material.opacity=night;MO.visible=HC.visible=b>=110&&b<120;s.fog.color.set(0xff9a78).lerp(new THREE.Color(0x3a1c7a),night);s.fog.near=b>=110&&b<120?30:70;hemi.intensity=lerp(1.7,1.5,night);hemi.color.set(0xffe6d8).lerp(new THREE.Color(0xa8b0ff),night);sun.intensity=lerp(2.9,2.5,night);sun.color.set(0xfff0d0).lerp(new THREE.Color(0xc8d8ff),night);A.cl.visible=night<.9;
  if(b<110||b>=120)foc=[foc[0],foc[1],foc[2]];sun.position.set(foc[0]-15,foc[1]+23,foc[2]+18);sun.target.position.set(...foc);
  const actP=act.position;pl.intensity=fill*(night>.6?20:34);pl.color.set(sv||b>=80&&b<122?0xb4f0ff:0xffc890);{const ry=act.rotation.y;pl.position.set(actP.x+Math.sin(ry)*3.6,actP.y+3.2,actP.z+Math.cos(ry)*3.6+.8);}
  A.wave(wave);A.crowd(T,ex);walls(b,T);rg(T);A.hide(b>=56.8&&b<62.5);if(!A.hid)A.torch(T,L.p);conf(conft);db(T,L.p);au(T,auP,auk,b>=120?9:6,1.2,L.p);
  tr(trf??(()=>V()),t,trf?1:0,b>=120?6:b>=110?3.4:2.8,b>=106?.014:.011);tw(twf??(()=>V()),t,twf?1:0,2.0,.012);
  pm.opacity=pillar*.42;pil.forEach((p,i)=>{p.visible=pillar>0;p.scale.set(1+.12*Math.sin(T*40+i),1,1+.12*Math.cos(T*37+i));p.rotation.y+=.02;});
  let sx=0,sy=0;SH.forEach(([n,a])=>{const d=T-T_(n);if(d>=0&&d<1.1){const e=a*Math.exp(-d*6.5);sx+=Math.sin(d*83+n)*e*.5;sy+=Math.cos(d*71+n*2)*e*.5;}});if(b>=19.8&&b<21.8){sx+=Math.sin(T*90)*.07;sy+=Math.cos(T*77)*.07;}if(b>=83&&b<86){sx+=Math.sin(T*90)*.05;sy+=Math.cos(T*77)*.05;}
  c.position.copy(L.p);c.fov=L.f;c.updateProjectionMatrix();c.up.set(Math.sin(L.r),Math.cos(L.r),0);c.lookAt(L.l);c.translateX(sx);c.translateY(sy);c.updateMatrixWorld(true);bs(T,c);
  I.spd=spd;I.b=b;gl.render(s,c);return R;};
 R.proj=(x,y,z)=>{const v=V(x,y,z).project(c);return[(v.x*.5+.5)*1080,(-v.y*.5+.5)*1920,v.z];};return R;}
let SHk=0;

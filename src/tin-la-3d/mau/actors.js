import {THREE,RoundedBoxGeometry,clamp,lerp,seg,eo,eio,back,rng,M,G,B,Grp,Vox,sky,dotTex,glow,stars,person,host} from './kit.js';
export const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z);
/* ---- stone boss, ~10 units tall, faces +z ---- */
export function golem(p,o={}){const g=Grp(p),S=[0x9296b8,0xa2a6c6,0x7e82a8,0xb0b4d0],r=rng(o.seed??5),L=M(0xff7a1a,{e:0xff4a00,ei:.75}),MO=0x63b83f,rk=(q,w,h,d,x,y,z,a={})=>B(q,w,h,d,S[(r()*4)|0],x,y,z,{rad:Math.min(w,h,d)*.13,r:.85,...a});
 const legs=[-1,1].map(s=>{const l=Grp(g,s*1.35,2.6,0);rk(l,1.7,2,1.8,0,-.9,0);rk(l,2.1,.9,2.5,0,-2.15,.2);return l;});
 const t=Grp(g,0,2.4,0);rk(t,3.9,1.5,2.9,0,.7,0);rk(t,5.2,2.6,3.5,0,2.5,0);rk(t,6.1,1.7,3.9,0,4.4,0);
 rk(t,1.7,1.4,.8,-1.5,3.2,1.75,{ry:.12});rk(t,1.9,1.2,.8,1.4,2.7,1.75,{ry:-.1});rk(t,1.5,1.1,.7,.3,4.5,1.95);rk(t,1.3,1.5,.8,-2.4,1.6,1.2);rk(t,1.4,1.3,.8,2.3,1.5,1.1);rk(t,1.6,1.2,.8,1.7,3.3,-1.8);rk(t,1.5,1.4,.8,-1.8,2.6,-1.8);
 B(t,.22,1.5,.2,L,-.35,2.6,1.76,{rz:.35});B(t,.2,1.0,.2,L,.05,3.55,1.8,{rz:-.5});B(t,.2,.9,.2,L,-.8,1.75,1.76,{rz:-.6});B(t,.9,.18,.2,L,2.5,4.3,1.95,{rz:.3});B(t,.8,.18,.2,L,-2.5,4.6,1.95,{rz:-.4});
 for(const s of[-1,1]){const q=Grp(t,s*3.5,4.9,0);rk(q,2.3,2.1,2.5,0,0,0,{rz:s*.1});B(q,2.4,.4,2.6,MO,0,1.1,0,{rad:.12});B(q,.6,.5,.3,MO,s*.5,.75,1.3,{rad:.08});rk(q,.9,1.1,.9,s*.5,1.6,-.2,{rz:-s*.3});}
 B(t,2.2,.34,1.5,MO,.6,5.35,-.7,{rad:.1});
 const wk=Grp(t,0,3.6,-2);const wm=M(0xff4df0,{e:0xff18d8,ei:1.6});B(wk,1.0,1.6,.8,wm,0,0,-.1,{rz:.12,rad:.2});B(wk,.6,1,.6,wm,.75,-.35,0,{rz:-.5,rad:.14});B(wk,.55,.9,.6,wm,-.7,.3,0,{rz:.55,rad:.14});const wg=glow(wk,0xff5cf0,5,0,0,-.4,.7);
 const n=Grp(t,0,5.5,.5);rk(n,2.7,1.7,2.4,0,1.0,0);const jaw=Grp(n,0,.35,.1);rk(jaw,2.3,.7,2.3,0,-.15,.15);for(const x of[-.7,-.1,.55])B(jaw,.34,.36,.24,0xf2efe0,x,.28,1.2,{rad:.05});const br=Grp(n,0,1.62,1.2);rk(br,2.9,.5,.6,0,0,0);
 const eyes=[-1,1].map(s=>{const e=Grp(n,s*.62,1.18,1.22);B(e,.56,.42,.12,M(0xffe14a,{e:0xff9a00,ei:.55}),0,0,0,{rad:.05,cast:false});B(e,.16,.24,.06,0x3a0f05,0,0,.07,{rad:.03,cast:false});return e;});
 const cr=Grp(n,0,2.05,-.1);B(cr,2.1,.4,1.9,0xffc62e,0,0,0,{m:.3,r:.35,rad:.08});for(const [x,z]of[[-.85,.75],[0,.8],[.85,.75],[-.85,-.75],[.85,-.75]])B(cr,.42,.6,.42,0xffc62e,x,.42,z,{m:.3,r:.35,rad:.08});B(cr,.36,.3,.12,0xe0263c,0,.02,.98,{rad:.05,e:0x90001a,ei:.6});
 const fist=s=>{const f=Grp(g);rk(f,2.7,2.5,2.6,0,0,0);for(let i=0;i<4;i++)rk(f,.6,1.1,.6,-1+i*.66,-.25,1.35);rk(f,.8,1.0,1.5,-s*1.45,.1,.5);B(f,1.3,.18,.16,L,.1,.95,1.3,{rz:.14});B(f,2.2,.3,2,MO,0,1.28,-.3,{rad:.09});return f;};
 const fl=fist(-1),fr=fist(1);const fa=[0,1].map(()=>{const a=Grp(g);rk(a,1.5,1.5,1.5,0,0,0);return a;}),fb=[0,1].map(()=>{const a=Grp(g);rk(a,1.2,1.2,1.2,0,0,0);return a;});
 const D={fl:[-4.4,2.8,1.4],fr:[4.4,2.8,1.4],y:0,rx:0,ry:0,rz:0,hx:0,hy:0,jaw:0,eye:1,brow:0,frL:0,frR:0,lL:0,lR:0,wk:1};
 Object.assign(g,{t,n,jaw,eyes,fl,fr,wk,wg,cr,legs,D,set(q,tm=0){q={...D,...q};const br1=Math.sin(tm*3)*.09;t.position.y=2.4+q.y+br1;t.rotation.set(q.rx,q.ry,q.rz);n.rotation.set(q.hx,q.hy,0);jaw.position.y=.35-q.jaw*.65;eyes.forEach(e=>e.scale.setScalar(q.eye));br.position.y=1.62+q.brow+(q.eye-1)*.35;legs[0].rotation.x=q.lL;legs[1].rotation.x=q.lR;legs[0].position.y=legs[1].position.y=2.6;
   [[fl,q.fl,-1,0,q.frL],[fr,q.fr,1,1,q.frR]].forEach(([f,P,s,i,rx])=>{f.position.set(P[0],P[1]+br1*1.5,P[2]);f.rotation.set(rx,0,-s*.12);const sh=V(s*3.7,4.4,0).applyEuler(t.rotation).add(t.position);fa[i].position.lerpVectors(sh,f.position,.68);fb[i].position.lerpVectors(sh,f.position,.34);fa[i].rotation.set(rx*.6,.3*s,0);});
   wg.material.opacity=.45*q.wk;wk.scale.setScalar(.9+.12*q.wk);}});return g;}
/* ---- wings + super form ---- */
export function superHost(p){const g=person(p,{shirt:M(0x25d8f5,{e:0x0090d8,ei:.14}),dragon:M(0x3fe9ff,{e:0x0098e8,ei:.2}),accent:M(0xffd84a,{e:0xffa000,ei:.4}),accent2:M(0xfff3a8,{e:0xffc000,ei:.6}),pants:0x23307a,skin:0xf9cba3});
 const W=[];for(const s of[-1,1]){const w=Grp(g.body,s*.3,1.7,-.5),q=[];let c=w;const wm=M(0x5ff2ff,{e:0x10a0ff,ei:.4}),w2=M(0xd2fcff,{e:0x5fd0ff,ei:.3}),am=M(0xffd84a,{e:0xffa000,ei:.4});
  for(let i=0;i<3;i++){const L=[1.5,1.4,1.2][i];const j=Grp(c,i?s*[0,1.45,1.35][i]:0,0,0);B(j,L,.26,.28,am,s*L/2,0,0,{rad:.08});for(let k=0;k<2;k++)B(j,.62,1.7-i*.3+k*.15,.12,k?wm:w2,s*(L*.28+k*.66),-.85+i*.12,0,{rad:.05,rz:s*.12*i});q.push(j);c=j;}W.push([s,q]);}
 g.wing=(o,f)=>W.forEach(([s,q])=>{q[0].rotation.set(0,s*lerp(1.35,.35,o),s*(lerp(-1.1,.55,o)+f*.45));q[1].rotation.set(0,0,s*(lerp(-1.9,-.12,o)+f*.3));q[2].rotation.set(0,0,s*(lerp(-1.6,-.35,o)+f*.25));});g.wing(0,0);return g;}
/* ---- arena ---- */
export function arena(s){const R={},S=1.6,l=[],r=rng(3),pal=[0xf0c58a,0xe8b877,0xf6d29c],pal2=[0xd98d5a,0xcf8250];
 for(let x=-11;x<=11;x++)for(let z=-11;z<=11;z++){const d=Math.hypot(x,z);if(d>10.6)continue;const rim=d>9.6,ring=Math.abs(d-6)<.5;l.push([x*S,-.8,z*S,rim?0x8a4fd0:ring||d<1.2?pal2[(r()*2)|0]:pal[(r()*3)|0]]);}
 for(let x=-38;x<-10;x++)for(let z=-4;z<=4;z++){if(Math.hypot(x,z)<=10.6)continue;l.push([x*S,-.8,z*S,Math.abs(z)==4?0x8a4fd0:pal[(r()*3)|0]]);}
 const f=Vox(s,l,S,{rad:.05,r:.9});R.floor=f;const M4=new THREE.Matrix4(),q=new THREE.Quaternion(),sc=V(1,1,1),ps=V();let was=false;
 R.wave=fn=>{if(!fn&&!was)return;was=!!fn;l.forEach((a,i)=>{const h=fn?fn(a[0],a[2]):0;ps.set(a[0],a[1]+h,a[2]);M4.compose(ps,q,sc);f.setMatrixAt(i,M4);});f.instanceMatrix.needsUpdate=true;};
 const u=[];for(let k=0;k<6;k++)for(let x=-10;x<=10;x++)for(let z=-10;z<=10;z++){const d=Math.hypot(x,z),m=10-k*1.7;if(d<m&&d>m-2.4)u.push([x*S,-2.4-k*S,z*S,[0x8b5a78,0x7a4c6e,0x9a6684][(r()*3)|0]]);}Vox(s,u,S,{rad:.08,r:1,cast:false});
 // stands
 const hk=s.children.length;const st=[],pp=[];for(let k=0;k<4;k++){const rad=20.5+k*2.3,n=Math.round(rad*2.6);for(let i=0;i<n;i++){const a=i/n*6.283;if(Math.abs(((a-Math.PI+9.42)%6.283)-3.1416)<.34)continue;const x=Math.cos(a)*rad,z=Math.sin(a)*rad;st.push([x,-1+k*1.1,z,k%2?0x5a4fc8:0x6a5fdc,2.5,2.6+k*.4,2.5,new THREE.Quaternion().setFromAxisAngle(V(0,1,0),-a)]);if(i%2==k%2&&r()<.8)pp.push([x,.35+k*1.25,z,Math.PI/2-a+Math.PI,r()*6]);}}
 Vox(s,st,1,{rad:.05,r:.9,cast:false});
 const cs=[0xff5a5f,0xffb400,0x2fbf71,0x4d7cff,0xff7ac6,0xffffff,0x00c2d1],sk=[0xf6c49a,0xd99b6c,0x9c623c,0xffd9b8];const mk=(w,h,d,c)=>Vox(s,pp.map((_,i)=>[0,-99,0,c(i)]),1,{geo:new RoundedBoxGeometry(w,h,d,1,.09),cast:false});
 const cb=mk(1.1,1.1,.8,i=>cs[(i*5+2)%7]),ch=mk(1.15,1.0,1.05,i=>sk[(i*3)%4]),ca=mk(1.25,.4,1.15,i=>cs[(i*3+1)%7]),ce=mk(.66,.2,.1,()=>0x2a1a3a),arm=mk(.26,.9,.3,i=>cs[(i*5+2)%7]);const o=new THREE.Object3D(),b=new THREE.Object3D();o.add(b);const put=(m,i,x,y,z,rz=0)=>{b.position.set(x,y,z);b.rotation.z=rz;b.updateMatrixWorld(true);m.setMatrixAt(i,b.matrixWorld);};
 R.crowd=(t,ex)=>{pp.forEach((p,i)=>{const h=Math.abs(Math.sin(t*(4+ex*4)+p[4]))*(.15+ex*.75);o.position.set(p[0],p[1]+h,p[2]);o.rotation.y=p[3];o.updateMatrixWorld(true);put(cb,i,0,.55,0);put(ch,i,0,1.6,0);put(ca,i,0,2.15,0);put(ce,i,0,1.65,.52);put(arm,i,i%2?.72:-.72,lerp(.6,1.5,ex),0,(i%2?-1:1)*lerp(.2,.5+Math.sin(t*12+i)*.4,ex));});[cb,ch,ca,ce,arm].forEach(m=>m.instanceMatrix.needsUpdate=true);};
 // banners/torches
 const tor=[];for(let i=0;i<10;i++){const a=i/10*6.283;const x=Math.cos(a)*18.2,z=Math.sin(a)*18.2;B(s,.9,4.4,.9,0x5b3f96,x,1.6,z,{cast:false});B(s,1.3,.5,1.3,0xffc62e,x,4,z,{cast:false});const fl=B(s,.8,1.1,.8,M(0xffd24a,{e:0xff7a00,ei:2.2}),x,4.8,z,{cast:false});{const c=s.children;tor.push([fl,glow(s,0xff9a3a,4.6,x,5,z,.6),i,c.slice(c.length-4),x,z]);}}
 const hs=s.children.slice(hk);R.hide=h=>{R.hid=h;hs.forEach(o=>o.visible=!h);};R.torch=(t,e)=>tor.forEach(([f,g,i,P,x,z])=>{const v=Math.hypot(e.x-x,e.z-z)>10.5;P.forEach(o=>o.visible=o.visible&&v||(v&&!R.hid));const k=1+.25*Math.sin(t*17+i*2);f.scale.set(1,k,1);f.rotation.y=t*3+i;g.material.opacity=.45+.15*k;});
 // clouds
 const cl=[],r2=rng(44);for(let i=0;i<34;i++){const a=r2()*6.283,d=70+r2()*90,x=Math.cos(a)*d,z=Math.sin(a)*d,y=-16+r2()*44;for(let k=0;k<6;k++)cl.push([x+(r2()-.5)*22,y+r2()*4,z+(r2()-.5)*10,[0xffe2cf,0xffcfc4,0xfff2e4][(r2()*3)|0],8+r2()*9,3+r2()*3.5,6+r2()*5]);}R.cl=Vox(s,cl,1,{rad:.12,r:1,cast:false,recv:false,glow:.25});
 return R;}
/* ---- particles: closed form, events [{t,p,n,c,sp,up,sz,dir,g,life,floor}] ---- */
export function debris(s,ev,seed=9){const r=rng(seed),P=[],l=[];ev.forEach(e=>{for(let i=0;i<e.n;i++){const a=r()*6.283,u=r()*2-1,q=Math.sqrt(1-u*u),sp=e.sp*(.35+r()*.9);const v=[Math.cos(a)*q*sp+(e.dir?.[0]??0)*(.4+r()),Math.abs(u)*sp*(e.flat??1)+(e.up??3)*r()+(e.dir?.[1]??0)*(.4+r()),Math.sin(a)*q*sp+(e.dir?.[2]??0)*(.4+r())];P.push({e,v,p:[e.p[0]+(r()-.5)*(e.w??1),e.p[1]+(r()-.5)*(e.w??1),e.p[2]+(r()-.5)*(e.w??1)],sz:e.sz*(.35+r()),w:[r()*9,r()*9],life:(e.life??1.3)*(.6+r()*.6)});l.push([0,-99,0,e.c[(r()*e.c.length)|0]]);}});
 const m=Vox(s,l,1,{rad:.1,glow:.12});const o=new THREE.Object3D();const zero=new THREE.Matrix4().makeScale(0,0,0);
 return(T,eye)=>{P.forEach((q,i)=>{const t=T-q.e.t;if(t<0||t>q.life){m.setMatrixAt(i,zero);return;}const g=q.e.g??22,f=q.e.floor??0;let y=q.p[1]+q.v[1]*t-.5*g*t*t,k=1;const hs=q.sz/2;if(y<f+hs&&g>0){const tl=(q.v[1]+Math.sqrt(Math.max(0,q.v[1]**2+2*g*(q.p[1]-f-hs))))/g,b=t-tl,v2=Math.abs(q.v[1]-g*tl)*.3;y=f+hs+Math.max(0,v2*b-.5*g*b*b);k=.55;}
  const dr=q.e.drag?(1-Math.exp(-t*q.e.drag))/q.e.drag:t;o.position.set(q.p[0]+q.v[0]*dr*(k<1?.85:1),y,q.p[2]+q.v[2]*dr*(k<1?.85:1));o.rotation.set(q.w[0]*t,q.w[1]*t,0);o.scale.setScalar(q.sz*clamp((q.life-t)*3.5)*clamp(t*20+.3)*clamp((o.position.distanceTo(eye)-3.5)/5));o.updateMatrix();m.setMatrixAt(i,o.matrix);});m.instanceMatrix.needsUpdate=true;};}
/* ---- impact bursts [{t,p,s,c}] ---- */
export function bursts(s,ev){const L=ev.map((e,i)=>{const g=Grp(s,...e.p);const a=glow(g,0xffffff,1,0,0,0,1),b=glow(g,e.c??0xffc04a,1,0,0,0,1);const mt=new THREE.MeshBasicMaterial({color:e.c2??0xfff2b0,transparent:true,depthWrite:false,fog:false,toneMapped:false});const sp=Grp(g);const r=rng(i+3);for(let k=0;k<11;k++){const m=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),mt);m.userData={a:k/11*6.283+r()*.4,l:.7+r()*.9};sp.add(m);}
  const rm=new THREE.MeshBasicMaterial({color:e.c??0xffc04a,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,fog:false});const ring=new THREE.Mesh(new THREE.TorusGeometry(1,.09,6,36),rm);g.add(ring);return{e,g,a,b,sp,mt,ring,rm};});
 return(T,cam)=>L.forEach(q=>{const t=T-q.e.t,d=q.e.d??.38;q.g.visible=t>=0&&t<d;if(!q.g.visible)return;const u=t/d,S=q.e.s,o=eo(u);q.g.quaternion.copy(cam.quaternion);q.a.scale.setScalar(S*3.4*(1-u)+.01);q.b.scale.setScalar(S*7*(1-u*.6));q.b.material.opacity=(1-u)*.9;q.mt.opacity=1-u*u;q.sp.children.forEach(m=>{const L0=m.userData.l*S*(1.2-u);const R=S*(.4+o*2.2)*m.userData.l;m.position.set(Math.cos(m.userData.a)*R,Math.sin(m.userData.a)*R,0);m.rotation.z=m.userData.a;m.scale.set(L0,S*.16*(1-u)+.01,.05);});q.ring.scale.setScalar(S*(.5+o*3));q.rm.opacity=(1-u)*.9;});}
/* flat shock rings on floor */
export function rings(s,ev){const L=ev.map(e=>{const m=new THREE.Mesh(new THREE.RingGeometry(.82,1,48),new THREE.MeshBasicMaterial({color:e.c??0xfff0c0,transparent:true,side:THREE.DoubleSide,depthWrite:false,blending:THREE.AdditiveBlending,fog:false}));m.rotation.x=-Math.PI/2;m.position.set(e.p[0],(e.p[1]??0)+.12,e.p[2]);s.add(m);return[e,m];});return T=>L.forEach(([e,m])=>{const t=T-e.t,d=e.d??.7;m.visible=t>=0&&t<d;if(m.visible){m.scale.setScalar(.5+eo(t/d)*e.s);m.material.opacity=(1-t/d)*.95;}});}
/* aura: rising cubes around a point */
export function aura(s,n,cols,seed=6){const r=rng(seed),a=[],l=[];for(let i=0;i<n;i++){a.push([r()*6.283,1.3+r()*1.3,r(),.8+r()*1.2,.1+r()*.2]);l.push([0,-99,0,cols[(r()*cols.length)|0]]);}const m=Vox(s,l,1,{cast:false,recv:false,glow:1.3,rad:.08});const o=new THREE.Object3D();return(t,p,k=1,H=6,sp=1,eye=null)=>{const ax=eye?eye.x-p.x:0,az=eye?eye.z-p.z:1,al=Math.hypot(ax,az)||1;m.visible=k>0;if(!k)return;a.forEach((q,i)=>{const u=(q[2]+t*sp*q[3]*.7)%1,R=q[1]*(1-u*.45)*(.8+.4*k),an=q[0]+t*3+u*2.5;o.position.set(p.x+Math.cos(an)*R,p.y+u*H,p.z+Math.sin(an)*R);o.rotation.set(t*4+i,t*3,0);const fr=(Math.cos(an)*ax+Math.sin(an)*az)/al;o.scale.setScalar(q[4]*Math.sin(Math.min(1,u*1.05)*Math.PI)*Math.min(k,1.4)*1.3*(fr>.35&&u*H<4.6?0:1)+.001);o.updateMatrix();m.setMatrixAt(i,o.matrix);});m.instanceMatrix.needsUpdate=true;};}
/* motion trail */
export function trail(s,n,color,op=.75){const L=[];for(let i=0;i<n;i++)L.push(glow(s,color,1,0,-99,0,op));return(fn,t,on=1,w=2.4,dt=.012)=>L.forEach((g,i)=>{g.visible=on>0;if(!on)return;const p=fn(t-(i+1)*dt);g.position.set(p.x,p.y,p.z);g.scale.setScalar(w*(1-i/n)+.05);g.material.opacity=op*on*(1-i/n);});}
/* poses */
export const PS={
 idle:{aL:[0,0,-.18],aR:[0,0,.18],lL:0,lR:0,b:[0,0,0],h:[0,0,0],y:0},
 guard:{aL:[-1.5,.35,-.1],aR:[-1.15,-.35,.1],lL:-.35,lR:.4,b:[.12,.3,0],h:[0,-.25,0],y:-.08},
 fly:{aL:[.7,0,-.35],aR:[-3.0,0,.1],lL:.35,lR:.1,b:[1.25,0,0],h:[-1.05,0,0],y:0},
 pR:{aL:[-1.0,.5,-.1],aR:[-1.62,0,.05],lL:-.6,lR:.7,b:[.2,.55,0],h:[0,-.45,0],y:0},
 pL:{aL:[-1.62,0,-.05],aR:[-1.0,-.5,.1],lL:.7,lR:-.6,b:[.2,-.55,0],h:[0,.45,0],y:0},
 pant:{aL:[-.5,0,-.3],aR:[-.5,0,.3],lL:-.15,lR:.15,b:[.45,0,0],h:[-.35,0,0],y:-.15},
 cheer:{aL:[0,0,-2.6],aR:[0,0,2.6],lL:0,lR:0,b:[0,0,0],h:[-.1,0,0],y:0},
 hurt:{aL:[-1.7,0,-.7],aR:[-1.7,0,.7],lL:-1.3,lR:-1.1,b:[-.5,0,0],h:[.35,0,.12],y:0},
 prone:{aL:[-2.55,0,-.55],aR:[-2.7,0,.6],lL:.2,lR:.05,b:[1.15,0,0],h:[-1.2,0,.16],y:-.5},
 catch:{aL:[-.4,0,-.5],aR:[-2.95,0,.12],lL:-.55,lR:.6,b:[.1,.1,0],h:[-.15,0,0],y:-.2},
 power:{aL:[.25,0,-.95],aR:[.25,0,.95],lL:-.2,lR:.2,b:[-.12,0,0],h:[-.12,0,0],y:0},
 upper:{aL:[.3,0,-.5],aR:[-3.1,0,.05],lL:.5,lR:-.9,b:[-.15,.4,0],h:[-.35,-.2,0],y:0},
 kick:{aL:[.5,0,-1.3],aR:[.5,0,1.3],lL:-.1,lR:-1.55,b:[-.35,0,0],h:[.35,0,0],y:0},
 crouch:{aL:[.6,0,-.4],aR:[.6,0,.4],lL:-.9,lR:-.7,b:[.55,0,0],h:[-.5,0,0],y:-.5},
};
const mixn=(a,b,t)=>Array.isArray(a)?a.map((v,i)=>lerp(v,b[i],t)):lerp(a,b,t);
export const blend=(a,b,t)=>{const o={};for(const k in a)o[k]=mixn(a[k],b[k]??a[k],t);return o;};
export function key(tr,b,ez=eio){let i=0;while(i<tr.length-1&&b>=tr[i+1][0])i++;if(i===tr.length-1||b<tr[0][0])return tr[i][1];const t=clamp((b-tr[i][0])/(tr[i+1][0]-tr[i][0]));return mixn(tr[i][1],tr[i+1][1],(tr[i+1][2]??ez)(t));}
export function apply(h,p){h.armL.rotation.set(...p.aL);h.armR.rotation.set(...p.aR);h.armL.scale.y=p.sL??1;h.armR.scale.y=p.sR??1;h.legL.rotation.x=p.lL;h.legR.rotation.x=p.lR;h.body.rotation.set(...p.b);h.head.rotation.set(...p.h);h.body.position.y=p.y;}
export function pk(h,tr,b){let i=0;while(i<tr.length-1&&b>=tr[i+1][0])i++;const A=PS[tr[i][1]]??tr[i][1];if(i===tr.length-1||b<tr[0][0]){apply(h,A);return;}const C=PS[tr[i+1][1]]??tr[i+1][1];const t=clamp((b-tr[i][0])/(tr[i+1][0]-tr[i][0]));apply(h,blend(A,C,(tr[i+1][2]??eio)(t)));}
export const hold=t=>t<1?0:1,snap=t=>eo(t),lin=t=>t,ein=t=>t*t*t;

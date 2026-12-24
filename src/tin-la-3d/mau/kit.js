import * as THREE from './three.module.js';
import {RoundedBoxGeometry} from './RoundedBoxGeometry.js';
import {mergeGeometries} from './BufferGeometryUtils.js';
export {THREE,RoundedBoxGeometry,mergeGeometries};
export const W=1080,H=1920;
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,t)=>a+(b-a)*t;
export const seg=(t,a,b)=>clamp((t-a)/(b-a));
export const eo=t=>1-Math.pow(1-t,3);
export const eio=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
export const back=(t,s=1.9)=>t<=0?0:t>=1?1:1+(s+1)*Math.pow(t-1,3)+s*Math.pow(t-1,2);
export function rng(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const mats={};
export function M(color,o={}){const k=color+JSON.stringify(o);if(mats[k])return mats[k];
 return mats[k]=new THREE.MeshStandardMaterial({color,roughness:o.r??.55,metalness:o.m??0,emissive:o.e??0,emissiveIntensity:o.ei??1,transparent:o.op!=null,opacity:o.op??1});}
const geos={};
export function G(w,h,d,r){r=r??Math.min(w,h,d)*.14;const k=[w,h,d,r].map(v=>v.toFixed(3)).join();return geos[k]??=new RoundedBoxGeometry(w,h,d,2,r);}
export function B(p,w,h,d,color,x=0,y=0,z=0,o={}){const m=new THREE.Mesh(G(w,h,d,o.rad),color.isMaterial?color:M(color,o));m.position.set(x,y,z);m.castShadow=o.cast??true;m.receiveShadow=true;if(o.rz)m.rotation.z=o.rz;if(o.rx)m.rotation.x=o.rx;if(o.ry)m.rotation.y=o.ry;p.add(m);return m;}
export function Grp(p,x=0,y=0,z=0){const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g;}
// instanced boxes: list of [x,y,z,color,(sx,sy,sz)]
export function Vox(p,list,size=1,o={}){
 const g=o.geo||new RoundedBoxGeometry(size,size,size,1,size*(o.rad??.09));
 const mat=new THREE.MeshStandardMaterial({color:0xffffff,roughness:o.r??.7,transparent:o.op!=null,opacity:o.op??1});
 if(o.glow!=null)mat.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <emissivemap_fragment>','totalEmissiveRadiance += vColor*'+o.glow.toFixed(3)+';')};
 const m=new THREE.InstancedMesh(g,mat,list.length);const M4=new THREE.Matrix4(),q=new THREE.Quaternion(),s=new THREE.Vector3(),v=new THREE.Vector3(),c=new THREE.Color();
 list.forEach((a,i)=>{v.set(a[0],a[1],a[2]);s.set(a[4]??1,a[5]??1,a[6]??1);if(a[7])q.copy(a[7]);else q.identity();M4.compose(v,q,s);m.setMatrixAt(i,M4);m.setColorAt(i,c.set(a[3]));});
 m.castShadow=o.cast??true;m.receiveShadow=o.recv??true;m.frustumCulled=false;p.add(m);return m;}
export function sky(scene,stops,o={}){ // stops [[elev -1..1,color]]
 const g=new THREE.SphereGeometry(o.R??400,32,48);const c=[],P=g.attributes.position,a=new THREE.Color(),b=new THREE.Color();
 for(let i=0;i<P.count;i++){const e=P.getY(i)/(o.R??400);let k=0;while(k<stops.length-2&&e>stops[k+1][0])k++;const t=clamp((e-stops[k][0])/(stops[k+1][0]-stops[k][0]));a.set(stops[k][1]);b.set(stops[k+1][1]);a.lerp(b,t);c.push(a.r,a.g,a.b);}
 g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));
 const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.BackSide,fog:false,toneMapped:false,depthWrite:false}));m.renderOrder=-10;scene.add(m);return m;}
let dot;export function dotTex(){if(dot)return dot;const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d');const g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return dot=new THREE.CanvasTexture(c);}
export function glow(p,color,s,x=0,y=0,z=0,op=.8){const m=new THREE.Sprite(new THREE.SpriteMaterial({map:dotTex(),color,transparent:true,opacity:op,blending:THREE.AdditiveBlending,depthWrite:false,fog:false}));m.scale.set(s,s,1);m.position.set(x,y,z);p.add(m);return m;}
export function stars(scene,n,R,seed=1,o={}){const r=rng(seed),p=[],c=[];const k=new THREE.Color();for(let i=0;i<n;i++){const y=o.full?r()*2-1:r()*.98+.02,a=r()*6.283,s=Math.sqrt(1-y*y);p.push(R*s*Math.cos(a),R*y,R*s*Math.sin(a));k.setHSL(r()<.5?.6:.1,.5,.6+.4*r()).multiplyScalar(.4+r()*r()*1.2);c.push(k.r,k.g,k.b);}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));const m=new THREE.Points(g,new THREE.PointsMaterial({size:o.size??7,sizeAttenuation:false,vertexColors:true,transparent:true,map:dotTex(),depthWrite:false,fog:false,blending:THREE.AdditiveBlending}));m.renderOrder=-9;m.frustumCulled=false;scene.add(m);return m;}
export function lights(scene,o={}){const h=new THREE.HemisphereLight(o.sky??0xbfd8ff,o.gnd??0x60508a,o.hi??1.4);scene.add(h);const d=new THREE.DirectionalLight(o.sun??0xfff0d8,o.si??2.6);d.position.set(...(o.pos??[8,16,12]));d.castShadow=true;const s=o.ext??14;Object.assign(d.shadow.camera,{left:-s,right:s,top:s,bottom:-s,near:1,far:o.far??80});d.shadow.mapSize.set(1536,1536);d.shadow.bias=-.0006;d.shadow.normalBias=.03;scene.add(d,d.target);return{h,d};}
// snow
export function snow(p,n,box,seed=3,size=.16){const r=rng(seed),a=[];for(let i=0;i<n;i++)a.push([r(),r(),r(),.6+r(),r()*6.28,.5+r()]);const m=new THREE.InstancedMesh(new THREE.BoxGeometry(size,size,size),new THREE.MeshBasicMaterial({color:0xffffff}),n);m.frustumCulled=false;p.add(m);const o=new THREE.Object3D();
 return(t,c=[0,0,0],v=[0,-3,0],eye=null)=>{a.forEach((s,i)=>{const f=(k,q)=>{const L=box[k];let u=(s[k]*L+v[k]*t*s[3]+q-c[k])%L;if(u<0)u+=L;return c[k]+u-L/2;};o.position.set(f(0,Math.sin(t*s[5]+s[4])*.6),f(1,0),f(2,0));o.rotation.set(t*s[5]+s[4],t+s[4],0);let k=.5+s[3]*.5;if(eye)k*=clamp((Math.hypot(o.position.x-eye[0],o.position.y-eye[1],o.position.z-eye[2])-4)/4);o.scale.set(k,k,k);o.updateMatrix();m.setMatrixAt(i,o.matrix);});m.instanceMatrix.needsUpdate=true;};}

/* ---------- face ---------- */
function rr(x,a,b,w,h,r){x.beginPath();x.roundRect(a,b,w,h,r);}
export function makeFace(p,w,h,z,o={}){const c=document.createElement('canvas');c.width=c.height=320;const x=c.getContext('2d');const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial({map:tx,transparent:true,roughness:.6}));m.position.z=z;p.add(m);let last='';
 return(mode='happy',mouth=0,blink=false)=>{mouth=Math.round(mouth*6)/6;const k=mode+mouth+blink;if(k===last)return;last=k;x.clearRect(0,0,320,320);const ey=o.ey??135,dx=o.dx??74,eye=o.eye??'#2a1a3a';
  for(const s of[-1,1]){const cx=160+s*dx;
   if(mode==='power'){x.shadowColor='#3df2ff';x.shadowBlur=34;x.fillStyle='#d8fdff';x.save();x.translate(cx,ey);x.rotate(s*-.16);rr(x,-34,-24,68,46,12);x.fill();x.fill();x.restore();x.shadowBlur=0;}
   else if(mode==='hurt'){x.strokeStyle=eye;x.lineWidth=17;x.lineCap='round';x.lineJoin='round';x.beginPath();x.moveTo(cx-s*-26,ey-28);x.lineTo(cx-s*22,ey);x.lineTo(cx-s*-26,ey+28);x.stroke();}
   else if(mode==='angry'){x.fillStyle=eye;rr(x,cx-27,ey-30,54,66,18);x.fill();x.fillStyle='#fff';rr(x,cx-14,ey-16,20,22,7);x.fill();}
   else if(mode==='shock'){x.fillStyle='#fff';rr(x,cx-46,ey-56,92,104,30);x.fill();x.lineWidth=7;x.strokeStyle=eye;x.stroke();x.fillStyle=eye;rr(x,cx-13,ey-18,26,28,9);x.fill();}
   else if(blink){x.fillStyle=eye;rr(x,cx-30,ey+8,60,13,6);x.fill();}
   else if(mode==='joy'){x.strokeStyle=eye;x.lineWidth=16;x.lineCap='round';x.lineJoin='round';x.beginPath();x.moveTo(cx-28,ey+20);x.lineTo(cx,ey-16);x.lineTo(cx+28,ey+20);x.stroke();}
   else{x.fillStyle=eye;rr(x,cx-28,ey-40,56,80,20);x.fill();x.fillStyle='#fff';rr(x,cx-16,ey-28,22,26,8);x.fill();rr(x,cx+6,ey+14,12,13,5);x.fill();}
   if(!o.noblush){x.fillStyle=o.blush??'rgba(255,96,110,.55)';rr(x,cx+s*22-28,ey+52,56,26,11);x.fill();}
   x.fillStyle=o.brow??eye;const by=mode==='shock'?ey-88:mode==='angry'||mode==='power'?ey-52:ey-70;x.save();x.translate(cx,by);x.rotate(s*(mode==='shock'?-.12:mode==='angry'||mode==='power'?-.42:mode==='hurt'?.3:o.browT??.08));rr(x,-30,-7,60,o.bh??14,6);x.fill();x.restore();}
  if(!o.nomouth){const my=o.my??222;if(mode==='shock'){x.fillStyle='#5a1630';rr(x,160-30,my-20,60,54+mouth*22,24);x.fill();x.fillStyle='#ff6f7d';rr(x,160-20,my+14+mouth*18,40,18,9);x.fill();}
   else if(mode==='angry'||mode==='power'||mode==='hurt'){x.fillStyle='#5a1630';rr(x,160-44,my-14,88,36+mouth*20,14);x.fill();x.fillStyle='#fff';rr(x,160-36,my-8,72,14,4);x.fill();if(mode!=='hurt'||mouth<.3){rr(x,160-36,my+6+mouth*18,72,10,4);x.fill();}}
   else if(mouth>.05||mode==='joy'){const mh=22+mouth*52+(mode==='joy'?18:0);x.fillStyle='#5a1630';rr(x,160-42,my-10,84,mh,[8,8,34,34]);x.fill();x.fillStyle='#fff';rr(x,160-32,my-10,64,11,3);x.fill();if(mh>44){x.fillStyle='#ff6f7d';rr(x,160-24,my+mh-28,48,14,7);x.fill();}}
   else{x.strokeStyle='#5a1630';x.lineWidth=11;x.lineCap='round';x.beginPath();x.moveTo(126,my);x.quadraticCurveTo(160,my+26,194,my);x.stroke();}}
  tx.needsUpdate=true;};}

/* ---------- people ---------- */
export function person(p,o={}){ // origin at feet, ~3.3 tall
 const g=Grp(p),skin=o.skin??0xf6c49a,sh=o.shirt??0x18b7a6,pa=o.pants??0x2b3a7a,body=Grp(g,0,0,0);
 const leg=s=>{const l=Grp(body,s*.3,.85,0);B(l,.5,.62,.56,pa,0,-.36,0);B(l,.56,.3,.76,o.shoe??0xffffff,0,-.7,.08);return l;};
 const legL=leg(-1),legR=leg(1);B(body,1.3,1.1,.84,sh,0,1.36,0,{rad:.16});
 const arm=s=>{const a=Grp(body,s*.8,1.78,0);B(a,.4,.8,.46,sh,0,-.32,0);B(a,.42,.3,.46,o.glove??skin,0,-.82,0);return a;};
 const armL=arm(-1),armR=arm(1),head=Grp(body,0,1.88,0);B(body,.6,.4,.56,skin,0,1.95,0);B(head,1.66,1.5,1.46,skin,0,.75,0,{rad:.24});
 const fz=Grp(head,0,.74,0);const face=makeFace(fz,1.5,1.5,.745,o.face);
 if(o.dragon){const D=o.dragon,A=o.accent??0xffa51f,A2=o.accent2??0xffcf5a;B(head,1.94,.4,1.6,D,0,1.55,-.1,{rad:.16});B(head,.3,1.62,1.5,D,-.9,.78,-.16,{rad:.12});B(head,.3,1.62,1.5,D,.9,.78,-.16,{rad:.12});B(head,1.94,1.7,.4,D,0,.82,-.78,{rad:.16});
  for(const s of[-1,1]){B(head,.32,.36,.32,A,s*.56,1.9,-.05,{rad:.07});B(head,.22,.3,.22,A2,s*.62,2.18,-.05,{rad:.05});B(head,.16,.34,.2,D,s*.98,1.5,-.2);}
  for(let i=0;i<4;i++)B(head,.24,.36,.36,A,0,1.9-i*.12-(i>1?.35*(i-1):0),-.62-Math.min(i,2)*.22,{rad:.07,rx:.5});
  for(const s of[-1,1]){B(head,.18,.16,.06,0xffffff,s*.42,1.4,.72,{rad:.03});}
  B(body,.72,.72,.1,0xfff1c9,0,1.3,.41,{rad:.05});const tl=Grp(body,0,1,-.42);B(tl,.5,.44,.6,D,0,0,-.2);B(tl,.36,.34,.5,D,0,.08,-.62);B(tl,.22,.24,.36,A,0,.24,-.95);g.tail=tl;}
 if(o.hair!=null){B(head,1.8,.46,1.6,o.hair,0,1.5,0,{rad:.16});B(head,1.8,1.1,.36,o.hair,0,1,-.68,{rad:.12});B(head,.5,.3,.2,o.hair,-.4,1.24,.72,{rad:.07});B(head,.7,.24,.2,o.hair,.3,1.28,.72,{rad:.07});}
 if(o.beanie!=null){B(head,1.84,.6,1.62,o.beanie,0,1.55,0,{rad:.2});B(head,1.92,.3,1.7,0xffffff,0,1.26,0,{rad:.12});B(head,.4,.4,.4,0xffffff,0,2,0,{rad:.12});}
 if(o.cap!=null){B(head,1.86,.3,1.66,o.cap,0,1.4,0);B(head,2.1,.42,1.86,o.cap,0,1.7,0,{rad:.12});B(head,1.7,.12,.6,0x1a1a22,0,1.3,.95,{rad:.05});B(head,.32,.32,.1,0xffd24a,0,1.6,.95,{rad:.05});}
 if(o.scarf!=null){B(body,1.24,.3,1.1,o.scarf,0,1.98,0,{rad:.1});B(body,.34,.8,.2,o.scarf,.32,1.62,.5,{rad:.07});}
 Object.assign(g,{body,legL,legR,armL,armR,head,face});return g;}
export const host=p=>person(p,{shirt:0x12a594,dragon:0x18c4ae,pants:0x33408a,shoe:0xffffff,skin:0xf9cba3});
export function santa(p){const g=person(p,{shirt:0xd8232f,pants:0xd8232f,shoe:0x2a2028,glove:0xffffff,skin:0xf6bd98,face:{brow:'#ffffff',bh:20,nomouth:true,ey:120,dx:62}});
 const w=0xfdfdff;B(g.body,1.42,.24,.96,0x2a2028,0,1.02,0);B(g.body,.36,.32,.1,0xffc928,0,1.02,.5,{rad:.04});B(g.body,.3,1.1,.1,w,0,1.4,.42,{rad:.04});
 const b=Grp(g.head,0,0,0);B(b,1.76,.74,.4,w,0,.32,.72,{rad:.16});B(b,1.3,.4,.36,w,0,-.12,.68,{rad:.14});B(b,.3,.9,.5,w,-.86,.6,.4,{rad:.1});B(b,.3,.9,.5,w,.86,.6,.4,{rad:.1});B(b,.34,.24,.22,0xf09a80,0,.74,.86,{rad:.09});B(b,.6,.2,.24,w,-.32,.56,.9,{rad:.08,rz:.2});B(b,.6,.2,.24,w,.32,.56,.9,{rad:.08,rz:-.2});
 const h=Grp(g.head,0,1.4,0);B(h,1.9,.36,1.7,w,0,0,0,{rad:.14});B(h,1.6,.5,1.42,0xd8232f,0,.38,0,{rad:.14});B(h,1.15,.5,1.05,0xd8232f,.12,.8,-.05,{rad:.14});B(h,.75,.45,.7,0xd8232f,.42,1.12,-.1,{rad:.12});B(h,.46,.46,.46,w,.86,1.02,-.1,{rad:.16});g.beard=b;return g;}
export function deer(p){const g=Grp(p),c=0xa9683a,d=0x7a4524;B(g,.9,.95,1.8,c,0,1.6,0,{rad:.18});B(g,.7,.5,.12,0xf0d9b8,0,1.5,.92,{rad:.05});const n=Grp(g,0,2,.8);B(n,.5,.9,.5,c,0,.25,.05);const h=Grp(n,0,.8,.2);B(h,.8,.72,.8,c,0,.1,.1,{rad:.14});B(h,.56,.44,.46,0xd9a577,0,-.06,.62,{rad:.12});B(h,.24,.2,.14,0x2a1a1a,0,.06,.88,{rad:.05});
 for(const s of[-1,1]){B(h,.12,.2,.08,0x1e1420,s*.24,.22,.5,{rad:.03});B(h,.34,.16,.16,c,s*.54,.32,-.04);B(h,.14,.8,.14,0xe9cf9f,s*.28,.84,-.04,{rad:.04,rz:-s*.3});B(h,.46,.13,.13,0xe9cf9f,s*.55,.95,-.04,{rad:.04});B(h,.13,.34,.13,0xe9cf9f,s*.76,1.14,-.04,{rad:.04});}
 B(g,1,.2,.3,0xd8232f,0,1.66,.55,{rad:.06});B(g,.26,.26,.2,0xffc928,0,1.36,1.0,{rad:.08,e:0xffa000,ei:.5});B(g,.26,.3,.2,0xf0d9b8,0,1.95,-.95,{rad:.08});
 g.legs=[[-1,.62],[1,.62],[-1,-.62],[1,-.62]].map(([s,z])=>{const l=Grp(g,s*.28,1.25,z);B(l,.26,.8,.28,c,0,-.4,0);B(l,.28,.24,.32,d,0,-.88,0);return l;});g.h=h;return g;}
export function gift(p,s,c,r,x=0,y=0,z=0){const g=Grp(p,x,y,z);B(g,s,s*.86,s,c,0,0,0,{rad:s*.07});B(g,s*1.03,s*.88,s*.2,r,0,0,0,{rad:s*.02});B(g,s*.2,s*.88,s*1.03,r,0,0,0,{rad:s*.02});B(g,s*1.1,s*.2,s*1.1,c,0,s*.4,0,{rad:s*.04});B(g,s*.34,s*.2,s*.2,r,-s*.17,s*.6,0,{rad:s*.05,rz:.5});B(g,s*.34,s*.2,s*.2,r,s*.17,s*.6,0,{rad:s*.05,rz:-.5});return g;}
export function sleighTeam(p){const g=Grp(p);const s=Grp(g,0,0,-1);const R=0xc81d2c,Y=0xffc433;B(s,2.4,.5,3.2,R,0,.9,0,{rad:.14});B(s,.3,1,3.2,R,-1.15,1.5,0);B(s,.3,1,3.2,R,1.15,1.5,0);B(s,2.5,2,.36,R,0,1.9,-1.6,{rad:.14});B(s,2.5,1.1,.34,R,0,1.5,1.6,{rad:.14});B(s,2.7,.2,.5,Y,0,2.95,-1.6);B(s,2.66,.2,.46,Y,0,2.1,1.6);for(const q of[-1,1]){B(s,.4,.18,3,Y,q*1.15,2.04,0);B(s,.2,.2,4.6,Y,q*.9,.12,.3);B(s,.2,.8,.2,Y,q*.9,.42,-1.1);B(s,.2,.8,.2,Y,q*.9,.42,1.1);B(s,.2,.7,.2,Y,q*.9,.42,2.6);}
 B(s,1.9,1.5,1.2,0x7a4a2a,0,2.5,-.9,{rad:.3});const cols=[[0x2fbf5b,0xffe14a],[0x3a7bff,0xffffff],[0xff5fa8,0xffffff],[0xffa726,0xd8232f]];gift(s,.8,...cols[0],-.55,3.5,-.9);gift(s,.7,...cols[1],.45,3.45,-.7);gift(s,.6,...cols[2],0,4.0,-1.0);
 const S=santa(s);S.position.set(0,.95,.45);S.scale.setScalar(.95);S.legL.rotation.x=S.legR.rotation.x=-1.4;
 g.deer=[];for(let r=0;r<2;r++)for(const q of[-1,1]){const d=deer(g);d.position.set(q*.85,0,3.6+r*3.1);g.deer.push(d);}
 for(const q of[-1,1])B(g,.07,.07,8.4,0xffd98a,q*.3,1.9,4,{rad:.02});g.santa=S;g.sl=s;
 g.anim=t=>{g.deer.forEach((d,i)=>{const f=t*11+i*1.3;d.position.y=Math.sin(f)*.22;d.legs.forEach((l,j)=>l.rotation.x=Math.sin(f+(j>1?2.2:0)+(j%2)*.5)*.95);d.h.rotation.x=Math.sin(f)*.12;});s.position.y=Math.sin(t*5)*.12;S.armR.rotation.z=2.6+Math.sin(t*9)*.35;S.armL.rotation.x=-1.2;S.body.rotation.z=Math.sin(t*5)*.05;};return g;}
import {LAND} from './land.js';
export function earth(p,R=13,vs=.5){const l=[];const r=rng(9);for(let x=-R-1;x<=R+1;x++)for(let y=-R-1;y<=R+1;y++)for(let z=-R-1;z<=R+1;z++){const d=Math.hypot(x,y,z);if(d>R+.35||d<R-.95)continue;const la=Math.asin(y/d)*57.2958,lo=Math.atan2(x,z)*57.2958;const i=clamp(Math.round((88-la)/4),0,44),j=clamp(Math.round((lo+178)/4),0,89);const land=LAND[i*90+j]==='1';const q=r();let c,k=vs;
  if(la<-66||(land&&la>66)){c=q<.5?0xf4faff:0xe2eefb;k=vs*1.05;}else if(land){const dry=(la>14&&la<32&&lo>-16&&lo<58)||(la<-18&&la>-32&&lo>115&&lo<146);c=dry?(q<.5?0xf0c86a:0xe6b955):(q<.35?0x37b24d:q<.7?0x4cc95f:0x2f9e44);k=vs*1.05;}else c=q<.35?0x1f7ae0:q<.7?0x2b8cf0:0x1c6fd0;
  l.push([x*k,y*k,z*k,c]);}
 return Vox(p,l,vs,{r:.6,rad:.1});}

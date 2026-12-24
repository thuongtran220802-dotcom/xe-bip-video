import {THREE,W,H,clamp,lerp,seg,eo,eio,back} from './kit.js';
import {S0,S1,S2,S3,S4} from './scenes.js';import {ENV,CAP,CUTS} from './data.js';
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.NeutralToneMapping;R.toneMappingExposure=1.05;
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c;};
const out=mk(W,H),x=out.getContext('2d',{willReadFrequently:true}),q=mk(270,480),qx=q.getContext('2d',{willReadFrequently:true}),q2=mk(270,480),qx2=q2.getContext('2d',{willReadFrequently:true});document.body.appendChild(out);
const F=[S0,S1,S2,S3,S4],C={};const get=i=>C[i]??=F[i]();
const BG='Bungee',BA='Baloo';
/* chunky extruded letters */
function block(s,cx,cy,sz,fill,side,o={}){const p=o.pop==null?1:back(o.pop,2.2);if(p<=0)return;x.save();x.translate(cx,cy);x.rotate(o.rot??0);x.scale(p,p);x.font=`${sz}px ${o.font??BG}`;x.textAlign=o.al??'center';x.textBaseline='alphabetic';x.lineJoin='round';const mw=o.max??960;const w=x.measureText(s).width;if(w>mw)x.scale(mw/w,mw/w);const d=Math.round(sz*.11);
 x.strokeStyle='#1a0f3a';x.fillStyle='#1a0f3a';x.lineWidth=sz*.2;for(let i=0;i<=d;i+=3)x.strokeText(s,0,i);x.fillStyle=side;for(let i=d;i>0;i-=2)x.fillText(s,0,i);x.fillStyle=fill;x.fillText(s,0,0);x.restore();}
function slab(cx,cy,w,h,c,side,o={}){const p=o.pop==null?1:back(o.pop,1.8);if(p<=0)return;x.save();x.translate(cx,cy);x.rotate(o.rot??0);x.scale(p,p);const r=o.r??26;x.fillStyle='#1a0f3a';x.beginPath();x.roundRect(-w/2-10,-h/2-10,w+20,h+36,r+8);x.fill();x.fillStyle=side;x.beginPath();x.roundRect(-w/2,-h/2,w,h+16,r);x.fill();x.fillStyle=c;x.beginPath();x.roundRect(-w/2,-h/2,w,h,r);x.fill();x.restore();}
function head(n,l1,l2,c,side,t,o={}){const p=seg(t,.12,.5),e=o.end??99;if(t>e)return;const wob=Math.sin(t*3)*.02;slab(172,300,196,196,c,side,{pop:p,rot:-.07+wob});block('#'+n,172,336,104,'#ffffff','#d9d2ff',{pop:p,rot:-.07+wob,max:176});
 const a=seg(t,.3,.62);block(l1,302,282,o.s1??74,'#ffffff','#b9b4ea',{pop:a,al:'left',max:700});block(l2,302,384,o.s2??74,'#ffe14a','#e8901a',{pop:seg(t,.42,.74),al:'left',max:700});}
function caps(T){const c=CAP.find(c=>T>=c.a-.04&&T<c.b);if(!c||c.w[0][0]==='Bình')return;const p=back(seg(T,c.a-.04,c.a+.12),1.6);x.save();x.translate(540,1500);x.scale(.7+.3*p,.7+.3*p);x.font=`84px ${BA}`;x.textBaseline='alphabetic';x.textAlign='left';x.lineJoin='round';const sp=22,ws=c.w.map(w=>x.measureText(w[0]).width),tw=ws.reduce((a,b)=>a+b,0)+sp*(ws.length-1);if(tw>860)x.scale(860/tw,860/tw);let px=-tw/2;let cur=-1;c.w.forEach((w,i)=>{if(T>=w[1]-.02)cur=i;});
 px=-tw/2;c.w.forEach((w,i)=>{x.lineWidth=24;x.strokeStyle='#1a0f3a';x.strokeText(w[0],px,0);x.strokeText(w[0],px,7);px+=ws[i]+sp;});px=-tw/2;c.w.forEach((w,i)=>{x.fillStyle=i===cur?'#ffe14a':'#ffffff';x.fillText(w[0],px,0);px+=ws[i]+sp;});x.restore();}
function bubble(s,cx,cy,w,tx,ty,p,c='#ffffff'){p=back(p,2);if(p<=0)return;x.save();x.translate(tx,ty);x.scale(p,p);x.translate(cx-tx,cy-ty);const h=56+s.length*66;const dx=tx-cx,dy=ty-cy,dir=Math.sign(dy);const pa=g=>{x.beginPath();x.roundRect(-w/2-g,-h/2-g,w+2*g,h+2*g,30+g);x.moveTo(dx*.35-34-g,dir*(h/2-4));x.lineTo(dx,dy+g*dir);x.lineTo(dx*.35+34+g,dir*(h/2-4));x.closePath();};x.fillStyle='#1a0f3a';pa(10);x.fill();x.fillStyle=c;pa(0);x.fill();x.fillStyle='#1a0f3a';x.font=`62px ${BA}`;x.textAlign='center';x.textBaseline='middle';s.forEach((l,i)=>x.fillText(l,0,-h/2+66+i*66));x.restore();}
const vn=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');
const OV=[
 t=>{const e=1-seg(t,1.75,2.0);if(e>0){const p=.35+.65*seg(t+.25,0,.4);x.save();x.globalAlpha=e;block('3 TIN HOT',540,360,168,'#ffe14a','#ff7a1a',{pop:p,rot:-.035+Math.sin(t*6)*.012,max:980});block('THẾ GIỚI ĐÊM NAY',540,486,92,'#ffffff','#b9b4ea',{pop:seg(t,.18,.5),rot:-.035,max:940});x.restore();}},
 t=>{head(3,'CÔNG VIÊN BĂNG','LỚN NHẤT LỊCH SỬ','#19b5f0','#0b6fb8',t);
  if(t>2.0&&t<3.6)block('1,25 TRIỆU M²',540,1385,108,'#8ff0ff','#1a8fd8',{pop:seg(t,2.0,2.3),rot:-.03});
  if(t>=3.75){const n=521*eo(seg(t,3.85,5.5));block(vn(n)+' M',540,1385,160,'#ffe14a','#ff7a1a',{pop:seg(t,3.75,4.05),rot:-.04+Math.sin(t*20)*.006});}},
 t=>{head(2,'1 TRIỆU VỆ TINH','AI TRONG VŨ TRỤ','#8a4dff','#5320b8',t);
  if(t>1.4&&t<5.5){const n=1e6*Math.pow(seg(t,1.5,3.6),2.4);block(vn(n),540,1290,150,'#ffffff','#b9b4ea',{pop:seg(t,1.4,1.7),rot:-.03+Math.sin(t*24)*.005*(t<3.6),max:980});if(t>3.95)block('GẤP ~59 LẦN HIỆN NAY',540,1388,68,'#ffe14a','#ff7a1a',{pop:seg(t,3.95,4.25),rot:-.03});}
  if(t>6.35)block('CÒN SAO ĐÂU?!',540,1365,122,'#ffe14a','#ff4d3a',{pop:seg(t,6.35,6.65),rot:Math.sin(t*30)*.012-.03});},
 (t,o)=>{head(1,'RADAR DÕI THEO','ÔNG GIÀ NOEL','#ff3b4a','#a8102a',t,{end:7.0});
  if(o.hud){const g=o.hud,cx=g.x*W,cy=g.y*H,s=lerp(520,300,eo(g.a))+Math.sin(t*8)*8;x.save();x.globalAlpha=g.a;x.strokeStyle='#0a3a20';x.lineCap='square';for(const [w,c] of[[20,'#0a3a20'],[10,'#4dff9a']]){x.lineWidth=w;x.strokeStyle=c;for(const a of[-1,1])for(const b of[-1,1]){x.beginPath();x.moveTo(cx+a*s,cy+b*(s*.78-80));x.lineTo(cx+a*s,cy+b*s*.78);x.lineTo(cx+a*(s-80),cy+b*s*.78);x.stroke();}}
   if(Math.sin(t*16)>-.4)block('ĐÃ KHÓA MỤC TIÊU',cx,cy+s*.78+74,56,'#4dff9a','#12804a',{max:760});x.restore();}
  if(t>2.1&&t<4.2)block('NĂM THỨ 71!',540,1365,118,'#ffe14a','#ff7a1a',{pop:seg(t,2.1,2.4),rot:-.03});
  if(t>=4.2){const u=t-4.2;if(u>.25&&u<1.2)bubble(['Alo, ông già Noel ạ?'],600,560,600,520,770,seg(u,.2,.42)*(1-seg(u,1.08,1.2)));if(u>1.95&&u<2.95)bubble(['Ơ… đây là quân đội!'],620,560,620,500,800,seg(u,1.95,2.2)*(1-seg(u,2.8,2.95)),'#ffe14a');
   if(u>2.85){block('1 CUỘC GỌI NHẦM',540,262,88,'#ffffff','#b9b4ea',{pop:seg(u,2.85,3.1),rot:-.03});block('1955',540,462,160,'#ffe14a','#ff7a1a',{pop:seg(u,3.2,3.5),rot:-.03});}}},
 (t,o)=>{block('TIN NÀO',540,262,116,'#ffffff','#5a6fe8',{pop:seg(t,.05,.35),rot:-.03+Math.sin(t*5)*.01});block('SỐC NHẤT?',540,455,144,'#ffe14a','#ff4d3a',{pop:seg(t,.2,.5),rot:-.03+Math.sin(t*5)*.01,max:960});
  o.nums?.forEach(([n,px,py,s],i)=>block(n,px,py,s,'#ffffff','#1a0f3a',{pop:seg(t,.4+i*.14,.7+i*.14)}));
  if(t>1.65){slab(540,1470,860,140,'#19b36b','#0b7a45',{pop:seg(t,1.65,1.90)});block('BÌNH LUẬN 1, 2 HAY 3',540,1496,66,'#ffffff','#0b7a45',{pop:seg(t,1.68,1.93),max:760});}}];
/* block wipe */
const WC=['#ffe14a','#ff7a1a','#19b5f0','#8a4dff','#ff3b4a','#ffffff'];
function wipe(T){for(let i=1;i<CUTS.length-1;i++){const d=T-CUTS[i];if(Math.abs(d)>.24)continue;const S=180;for(let r=0;r<11;r++)for(let c=0;c<6;c++){const h=((r*7+c*13)%10)/10*.09+(d<0?(10-r):r)*.004;let k=d<0?seg(d,-.24+h,-.1+h):1-seg(d,.03+h,.12+h);if(k<=0)continue;const s=S*k+(k>=1?2:0);x.fillStyle=WC[(r*3+c*5+i)%6];x.fillRect(c*S+S/2-s/2,r*S+S/2-s/2,s,s);}}
 for(const f of[7.1,15.3,22.3]){const d=T-f;if(d>=0&&d<.14){x.fillStyle=`rgba(255,255,255,${.75*(1-d/.14)})`;x.fillRect(0,0,W,H);}}}
let fonts;window.ready=(async()=>{for(const[n,u]of[[BG,'Bungee.ttf'],[BA,'Baloo.ttf']]){const f=new FontFace(n,`url(${u})`);await f.load();document.fonts.add(f);}})();
window.draw=(T,o={})=>{let i=0;while(i<4&&T>=CUTS[i+1])i++;const t=T-CUTS[i];const S=get(i);const f=Math.round(T*30);S.up(t,ENV[clamp(f,0,899)]??0);R.render(S.s,S.c);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.drawImage(R.domElement,0,0);
 qx.globalCompositeOperation='copy';qx.drawImage(out,0,0,270,480);qx.globalCompositeOperation='multiply';qx.drawImage(q,0,0);qx.drawImage(q,0,0);qx2.globalCompositeOperation='copy';qx2.filter='blur(9px)';qx2.drawImage(q,0,0);x.globalCompositeOperation='screen';x.globalAlpha=i===4?.22:.62;x.imageSmoothingQuality='high';x.drawImage(q2,0,0,W,H);x.globalAlpha=1;x.globalCompositeOperation='source-over';
 const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'rgba(14,6,48,.42)');g.addColorStop(.28,'rgba(14,6,48,0)');g.addColorStop(.62,'rgba(14,6,48,0)');g.addColorStop(1,'rgba(14,6,48,.4)');if(i!==4){x.fillStyle=g;x.fillRect(0,0,W,H);}
 if(!o.clean){if(i===4&&S.s){S.nums=[['2',-2.75,2.3,-.88],['1',0,3.15,-.88],['3',2.75,1.8,-.88]].map(([n,a,b,c])=>{const v=new THREE.Vector3(a,b,c).project(S.c);return[n,(v.x*.5+.5)*W,(-v.y*.5+.5)*H+44,128];});}
 OV[i](t,S);if(!o.nocap)caps(T);wipe(T);}
 return 1;};
window.jpg=(T,qq=.92,o)=>{draw(T,o);return out.toDataURL('image/jpeg',qq);};

import {THREE,clamp,lerp,seg,eo,eio,back,rng} from './kit.js';import {BUILD,SH,TR,wt,KEY} from './sets.js';import {outroText} from './outro.js';import {warp,cover} from './trans.js';import {ENV,CAP,S as K,END} from './data.js';
const W=1080,H=1920,R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.NeutralToneMapping;R.toneMappingExposure=1.05;
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c;},out=mk(W,H),x=out.getContext('2d',{willReadFrequently:true}),q=mk(270,480),qx=q.getContext('2d',{willReadFrequently:true}),q2=mk(270,480),qx2=q2.getContext('2d',{willReadFrequently:true});document.body.appendChild(out);
const BG='Bungee',BA='Baloo',INK='#1a0f3a',C={};const get=i=>C[i]??=BUILD[i]();
function block(s,cx,cy,sz,fill,side,o={}){const p=o.pop==null?1:back(o.pop,2.2);if(p<=0||o.a===0)return;x.save();x.globalAlpha=o.a??1;x.translate(cx,cy);x.rotate(o.rot??0);x.scale(p,p);x.font=`${sz}px ${o.font??BG}`;x.textAlign=o.al??'center';x.textBaseline='alphabetic';x.lineJoin='round';const mw=o.max??960,w=x.measureText(s).width;if(w>mw)x.scale(mw/w,mw/w);{const e=Math.min(w,mw)*p;if(e>1036)x.scale(1036/e,1036/e);}const d=Math.round(sz*.11);x.strokeStyle=INK;x.lineWidth=sz*.2;for(let i=0;i<=d;i+=3)x.strokeText(s,0,i);x.fillStyle=side;for(let i=d;i>0;i-=2)x.fillText(s,0,i);x.fillStyle=fill;x.fillText(s,0,0);x.restore();}
function slab(cx,cy,w,h,c,side,o={}){const p=o.pop==null?1:back(o.pop,1.8);if(p<=0)return;x.save();x.translate(cx,cy);x.rotate(o.rot??0);x.scale(p,p);const r=o.r??26;x.fillStyle=INK;x.beginPath();x.roundRect(-w/2-10,-h/2-10,w+20,h+36,r+8);x.fill();x.fillStyle=side;x.beginPath();x.roundRect(-w/2,-h/2,w,h+16,r);x.fill();x.fillStyle=c;x.beginPath();x.roundRect(-w/2,-h/2,w,h,r);x.fill();x.restore();}
function bubble(l,cx,cy,w,tx,ty,p,c='#fff',fs=62){p=back(p,2);if(p<=0)return;x.save();x.translate(tx,ty);x.scale(p,p);x.translate(cx-tx,cy-ty);const h=56+l.length*fs*1.07;const dx=tx-cx,dy=ty-cy,dir=Math.sign(dy);const pa=g=>{x.beginPath();x.roundRect(-w/2-g,-h/2-g,w+2*g,h+2*g,30+g);x.moveTo(dx*.35-34-g,dir*(h/2-4));x.lineTo(dx,dy+g*dir);x.lineTo(dx*.35+34+g,dir*(h/2-4));x.closePath();};x.fillStyle=INK;pa(10);x.fill();x.fillStyle=c;pa(0);x.fill();x.fillStyle=INK;x.font=`${fs}px ${BA}`;x.textAlign='center';x.textBaseline='middle';l.forEach((s,i)=>x.fillText(s,0,(i-(l.length-1)/2)*fs*1.07+5));x.restore();}
function caps(T){const c=CAP.find(c=>T>=c.a-.04&&T<c.b);if(!c)return;const p=back(seg(T,c.a-.04,c.a+.12),1.6);x.save();x.translate(540,1500);x.scale(.7+.3*p,.7+.3*p);x.font=`88px ${BA}`;x.textBaseline='alphabetic';x.textAlign='left';x.lineJoin='round';const sp=23,ws=c.w.map(w=>x.measureText(w[0]).width),tw=ws.reduce((a,b)=>a+b,0)+sp*(ws.length-1);if(tw>860)x.scale(860/tw,860/tw);let px=-tw/2,cur=-1;c.w.forEach((w,i)=>{if(T>=w[1]-.02)cur=i;});c.w.forEach((w,i)=>{x.lineWidth=26;x.strokeStyle=INK;x.strokeText(w[0],px,0);x.strokeText(w[0],px,8);px+=ws[i]+sp;});px=-tw/2;c.w.forEach((w,i)=>{x.fillStyle=i===cur?'#ffe14a':'#fff';x.fillText(w[0],px,0);px+=ws[i]+sp;});x.restore();}
const vn=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');
const Y1='#ffe14a',Y2='#ff7a1a',W1='#fff',W2='#b9b4ea',G1='#4dff9a',G2='#12804a',C1='#8ff0ff',C2='#1a8fd8',R1='#ff5a66',R2='#8a0f2a';
const two=(a,b,t,t0,o={})=>{const s1=o.s1??96,s2=o.s2??116,g0=o.gap??132;x.font=`${s2}px ${BG}`;const w=x.measureText(b).width,e=s2*Math.min(1,970/w),g=Math.max(g0,e*.98+s1*.24),y=(o.y??290)-(g-g0)*.6;block(a,540,y,s1,o.c1??W1,o.d1??W2,{pop:seg(t,t0,t0+.3),rot:-.03,max:960,a:o.a});block(b,540,y+g,s2,o.c2??Y1,o.d2??Y2,{pop:seg(t,t0+.14,t0+.44),rot:-.03,max:970,a:o.a});};
const kk=(k,f=0)=>K[k][0]+(K[k][1]-K[k][0])*f;
const P1='#ff9ad8',P2='#b02a8a';
const pop1=(s,T,t,sz,c1=Y1,c2=Y2,r=-.04,y=370,sh=0)=>block(s,540,y,sz,c1,c2,{pop:seg(T,t,t+.24),rot:r+(sh?Math.sin(T*sh)*.01:0)});
/* chữ lớn: mỗi cảnh một mảng theo đoạn cắt; mỗi đoạn là các [từ thứ mấy (-1 = đầu đoạn), dòng 1, dòng 2, màu] */
const CL={v:[W1,C2,Y1,R1],c:[W1,Y2,C1,C2],p:[W1,P2,Y1,P2],r:[Y1,Y2,W1,R1],g:[W1,C2,G1,G2],y:[W1,R1,Y1,Y2],w:[W1,P2,P1,P2]};
const O2=[
 [[[-9,'MẶT TRỜI','BIẾN MẤT?!','v']],[[-1,'HƠN','6 PHÚT!','y']]],
 [[[-1,'BAN NGÀY MÀ','TỐI THUI!','p']],[[-1,'SAO HIỆN RA','ĐẦY TRỜI!','c']]],
 [[[-1,'TẤT CẢ','BẮT ĐẦU TỪ…','c']],[[-1,'SỰ TRÙNG HỢP','KỲ LẠ!','y']]],
 [[[-1,'MẶT TRỜI…',0,'w']],[[-1,'TO GẤP','400 LẦN!','y']]],
 [[[-1,'NHƯNG NÓ','Ở XA…','c']],[[-1,'CŨNG GẤP','400 LẦN!','y']],[[-1,'NHÌN LÊN','BẰNG NHAU!','v']]],
 [[[-1,'MẶT TRĂNG','CHẠY NGANG!','v']],[[-1,'CHE','KÍN MÍT!','y']],[[-1,'NHẬT THỰC','TOÀN PHẦN!','c']]],
 [[[-1,'NĂM NAY!',0,'y']],[[-1,'MẶT TRĂNG','TỚI GẦN…','c']],[[-1,'NHÌN','BỰ HƠN!','y']],[[-1,'NÊN CHE','LÂU HƠN!','v']]],
 [[[-1,'CHỖ','LÂU NHẤT','c']],[[-1,'6 PHÚT','23 GIÂY!','y']],[[-1,'DÀI NHẤT','THẾ KỶ!','v'],[12,'TÍNH TRÊN','ĐẤT LIỀN!','p']]],
 [[[-1,'MUỐN COI','LÂU HƠN?','v']],[[-1,'ĐỢI TỚI','NĂM 2114!','y']]],
 [[[-1,'ĐỘNG VẬT','HẾT HỒN!','v']],[[-1,'NĂM 2017…',0,'y'],[7,'TRỜI','TỐI HẲN!','p']],[[-1,'BẦY ONG','IM RE!','y']]],
 [[[-1,'HƯƠU','CAO CỔ…','p']],[[-1,'CHẠY','VÒNG VÒNG!','y']]],
 [[[-1,'KHOAN ĐÃ!',0,'r']],[[-1,'CẢ THẾ GIỚI','TỐI THUI?','c']],[[-1,'SAI BÉT!',0,'r']]],
 [[[-1,'CHỈ','MỘT DẢI!','y']],[[-1,'RỘNG CHỪNG','260 CÂY SỐ!','y'],[8,'MỚI','TỐI HẲN!','p']],[[-1,'TỪ TÂY','SANG ĐÔNG!','c']]],
 [[[-1,'7 NHÀ KHOA HỌC','LÌ HƠN!','v']],[[-1,'LÊN','MÁY BAY!','y']],[[-1,'NHANH GẤP ĐÔI','TIẾNG ĐỘNG!','v']],[[-1,'RƯỢT THEO','BÓNG TRĂNG!','y']]],
 [[[-1,'COI MỘT LÈO','74 PHÚT!','y']]],
 [[[-1,'CÒN','SÀI GÒN?','y']],[[-1,'SÁT LÚC','TRỜI LẶN…','v']],[[-1,'CẮN MỘT','MIẾNG NHỎ!','y']]],
 [[[-1,'MUỐN COI?',0,'y'],[2,'NHỚ ĐEO','KÍNH NHA!','v']]],
 [[[-1,'NẾU TRỜI','TỐI 6 PHÚT…','c']],[[-1,'BẠN','LÀM GÌ?!','y']]]];
const OV=[...O2.map((L,i)=>(u,T,S)=>{const k=S.k??0,t0=k?S.cuts[k-1]:SH[i],W=wt(KEY[i]);let e=null,te=0;for(const q of L[k]){const t=q[0]===-9?-.3:q[0]<0?t0+.05:W[q[0]]-.04;if(T>=t){e=q;te=t;}}if(!e)return;const[,a,b,c]=e,m=CL[c];
  if(!b){const ww=(x.font=`100px ${BG}`,x.measureText(a).width);pop1(a,T,te,Math.min(230,96000/ww),c==='r'?Y1:m[2],c==='r'?R1:m[3],-.04,350,a.endsWith('!')?30:0);}
  else{x.font=`100px ${BG}`;const wa=x.measureText(a).width,wb=x.measureText(b).width,s1=Math.min(132,90000/wa),s2=Math.min(210,98000/wb);two(a,b,T,te,{s1,s2,y:238+(210-s2)*.12,gap:s2*.94+34,c1:m[0],d1:m[1],c2:m[2],d2:m[3]});}}),
 (u,T)=>outroText(x,u,T,kk('z2',.3),kk('z2',.56),kk('z2',.8),block)];
window.ready=(async()=>{for(const[n,u]of[[BG,'Bungee.ttf'],[BA,'Baloo.ttf']]){const f=new FontFace(n,`url(${u})`);await f.load();document.fonts.add(f);}})();
window.draw=(T,o={})=>{let i=0;while(i<BUILD.length-1&&T>=SH[i+1]-1e-4)i++;const u=T-SH[i],d=SH[i+1]-SH[i],S=get(i);S.up(u,T,d);R.render(S.s,S.c);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.drawImage(R.domElement,0,0);
 qx.globalCompositeOperation='copy';qx.drawImage(out,0,0,270,480);qx.globalCompositeOperation='multiply';qx.drawImage(q,0,0);qx.drawImage(q,0,0);qx2.globalCompositeOperation='copy';qx2.filter='blur(9px)';qx2.drawImage(q,0,0);x.globalCompositeOperation='screen';x.globalAlpha=.3;x.imageSmoothingQuality='high';x.drawImage(q2,0,0,W,H);x.globalAlpha=1;x.globalCompositeOperation='source-over';
 const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'rgba(14,6,48,.42)');g.addColorStop(.26,'rgba(14,6,48,0)');g.addColorStop(.64,'rgba(14,6,48,0)');g.addColorStop(1,'rgba(14,6,48,.42)');x.fillStyle=g;x.fillRect(0,0,W,H);
 warp(x,T,TR);if(!o.clean){OV[i](u,T,S);cover(x,T,TR);if(!o.nocap)caps(T);}return 1;};
window.meta=()=>({SH,TR,END});
window.jpg=(T,qq=.92,o)=>{draw(T,o);return out.toDataURL('image/jpeg',qq);};

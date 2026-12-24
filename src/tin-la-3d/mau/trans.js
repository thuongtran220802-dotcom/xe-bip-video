// Chuyển cảnh dùng chung. TR=[[thời điểm, kiểu, hướng]]. warp() bẻ hình 3D trước khi vẽ chữ; cover() phủ lên sau chữ lớn, trước phụ đề.
// warp: 'whip' (lia máy, hướng 1/-1), 'drop' (lia dọc), 'zoom' (lao vào), 'spin' (xoay), 'shake' (giật + lóe). cover: 'blocks','ink','iris','bars'
import {clamp,seg,eo,rng} from './kit.js';
const W=1080,H=1920,b=document.createElement('canvas');b.width=W;b.height=H;const bx=b.getContext('2d');
const IN=.15,OUT=.24,N=9;
export function warp(x,T,TR){for(const[t,kind,dir=1]of TR){const d=T-t;if(d<-IN||d>=OUT)continue;const out=d<0,k=out?Math.pow(1+d/IN,2.2):Math.pow(1-d/OUT,2.6);if(k<.004)continue;
  bx.globalCompositeOperation='copy';bx.drawImage(x.canvas,0,0);x.save();x.imageSmoothingEnabled=true;
  for(let i=0;i<N;i++){x.globalAlpha=1/(i+1);const f=i/(N-1)-.5;
   if(kind==='whip'||kind==='drop'){const v=kind==='drop',L=v?H:W;let o=(out?-1:1)*dir*k*L*.95+f*k*L*.34;for(let n=-2;n<=2;n++){const p=o+n*L;if(p<=-L||p>=L)continue;x.save();if(n&1){v?(x.translate(0,p+L),x.scale(1,-1)):(x.translate(p+L,0),x.scale(-1,1));}else v?x.translate(0,p):x.translate(p,0);x.drawImage(b,0,0);x.restore();}}
   else if(kind==='zoom'||kind==='spin'){const s=1+k*(out?1.3:.9)+(f+.5)*k*.45;x.save();x.translate(W/2,H*.44);if(kind==='spin')x.rotate(dir*(out?1:-1)*k*.85+f*k*.22);x.scale(s,s);x.drawImage(b,-W/2,-H*.44);x.restore();}
   else if(kind==='shake'&&!out){const s=1.02+k*.22;x.save();x.translate(W/2+Math.sin(T*95)*46*k+f*30*k,H*.44+Math.cos(T*81)*34*k);x.scale(s,s);x.drawImage(b,-W/2,-H*.44);x.restore();}
   else break;}
  x.restore();}}
export function cover(x,T,TR,pal=['#19b5f0','#8ff0ff','#1a8fd8','#ffffff']){for(const[t,kind,dir=1,col]of TR){const d=T-t;if(d<-.2||d>.3)continue;
  if(kind==='shake'||kind==='zoom'){const f=d>=0?.5*(1-d/.14):0;if(f>0){x.fillStyle=`rgba(255,255,255,${f})`;x.fillRect(0,0,W,H);}}
  else if(kind==='blocks'){if(Math.abs(d)>.17)continue;const S=180;for(let r=0;r<11;r++)for(let c=0;c<6;c++){const h=((r*7+c*13)%10)/10*.05,k=d<0?seg(d,-.17+h,-.08+h):1-seg(d,.02+h,.09+h);if(k<=0)continue;const s=S*k+(k>=1?2:0);x.fillStyle=pal[(r*3+c*5)%pal.length];x.fillRect(c*S+S/2-s/2,r*S+S/2-s/2,s,s);}}
  else if(kind==='iris'){const k=d<0?1-eo(seg(d,-.2,-.01)):Math.pow(seg(d,0,.28),.85),R=1180*k;x.save();for(const[g,c]of[[70,pal[1]],[0,col??'#12305e']]){x.fillStyle=c;x.beginPath();x.rect(0,0,W,H);x.roundRect(W/2-Math.max(0,R-g*(k>0?1:0)),H*.45-Math.max(0,R-g)*1.25,2*Math.max(0,R-g),2.5*Math.max(0,R-g),Math.max(0,R-g)*.35);x.fill('evenodd');if(g===70&&k>=.985)break;}x.restore();}
  else if(kind==='ink'){const r=rng(7),k=d<0?Math.pow(seg(d,-.2,0),1.5):1,q=d<0?0:seg(d,0,.26)*.95+.1;x.save();x.fillStyle=col??'#2a1658';if(Math.abs(d)<.02)x.fillRect(0,0,W,H);for(let i=0;i<46;i++){const cx=((i%6)+.5+(r()-.5)*.7)/6*W,cy=(((i/6)|0)+.5+(r()-.5)*.6)/8*H,dl=r()*.35,R=250*clamp(k*1.35-dl)*(1-clamp(q*1.35-dl));if(R>2){x.beginPath();x.roundRect(cx-R,cy-R+q*260,2*R,2*R,R*.42);x.fill();}}x.restore();}
  else if(kind==='bars'){for(let i=0;i<8;i++){const h=i*.012,k=d<0?eo(seg(d,-.18+h,-.02)):1,q=d<0?0:eo(seg(d,.02+h,.2+h));const a=dir*(i&1?1:-1);const x0=a>0?W*q:0,w=W*(k-q);x.fillStyle=pal[i%pal.length];x.fillRect(a>0?x0:W-W*k,i*240-1,Math.max(0,w),242);}}}}

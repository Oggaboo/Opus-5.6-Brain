// Shared stage: board, tiles, bursts, header, timing. draw(t) depends only on t. Characters live in cast.js.
const c=document.getElementById('c'),x=c.getContext('2d');
const INK='#15122B',PAPER='#FFFCF2',BLUE='#2F50FF',RED='#FF3B2F',GOLD='#FFC928',PINK='#FF6F9F',GREEN='#19B37A';
const X0=120,BW=840,TOP=440,PX=225;let S,B,EP,HIT;
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),ss=v=>(v=cl(v),v*v*(3-2*v)),mix=(a,b,k)=>a+(b-a)*k;
const back=v=>{v=cl(v);const q=v-1;return 1+2.7*q*q*q+1.7*q*q},rnd=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
function rr(X,Y,w,h,r){x.beginPath();x.roundRect(X,Y,w,h,Math.min(r,w/2,Math.max(0,h/2)))}
function out(w,col){x.lineJoin='round';if(w){x.lineWidth=w;x.strokeStyle=INK;x.stroke()}x.fillStyle=col;x.fill()}
function line(w,col,f){x.lineWidth=w;x.strokeStyle=col;x.lineCap='round';x.lineJoin='round';x.beginPath();f();x.stroke()}
function ell(X,Y,a,b,col,w=0,r=0){x.beginPath();x.ellipse(X,Y,a,Math.max(.1,b),r,0,7);out(w,col)}
function path(col,w,f){x.beginPath();f();x.closePath();out(w,col)}
function at(X,Y,a,z,f){x.save();x.translate(X,Y);x.rotate(a);x.scale(z,Math.abs(z));f();x.restore()}
function fit(s,X,Y,size,col,max,f='Dela'){x.font=`${f==='Arch'?800:400} ${size}px ${f}`;const w=x.measureText(s).width;if(w>max)x.font=`${f==='Arch'?800:400} ${size*max/w}px ${f}`;x.textAlign='center';x.textBaseline='middle';x.fillStyle=col;x.fillText(s,X,Y)}
// 1 at the hit, held through holds, dips below 0 in anticipation
function act(b,lane,k){let v=0;for(const o of S.tiles){if(o.lane!==lane||(k&&o.k!==k))continue;const d=b-o.b,h=o.d||.1;if(d<-.42||d>h+.45)continue;
  let q=d<-.16?-.16*Math.sin(Math.PI*cl((d+.42)/.26)):d<0?ss((d+.16)/.16):d<h?1:1-back((d-h)/.45);if(o.d&&d>0&&d<h)q=1+.05*Math.sin(d*26);if(Math.abs(q)>Math.abs(v))v=q}return v}
const fly=(b,s=60.1,e=63)=>{const u=(b-s)/(e-s);return u>0&&u<1?u:0},arc=u=>4*u*(1-u);
const land=b=>b>63?Math.exp(-(b-63)*6)*Math.sin((b-63)*20)*14:0;
function gaze(b){let sx=0,sy=0,sw=.05;for(const o of S.tiles)for(const q of[o.b,o.b+64]){const d=q-b,w=d>0?Math.exp(-2.2*d):Math.exp(5*d),L=EP.lanes[o.lane];sw+=w;sx+=w*cl((L.x+L.w/2-540)/260,-1,1);sy+=w*Math.min(1,.35+Math.max(0,d)*.5)}return[sx/sw,sy/sw]}
function eye(X,Y,a,b,gx,gy,o={}){const bl=o.blink||0,ry=b*(1-bl);if(bl>.85){line(o.w||13,INK,()=>x.arc(X,Y-b*.55,a*.95,.55,Math.PI-.55));return}
  x.save();x.beginPath();x.ellipse(X,Y,a,ry,0,0,7);out(o.w||14,o.white||'#fff');x.clip();const p=o.p||a*.42;x.fillStyle=o.iris||INK;x.beginPath();x.arc(X+gx*(a-p)*.85,Y-gy*(b-p*.6)*.8,p,0,7);x.fill();
  if(o.iris){x.fillStyle=INK;x.beginPath();x.arc(X+gx*(a-p)*.85,Y-gy*(b-p*.6)*.8,p*.55,0,7);x.fill()}
  x.fillStyle='#fff';x.beginPath();x.arc(X+gx*(a-p)*.85-p*.32,Y-gy*(b-p*.6)*.8-p*.35,p*.28,0,7);x.fill();
  if(o.lid){const h=ry*2*o.lid;x.fillStyle=o.lidc||'#0003';x.fillRect(X-a,Y-ry-4,a*2,h+4);x.fillStyle=INK;x.fillRect(X-a,Y-ry+h-4,a*2,9)}x.restore()}
function sweat(X,Y,b,ph){const q=(b*.5+ph)%1;x.save();x.globalAlpha=1-q;x.translate(X,Y+q*240);path('#8FE3FF',10,()=>{x.moveTo(0,-32);x.quadraticCurveTo(28,8,0,18);x.quadraticCurveTo(-28,8,0,-32)});x.restore()}

function tile(t,b){const L=EP.lanes[t.lane],w=L.w-18,X=L.x+9,h=t.d?t.d*PX:104,bot=HIT-(t.b-b)*PX,y=bot-h;if(b>t.b+(t.d||0)||y>HIT||bot<TOP)return;
  x.save();x.beginPath();x.rect(X0,TOP,BW,HIT+14-TOP);x.clip();rr(X,y,w,h,18);x.fillStyle=INK;x.fill();rr(X+8,y+8,w-16,h-22,12);x.fillStyle=L.col;x.fill();x.fillStyle='rgba(255,255,255,.28)';rr(X+18,y+16,w-36,9,5);x.fill();
  const lab=t.d?(L.hold||'HOLD'):L.label(t),v=L.vis||w,cx=L.side<0?X+v/2:L.side>0?X+w-v/2:X+w/2;if(!t.d||bot-h<HIT-100)fit(lab,cx,t.d?Math.min(bot-52,HIT-52):y+h/2-1,L.size||48,L.ink||'#fff',v-34);
  if(t.d&&b>t.b){x.globalAlpha=.35+.25*Math.sin(b*40);x.fillStyle='#fff';x.fillRect(X+8,HIT-26,w-16,40)}x.restore()}
function flash(t,b){const d=(b-t.b)*B,f=1-d/.16;if(d<0||f<=0)return;const L=EP.lanes[t.lane];x.save();x.globalAlpha=f*.55;const g=x.createLinearGradient(0,TOP,0,HIT);g.addColorStop(0,L.col+'00');g.addColorStop(1,L.col);x.fillStyle=g;x.fillRect(L.x,TOP,L.w,HIT-TOP);x.restore()}
function shard(px,py,z,a,col){x.save();x.translate(px,py);x.rotate(a);x.fillStyle=INK;x.fillRect(-z/2-5,-z/2-5,z+10,z+10);x.fillStyle=col;x.fillRect(-z/2,-z/2,z,z);x.restore()}
function burst(t,b,i){const d=(b-t.b)*B,L=EP.lanes[t.lane];if(d<0)return;
  if(d<=.6)for(let k=0;k<11;k++){const s=i*31+k,a=-Math.PI*(.12+.76*rnd(s)),v=520+700*rnd(s+.3);shard(L.x+L.w/2+(rnd(s+.7)-.5)*L.w*.8+Math.cos(a)*v*d,HIT-10+Math.sin(a)*v*d+1500*d*d,(16+24*rnd(s+.9))*(1-d/.6),rnd(s+.1)*6+d*18*(rnd(s+.2)-.5),k%4?L.col:'#fff')}
  if(t.d&&b<t.b+t.d){const q=d*14;for(let k=0;k<6&&q>=k;k++){const id=Math.floor(q)-k,l=(q-Math.floor(q)+k)/6,s=i*77+id;shard(L.x+L.w*rnd(s),HIT-20-l*170,24*(1-l),0,id%2?L.col:'#fff')}}}
function header(lv,b,st){const ink=lv===4?PAPER:INK,e=b-st;x.save();x.globalAlpha=cl(e/.2);x.translate(0,(1-back(e/.55))*50);
  if(lv===0){fit('USE YOUR',540,168,88,ink,880);fit(EP.part,540,266,112,ink,880);fit('for this rhythm game',540,366,50,ink,880,'Arch')}
  else if(lv===4&&b>58){fit(EP.end[0],540,220,90,ink,880);fit(EP.end[1],540,330,100,EP.bg[1],880)}
  else{const[h,s]=EP.heads[lv-1];fit(h,540,262,98,ink,880);fit(s,540,362,50,ink,880,'Arch');for(let i=1;i<5;i++){x.beginPath();x.arc(540+(i-2.5)*46,172,13,0,7);x.lineWidth=6;x.strokeStyle=ink;x.stroke();if(i<=lv){x.fillStyle=ink;x.fill()}}}
  x.restore()}
function draw(t){const b=((t/B)%64+64)%64;let li=0;S.levels.forEach((l,i)=>{if(b>=l.b)li=i});const L=S.levels[li],lv=L.n,bg=n=>n===4?INK:EP.bg[n];
  x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.fillStyle=bg(li?S.levels[li-1].n:0);x.fillRect(0,0,1080,1920);if(li){x.fillStyle=bg(lv);x.beginPath();x.arc(540,HIT,ss((b-L.b)/1.1)*1500,0,7);x.fill()}
  x.fillStyle=INK;rr(X0-4,TOP,BW+28,1700,30);x.fill();rr(X0-14,TOP-14,BW+28,1700,30);x.fillStyle=lv===4?PAPER:INK;x.fill();
  x.save();rr(X0,TOP,BW,1700,18);x.clip();x.fillStyle=PAPER;x.fillRect(X0,TOP,BW,1700);for(let q=Math.ceil(b);q<b+5;q++){x.fillStyle=q%4?'#EFE8D8':'#D8CFBC';x.fillRect(X0,HIT-(q-b)*PX-3,BW,q%4?4:8)}
  x.fillStyle=INK;EP.seps.forEach(X=>x.fillRect(X-3,TOP,6,1700));x.restore();
  let n=0,last=-9;if(b<62.6)for(const o of S.tiles)if(o.b<=b){n++;last=o.b}if(n>2){const p=1+.16*Math.exp(-(b-last)*7);x.save();x.translate(540,(TOP+Math.min(HIT,1200))/2-90);x.scale(p,p);x.globalAlpha=.13;fit(n,0,0,300,INK,760);x.restore()}
  x.fillStyle=INK;x.fillRect(X0,HIT-5,BW,10);
  const vis=[...S.tiles,...S.tiles.filter(o=>o.b<6).map(o=>({...o,b:o.b+64}))],fr=o=>EP.lanes[o.lane].front;
  S.tiles.forEach(o=>flash(o,b));vis.filter(o=>!fr(o)).forEach(o=>tile(o,b));x.save();EP.draw(b,lv);x.restore();vis.filter(fr).forEach(o=>tile(o,b));if(EP.over){x.save();EP.over(b,lv);x.restore()}
  S.tiles.forEach((o,i)=>burst(o,b,i));if(b>58&&b<62.6)header(4,b,58);else header(lv,b,li?L.b+.15:-9)}
async function init(song,name){S=song;B=60/S.bpm;EP=CAST[name];HIT=EP.hit;await Promise.all([document.fonts.load('80px Dela'),document.fonts.load('800 40px Arch')])}

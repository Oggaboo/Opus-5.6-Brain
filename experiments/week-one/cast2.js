// ---------------------------------------------------------------- SHOULDERS: gym bro, very small head
{const SK='#D98F63',SH='#A9623C';
CAST.shoulders={part:'SHOULDERS',bg:['#A5E34B','#A5E34B','#FF9BB5','#62CBF5'],hit:1200,seps:[540],end:['WHICH PEC','IS STRONGER?'],
 heads:[['SHRUG.','both, all the way up'],['ONE AT A TIME.','left, then right'],['HOLD THE SHRUG.','ears and shoulders, touching'],['NOW YOUR PECS.','bounce them. or just try']],
 lanes:{L:{x:120,w:420,vis:300,side:-1,col:BLUE,label:t=>t.k==='p'?'PEC':'SHRUG'},R:{x:540,w:420,vis:300,side:1,col:RED,label:t=>t.k==='p'?'PEC':'SHRUG'}},
 draw(b,lv){const A={L:act(b,'L','x'),R:act(b,'R','x')},P={L:Math.max(0,act(b,'L','p')),R:Math.max(0,act(b,'R','p'))},u=fly(b),y=h=>-100*A[h];x.translate(0,land(b));
  for(const[s,h]of[[-1,'L'],[1,'R']]){path(SK,18,()=>{x.moveTo(540+s*250,1320+y(h));x.bezierCurveTo(540+s*470,1250+y(h),540+s*480,1600,540+s*440,2000);x.lineTo(540+s*270,2000)})}
  path(SK,18,()=>{x.moveTo(540-300,2000);x.lineTo(540-300,1330+y('L'));x.quadraticCurveTo(540-190,1190+y('L')*.9,540-70,1190);x.lineTo(540+70,1190);x.quadraticCurveTo(540+190,1190+y('R')*.9,540+300,1330+y('R'));x.lineTo(540+300,2000)});
  for(const[s,h]of[[-1,'L'],[1,'R']]){ell(540+s*300,1332+y(h),128,122,SK,18);x.fillStyle=SK;x.fillRect(540+s*215-60,1330+y(h),120,150);ell(540+s*330,1290+y(h),40,22,'#F3B98F',0,s*.6);
   const py=1560-52*P[h];rr(s<0?540-222:540+2,py-92,220,150-14*P[h],56);out(13,SK);line(8,SH,()=>{x.moveTo(540+s*40,py+34);x.lineTo(540+s*180,py+30)})}
  for(const s of[-1,1])line(34,INK,()=>{x.moveTo(540+s*150,1262+y(s<0?'L':'R')*.6);x.quadraticCurveTo(540+s*120,1480,540+s*150,1680)});for(const s of[-1,1])line(18,'#fff',()=>{x.moveTo(540+s*150,1262+y(s<0?'L':'R')*.6);x.quadraticCurveTo(540+s*120,1480,540+s*150,1690)})
  path('#fff',16,()=>{x.moveTo(300,2000);x.lineTo(300,1690);x.quadraticCurveTo(540,1650,780,1690);x.lineTo(780,2000)});
  fit('GAINS',540,1770,96,INK,400);
  const sink=30*(cl(A.L)+cl(A.R)),hy=1090+sink-arc(u)*480;if(u)line(16,'#8890A0',()=>{for(let i=0;i<=40;i++){const q=i/40;x.lineTo(540+Math.sin(i*1.57)*34,mix(1190,hy+80,q))}});else{x.fillStyle=SK;x.fillRect(498,1130+sink,84,90)}
  at(540,hy,Math.sin(u*20)*.25,1,()=>{ell(0,0,82,96,SK,16);path('#3A2418',14,()=>{x.moveTo(-84,-20);x.bezierCurveTo(-90,-130,90,-130,84,-20);x.lineTo(60,-46);x.lineTo(-60,-46)});rr(-88,-52,176,34,10);out(12,h2(b));const[gx,gy]=u?[0,-1]:gaze(b);for(const s of[-1,1])eye(s*32,8,24,20,gx,gy,{w:9,p:10});line(11,'#3A2418',()=>{x.moveTo(-26,44);x.quadraticCurveTo(0,30,26,44)});if(u)ell(0,64,13,15,INK);else line(8,INK,()=>{x.moveTo(-14,64);x.lineTo(14,64)})});
  if(lv>=3&&!u){sweat(410,1080,b,0);sweat(670,1080,b,.5)}}};function h2(b){return b>43.6&&b<62.6?GOLD:PINK}}
// ---------------------------------------------------------------- NECK: a cowboy with far too much of it
{const SK='#E9A97C',SH='#B8703F';
CAST.neck={part:'NECK',bg:['#FFB347','#FFB347','#8ED8F8','#F7A6D8'],hit:1040,seps:[400,680],end:['DID YOUR','NECK CLICK?'],
 heads:[['SLIDE IT.','shoulders stay still'],['NOW CHICKEN.','push your head forward'],['STAY THERE.','hold the slide'],['ALL OF IT.','gently. you need that neck']],
 lanes:{L:{x:120,w:280,col:BLUE,label:_=>'LEFT'},X:{x:400,w:280,col:INK,label:_=>'CHICKEN'},R:{x:680,w:280,col:RED,label:_=>'RIGHT'}},
 draw(b,lv){const L=act(b,'L'),R=act(b,'R'),X=act(b,'X'),u=fly(b),hx=540+(R-L)*(u?0:276),hy=1270-arc(u)*430+land(b),z=1+.28*Math.max(0,u?0:X);
  path('#C2452D',18,()=>{x.moveTo(60,2000);x.bezierCurveTo(100,1810,330,1790,440,1760);x.lineTo(640,1760);x.bezierCurveTo(750,1790,980,1810,1020,2000)});for(const s of[-1,1])line(9,GOLD,()=>{x.moveTo(540+s*150,1810);x.quadraticCurveTo(540+s*170,1890,540+s*330,1880)});
  const nk=(w,c)=>line(w,c,()=>{x.moveTo(540,1790);x.bezierCurveTo(540,1620,hx,1640,hx+Math.sin(u*14)*50*arc(u),hy+90)});nk(142,INK);nk(108,SK);for(let i=1;i<5;i++){const q=i/5,m=1-q;x.globalAlpha=.6;const Y=m*m*m*1790+3*m*m*q*1620+3*m*q*q*1640+q*q*q*(hy+90),XX=(m*m*m+3*m*m*q)*540+(3*m*q*q+q*q*q)*hx;line(7,SH,()=>{x.moveTo(XX-36,Y);x.quadraticCurveTo(XX,Y+14,XX+36,Y)});x.globalAlpha=1}
  path(BLUE,16,()=>{x.moveTo(430,1750);x.quadraticCurveTo(540,1800,650,1750);x.lineTo(640,1800);x.lineTo(560,1900);x.lineTo(520,1900);x.lineTo(440,1800)});for(const[p,q]of[[490,1800],[540,1840],[590,1800]])ell(p,q,8,8,'#fff');
  at(hx,hy,u*Math.PI*4+(R-L)*.06*(u?0:1),z,()=>{for(const s of[-1,1])ell(s*122,10,24,38,SK,14);path(SK,18,()=>{x.moveTo(-118,-90);x.lineTo(-112,70);x.bezierCurveTo(-90,170,90,170,112,70);x.lineTo(118,-90)});
   x.save();x.globalAlpha=.28;path('#7A4B2B',0,()=>{x.moveTo(-108,50);x.bezierCurveTo(-90,166,90,166,108,50);x.quadraticCurveTo(0,30,-108,50)});x.restore();
   const[gx,gy]=u?[Math.cos(b*20),Math.sin(b*20)]:gaze(b);for(const s of[-1,1]){eye(s*48,-14,34,30,gx,gy,{w:11,p:14,lid:.25-.2*cl(X),lidc:SH});line(12,'#7A3E1D',()=>{x.moveTo(s*20,-62);x.lineTo(s*82,-66)})}
   ell(0,30,24,20,SH);path('#B5602C',12,()=>{x.moveTo(0,56);x.bezierCurveTo(40,40,90,60,96,110);x.quadraticCurveTo(50,80,0,84);x.quadraticCurveTo(-50,80,-96,110);x.bezierCurveTo(-90,60,-40,40,0,56)});line(9,INK,()=>{x.moveTo(-24,110);x.lineTo(26,108)});line(8,GOLD,()=>{x.moveTo(22,108);x.lineTo(92,132)});
   path('#8A5A32',18,()=>{x.moveTo(-104,-96);x.bezierCurveTo(-100,-250,-40,-214,0,-196);x.bezierCurveTo(40,-214,100,-250,104,-96)});rr(-106,-124,212,28,4);out(10,RED);path('#A86F40',18,()=>{x.moveTo(-196,-120);x.quadraticCurveTo(-150,-66,0,-70);x.quadraticCurveTo(150,-66,196,-120);x.quadraticCurveTo(150,-20,0,-36);x.quadraticCurveTo(-150,-20,-196,-120)})})}}}
// ---------------------------------------------------------------- BELLY: a painted football fan
{const SK='#F6BE98',SH='#D98B62';
CAST.belly={part:'BELLY',bg:['#6FE0B0','#6FE0B0','#FFC247','#C9A6FF'],hit:1210,seps:[540],end:['WAS THAT','AIR OR LUNCH?'],
 heads:[['PUSH IT OUT.','big, proud belly'],['NOW SUCK IT IN.','in, then out'],['HOLD IT IN.','like someone is taking a photo'],['BELLY WAVE.','in, out, in, out']],
 lanes:{L:{x:120,w:420,col:BLUE,label:_=>'IN',vis:300,side:-1},R:{x:540,w:420,col:RED,label:_=>'OUT',vis:300,side:1}},
 draw(b,lv){const I=act(b,'L'),O=act(b,'R'),u=fly(b),k=1+.2*O-.24*I,rx=318*k,ry=300*(1+.09*O-.03*I),cy=1590+20*I;x.translate(0,land(b));
  // arms up, shirt pulled over the head
  for(const s of[-1,1])line(120,INK,()=>{x.moveTo(540+s*230,1330);x.quadraticCurveTo(540+s*400,1300,540+s*360,1130)});for(const s of[-1,1]){line(88,SK,()=>{x.moveTo(540+s*230,1330);x.quadraticCurveTo(540+s*400,1300,540+s*360,1130)});ell(540+s*358,1100,50,50,SK,16)}
  path(SK,18,()=>{x.moveTo(280,2000);x.lineTo(270,1400);x.quadraticCurveTo(300,1280,540,1270);x.quadraticCurveTo(780,1280,810,1400);x.lineTo(800,2000)});
  const g=arc(u);if(u){ell(540,1160,86,100,SK,18);for(const s of[-1,1])eye(540+s*34,1150,26,26,0,-.4,{w:10,p:9});ell(540,1206,16,20,INK);for(const q of[-20,0,20])line(9,INK,()=>{x.moveTo(540+q,1062);x.lineTo(540+q*1.6,1030)})}
  at(540+Math.sin(u*9)*120*g,1180-g*620,Math.sin(u*10)*.7,1,()=>{path(GOLD,18,()=>{x.moveTo(-236,160);x.bezierCurveTo(-190,20,-120,30,-110,-60);x.bezierCurveTo(-100,-170,100,-170,110,-60);x.bezierCurveTo(120,30,190,20,236,160);x.quadraticCurveTo(0,90,-236,160)});fit('9',0,-10,120,INK,120)});
  // belly, half and half
  x.beginPath();x.ellipse(540,cy,rx,ry,0,0,7);out(18,SK);x.save();x.clip();x.fillStyle=BLUE;x.fillRect(0,1000,540,1000);x.fillStyle=RED;x.fillRect(540,1000,540,1000);x.fillStyle='rgba(255,255,255,.25)';x.beginPath();x.ellipse(540-rx*.45,cy-ry*.6,rx*.3,ry*.13,-.4,0,7);x.fill();x.restore();
  // the face painted on it
  const[gx,gy]=u?[0,1]:gaze(b);for(const s of[-1,1]){eye(540+s*118*k,cy-88,54*k,58+10*I,gx,gy,{p:23});line(16,'#fff',()=>{x.moveTo(540+s*60*k,cy-176-20*O);x.quadraticCurveTo(540+s*120*k,cy-204-26*O,540+s*180*k,cy-168)})}
  ell(540,cy+8,22,26*(1+.2*O),INK);ell(540,cy+2,34,40,'rgba(0,0,0,0)',9);
  const o=cl(O),i=cl(I);path('#fff',14,()=>{x.moveTo(540-(120-70*i)*k,cy+92);x.quadraticCurveTo(540,cy+92+10*o,540+(120-70*i)*k,cy+92);x.quadraticCurveTo(540,cy+130+110*o+40*i,540-(120-70*i)*k,cy+92)});
  path('#3E63DD',18,()=>{x.moveTo(250,2000);x.lineTo(262,1840);x.quadraticCurveTo(540,1960,818,1840);x.lineTo(830,2000)});if(lv>=3&&!u)sweat(790,1330,b,0)}}}
// ---------------------------------------------------------------- KNEES: shorts, plasters, enthusiasm
{const SK='#C98455',SH='#94562F';
CAST.knees={part:'KNEES',bg:['#FF9AA8','#FF9AA8','#8BE0D0','#FFD25A'],hit:1180,seps:[400,680],end:['DID THEY','CREAK?'],
 heads:[['KNEES UP.','left, right, keep it bouncy'],['NOW KNOCK.','bang them together'],['HOLD IT UP.','do not fall over'],['KNEES UP PARTY.','full speed']],
 lanes:{L:{x:120,w:280,col:BLUE,label:_=>'LEFT'},X:{x:400,w:280,col:INK,label:_=>'KNOCK'},R:{x:680,w:280,col:RED,label:_=>'RIGHT'}},
 draw(b,lv){const X=act(b,'X'),u=fly(b),A={L:act(b,'L'),R:act(b,'R')};x.translate(0,Math.sin(b*Math.PI*2)*5);
  for(const[s,h]of[[-1,'L'],[1,'R']]){const k=A[h],wob=u?Math.sin(b*13+s)*90*arc(u):0,kx=540+s*(178+40*Math.max(0,k)-104*cl(X))+wob,ky=1560-230*k,fx=540+s*(190+20*cl(k))-wob*.3,fy=1880-130*Math.max(0,k);
   const leg=(w,c)=>{line(w,c,()=>{x.moveTo(540+s*165,1330);x.lineTo(kx,ky);x.lineTo(fx,fy)})};leg(140,INK);leg(106,SK);
   // sock and shoe
   const sk=u?-arc(u)*760:0;x.save();x.translate(0,sk);if(u){x.translate(fx,fy-60);x.rotate(s*u*9);x.translate(-fx,-fy+60)}line(136,INK,()=>{x.moveTo(mix(kx,fx,.6),mix(ky,fy,.6));x.lineTo(fx,fy)});line(104,'#fff',()=>{x.moveTo(mix(kx,fx,.6),mix(ky,fy,.6));x.lineTo(fx,fy)});for(const q of[.62,.76])line(18,s<0?BLUE:RED,()=>{x.moveTo(mix(kx,fx,q)-46,mix(ky,fy,q));x.lineTo(mix(kx,fx,q)+46,mix(ky,fy,q))});x.restore();
   ell(fx+s*22,fy+52,96,46,s<0?BLUE:RED,18);line(9,'#fff',()=>{x.moveTo(fx-30,fy+34);x.lineTo(fx+30,fy+34)});
   // the knee has a face
   ell(kx,ky,82,80,SK,16);const[gx,gy]=u?[0,1]:gaze(b);for(const e of[-1,1])eye(kx+e*28,ky-14,21,20,gx,gy,{w:8,p:9,blink:cl(X)});if(k>.3||u)ell(kx,ky+32,17,16,INK);else line(9,INK,()=>{x.moveTo(kx-18,ky+32);x.quadraticCurveTo(kx,ky+40-20*cl(X),kx+18,ky+32)});
   if(s>0)at(kx+34,ky-56,.5,1,()=>{rr(-34,-13,68,26,13);out(8,'#FFD9B8');x.fillStyle=SH;x.fillRect(-10,-9,20,18)})}
  // shorts
  path('#4B2E83',18,()=>{x.moveTo(300,1185);x.lineTo(780,1185);x.lineTo(836,1440-120*Math.max(0,A.R));x.lineTo(580,1470-60*Math.max(0,A.R));x.lineTo(540,1360);x.lineTo(500,1470-60*Math.max(0,A.L));x.lineTo(244,1440-120*Math.max(0,A.L))});rr(292,1172,496,50,14);out(14,GOLD);for(const[p,q]of[[360,1290],[450,1370],[640,1290],[710,1370],[560,1270]])at(p,q,.4,1,()=>{for(let i=0;i<5;i++)ell(Math.cos(i*1.257)*13,Math.sin(i*1.257)*13,9,9,PINK);ell(0,0,6,6,'#fff')});
  if(cl(X)>.5)for(let i=0;i<8;i++){const a=i*.785;line(11,GOLD,()=>{x.moveTo(540+Math.cos(a)*50,1560+Math.sin(a)*50);x.lineTo(540+Math.cos(a)*(80+30*X),1560+Math.sin(a)*(80+30*X))})}}}}
// ---------------------------------------------------------------- LIPS: an alien influencer in wax lips and enormous sunglasses
{const SK='#C9B2FF',SH='#9A80DB';
function mouth(cx,cy,P,L,R,z,col,dk){const w=(190-62*P)*z,h=(44+20*P)*z,l=62*L*z,r=62*R*z;path(col,18,()=>{x.moveTo(cx-w-L*26,cy-l);x.bezierCurveTo(cx-w*.6,cy-h*1.5-l*.5,cx-w*.25,cy-h*1.7,cx,cy-h*.95);x.bezierCurveTo(cx+w*.25,cy-h*1.7,cx+w*.6,cy-h*1.5-r*.5,cx+w+R*26,cy-r);x.bezierCurveTo(cx+w*.7,cy+h*1.7-r*.3,cx-w*.7,cy+h*1.7-l*.3,cx-w-L*26,cy-l)});
  line(11*z,dk,()=>{x.moveTo(cx-w*.92-L*22,cy-l*.95);x.quadraticCurveTo(cx-w*.4,cy+8,cx,cy+4);x.quadraticCurveTo(cx+w*.4,cy+8,cx+w*.92+R*22,cy-r*.95)});x.globalAlpha=.65;ell(cx-w*.35,cy+h*.62,w*.2,h*.14,'#fff',0,.15);ell(cx+w*.3,cy-h*.78,w*.13,h*.1,'#fff',0,.3);x.globalAlpha=1}
CAST.lips={part:'LIPS',bg:['#FFD84F','#FFD84F','#FF9F7A','#8ED6FF'],hit:1170,seps:[400,680],end:['POUT OR','SMIRK?'],
 heads:[['POUT.','give it everything'],['NOW SMIRK.','one corner at a time'],['HOLD THE POSE.','wait for the photo'],['PAPARAZZI.','every angle, right now']],
 lanes:{L:{x:120,w:280,col:BLUE,label:_=>'SMIRK'},X:{x:400,w:280,col:'#E0287D',label:_=>'POUT',front:1},R:{x:680,w:280,col:RED,label:_=>'SMIRK'}},
 draw(b,lv){const L=act(b,'L'),R=act(b,'R'),P=act(b,'X'),u=fly(b);x.translate(0,land(b));for(const s of[-1,1])for(let i=0;i<7;i++)ell(540+s*(300+Math.sin(i*2)*22),1080+i*120,92,86,'#1FA588',16);ell(540,1010,330,160,'#1FA588',18);
  path(SK,18,()=>{x.moveTo(250,1150);x.bezierCurveTo(250,960,830,960,830,1150);x.lineTo(815,1500);x.bezierCurveTo(790,1720,660,1850,540,1850);x.bezierCurveTo(420,1850,290,1720,265,1500)});path('#1FA588',14,()=>{x.moveTo(250,1140);x.bezierCurveTo(270,900,810,900,830,1140);x.quadraticCurveTo(680,1010,540,1010);x.quadraticCurveTo(400,1010,250,1140)});
  // glasses reflect what is coming
  const[gx,gy]=gaze(b);for(const s of[-1,1]){x.beginPath();x.roundRect(540+s*140-122,1150,244,190,[40,40,92,92]);out(20,'#2A2140');x.save();x.clip();const o=540+s*140+gx*60,yy=1245-gy*60;for(const[l,q]of[['L',-1],['X',0],['R',1]]){const a=Math.max(0,act(b,l));x.globalAlpha=.25+.75*a;rr(540+s*140+q*66-26,1236-20*a,52,34+20*a,8);x.fillStyle=EP.lanes[l].col;x.fill()}x.globalAlpha=.35;x.fillStyle='#fff';x.beginPath();x.moveTo(540+s*140-100,1340);x.lineTo(540+s*140-20,1150);x.lineTo(540+s*140+16,1150);x.lineTo(540+s*140-64,1340);x.fill();x.restore();x.beginPath();x.roundRect(540+s*140-122,1150,244,190,[40,40,92,92]);x.lineWidth=9;x.strokeStyle=GOLD;x.stroke()}
  line(18,INK,()=>{x.moveTo(520,1190);x.quadraticCurveTo(540,1176,560,1190)});line(12,SH,()=>{x.moveTo(500,1430);x.quadraticCurveTo(540,1465,580,1430)});for(const s of[-1,1]){line(16,INK,()=>{x.moveTo(540+s*120,900);x.quadraticCurveTo(540+s*150,820,540+s*210,800+Math.sin(b*Math.PI+s)*10)});ell(540+s*214,794+Math.sin(b*Math.PI+s)*10,30,30,s<0?BLUE:RED,14)}
  if(u){line(12,INK,()=>{x.moveTo(500,1610);x.quadraticCurveTo(540,1600+Math.sin(b*9)*8,580,1610)});at(540+Math.sin(u*7)*210*arc(u),1600-arc(u)*900,Math.sin(u*14)*.6,1,()=>mouth(0,0,.5+.5*Math.sin(b*12),0,0,1,'#F0337F','#A8124F'))}else mouth(540,1600,P,L,R,1,'#F0337F','#A8124F');
  if(lv===4&&!u){const f=Math.max(0,1-((b*2)%2)*3)*.0;x.globalAlpha=f}},
 over(b){if(b>59.95&&b<60.35){x.globalAlpha=.55*(1-(b-59.95)/.4);x.fillStyle='#fff';x.fillRect(X0,TOP,BW,1500)}}}}
// ---------------------------------------------------------------- THUMBS: wrestling
{const SK='#EDAE86',SH='#C67B51';
CAST.thumbs={part:'THUMBS',bg:['#FFCB3D','#FFCB3D','#FF9A8B','#86D7F5'],hit:1190,seps:[540],end:['WHO WINS,','LEFT OR RIGHT?'],
 heads:[['BOTH THUMBS.','up, then down'],['TAKE TURNS.','one goes, one waits'],['OPPOSITES.','one up, one down'],['FINAL ROUND.','no biting']],
 lanes:{L:{x:120,w:420,col:BLUE,label:t=>t.k==='u'?'UP':'DOWN'},R:{x:540,w:420,col:RED,label:t=>t.k==='u'?'UP':'DOWN'}},
 draw(b,lv){const u=fly(b);path('#C9D2E6',18,()=>{x.moveTo(60,2000);x.lineTo(120,1800);x.lineTo(960,1800);x.lineTo(1020,2000)});for(const[y,k]of[[1660,RED],[1730,'#fff'],[1800,BLUE]]){x.fillStyle=INK;x.fillRect(X0,y-5,BW,24);x.fillStyle=k;x.fillRect(X0,y,BW,14)}
  for(const[s,h]of[[-1,'L'],[1,'R']]){let a=0,k=1,z=0;for(const o of S.tiles)if(o.lane===h&&o.b-.18<=b){a=z;z=o.k==='u'?0:1;k=(b-o.b+.18)/.2}if(b>62.6){a=z;z=0;k=(b-62.6)/.3}const q=k<1?mix(a,z,ss(k)):z+(z-a)*.09*Math.exp(-(k-1)*2)*Math.sin((k-1)*5),hit=Math.max(0,act(b,h));
   x.save();x.translate(540+s*210,1480-26*hit);const ang=u?s*u*Math.PI*6:s*q*Math.PI*.97;const col=s<0?BLUE:RED,ac=s<0?GOLD:'#fff';const front=Math.abs(q)>.3&&!u,thumb=()=>{x.save();x.rotate(ang);
   rr(-78,-300,156,360,78);out(18,SK);x.save();x.clip();x.fillStyle=col;x.fillRect(-90,-310,180,200);path(ac,0,()=>{x.moveTo(-90,-110);for(let i=0;i<7;i++)x.lineTo(-90+i*30,i%2?-150:-110);x.lineTo(90,-96);x.lineTo(-90,-96)});path(ac,0,()=>{x.moveTo(0,-310);x.lineTo(-26,-262);x.lineTo(0,-236);x.lineTo(26,-262)});x.restore();rr(-78,-300,156,360,78);x.lineWidth=18;x.strokeStyle=INK;x.stroke();
   for(const e of[-1,1]){ell(e*32,-196,31,29,ac,8);const[gx,gy]=u?[Math.cos(b*20),Math.sin(b*20)]:gaze(b);const f=Math.abs(q)>.5?-1:1;eye(e*32,-196,20,18,gx*f,gy*f,{w:7,p:9})}line(10,INK,()=>{const m=hit>.3?14:0;x.moveTo(-26,-138);x.quadraticCurveTo(0,-138+m,26,-138)});x.restore();};if(!front)thumb();
   // fist
   path(col,18,()=>{x.moveTo(-84,130);x.lineTo(-96,560);x.lineTo(96,560);x.lineTo(84,130)});rr(-122,-46,244,214,66);out(18,SK);for(let i=0;i<4;i++){rr(s>0?-126:-6,-40+i*50,132,54,27);out(12,SK)}line(8,SH,()=>{x.moveTo(-s*40,-10);x.lineTo(-s*70,20)});rr(-104,168,208,44,14);out(14,ac);if(front)thumb();x.restore()}}}}
// ---------------------------------------------------------------- ELBOWS: a man in a chicken suit, regretting it
{CAST.elbows={part:'ELBOWS',bg:['#FF9F6B','#FF9F6B','#95DCF7','#D8A8FF'],hit:1230,seps:[400,680],end:['WHO LAID','THAT EGG?'],
 heads:[['FLAP.','both elbows out'],['ONE WING.','then the other one'],['HOLD THE FLAP.','elbows high'],['NOW BAWK.','out loud. yes, really']],
 lanes:{L:{x:120,w:280,col:BLUE,label:_=>'FLAP'},X:{x:400,w:280,col:'#E89A00',label:_=>'BAWK!',front:1},R:{x:680,w:280,col:RED,label:_=>'FLAP'}},
 draw(b,lv){const L=act(b,'L'),R=act(b,'R'),X=Math.max(0,act(b,'X')),u=fly(b),j=arc(u),W='#fff',S2='#D9DCEA';if(u>.25||b>60.9&&b<63.4){const q=cl((b-60.9)/.3)*(1-cl((b-63.1)/.25));ell(540,1846,70*q,88*q,'#FFE9C9',16*q);ell(520,1810,12*q,18*q,'#fff')}
  x.translate(0,-j*330+Math.sin(b*Math.PI*2)*4+land(b));for(const s of[-1,1]){line(34,INK,()=>{x.moveTo(540+s*80,1760);x.lineTo(540+s*90,1880)});line(16,GOLD,()=>{x.moveTo(540+s*80,1760);x.lineTo(540+s*90,1880)});for(const q of[-50,0,50])line(16,GOLD,()=>{x.moveTo(540+s*90,1880);x.lineTo(540+s*90+q,1915)})}
  for(const[s,k]of[[-1,L],[1,R]]){const p=u?Math.sin(b*24)*.7+.4:k;x.save();x.translate(540+s*190,1440);x.scale(s,1);x.rotate(.95-1.25*p);path(W,18,()=>{x.moveTo(-40,-60);x.bezierCurveTo(80,-120,200,-80,250,-10);x.quadraticCurveTo(262,40,216,34);x.quadraticCurveTo(212,84,160,70);x.quadraticCurveTo(140,112,90,88);x.quadraticCurveTo(20,110,-40,60)});line(9,S2,()=>{x.moveTo(60,-20);x.quadraticCurveTo(130,-30,180,0);x.moveTo(50,26);x.quadraticCurveTo(100,20,140,36)});x.restore()}
  path(W,18,()=>{x.moveTo(540,1300);x.bezierCurveTo(860,1300,830,1800,540,1800);x.bezierCurveTo(250,1800,220,1300,540,1300)});for(const[p,q]of[[450,1560],[540,1600],[630,1560],[495,1660],[585,1660]])line(10,S2,()=>x.arc(p,q,28,.4,Math.PI-.4));
  // hood, comb and the face inside
  for(const[p,q,r]of[[480,980,42],[540,950,52],[600,980,42]])ell(p,q,r,r,RED,16);ell(540,1180,190,212,W,18);ell(540,1210,128,136,'#C88A5E',14);for(const s of[-1,1])ell(540+s*96,1052,26,28,INK);for(const s of[-1,1])ell(540+s*88,1044,9,9,'#fff');path(GOLD,14,()=>{x.moveTo(478,1088);x.quadraticCurveTo(540,1020,602,1088);x.lineTo(540,1140)});
  const[gx,gy]=u?[0,-1]:gaze(b);for(const s of[-1,1]){eye(540+s*50,1196,34,28+8*X,gx,gy,{w:11,p:13,lid:.42*(1-X)*(u?0:1),lidc:'#8F5A36'});line(11,'#3A2418',()=>{x.moveTo(540+s*20,1158-8*X);x.lineTo(540+s*78,1150-16*X)})}ell(540,1232,18,14,'#8F5A36');
  const m=u?1:X;if(m>.1){ell(540,1288,34,10+30*m,INK);ell(540,1300+12*m,20,10*m,PINK)}else line(10,INK,()=>{x.moveTo(506,1288);x.quadraticCurveTo(540,1276,574,1288)})}}}

// ---------------------------------------------------------------- HANDS: rock paper scissors, one shape per hand
{const SHAPE={r:[0,0,0,0,0],p:[1,1,1,1,1],s:[0,1,1,0,0]},NAME={r:'ROCK',p:'PAPER',s:'SCISSORS'};
function pose(b,h){let a=SHAPE.p,k=1,z=SHAPE.p;for(const o of S.tiles)if(o.lane===h&&o.b-.16<=b){a=z;z=SHAPE[o.k];k=ss((b-o.b+.16)/.16)}return z.map((v,i)=>mix(a[i],v,k))}
function hand(s,e,lift,skin,shade,cuff,nail){const up=Math.max(e[1],e[2],e[3],e[4]);x.save();x.translate(540+s*215,1450-lift*60-(1-up)*110);x.scale(s*1.12,1.12);
  path(cuff,18,()=>{x.moveTo(-92,250);x.lineTo(-104,900);x.lineTo(104,900);x.lineTo(92,250)});
  const F=[null,[-84,210,31],[-29,242,33],[28,226,32],[82,172,28]];
  const V=ss((e[1]*e[2]*(1-Math.max(e[3],e[4]))-.3)/.6),W=.27*V;for(const i of[4,3,2,1]){const[X,l,r]=F[i],q=mix(46,l,e[i])-(i===2?16*V:0);x.save();x.translate(X,20);x.rotate(i===1?-W:i===2?W:0);rr(-r,-q-20,r*2,q+90,r);out(18,skin);if(nail&&e[i]>.4)ell(0,-q+6,r*.6,20,nail,6);x.restore()}
  rr(-122,-22,240,300,64);out(18,skin);for(let i=1;i<5;i++){const[X,l,r]=F[i],q=mix(46,l,e[i]);if(V<.05||i>2){rr(X-r,-q,r*2,q+60,r);x.fillStyle=skin;x.fill()}if(e[i]<.6){x.globalAlpha=1-e[i];ell(X,-8,r*.62,13,shade);x.globalAlpha=1}else if(V<.05)line(6,shade,()=>{x.moveTo(X-13,-q*.55);x.lineTo(X+13,-q*.55)});if(nail&&e[i]>.4&&V<.05)ell(X,-q+26,r*.6,20,nail,6)}
  for(let i=1;i<4;i++)if(V<.05||i===3)line(9,INK,()=>{const X=(F[i][0]+F[i+1][0])/2;x.moveTo(X,-Math.min(mix(46,F[i][1],e[i]),mix(46,F[i+1][1],e[i+1]))+30);x.lineTo(X,14)});
  const th=mix(1.15,-.75,e[0]);x.save();x.translate(-88,170);x.rotate(th);rr(-33,-150,66,180,33);out(16,skin);if(nail)ell(0,-122,19,20,nail,6);x.restore();x.fillStyle=skin;rr(-108,120,90,110,40);x.fill();
  path(shade,16,()=>{x.moveTo(-112,262);x.quadraticCurveTo(0,292,112,262);x.lineTo(118,330);x.quadraticCurveTo(0,362,-118,330)});x.restore()}
CAST.hands={part:'HANDS',bg:['#FF8A73','#FF8A73','#5FD3F3','#B9A2FF'],hit:1200,seps:[540],end:['WHICH HAND','WON?'],
 heads:[['BOTH THE SAME.','rock, paper, scissors'],['TAKE TURNS.','one hand, then the other'],['NOW DIFFERENT.','two hands, two shapes'],['CHAOS.','do not let them copy each other']],
 lanes:{L:{x:120,w:420,col:BLUE,label:t=>NAME[t.k]},R:{x:540,w:420,col:RED,label:t=>NAME[t.k]}},
 draw(b){const u=fly(b);for(const[s,h]of[[-1,'L'],[1,'R']]){const e=pose(b,h),l=act(b,h);
   if(u){hand(s,[1,1,1,1,1].map((v,i)=>v*(.75+.25*Math.sin(b*14+i))),0,'#F2B48C','#D98B5F','#F2B48C',RED);const g=arc(u);x.save();x.translate(540+s*215,1500-g*760);x.rotate(s*u*Math.PI*2);x.translate(-540-s*215,-1500);
     x.beginPath();x.rect(0,900,1080,960);x.clip();hand(s,e,0,GOLD,'#E0A000',GOLD);x.restore()}
   else hand(s,e,l,GOLD,'#E0A000',h==='L'?BLUE:RED)}}}}
// ---------------------------------------------------------------- EARS: he can flap them, you cannot
{const SK='#F7C59F',SH='#DE9468';
function head(b,lv,L,R,X,u){const wob=Math.sin(b*Math.PI)*4;
  for(const[s,k]of[[-1,L],[1,R]]){const p=u?Math.sin(b*22)*.8+.3:k;x.save();x.translate(540+s*178,1330);x.rotate(s*(.12-.62*p));x.scale(s*(.86+.38*Math.max(-.2,p)),.92+.2*Math.max(-.2,p));
    path(SK,18,()=>{x.moveTo(-10,-70);x.bezierCurveTo(60,-190,250,-170,236,-20);x.bezierCurveTo(226,90,110,150,-10,90)});path(SH,0,()=>{x.moveTo(40,-50);x.bezierCurveTo(90,-120,196,-110,184,-20);x.bezierCurveTo(176,50,110,90,50,50)});
    line(9,INK,()=>{x.moveTo(60,-40);x.bezierCurveTo(110,-90,160,-60,140,-10)});x.fillStyle=s<0?BLUE:RED;x.beginPath();x.arc(120,86,20,0,7);out(10,s<0?BLUE:RED);x.restore()}
  path(SK,18,()=>{x.moveTo(352,1180);x.bezierCurveTo(352,1000,728,1000,728,1180);x.lineTo(722,1440);x.bezierCurveTo(716,1590,640,1650,540,1650);x.bezierCurveTo(440,1650,364,1590,358,1440)});
  path('#7A3E1D',18,()=>{x.moveTo(330,1250);x.bezierCurveTo(300,930,780,930,750,1250);x.quadraticCurveTo(540,1200,330,1250)});for(const q of[-120,-40,40,120])line(7,'#56280F',()=>{x.moveTo(540+q,1212);x.quadraticCurveTo(540+q*.9,1110,540+q*.6,1050)});
  const[gx,gy]=u?[0,-1]:gaze(b),w=cl(Math.max(L,R)*.5+(u?1:0));for(const s of[-1,1]){eye(540+s*88,1345,56,44+16*w,gx,gy,{lid:.32*(1-w),lidc:SH});for(const[i,j]of[[0,0],[30,16],[-28,20]])ell(540+s*(120+i*.6),1430+j,6,6,SH)}
  ell(540,1420,30,22,SH);const m=u?1:cl(X);if(m>.15){path('#fff',14,()=>{x.moveTo(540-100*m,1500);x.quadraticCurveTo(540,1530,540+100*m,1500);x.quadraticCurveTo(540+80*m,1500+100*m,540,1505+96*m);x.quadraticCurveTo(540-80*m,1500+100*m,540-100*m,1500)});for(const q of[-50,0,50])line(6,INK,()=>{x.moveTo(540+q*m,1512);x.lineTo(540+q*m,1500+76*m)})}
  else line(14,INK,()=>{const t=(cl(R)-cl(L))*12;x.moveTo(480,1525+t);x.quadraticCurveTo(540,1518,600,1525-t)});if(lv===4&&!u){sweat(410,1240,b,0);sweat(670,1240,b,.5)}}
CAST.ears={part:'EARS',bg:['#FFD54A','#FFD54A','#FF9EC4','#7FDCA0'],hit:1220,seps:[400,680],end:['CAN YOU','WIGGLE THEM?'],
 heads:[['BOTH EARS.','wiggle them. no hands'],['ONE EAR.','sorry in advance'],['HOLD THEM OUT.','keep them wiggled'],['NOW SMILE TOO.','on the green tile']],
 lanes:{L:{x:120,w:280,col:BLUE,label:_=>'LEFT'},R:{x:680,w:280,col:RED,label:_=>'RIGHT'},X:{x:400,w:280,col:GREEN,label:_=>'SMILE',front:1}},
 draw(b,lv){const L=act(b,'L'),R=act(b,'R'),X=act(b,'X'),u=fly(b);path('#3E63DD',18,()=>{x.moveTo(90,1990);x.bezierCurveTo(130,1800,330,1760,450,1730);x.lineTo(630,1730);x.bezierCurveTo(750,1760,950,1800,990,1990)});
  path(SH,18,()=>{x.moveTo(468,u?1700:1600);x.lineTo(462,1740);x.quadraticCurveTo(540,1800,618,1740);x.lineTo(612,u?1700:1600)});if(u)ell(540,1704,74,16,'#B5633B',12);
  x.translate(Math.sin(u*9)*40*arc(u),land(b)-arc(u)*520);x.translate(540,1330);x.rotate(Math.sin(u*12)*.1*arc(u));x.translate(-540,-1330);head(b,lv,L,R,X,u)}}}
// ---------------------------------------------------------------- NOSE: enormous, wearing a party hat
{const SK='#EFA27F',SH='#C96F4E',LI='#FFC9AE';
CAST.nose={part:'NOSE',bg:['#7FD6FF','#7FD6FF','#FFB84D','#A8E06C'],hit:1210,seps:[400,680],end:['BLESS YOU.','WHICH NOSTRIL?'],
 heads:[['FLARE IT.','both nostrils, big as you can'],['NOW SCRUNCH.','like something smells bad'],['HOLD THAT FACE.','people are watching'],['ONE NOSTRIL.','good luck with this one']],
 lanes:{L:{x:120,w:280,col:BLUE,label:_=>'FLARE'},R:{x:680,w:280,col:RED,label:_=>'FLARE'},X:{x:400,w:280,col:INK,label:_=>'SCRUNCH',size:44,front:1}},
 draw(b,lv){const L=act(b,'L'),R=act(b,'R'),X=cl(act(b,'X'),-.2),u=fly(b),wind=b>58&&b<60.1?ss((b-58)/2)*Math.max(0,1):0,sn=u?Math.exp(-u*5):0,[gx,gy]=gaze(b);
  x.translate(Math.sin(b*50)*7*wind,land(b)+Math.sin(b*Math.PI)*4);
  path(SK,18,()=>{x.moveTo(150,1990);x.bezierCurveTo(60,1500,140,1010,540,1000);x.bezierCurveTo(940,1010,1020,1500,930,1990)});
  // hat
  const hu=u?arc(u):0;x.save();x.translate(540+Math.sin(u*8)*90*hu,1010-hu*330);x.rotate(u*Math.PI*4);path('#C04BE0',16,()=>{x.moveTo(-112,10);x.lineTo(0,-250);x.lineTo(112,10);x.quadraticCurveTo(0,46,-112,10)});for(const[p,q,k]of[[-50,-20,GOLD],[20,-70,'#fff'],[-10,-140,GOLD],[52,-6,'#fff']])ell(p,q,15,15,k,7);for(let i=0;i<8;i++)ell(Math.cos(i/8*6.28)*26,-256+Math.sin(i/8*6.28)*26,16,16,i%2?GOLD:'#fff',8);x.restore();
  // eyes squeeze shut on a scrunch
  const sq=Math.max(X,wind,sn);for(const s of[-1,1]){eye(540+s*225,1230+20*X,72,58,gx,gy,{blink:cl(sq*1.1),lid:.25,lidc:SH});line(20,'#5B2A16',()=>{x.moveTo(540+s*150,1130+34*sq);x.quadraticCurveTo(540+s*230,1092+20*sq,540+s*310,1138)})}
  // the nose
  const oy=-46*X-30*wind+30*sn,wd=1+.05*Math.max(L,R)+.35*sn;x.save();x.translate(540,oy);const l=Math.max(L,wind,sn*1.6),r=Math.max(R,wind,sn*1.6);
  path(SK,18,()=>{x.moveTo(-62,1190);x.bezierCurveTo(-80,1330,-150,1400,-196-46*l,1500);x.bezierCurveTo(-262-60*l,1590,-190-20*l,1660,-104,1640);x.bezierCurveTo(-60,1690,60,1690,104,1640);x.bezierCurveTo(190+20*r,1660,262+60*r,1590,196+46*r,1500);x.bezierCurveTo(150,1400,80,1330,62,1190)});
  x.fillStyle=SK;x.fillRect(-52,1176,104,40);ell(-34,1440,34,62,LI,0,.2);for(const[s,k]of[[-1,l],[1,r]]){ell(s*(112+22*k),1604-8*k,46+26*Math.max(-.4,k),26+30*Math.max(-.4,k),INK,0,s*.25);for(const q of[-1,0,1])line(5,'#5B2A16',()=>{x.moveTo(s*(112+22*k)+q*16,1620+16*k);x.lineTo(s*(112+22*k)+q*24,1652+22*k)})}
  if(X>.05){x.globalAlpha=cl(X);for(const q of[0,1,2])line(10,SH,()=>{x.moveTo(-60-q*6,1240+q*44);x.quadraticCurveTo(0,1216+q*44,60+q*6,1240+q*44)});for(const s of[-1,1])line(9,SH,()=>{x.moveTo(s*120,1360);x.lineTo(s*170,1320)});x.globalAlpha=1}x.restore();
  line(15,INK,()=>{const o=30*X;x.moveTo(430,1790-o*.3);x.quadraticCurveTo(540,1760-o,650,1790-o*.3)})},
 over(b){if(b>60&&b<63.2){const d=(b-60)*B;for(let i=0;i<70;i++){const a=-Math.PI*(-.1+1.2*rnd(i)),v=500+1300*rnd(i+.4),px=540+Math.cos(a)*v*d*.8,py=1600+Math.sin(a)*v*d*1.25+700*d*d;shard(px,py,20+16*rnd(i+.8),d*9*(rnd(i+.2)-.5)+i,[BLUE,RED,GOLD,GREEN,PINK][i%5])}}}}}
// ---------------------------------------------------------------- EYES: the portrait that watches back
{const SK='#A9CDB4',SH='#6F9C82';
CAST.eyes={part:'EYES',bg:['#C7A3FF','#C7A3FF','#FF9270','#6FD9D2'],hit:1130,seps:[330,540,750],end:['WHO SAW THE','PAINTING MOVE?'],
 heads:[['LEFT. RIGHT.','eyes only, keep your head still'],['UP. DOWN.','head still. we can tell'],['HOLD THE STARE.','do not look away'],['FULL CIRCLE.','round and round and round']],
 lanes:{L:{x:120,w:210,col:BLUE,label:_=>'LEFT'},U:{x:330,w:210,col:'#E89A00',label:_=>'UP'},D:{x:540,w:210,col:INK,label:_=>'DOWN'},R:{x:750,w:210,col:RED,label:_=>'RIGHT'}},
 draw(b,lv){const g=l=>Math.max(0,act(b,l)),u=fly(b);const gx=g('R')-g('L'),gy=g('U')-g('D');x.translate(540,1560);x.rotate(Math.sin((b-60)*14)*.05*(u?1-u:0));x.translate(-540,-1560+land(b));
  rr(150,1130,780,1000,20);out(18,'#C98A1B');rr(172,1152,736,1000,14);out(0,GOLD);for(let i=0;i<13;i++)ell(180+i*60,1164,17,13,'#E0A000',6);rr(214,1200,652,900,10);out(16,'#5A2333');
  x.save();x.clip();for(let i=0;i<6;i++){x.globalAlpha=.25;x.fillStyle='#2F0F1B';x.fillRect(214+i*120,1200,50,900)}x.globalAlpha=1;
  path('#2B1C54',18,()=>{x.moveTo(200,2000);x.bezierCurveTo(240,1810,420,1790,540,1790);x.bezierCurveTo(660,1790,840,1810,880,2000)});
  // ruff collar
  for(let i=0;i<13;i++){const a=Math.PI*(i/12);ell(540-Math.cos(a)*222,1735+Math.sin(a)*70,42,48,i%2?'#fff':'#DDE3F2',12)}
  ell(540,1330,196,150,'#D8472B',18);for(const s of[-1,1])for(let i=0;i<3;i++)ell(540+s*(186+i*6),1340+i*62,42,40,'#D8472B',14);
  path(SK,18,()=>{x.moveTo(382,1400);x.bezierCurveTo(380,1240,700,1240,698,1400);x.bezierCurveTo(700,1610,640,1720,540,1720);x.bezierCurveTo(440,1720,380,1610,382,1400)});
  path(GOLD,16,()=>{x.moveTo(420,1290);x.lineTo(396,1210);x.lineTo(470,1246);x.lineTo(540,1190);x.lineTo(610,1246);x.lineTo(684,1210);x.lineTo(660,1290);x.quadraticCurveTo(540,1262,420,1290)});ell(540,1250,13,13,RED,7);
  for(const s of[-1,1]){const X=540+s*76,Y=1440;if(u){ell(X,Y,56,46,INK,14)}else eye(X,Y,58,48,gx,gy,{p:23,lid:.16*(1-Math.max(0,gy)),lidc:SH});line(9,'#8E2A16',()=>{x.moveTo(X-50,1366);x.quadraticCurveTo(X,1340-12*gy,X+50,1366)});x.globalAlpha=.5;ell(540+s*106,1540,30,20,'#E07A7A');x.globalAlpha=1}
  line(10,SH,()=>{x.moveTo(552,1460);x.quadraticCurveTo(582,1550,540,1556)});if(u)ell(540,1628,24,30,INK);else{path('#A8203A',10,()=>{x.moveTo(500,1622);x.quadraticCurveTo(525,1600,540,1612);x.quadraticCurveTo(555,1600,580,1622);x.quadraticCurveTo(540,1650,500,1622)})}
  ell(598,1600,7,7,INK);x.globalAlpha=.3;line(4,INK,()=>{x.moveTo(420,1500);x.lineTo(446,1540);x.lineTo(436,1580);x.moveTo(660,1330);x.lineTo(640,1360);x.lineTo(652,1390)});x.globalAlpha=1;x.restore();
  rr(410,1880,260,60,8);out(12,'#C98A1B')},
 over(b){const u=fly(b);if(u)for(const s of[-1,1]){const v=(u*3)%1,h=[700,420,170][Math.floor(u*3)],X=540+s*(76+Math.sin(u*Math.PI)*170);at(X,1440-arc(v)*h,s*u*12,1,()=>{ell(0,0,56,56,'#fff',14);ell(16,-6,25,25,INK);ell(8,-14,8,8,'#fff');line(5,RED,()=>{x.moveTo(-44,10);x.lineTo(-24,4);x.lineTo(-14,14)})})}}}}

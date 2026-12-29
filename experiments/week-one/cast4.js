// ---------------------------------------------------------------- JAW: a skeleton with nothing to hide
{const BN='#FFF6E0',BS='#D9C9A3';
CAST.jaw={part:'JAW',bg:['#C38BFF','#C38BFF','#FFB13D','#7DE39A'],hit:1010,seps:[400,680],end:['DID YOUR','JAW CLICK?'],
 heads:[['CHOMP.','open wide, then bite'],['SIDE TO SIDE.','just the bottom half'],['HOLD IT OPEN.','like you are at the dentist'],['CHATTER.','as if it is freezing']],
 lanes:{L:{x:120,w:280,col:BLUE,label:_=>'LEFT'},X:{x:400,w:280,col:INK,label:_=>'CHOMP',front:1},R:{x:680,w:280,col:RED,label:_=>'RIGHT'}},
 draw(b,lv){const X=Math.max(0,act(b,'X')),L=act(b,'L'),R=act(b,'R'),u=fly(b),g=arc(u),jx=(R-L)*92,jy=150*X;x.translate(0,land(b));
  for(let i=0;i<3;i++){const Y=1770+i*70;ell(540,Y,62,30,BN,14);for(const s of[-1,1])if(i)line(12,INK,()=>{x.moveTo(540+s*70,Y);x.quadraticCurveTo(540+s*300,Y-40,540+s*330,Y+80)})}
  path(RED,16,()=>{x.moveTo(540,1800);x.lineTo(430,1750);x.lineTo(430,1856)});path(RED,16,()=>{x.moveTo(540,1800);x.lineTo(650,1750);x.lineTo(650,1856)});ell(540,1802,30,30,RED,14);
  // lower jaw: falls off at the end, and has to be caught
  const drop=u?(u<.55?ss(u/.55)*210:210*(1-ss((u-.55)/.35))):0;at(540+jx+Math.sin(u*30)*20*g,1400+jy+drop,(R-L)*.09+Math.sin(u*9)*.3*g,1,()=>{if(!u)path('#5A1730',0,()=>{x.moveTo(-170,-40-jy-drop);x.lineTo(170,-40-jy-drop);x.lineTo(150,70);x.lineTo(-150,70)});
   path(BN,18,()=>{x.moveTo(-230,-130);x.lineTo(-178,-120);x.lineTo(-160,30);x.lineTo(160,30);x.lineTo(178,-120);x.lineTo(230,-130);x.bezierCurveTo(230,60,180,190,90,206);x.lineTo(-90,206);x.bezierCurveTo(-180,190,-230,60,-230,-130)});for(let i=0;i<6;i++){rr(-150+i*50,-24,50,70,14);out(11,i===4?GOLD:'#fff')}line(8,BS,()=>{x.moveTo(-60,150);x.quadraticCurveTo(0,170,60,150)})});
  at(540,1240-g*70,(L-R)*.03,1,()=>{path(BN,18,()=>{x.moveTo(-290,-40);x.bezierCurveTo(-300,-310,300,-310,290,-40);x.bezierCurveTo(290,40,250,60,236,100);x.lineTo(150,130);x.lineTo(-150,130);x.lineTo(-236,100);x.bezierCurveTo(-250,60,-290,40,-290,-40)});for(let i=0;i<6;i++){rr(-150+i*50,96,50,62,14);out(11,'#fff')}
   const[gx,gy]=u?[0,1]:gaze(b);for(const s of[-1,1]){ell(s*118,-40,88,92,INK);const f=7+3*Math.sin(b*12);ell(s*118+gx*34,-40-gy*30,34,34,s<0?'#FFE27A':'#FFE27A');ell(s*118+gx*40,-40-gy*36,13,13,INK);line(16,BS,()=>{x.moveTo(s*50,-152-16*X);x.quadraticCurveTo(s*120,-176-24*X,s*190,-140-10*X)})}path(INK,0,()=>{x.moveTo(0,20);x.lineTo(-30,78);x.lineTo(0,66);x.lineTo(30,78)});
   path('#23203F',16,()=>{x.moveTo(-96,-226);x.lineTo(-86,-330);x.lineTo(86,-330);x.lineTo(96,-226)});rr(-150,-240,300,32,12);out(14,'#23203F');x.fillStyle=PINK;x.fillRect(-88,-268,176,26)});
  if(lv===4&&!u)sweat(840,1130,b,0)}}}
// ---------------------------------------------------------------- WRISTS: flamenco dancer, two fans, no mercy
{const SK='#D9925F',SH='#A9643A';
function fan(X,Y,s,open,rot,col){at(X,Y,rot,1,()=>{const n=9,sp=.12+1.15*open;for(let i=0;i<n;i++){const a0=-Math.PI/2+(i/n-.5)*2*sp,a1=-Math.PI/2+((i+1)/n-.5)*2*sp;path(i%2?'#fff':col,10,()=>{x.moveTo(0,0);x.lineTo(Math.cos(a0)*225,Math.sin(a0)*225);x.quadraticCurveTo(Math.cos((a0+a1)/2)*252,Math.sin((a0+a1)/2)*252,Math.cos(a1)*225,Math.sin(a1)*225)})}ell(0,0,24,24,GOLD,11)})}
CAST.wrists={part:'WRISTS',bg:['#FF7F6E','#FF7F6E','#FFCE4A','#93D8FF'],hit:1080,seps:[540],end:['DRAMATIC','ENOUGH?'],
 heads:[['FLICK.','left wrist, right wrist'],['DOUBLE FLICK.','sharper than that'],['HOLD AND FLUTTER.','tiny fast shakes'],['MAKE IT DRAMATIC.','nobody asked you to stop']],
 lanes:{L:{x:120,w:420,col:BLUE,label:_=>'FLICK',vis:300,side:-1},R:{x:540,w:420,col:RED,label:_=>'FLICK',vis:300,side:1}},
 draw(b,lv){const A={L:act(b,'L'),R:act(b,'R')},u=fly(b),g=arc(u);x.translate(0,land(b));
  path('#C2203A',18,()=>{x.moveTo(420,1500);x.lineTo(660,1500);x.quadraticCurveTo(640,1680,820,2000);x.lineTo(260,2000);x.quadraticCurveTo(440,1680,420,1500)});for(let r=0;r<3;r++)path(r%2?'#C2203A':INK,12,()=>{const y=1760+r*80,w=150+r*62;x.moveTo(540-w,y);for(let i=0;i<8;i++)x.quadraticCurveTo(540-w+(i+.5)*w/4,y+56,540-w+(i+1)*w/4,y);x.lineTo(540+w,y-22);x.lineTo(540-w,y-22)});
  for(const[s,h]of[[-1,'L'],[1,'R']]){const k=A[h],hx=540+s*(272-10*k),hy=1330-24*k-g*60,arm=(w,c)=>line(w,c,()=>{x.moveTo(540+s*96,1540);x.quadraticCurveTo(540+s*330,1600,hx,hy)});arm(92,INK);arm(58,SK);
   const sp=u?1:.12+.88*cl(k,0,1.1);if(!u||u<.0)fan(hx,hy-20,s,sp,s*(.75-.75*k),s<0?BLUE:'#FF4F64');else{const f=ss(u);fan(hx,hy-20-g*520,s,1,s*f*Math.PI*4+s*.75,s<0?BLUE:'#FF4F64')}
   ell(hx,hy,48,46,SK,15);for(const q of[-16,4,24])line(8,SH,()=>{x.moveTo(hx-s*30,hy+q-6);x.lineTo(hx+s*4,hy+q-6)});rr(hx-46,hy+42,92,30,12);out(12,GOLD)}
  path(SK,14,()=>{x.moveTo(500,1400);x.lineTo(494,1520);x.quadraticCurveTo(540,1560,586,1520);x.lineTo(580,1400)});ell(540,1080,74,64,'#1D1330',16);path('#1D1330',16,()=>{x.moveTo(396,1290);x.bezierCurveTo(380,1070,700,1070,684,1290);x.lineTo(640,1380);x.lineTo(440,1380)});
  path(SK,16,()=>{x.moveTo(422,1240);x.bezierCurveTo(430,1130,650,1130,658,1240);x.bezierCurveTo(660,1390,600,1450,540,1450);x.bezierCurveTo(480,1450,420,1390,422,1240)});path('#1D1330',0,()=>{x.moveTo(418,1262);x.quadraticCurveTo(430,1180,540,1166);x.quadraticCurveTo(650,1180,662,1262);x.quadraticCurveTo(690,1110,540,1110);x.quadraticCurveTo(390,1110,418,1262)});
  const[gx,gy]=u?[0,-1]:gaze(b),m=cl(Math.max(A.L,A.R));for(const s of[-1,1]){eye(540+s*54,1286,34,28,gx,gy,{w:11,p:13,lid:.35,lidc:'#6C3FA0'});line(13,'#1D1330',()=>{x.moveTo(540+s*22,1236+6*m);x.quadraticCurveTo(540+s*60,1206-16*m,540+s*98,1236-14*m)});ell(540+s*122,1340,13,26,GOLD,9)}
  line(8,SH,()=>{x.moveTo(534,1316);x.quadraticCurveTo(552,1344,528,1346)});if(m>.4||u)ell(540,1392,24,20,'#C2203A',10);else path('#C2203A',9,()=>{x.moveTo(508,1390);x.quadraticCurveTo(540,1372,572,1390);x.quadraticCurveTo(540,1410,508,1390)});ell(590,1360,6,6,'#1D1330');
  // the rose changes owner
  const rx=u?mix(650,540,ss(u)):b>63.0?mix(540,650,ss((b-63)/.8)):650,ry=u?1150-g*330:1150;for(let i=0;i<5;i++)ell(rx+Math.cos(i*1.257+u*9)*24,ry+Math.sin(i*1.257+u*9)*24,22,22,RED,9);ell(rx,ry,16,16,'#8E1024',7)}}}
// ---------------------------------------------------------------- BREATH: a dragon with one candle to blow out
{const G='#3FC27A',GD='#218A50',BL='#FFE9A8';
CAST.breath={part:'BREATH',bg:['#FF9B54','#FF9B54','#8FD6FF','#F59BE0'],hit:1040,seps:[540],end:['NEED TO','SIT DOWN?'],
 heads:[['PUFF.','short and sharp'],['BREATHE IN FIRST.','in, then puff'],['BIG BREATH.','fill right up'],['DRAGON MODE.','stop if you feel dizzy']],
 lanes:{L:{x:120,w:420,col:BLUE,label:_=>'IN',hold:'IN',vis:300,side:-1},R:{x:540,w:420,col:RED,label:_=>'PUFF',vis:300,side:1}},
 draw(b,lv){const I=Math.max(0,act(b,'L')),P=Math.max(0,act(b,'R')),u=fly(b),g=arc(u);x.translate(0,land(b));
  // how full: ramps across the hold
  let full=0;for(const o of S.tiles)if(o.lane==='L'){const h=o.d||.5;if(b>=o.b&&b<o.b+h+1)full=b<o.b+h?ss((b-o.b)/h)*.6+.4:1-ss((b-o.b-h-.1)/.5)}full=cl(full);if(u)full=u<.35?ss(u/.35)*1.3:1.3*(1-ss((u-.35)/.4));const r=1+.24*full;
  for(const s of[-1,1]){const fl=Math.sin(b*Math.PI)*.12+.5*P+(u?Math.sin(b*20)*.5:0);x.save();x.translate(540+s*200,1540);x.scale(s,1);x.rotate(-fl);path('#FF7A59',18,()=>{x.moveTo(0,0);x.quadraticCurveTo(90,-190,230,-210);x.quadraticCurveTo(200,-130,236,-70);x.quadraticCurveTo(170,-70,176,10);x.quadraticCurveTo(100,-10,0,90)});x.restore()}
  path(G,18,()=>{x.moveTo(540,1460);x.bezierCurveTo(540+330*r,1440,540+330*r,2010,540+220,2010);x.lineTo(320,2010);x.bezierCurveTo(540-330*r,2010,540-330*r,1440,540,1460)});ell(540,1800,178*r,220,BL,14);for(let i=0;i<4;i++)line(8,'#E2BF62',()=>{x.moveTo(540-130*r,1690+i*72);x.quadraticCurveTo(540,1720+i*72,540+130*r,1690+i*72)});
  at(540,1300-g*60,u?Math.sin(u*10)*.1:0,1,()=>{for(const s of[-1,1]){path('#FFF3D0',16,()=>{x.moveTo(s*96,-170);x.quadraticCurveTo(s*120,-290,s*196,-300);x.quadraticCurveTo(s*190,-210,s*176,-140)});path('#FF7A59',16,()=>{x.moveTo(s*200,-60);x.lineTo(s*320,-120);x.lineTo(s*292,-40);x.lineTo(s*330,20);x.lineTo(s*200,40)})}for(let i=-1;i<2;i++)path('#FF7A59',14,()=>{x.moveTo(i*56-36,-190+Math.abs(i)*10);x.lineTo(i*56,-262+Math.abs(i)*22);x.lineTo(i*56+36,-190+Math.abs(i)*10)});
   const ck=60*full;path(G,18,()=>{x.moveTo(-200,-90);x.bezierCurveTo(-190,-250,190,-250,200,-90);x.bezierCurveTo(210+ck,0,240+ck,90,190+ck*.4,150);x.bezierCurveTo(120,220,-120,220,-190-ck*.4,150);x.bezierCurveTo(-240-ck,90,-210-ck,0,-200,-90)});
   const[gx,gy]=u?[0,-1]:gaze(b);for(const s of[-1,1]){eye(s*92,-90,62,58,gx,gy,{p:23,blink:u&&u<.4?1:0,lid:.18*(1-full),lidc:GD});ell(s*52,38,20,15+5*I,GD);line(17,GD,()=>{x.moveTo(s*44,-166-14*full);x.lineTo(s*138,-178-6*full)})}
   if(P>.12&&!u){ell(0,122,40+22*P,34+18*P,INK,12);ell(0,140,24,14,PINK)}else if(full>.1||u)ell(0,122,24,20,INK,12);else{line(13,INK,()=>{x.moveTo(-86,112);x.quadraticCurveTo(0,150,86,112)});for(const s of[-1,1])path('#fff',8,()=>{x.moveTo(s*56-14,124);x.lineTo(s*56+14,120);x.lineTo(s*56,152)})}});
  // flame on the puff, air lines on the way in
  const fire=(X,Y,k,a)=>at(X,Y,a,k,()=>{path('#FF5A2A',14,()=>{x.moveTo(0,0);x.bezierCurveTo(-150,-60,-120,-210,-60,-290);x.quadraticCurveTo(-40,-230,0,-370-30*Math.sin(b*40));x.quadraticCurveTo(40,-230,70,-280);x.bezierCurveTo(130,-200,140,-60,0,0)});path(GOLD,0,()=>{x.moveTo(0,-14);x.bezierCurveTo(-80,-60,-60,-160,0,-240);x.bezierCurveTo(60,-160,80,-60,0,-14)})});
  if(P>.1&&!u)fire(590,1424,.8*P,1.15);if(I>.1)for(let i=0;i<5;i++){const q=(b*1.6+i*.2)%1,a=-2.5+i*.13;x.globalAlpha=Math.sin(q*Math.PI);line(12,BLUE,()=>{const d=mix(420,150,q);x.moveTo(500+Math.cos(a)*d,1410+Math.sin(a)*d);x.lineTo(500+Math.cos(a)*(d+60),1410+Math.sin(a)*(d+60))});x.globalAlpha=1}
  // birthday cake: every puff misses, the last one does not
  const lit=!(b>61.2&&b<62.9);at(250,1850,0,1,()=>{rr(-110,-50,220,120,18);out(16,PINK);for(let i=0;i<4;i++)ell(-78+i*52,-46,28,22,'#fff',9);rr(-15,-140,30,84,8);out(11,BLUE);if(lit)path(GOLD,10,()=>{const w=Math.sin(b*15)*5+P*14;x.moveTo(0,-146);x.quadraticCurveTo(-30,-178,w,-222);x.quadraticCurveTo(30,-178,0,-146)});else for(let i=0;i<4;i++)ell(Math.sin(i+b*4)*16,-170-i*50*cl((b-61.2)*2),13+i*5,13+i*5,'#C9CFDC')});
  if(u>.36&&u<.75){const k=arc((u-.36)/.39);fire(540,1420,1.9*k,0);fire(420,1460,1.3*k,-.35);fire(660,1460,1.3*k,.35)}}}}

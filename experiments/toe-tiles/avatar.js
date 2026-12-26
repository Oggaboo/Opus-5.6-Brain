// node avatar.js OUTDIR : square profile picture, designed for a circular crop
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),out=process.argv[2];
(async()=>{const br=await chromium.launch(),p=await br.newPage();await p.goto('file://'+path.join(__dirname,'scene.html')+'#render');
 for(const v of ['a']){const d=await p.evaluate(async v=>{
  c.width=c.height=1080;await init({bpm:132,beats:72,levels:[],tiles:[]});
  const view=(cx,cy,r)=>{x.setTransform(540/r,0,0,540/r,540-cx*540/r,540-cy*540/r)};
  const tile=(X,Y,w,h,col)=>{rr(X,Y,w,h,26);x.fillStyle=INK;x.fill();rr(X+13,Y+13,w-26,h-36,16);x.fillStyle=col;x.fill();x.fillStyle='rgba(255,255,255,.3)';rr(X+30,Y+28,w-60,13,7);x.fill()};
  if(v==='a'){x.fillStyle='#FFC928';x.fillRect(0,0,1080,1080);view(752,1262,302);tile(557,1066,206,118,COL.L);drawFoot('R',5,false)}
  x.setTransform(1,0,0,1,0,0);return c.toDataURL('image/png')},v);
  fs.writeFileSync(`${out}/avatar_${v}.png`,Buffer.from(d.split(',')[1],'base64'))}
 // proof: circular crops at real display sizes
 const im=v=>'data:image/png;base64,'+fs.readFileSync(`${out}/avatar_${v}.png`).toString('base64');
 await p.setViewportSize({width:1500,height:640});await p.setContent('<body style="margin:0;background:#fff;display:flex">'+['a'].map(v=>`<div style="width:500px;text-align:center">${[400,98,48,28].map(s=>`<img src="${im(v)}" width=${s} style="border-radius:50%;margin:12px">`).join('')}</div>`).join(''));await p.screenshot({path:out+'/proof.png'});
 await br.close()})();

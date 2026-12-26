// node render.js OUTDIR stills t1 t2 ...   |   node render.js OUTDIR video
const {chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs'),path=require('path');
const [,,out,mode,...ts]=process.argv,FPS=60,W=4,song=JSON.parse(fs.readFileSync(out+'/song.json'));
(async()=>{const br=await chromium.launch();
 const open=async()=>{const p=await br.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+path.join(__dirname,'scene.html')+'#render');await p.evaluate(s=>init(s),song);return p};
 const grab=async(p,t,q)=>Buffer.from((await p.evaluate(([t,q])=>{draw(t);return c.toDataURL('image/jpeg',q)},[t,q])).split(',')[1],'base64');
 if(mode==='stills'){const p=await open();for(const t of ts)fs.writeFileSync(`${out}/s_${t}.jpg`,await grab(p,+t,.9))}
 else{const total=Math.round(song.beats*60/song.bpm*FPS),n=Math.ceil(total/W);
  await Promise.all([...Array(W).keys()].map(async w=>{const p=await open(),ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-vf','scale=out_range=tv:out_color_matrix=bt709','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',`${out}/part${w}.mp4`],{stdio:['pipe','inherit','inherit']});
   for(let i=w*n;i<Math.min(total,(w+1)*n);i++)if(!ff.stdin.write(await grab(p,i/FPS,.97)))await new Promise(r=>ff.stdin.once('drain',r));
   ff.stdin.end();await new Promise(r=>ff.on('close',r))}));
  fs.writeFileSync(out+'/parts.txt',[...Array(W).keys()].map(w=>`file part${w}.mp4`).join('\n'))}
 await br.close()})();

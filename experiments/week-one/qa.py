"""python qa.py NAME... : chart, sync, loudness and file checks on finished videos"""
import json,sys,subprocess as sp,re,numpy as np
from concurrent.futures import ThreadPoolExecutor
def run(n):
    s=json.load(open(f'build/{n}/song.json')); T=sorted(s['tiles'],key=lambda t:t['b']); bad=[]; B=60/s['bpm']
    for i,a in enumerate(T):
        for b in T[i+1:]:
            if a['lane']==b['lane'] and b['b']<a['b']+max(a.get('d') or 0,.24)-1e-6: bad.append((a['lane'],a['b'],b['b']))
    f=f'out/{n}.mp4'; err=sp.run(['ffmpeg','-v','error','-i',f,'-f','null','-'],capture_output=True,text=True).stderr.strip()
    p=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']; v,a=p[0],p[1]
    e=sp.run(['ffmpeg','-hide_banner','-i',f,'-map','0:a','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    I=float(re.findall(r'I:\s+(-[\d.]+) LUFS',e)[-1]); pk=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1])
    y=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-map','0:a','-f','f32le','-ac','2','-ar','48000','-']),np.float32).reshape(-1,2); sr=48000
    def en(t,fq,w=.06):
        i=int(max(0,t)*sr); z=y[i:i+int(w*sr)]; h=np.hanning(len(z))[:,None]; k=np.exp(-2j*np.pi*fq*np.arange(len(z))/sr)[:,None]; return np.abs((z*h*k).sum(0)).max()/h.sum()
    U=12 if n=='jaw' else 0                                             # jaw's xylophone sounds an octave above the chart
    r=np.array([20*np.log10((en(t['b']*B+.005,440*2**((t['m']+U-69)/12))+1e-7)/(en(t['b']*B-.07,440*2**((t['m']+U-69)/12))+1e-7)) for t in T])
    dv,da=float(v['duration']),float(a['duration'])
    ok=not bad and not err and abs(I+14)<1 and pk<=-.3 and abs(dv-s['beats']*B)<.05 and abs(da-dv)<.1 and v['width']==1080 and v['height']==1920 and np.median(r)>5
    return f"{'OK ' if ok else 'BAD'} {n:10s} {len(T):3d} tiles {dv:.2f}s/{da:.2f}s {v['r_frame_rate']} {I} LUFS peak {pk} | hit rise median {np.median(r):.0f} dB, weak {(r<3).sum()} | overlaps {bad[:3]} {err[:80]}"
with ThreadPoolExecutor(4) as p:
    for l in p.map(run,sys.argv[1:]): print(l)

"""Shared synth + arranger. Each episode supplies a chart, chords, drum/bass patterns and its own instruments."""
import json, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=48000
f0=lambda m:440*2**((m-69)/12)
tt=lambda d:np.arange(int(d*SR))/SR
rng=np.random.default_rng(4)
def filt(x,k,fc,o=2): return sosfilt(butter(o,fc,k,fs=SR,output='sos'),x)
def fade(x,a=.002,r=.02): t=np.arange(len(x))/SR; return x*np.minimum(1,t/a)*np.minimum(1,(t[-1]-t)/r)
def noise(t,k,fc): return filt(rng.normal(size=len(t)),k,fc)
def saw(f,t,ph=0): return .55*sum(np.sin(2*np.pi*k*f*t+ph*k)/k for k in range(1,min(36,int(13000/f))+1))
def sq(f,t): return sum(np.sin(2*np.pi*k*f*t)/k for k in range(1,min(30,int(13000/f))+1,2))
# --- drums
def kick(): t=tt(.32); return np.tanh(2.2*np.sin(2*np.pi*(48*t+5*(1-np.exp(-30*t))))*np.exp(-9*t))*.9
def kick808(): t=tt(.55); return np.tanh(3*np.sin(2*np.pi*(44*t+4*(1-np.exp(-26*t))))*np.exp(-4.5*t))*.85
def clap():
    t=tt(.25); e=sum(np.exp(-90*np.clip(t-d,0,9))*(t>=d) for d in (0,.011,.022))*.3+np.exp(-18*t)*.5; return noise(t,'band',(900,5200))*e
def snare(): t=tt(.2); return noise(t,'high',1500)*np.exp(-22*t)*.5+np.sin(2*np.pi*190*t)*np.exp(-28*t)*.5
def rim(): t=tt(.06); return np.sin(2*np.pi*1700*t)*np.exp(-90*t)+noise(t,'band',(2000,6000))*np.exp(-120*t)*.4
def hat(): t=tt(.05); return noise(t,'high',7500)*np.exp(-85*t)
def ohat(): t=tt(.18); return noise(t,'high',7500)*np.exp(-16*t)
def shaker(): t=tt(.09); return noise(t,'band',(4500,11000))*np.sin(np.pi*t/.09)**2*.7
def conga(f=210): t=tt(.22); return np.sin(2*np.pi*(f*t+1.2*(1-np.exp(-50*t))))*np.exp(-16*t)
# --- pitched, all (midi, seconds)
def epiano(m,d=.7): t=tt(max(d,.5)); p=2*np.pi*f0(m)*t; return fade(np.sin(p+1.8*np.exp(-7*t)*np.sin(p)+.5*np.exp(-30*t)*np.sin(14*p))*np.exp(-3.2*t))
def steelpan(m,d=.7): t=tt(max(d,.6)); p=2*np.pi*f0(m)*t; return fade((np.sin(p)+.6*np.sin(2.005*p)*np.exp(-3*t)+.35*np.sin(3.01*p)*np.exp(-8*t)+.2*np.sin(4.2*p)*np.exp(-20*t))*np.exp(-5*t)*(1+.2*np.sin(2*np.pi*7*t)))*.8
def brass(m,d=.3): t=tt(max(d,.26)); p=2*np.pi*np.cumsum(f0(m)*(1-.06*np.exp(-30*t)))/SR; e=np.minimum(1,t/.02); return fade(sum(np.sin(n*p)/n**(1+.9*(1-e*np.exp(-2*t))) for n in range(1,12))*np.exp(-2.5*t),.008,.04)*.6
def harpsi(m,d=.6): t=tt(max(d,.6)); f=f0(m); return fade(sum(np.sin(2*np.pi*f*n*t)*np.exp(-(3+n*.35)*t)/n**.6 for n in range(1,18)))*.45
def theremin(m,d=.5): t=tt(max(d,.4)); f=f0(m)*(1-.07*np.exp(-12*t))*(1+.012*np.sin(2*np.pi*6*t)); p=2*np.pi*np.cumsum(f)/SR; return fade(np.sin(p)+.25*np.sin(2*p)+.1*np.sin(3*p),.03,.12)*.7
def cowbell(m,d=.4): t=tt(max(d,.4)); f=f0(m); return fade(filt(sq(f,t)+.8*sq(f*1.483,t),'band',(350,6000))*(np.exp(-9*t)*.7+np.exp(-50*t)*.5))*.7
def banjo(m,d=.4): t=tt(max(d,.45)); f=f0(m)*(1+.01*np.exp(-60*t)); p=2*np.pi*np.cumsum(f)/SR; return fade(sum(np.sin(n*p)*np.sin(n*np.pi*.09)/n**.45*np.exp(-(5+n*1.1)*t) for n in range(1,18)),.001)*.8
def marimba(m,d=.5): t=tt(max(d,.5)); p=2*np.pi*f0(m)*t; return fade(np.sin(p)*np.exp(-6*t)+.5*np.sin(3.93*p)*np.exp(-22*t)+.2*np.sin(9.2*p)*np.exp(-60*t),.001)
def bass(m,d=.2): t=tt(d); f=f0(m); return fade(np.tanh(1.5*(filt(saw(f,t),'low',900)*.6+np.sin(2*np.pi*f*t))),.004)
def sub(m,d=.4): t=tt(d); return fade(np.tanh(2.4*np.sin(2*np.pi*f0(m)*t)),.004,.05)*.8
def organ(m,d=.2): t=tt(d); p=2*np.pi*f0(m)*t; return fade(np.sin(p)+.6*np.sin(2*p)+.4*np.sin(3*p)+.2*np.sin(6*p),.005)*.5
def pad(m,d): t=tt(d); return fade(filt(saw(f0(m)*.995,t,.3)+saw(f0(m)*1.005,t,1.7),'low',1500),.05,.12)*.5
def slide(a,b,d,shape='sin'): t=tt(d); u=t/t[-1]; v=u if shape=='sin' else np.sin(np.pi*u); return fade(np.sin(2*np.pi*np.cumsum(f0(a+(b-a)*v))/SR),.02,.03)
def crash(d=1.4): t=tt(d); return noise(t,'high',4000)*np.exp(-3.5*t)

def vowel(F1,F2):                                                      # sung vowel: harmonics under two formants
    def g(m,d):
        t=tt(max(d,.42)); f=f0(m-12)*(1+.014*np.sin(2*np.pi*5.8*t)*np.clip(t/.15,0,1)); p=2*np.pi*np.cumsum(f)/SR; h=f0(m-12)
        return fade(sum(np.sin(n*p)*(np.exp(-((n*h-F1)/170)**2)+.6*np.exp(-((n*h-F2)/260)**2)+.25*(n<3)+.12*np.exp(-((n*h-2900)/300)**2)) for n in range(1,18)),.03,.1)*.8
    return g
def chip(m,d=.2): t=tt(max(d,.16)); f=f0(m); return fade(np.sign(np.sin(2*np.pi*f*t)+.5)*np.exp(-6*t))*.35
def piano(m,d=.7): t=tt(max(d,.7)); f=f0(m); return fade(sum(np.sin(2*np.pi*f*n*(1+.0004*n*n)*t)*np.exp(-(2.2+n*.9)*t)/n**1.2 for n in range(1,12)),.002)*.7
def uke(m,d=.4): t=tt(max(d,.5)); f=f0(m); return fade(sum(np.sin(2*np.pi*f*n*t)*np.exp(-(5+n*1.6)*t)/n**1.1 for n in range(1,9)),.002)*.8
def accordion(m,d=.2): t=tt(max(d,.18)); return fade(filt(saw(f0(m)*.996,t)+saw(f0(m)*1.004,t,2),'low',3200),.02,.04)*.45
def acid(m,d=.18): t=tt(max(d,.18)); x=saw(f0(m),t); return fade(np.tanh(2*(filt(x,'low',700)+filt(x,'band',(700,2600))*np.exp(-14*t)*1.6)))*.55
def sequence(pre,l1,l2,l3,l4,keys={}):
    """Levels as beats separated by spaces; a comma splits a beat in two; + joins parts; a digit after a key holds it that many beats."""
    T=[]
    for b0,n,s in ((2,2,pre),(4,8,l1),(12,16,l2),(28,16,l3),(44,16,l4)):
        q=s.split(); assert len(q)==n,(n,len(q),s)
        for i,beat in enumerate(q):
            h=beat.split(',')
            for j,cell in enumerate(h):
                if cell in '._': continue
                for p in cell.split('+'):
                    lane,k=keys.get(p[0],(p[0],'x')); d=int(p[1:])-.25 if len(p)>1 else 0; T.append(dict(b=b0+i+j/len(h),lane=lane,k=k,d=d))
    return T
LV=lambda b:1 if b<12 else 2 if b<28 else 3 if b<44 else 4
def build(out,c):
    bpm=c['bpm']; B=60/bpm; END=c.get('end',60); LEN=END+4; NB=(END-4)//4; LV_=c.get('lv',LV); N=int(round(LEN*B*SR)); sw=c.get('swing',0)
    T=[dict(t) for t in c.get('tiles',[])]; chords=c['chords']; rank=c['rank']; motif=c.get('motif',(0,2,1,2))
    for lane,row in c.get('rows',{}).items():
        s=row.replace(' ','').replace('|',''); assert len(s)==116,(lane,len(s))
        for i,ch in enumerate(s):
            if ch in '.-': continue
            n=1
            while i+n<len(s) and s[i+n]=='-': n+=1
            T.append(dict(b=2+i/2,lane=lane,k=ch,d=n/2-.25 if n>1 else 0))
    T+=[dict(b=END,lane=l,k=k,d=0) for l,k in c['final']]
    T.sort(key=lambda t:(t['b'],rank[t['lane']]))
    cnt={}
    for t in T:
        r,ms=chords[min(NB-1,max(0,int((t['b']-4)//4)))] if t['b']<END else c['home']
        pool=sorted(m for m in range(c.get('lo',64),c.get('lo',64)+22) if m%12 in {x%12 for x in ms})
        k=cnt[t['lane']]=cnt.get(t['lane'],-1)+1
        t['m']=pool[min(len(pool)-1,int(round(rank[t['lane']]*(len(pool)-3)))+motif[k%len(motif)])]
    lv=[dict(b=b,n=n) for b,n in ((0,0),(3.6,1),(11.6,2),(27.6,3),(43.6,4),(62.6,0))]
    json.dump(dict(bpm=bpm,beats=LEN,tiles=T,levels=lv),open(out+'/song.json','w'))
    bus={k:np.zeros((2,N)) for k in ('drum','music','lead','send')}; kicks=[]
    def put(name,x,beat,g=1,pan=0,send=0):
        i=int(round(beat*B*SR)); idx=(i+np.arange(len(x)))%N; a=(pan+1)*np.pi/4
        for ch,w in enumerate((np.cos(a),np.sin(a))):
            np.add.at(bus[name][ch],idx,x*g*w*1.414)
            if send: np.add.at(bus['send'][ch],idx,x*g*w*send)
    st=lambda s:s/4+(sw/4 if s%4==2 else sw/6 if s%4==3 else 0)
    cache={k:f() for k,(f,_,_) in c['kit'].items()}
    for bar in range(NB):
        b0=4+bar*4; l=LV_(b0); r,ms=chords[bar]
        for k,(f,g,pan) in c['kit'].items():
            pat=c['drums'][l].get(k,''); pat=(pat*2)[:16] if len(pat)==8 else pat
            for s,ch in enumerate(pat):
                if ch!='.': put('drum',cache[k],b0+st(s),g*(1 if ch=='x' else .5),pan,.15 if k in 'sc' else 0); 
                if ch=='x' and k=='k': kicks.append(b0+st(s))
        if b0+4 in c.get('fills',(12,28,44,60)):
            for s in range(4): put('drum',cache.get('s',cache.get('c')),b0+3+s/4,.2+.12*s,0,.2)
            t=tt(B); put('music',noise(t,'band',(2500,9000))*(t/t[-1])**2,b0+3,.13,0,.3)
        for s,ch in enumerate(c['bass'][l]):
            if ch!='.': put('music',c.get('bassfn',bass)(r+{'0':0,'5':7,'8':12,'3':(ms[1]-r)%12,'7':10}[ch],c.get('blen',.2)),b0+st(s),c.get('bg',.55))
        for s,ch in enumerate(c['comp'][l]):
            if ch!='.':
                for m in ms: put('music',c['compfn'](m,c.get('clen',.18)),b0+st(s),c.get('cg',.13)*(1 if ch=='x' else .6),-.25,.3)
        if l in c.get('pads',(3,)):
            for m in ms: put('music',pad(m,4*B),b0,.06,.1,.4)
    r,ms=c['home']
    put('drum',cache['k'],END,1); kicks.append(END); put('drum',crash(),END,.2,0,.3)
    for m in ms: put('music',c['compfn'](m,1.),END,.2,0,.5); put('music',pad(m,3*B),0,.05,0,.3)
    put('music',c.get('bassfn',bass)(r,1.),END,.6); [put('music',c.get('bassfn',bass)(r,.2),s,.45) for s in (0,1,2,3,3.5)]
    for b in c.get('hits',(4,12,28,44)): put('music',crash(),b,.12,0,.3)
    for t in T:
        p=(rank[t['lane']]-.5)*.9; f=c['lead'].get(t['k'],c['lead'].get(t['lane'],c['lead'].get('*')))
        put('lead',f(t['m'],t['d']*B if t['d'] else .3),t['b'],c.get('lg',.42),p,.3)
        put('lead',marimba(t['m']+12),t['b'],.08,p,.2)
        if t['d']: put('lead',theremin(t['m'],t['d']*B),t['b'],.14,p,.3)
    c['fx'](put,B)
    duck=np.ones(N); t=tt(.24); env=1-.65*(1-t/.24)**1.5
    for b in kicks: i=(int(round(b*B*SR))+np.arange(len(t)))%N; duck[i]=np.minimum(duck[i],env)
    irt=tt(1.4); mix=np.zeros((2,N))
    for ch in (0,1):
        ir=noise(irt,'band',(350,6500))*np.exp(-4.8*irt); ir/=np.sqrt((ir**2).sum()); wet=np.fft.irfft(np.fft.rfft(bus['send'][ch])*np.fft.rfft(ir,N),N)
        mix[ch]=bus['drum'][ch]+(bus['music'][ch]+wet*.5)*duck+bus['lead'][ch]*(.4+.6*duck)
    mix=np.tanh(mix*.9/np.percentile(abs(mix),99.7))
    wavfile.write(out+'/audio_raw.wav',SR,(mix.T/abs(mix).max()*.9*32767).astype(np.int16)); print(c['name'],len(T),'tiles',round(N/SR,2),'s')

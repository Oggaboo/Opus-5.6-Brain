"""Tongue episode: chart + original surf tune. Every tile is a melody note.
Writes song.json (for scene.html) and audio_raw.wav.  usage: python song.py OUTDIR"""
import sys, json, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
out = sys.argv[1]
BPM, SR, BEATS = 126, 48000, 64
B = 60 / BPM
N = int(round(BEATS * B * SR))
rng = np.random.default_rng(3)

# ---------- chart ----------  L R = tongue to the side, X = up to the nose. One tongue, so never two at once.
T = []
def tile(beat, lane, midi, dur=0): T.append(dict(b=beat, lane=lane, m=midi, d=dur))
def run(b0, s, step=1):
    for i,q in enumerate(s.split()): tile(b0+i*step, q[0], int(q[1:]))
run(2,'L66 R71')
run(4,'L71 R76 L71 R79 L72 L67 R76 R79')                                       # 1: side to side
run(12,'L69 X72 R76 X72 R79 X71 L67 X71 L67 X72 R76 X79 L71 X75 R78 L71')      # 2: add up
for i,(l,m) in enumerate((('L',71),('R',79),('X',76),('L',72),('R',76),('X',81))): tile(28+2*i,l,m,1.75)
tile(40,'X',78,3.5)                                                            # 3: hold
run(44,'X76 L71 X79 R76 X76 L72 X79 R76'); run(52,'L69 X72 R76',.5); run(54,'R81 X76 L72',.5)   # 4: nose
tile(56,'X',78,3.5); tile(60,'L',76)
T.sort(key=lambda t:(t['b'],t['lane']))
levels=[dict(b=0,n=0),dict(b=3.6,n=1),dict(b=11.6,n=2),dict(b=27.6,n=3),dict(b=43.6,n=4),dict(b=62.6,n=0)]
json.dump(dict(bpm=BPM,beats=BEATS,tiles=T,levels=levels),open(out+'/song.json','w'))

# ---------- synth ----------
f0 = lambda m: 440*2**((m-69)/12)
tt = lambda d: np.arange(int(d*SR))/SR
def filt(x, kind, fc, o=2): return sosfilt(butter(o, fc, kind, fs=SR, output='sos'), x)
def saw(f, t, ph=0):                                                  # band-limited additive saw
    y = np.zeros_like(t)
    for k in range(1, min(40, int(14000/f))+1): y += np.sin(2*np.pi*k*f*t+ph*k)/k
    return y*.55
bus = {k: np.zeros((2, N)) for k in ('drum','music','lead','send')}
def put(name, x, beat, g=1, pan=0, send=0):
    i = int(round(beat*B*SR)); idx = (i+np.arange(len(x))) % N         # wrap: tails run into the loop start
    a = (pan+1)*np.pi/4
    for ch, w in enumerate((np.cos(a), np.sin(a))):
        np.add.at(bus[name][ch], idx, x*g*w*1.414)
        if send: np.add.at(bus['send'][ch], idx, x*g*w*send)

def kick():
    t=tt(.32); return np.tanh(2.2*np.sin(2*np.pi*(48*t+ (150/30)*(1-np.exp(-30*t))))*np.exp(-9*t))*.9 + filt(rng.normal(size=len(t)),'high',3000)*np.exp(-300*t)*.15
def clap():
    t=tt(.25); n=filt(rng.normal(size=len(t)),'band',(900,5200)); e=sum(np.exp(-90*np.clip(t-d,0,9))*(t>=d) for d in (0,.011,.022))*.3+np.exp(-18*t)*.5
    return n*e
def hat(o=False):
    t=tt(.18 if o else .05); return filt(rng.normal(size=len(t)),'high',7500)*np.exp(-(16 if o else 85)*t)
K,C,H,HO=kick(),clap(),hat(),hat(True)
kicks=[]
def k(b,g=1): put('drum',K,b,.85*g); kicks.append(b)
def twang(m,d=.9,mute=0):                                              # surf guitar: bright pick, spring wobble
    t=tt(d); f=f0(m)*(1+.004*np.sin(2*np.pi*6*t)*np.clip(t/.2,0,1)); ph=2*np.pi*np.cumsum(f)/SR
    x=sum(np.sin(n*ph)*np.sin(n*np.pi*.14)/n**.75*np.exp(-(2.2+mute+n*.8)*t) for n in range(1,16))
    return np.tanh(1.3*x)*np.minimum(1,t/.0012)*np.minimum(1,(d-t)/.03)
def boing(d=.6):                                                       # jaw harp
    t=tt(d); F=700+2300*np.exp(-9*t)+250*np.sin(2*np.pi*9*t)
    return sum(np.sin(2*np.pi*82.4*n*t)*np.exp(-((82.4*n-F)/330)**2) for n in range(2,42))*np.exp(-5*t)*np.minimum(1,t/.002)
for b in range(4,60):
    p=b%4; lv=1 if b<12 else 2 if b<28 else 3 if b<44 else 4; roll=b in (11,27,43) or b>=56
    if p in (0,2) and b<56: k(b)
    if p==2 and lv!=3: k(b+.5,.7)
    if p in (1,3): put('drum',C,b,.55,0,.3)
    if p==1 and lv!=3: put('drum',C,b+.5,.45,0,.3)
    for s in (0,.5): put('drum',H,b+s,.22,.3)
    if roll:
        for s in (0,.25,.5,.75): put('drum',C,b+s,.12+.3*((b+s-56)/4 if b>=56 else s),0,.2)
k(60); put('drum',C,60,.9,0,.7)

def bassn(m,d):
    t=tt(d); f=f0(m); x=saw(f,t)*.6+np.sin(2*np.pi*f*t)
    lo=filt(x,'low',320); hi=filt(x,'low',1500); e=np.exp(-9*t); x=lo*(1-e)+hi*e
    return np.tanh(1.5*x)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
def pad(ms,d,fc):
    t=tt(d); x=sum(saw(f0(m)*2**(c/1200),t,ph) for m in ms for c,ph in ((-9,.3),(8,1.7)))
    return filt(x,'low',fc)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)
Em,Cc,Am,B7=(40,(59,64,67)),(36,(60,64,67)),(45,(60,64,69)),(47,(59,63,69))
chords=[Em,Cc,Am,Em,Cc,B7,Em,Cc,Am,B7,Em,Cc,Am,B7]
for i,(r,ms) in enumerate(chords):
    b0=4+i*4; lv=1 if i<2 else 2 if i<6 else 3 if i<10 else 4; r=r-12 if r>43 else r
    for j,iv in enumerate((0,0,7,0,10,0,7,3 if r!=35 else 4)):           # driving eighth-note bass
        put('music',bassn(r+iv,.2),b0+j/2,.55)
    for s in ((1,1.5,3) if lv!=3 else (0,)):                             # tremolo chords
        d=.35 if lv!=3 else 3.8*B; t=tt(d); c=sum(twang(m,d,0 if lv==3 else 3) for m in ms)
        put('music',c*(1-.45*(np.sin(2*np.pi*8.4*t)>0)),b0+s,.10,-.25,.4)
put('music',sum(twang(m,2.2) for m in (52,59,64,67,71,78)),60,.22,0,.7); put('music',bassn(28,1.2),60,.6)
put('music',sum(twang(m,1.8) for m in (47,54,59)),0,.14,-.2,.5)
for s,m in ((0,35),(1,35),(2,38),(3,39)): put('music',bassn(m,.25),s,.5)
put('lead',boing(1.1),60.1,.5,0,.4)                                      # tongue meets hat
t=tt(1.2); put('lead',sum(np.sin(2*np.pi*f0(88)*q*t)*np.exp(-w*t) for q,w in ((1,4),(2.76,7),(5.4,11))),63,.16,0,.4)  # hat lands
for b in (4,12,28,44,60):
    t=tt(1.4); put('music',filt(rng.normal(size=len(t)),'high',4500)*np.exp(-3.5*t),b,.12,0,.3)
for t in T:
    pan={'L':-.45,'R':.45,'X':0}[t['lane']]; d=max(.9,t['d']*B+.1)
    put('lead',twang(t['m'],d,-1.4 if t['d'] else 0),t['b'],.42,pan,.35); put('lead',twang(t['m']-12,.5),t['b'],.16,pan,.2)
    if t['lane']=='X': put('lead',boing(),t['b'],.16,0,.2)
    if t['d']: put('lead',twang(t['m'],d,-1.4)*(.5+.5*np.sin(2*np.pi*12.6*tt(d))),t['b'],.2,pan,.35)

# sidechain, reverb (circular FFT so it loops), master
duck=np.ones(N); t=tt(.26); env=1-.75*(1-t/.26)**1.5
for b in kicks:
    i=(int(round(b*B*SR))+np.arange(len(t)))%N; duck[i]=np.minimum(duck[i],env)
irt=tt(1.5); mix=np.zeros((2,N))
for ch in (0,1):
    ir=filt(rng.normal(size=len(irt)),'band',(350,6500))*np.exp(-4.6*irt); ir/=np.sqrt((ir**2).sum())
    wet=np.fft.irfft(np.fft.rfft(bus['send'][ch])*np.fft.rfft(ir,N),N)
    mix[ch]=bus['drum'][ch]+(bus['music'][ch]+wet*.55)*duck+bus['lead'][ch]*(.35+.65*duck)
mix=np.tanh(mix*1.05/np.percentile(abs(mix),99.7)*.85)
wavfile.write(out+'/audio_raw.wav',SR,(mix.T/abs(mix).max()*.9*32767).astype(np.int16))
print(len(T),'tiles',round(N/SR,3),'s')

"""Cheek episode: chart + original polka. Every tile is a melody note.
Writes song.json (for scene.html) and audio_raw.wav.  usage: python song.py OUTDIR"""
import sys, json, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
out = sys.argv[1]
BPM, SR, BEATS = 124, 48000, 64
B = 60 / BPM
N = int(round(BEATS * B * SR))
rng = np.random.default_rng(5)

# ---------- chart ----------  L R = cheeks, X = lip pop
T = []
def tile(beat, lane, midi, dur=0): T.append(dict(b=beat, lane=lane, m=midi, d=dur))
def both(beat, a, c, dur=0): tile(beat, 'L', a, dur); tile(beat, 'R', c, dur)
both(2,64,70); both(3,67,72)
for i,p in enumerate(((69,77),(72,81),(69,77),(72,81),(67,76),(72,79),(67,76),(72,79))): both(4+i,*p)       # 1: both
for i,(b,m) in enumerate(((12,69),(13,77),(14,72),(15,81),(16,70),(17,77),(18,74),(18.5,82),(19,74),         # 2: pass the air
        (20,79),(21,72),(22,76),(23,67),(24,77),(24.5,69),(25,81),(26,72),(26.5,84),(27,77))): tile(b,'LR'[i%2],m)
tile(28,'L',69,1.75); tile(30,'R',77,1.75); tile(32,'L',70,1.75); tile(34,'R',79,1.75)                      # 3: hold
both(36,70,77,1.75); tile(38,'R',82,1.75); both(40,67,76,3.5)
both(44,69,77,2); tile(46,'X',81); both(48,70,77,2); tile(50,'X',82); tile(51,'X',82)                       # 4: fill, then pop
both(52,67,76,1); tile(53,'X',79); both(54,70,79,1); tile(55,'X',84); both(56,72,76,4); tile(60,'X',89)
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
for b in range(4,60):                                                  # oom-pah
    p=b%4; build=b>=56
    if p in (0,2) and not build: k(b)
    if p in (1,3) and not build: put('drum',C,b,.5,0,.2)
    if not build:
        for s in (0,.5,.75): put('drum',H,b+s,.2 if s else .13,.3)
    if b in (11,27,43) or build:
        for s in (0,.25,.5,.75): put('drum',C,b+s,.12+.35*(s if not build else (b+s-56)/4),0,.2)
k(60); put('drum',C,60,.9,0,.7)

def bassn(m,d):
    t=tt(d); f=f0(m); x=saw(f,t)*.6+np.sin(2*np.pi*f*t)
    lo=filt(x,'low',320); hi=filt(x,'low',1500); e=np.exp(-9*t); x=lo*(1-e)+hi*e
    return np.tanh(1.5*x)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
def pad(ms,d,fc):
    t=tt(d); x=sum(saw(f0(m)*2**(c/1200),t,ph) for m in ms for c,ph in ((-9,.3),(8,1.7)))
    return filt(x,'low',fc)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)
def tuba(m,d):
    t=tt(d); f=f0(m)*(1-.06*np.exp(-40*t)); ph=2*np.pi*np.cumsum(f)/SR
    x=sum(np.sin(n*ph)*g for n,g in ((1,1),(2,.7),(3,.42),(4,.22),(5,.1)))
    return np.tanh(1.2*x)*np.minimum(1,t/.012)*np.exp(-3*t)*np.minimum(1,(d-t)/.03)
chords=[(41,(57,60,65)),(36,(55,60,64)),(41,(57,60,65)),(46,(58,62,65)),(36,(55,60,64)),(41,(57,60,65)),(38,(57,62,65)),(43,(58,62,67)),
        (46,(58,62,65)),(36,(55,60,64)),(41,(57,60,65)),(46,(58,62,65)),(36,(55,58,64))]
for i,(r,ms) in enumerate(chords):
    b0=4+i*4
    for s,m in ((0,r),(2,r+7 if r<41 else r-5)): put('music',tuba(m-12 if m>40 else m,.42),b0+s,.6)
    for s in (1,3): put('music',pad(ms,.17,2800),b0+s,.13,-.2,.2)       # accordion
    if 6<=i<10: put('music',pad([m+12 for m in ms],4*B,1500),b0,.025,.2,.4)
t=tt(4*B); u=t/t[-1]; f=f0(48)*2**(u*2.2)                               # pressure rising before the last pop
put('music',filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),'low',2200)*u**1.5*(1+.4*np.sin(2*np.pi*(6+10*u)*t)),56,.13,0,.3)
put('music',tuba(29,1.1),60,.7); put('music',pad((57,60,65,69),1.2*B,2800),60,.1,0,.5)
t=tt(1.7*B); u=t/t[-1]; f=150*(1-.55*u)*(1+.05*np.sin(2*np.pi*9*t))      # all the air leaving
put('lead',filt(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),'low',1400)*(.55+.45*np.sign(np.sin(2*np.pi*27*t)))*(1-u)*np.minimum(1,t/.01),60.35,.13,0,.15)
for s,g in ((63,1),(63.12,.6)):                                         # dentures clack home
    t=tt(.08); put('drum',filt(rng.normal(size=len(t)),'band',(1500,4500))*np.exp(-70*t),s,.9*g,0,.3)
put('music',tuba(29,.5),0,.5); put('music',tuba(36,.5),2,.5)
for s in (1,3): put('music',pad((55,58,64),.17,2000),s,.11,-.2,.2)
for b in (4,12,28,44,60):
    t=tt(1.4); put('music',filt(rng.normal(size=len(t)),'high',4500)*np.exp(-3.5*t),b,.12,0,.3)

def pluck(m,bright):                                                   # rubbery mallet: the "toe" sound
    t=tt(.7); f=f0(m); bend=1+.035*np.exp(-45*t); ph=2*np.pi*f*np.cumsum(bend)/SR
    x=np.sin(ph+bright*np.exp(-16*t)*np.sin(2*ph))+.35*np.sin(2*ph)*np.exp(-9*t)+.2*np.sin(4*ph)*np.exp(-22*t)
    click=filt(rng.normal(size=len(t)),'band',(1200,5000))*np.exp(-220*t)*.5
    return (x*np.exp(-5.5*t)+click)*np.minimum(1,t/.0015)
def held(m,d):
    t=tt(d); f=f0(m)*(1+.006*np.sin(2*np.pi*5.6*t)*np.clip(t/.4,0,1)); ph=2*np.pi*np.cumsum(f)/SR
    x=sum(np.sin(k*ph)/k*(1 if k%2 else .5) for k in range(1,9)); fc=.55+.45*t/d
    return filt(x,'low',3200)*fc*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.03)
def puff(m):                                                           # small brass "bwop"
    t=tt(.34); f=f0(m)*(1-.09*np.exp(-28*t)); ph=2*np.pi*np.cumsum(f)/SR; e=np.minimum(1,t/.014)*np.exp(-6*t)
    return sum(np.sin(n*ph)/n**(1+1.6*(1-e)) for n in range(1,9))*e*np.minimum(1,(.34-t)/.03)
def cork():
    t=tt(.14); f=260+1500*np.minimum(1,t/.035); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-26*t)*np.minimum(1,t/.001)
for t in T:
    pan={'L':-.45,'R':.45,'X':0}[t['lane']]
    if t['lane']=='X': put('lead',cork(),t['b'],.8,0,.3); put('lead',pluck(t['m'],1.5),t['b'],.3,0,.3); continue
    put('lead',puff(t['m']),t['b'],.34,pan,.2); put('lead',pluck(t['m'],1.2),t['b'],.14,pan,.2)
    if t['d']: put('lead',held(t['m'],t['d']*B),t['b'],.15,pan,.3)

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

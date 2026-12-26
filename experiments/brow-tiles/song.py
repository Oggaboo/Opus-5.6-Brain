"""Eyebrow episode: chart + original shuffle tune. Every tile is a melody note.
Writes song.json (for scene.html) and audio_raw.wav.  usage: python song.py OUTDIR"""
import sys, json, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
out = sys.argv[1]
BPM, SR, BEATS = 116, 48000, 64
B = 60 / BPM
N = int(round(BEATS * B * SR))
rng = np.random.default_rng(11)

# ---------- chart ----------  L R = eyebrows, X = blink
T = []
def tile(beat, lane, midi, dur=0): T.append(dict(b=beat, lane=lane, m=midi, d=dur))
def both(beat, a, c, dur=0): tile(beat, 'L', a, dur); tile(beat, 'R', c, dur)
both(2,64,69); both(3,67,73)
for i,p in enumerate(((69,74),(69,77),(69,74),(69,77),(67,74),(71,79),(67,74),(71,79))): both(4+i,*p)      # 1: both
for i,(l,m) in enumerate(zip('LLRRLRLRLLRRLRLR',(69,74,77,81,70,77,74,82,67,72,76,79,69,76,73,79))): tile(12+i,l,m)  # 2: one
tile(28,'L',69,1.75); tile(30,'R',77,1.75); tile(32,'L',67,1.75); tile(34,'R',76,1.75)                      # 3: hold
tile(36,'L',70,3.5); [tile(37+i,'R',m) for i,m in enumerate((74,79,82))]
tile(40,'R',73,3.5); [tile(41+i,'L',m) for i,m in enumerate((69,76,81))]
tile(44,'X',74); tile(45,'X',74); both(46,77,81); tile(47,'X',74)                                           # 4: blink
tile(48,'X',70); both(49,74,77); tile(50,'X',70); both(51,77,82)
both(52,70,79,3.5); [tile(53+i,'X',m) for i,m in enumerate((74,77,82))]
tile(56,'L',69); tile(57,'X',73); tile(58,'R',76); tile(59,'X',81)
both(60,74,81)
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
def k(b,g=1): put('drum',K,b,.9*g); kicks.append(b)
SW=2/3                                                                # shuffle: the off-beat lands late
for b in range(4,60):
    lv=1 if b<12 else 2 if b<28 else 3 if b<44 else 4; p=b%4; fill=b in (11,27,43,59)
    if p in (0,2): k(b)
    if lv==4 and p==3: k(b+SW,.7)
    if p in (1,3) and lv>1: put('drum',C,b,.6,0,.25)
    put('drum',H,b,.2,.25); put('drum',HO if p==3 else H,b+SW,.24,-.25)
    if fill:
        for s in (0,1/3,2/3): put('drum',C,b+s,.3+.4*s,0,.2)
k(60); put('drum',C,60,.9,0,.7); k(63); put('drum',C,63,.45,0,.2)       # 63 = eyebrows land

def bassn(m,d):
    t=tt(d); f=f0(m); x=saw(f,t)*.6+np.sin(2*np.pi*f*t)
    lo=filt(x,'low',320); hi=filt(x,'low',1500); e=np.exp(-9*t); x=lo*(1-e)+hi*e
    return np.tanh(1.5*x)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
def pad(ms,d,fc):
    t=tt(d); x=sum(saw(f0(m)*2**(c/1200),t,ph) for m in ms for c,ph in ((-9,.3),(8,1.7)))
    return filt(x,'low',fc)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)
chords=[(38,(57,62,65)),(43,(59,62,67)),(38,(57,62,65)),(46,(58,62,65)),(36,(55,60,64)),(45,(57,61,64)),(41,(57,60,65)),(36,(55,60,64)),
        (43,(58,62,67)),(45,(57,61,64)),(38,(57,62,65)),(46,(58,62,65)),(43,(58,62,67)),(45,(57,61,64))]
for i,(r,ms) in enumerate(chords):
    b0=4+i*4; nxt=chords[i+1][0] if i<13 else 38
    third=min((m-r)%12 for m in ms if (m-r)%12 in (3,4))
    for s,m in enumerate((r,r+third,r+7,nxt-1 if nxt>r else nxt+1)):     # walking bass
        put('music',bassn(m-12 if m>43 else m,.36),b0+s,.62)
    lv=1 if i<2 else 2 if i<6 else 3 if i<10 else 4
    for s in ((1+SW,3+SW) if lv!=3 else (SW,2+SW)):                      # organ stabs
        put('music',pad(ms,.16,2600 if lv>1 else 1500),b0+s,.10,.2,.3)
    if lv==3: put('music',pad(ms,4*B,900),b0,.035,0,.3)
put('music',pad((57,62,65,72),1.6*B,2600),60,.07,0,.6); put('music',bassn(38,1.2),60,.6)
put('music',pad((57,61,64),4*B,700),0,.04,0,.4)
for s,m in ((0,57),(1,61),(2,64),(3,67)): put('music',bassn(m-24,.3),s,.35)
t=tt(3*B); u=t/t[-1]; f=380+1500*4*u*(1-u); w=np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.02)*np.minimum(1,(t[-1]-t)/.02)
put('lead',w,60,.085,0,.4)                                             # slide whistle for the flying eyebrows
for b in (11,27,43):
    t=tt(B); put('music',filt(rng.normal(size=len(t)),'band',(2500,9000))*(t/t[-1])**2,b,.14,0,.3)
for b in (4,12,28,44,60):
    t=tt(1.4); put('music',filt(rng.normal(size=len(t)),'high',4500)*np.exp(-3.5*t),b,.13,0,.3)

def pluck(m,bright):                                                   # rubbery mallet: the "toe" sound
    t=tt(.7); f=f0(m); bend=1+.035*np.exp(-45*t); ph=2*np.pi*f*np.cumsum(bend)/SR
    x=np.sin(ph+bright*np.exp(-16*t)*np.sin(2*ph))+.35*np.sin(2*ph)*np.exp(-9*t)+.2*np.sin(4*ph)*np.exp(-22*t)
    click=filt(rng.normal(size=len(t)),'band',(1200,5000))*np.exp(-220*t)*.5
    return (x*np.exp(-5.5*t)+click)*np.minimum(1,t/.0015)
def held(m,d):
    t=tt(d); f=f0(m)*(1+.006*np.sin(2*np.pi*5.6*t)*np.clip(t/.4,0,1)); ph=2*np.pi*np.cumsum(f)/SR
    x=sum(np.sin(k*ph)/k*(1 if k%2 else .5) for k in range(1,9)); fc=.55+.45*t/d
    return filt(x,'low',3200)*fc*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.03)
def pop(m):                                                            # blink: a chirpy droplet
    t=tt(.4); f=f0(m+12)*(1-.45*np.exp(-60*t)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-11*t)*np.minimum(1,t/.001)
for t in T:
    pan={'L':-.45,'R':.45,'X':0}[t['lane']]
    if t['lane']=='X': put('lead',pop(t['m']),t['b'],.42,0,.35); put('lead',pluck(t['m'],1),t['b'],.2,0,.2); continue
    put('lead',pluck(t['m'],3.2),t['b'],.36,pan,.25); put('lead',pluck(t['m']-12,2),t['b'],.14,pan,.1)
    if t['d']: put('lead',held(t['m'],t['d']*B),t['b'],.16,pan,.35)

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

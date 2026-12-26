"""Chart + original tune. Every tile IS a melody note, so picture and sound share one source.
Writes song.json (for scene.html) and audio.wav.  usage: python song.py OUTDIR"""
import sys, json, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
out = sys.argv[1]
BPM, SR, BEATS = 132, 48000, 72
B = 60 / BPM
N = int(round(BEATS * B * SR))
rng = np.random.default_rng(7)

# ---------- chart ----------  lanes: L R = whole foot, l r = big toe only
T = []
def tile(beat, lane, midi, dur=0): T.append(dict(b=beat, lane=lane, m=midi, d=dur))
def both(beat, a, c, dur=0): tile(beat, 'L', a, dur); tile(beat, 'R', c, dur)
tile(2, 'L', 64); tile(3, 'R', 67)                                   # pickup, visible in frame 1
# Level 1 - left, right
for bar, ns in enumerate([(69,76,72,76),(69,77,72,77)]):
    for i, m in enumerate(ns): tile(4+bar*4+i, 'LR'[i%2], m)
for bar, ns in enumerate([(67,72,76,79),(67,71,74,79)]):             # doubles: LL RR
    for i, m in enumerate(ns): tile(12+bar*4+i, 'LLRR'[i], m)
# Level 2 - both together
for bar, (p, q, s) in enumerate([((69,76),(72,76),(72,74)),((65,72),(69,72),(77,76)),
                                 ((67,76),(72,79),(76,74)),((67,74),(71,79),(74,71))]):
    o = 20+bar*4
    both(o, *p); tile(o+1, 'L', q[0]); tile(o+1.5, 'R', q[1]); both(o+2, *p); tile(o+3, 'L', s[0]); tile(o+3.5, 'R', s[1])
# Level 3 - hold; then one foot holds while the other taps
tile(36,'L',69,1.75); tile(38,'R',76,1.75); tile(40,'L',69,1.75); tile(42,'R',77,1.75)
tile(44,'L',67,3.5); [tile(b,'R',m) for b,m in ((45,76),(46,79),(47,84))]
tile(48,'R',74,3.5); [tile(b,'L',m) for b,m in ((49,67),(50,71),(51,67))]
# Level 4 - big toes only
for i,m in enumerate((69,76,72,81)): tile(52+i,'lr'[i%2],m)
for b,l,m in ((56,'l',69),(57,'r',77),(58,'l',72),(58.5,'r',77),(59,'l',76),(59.5,'r',81)): tile(b,l,m)
for i,m in enumerate((69,74,77,81,69,74,77,81)): tile(60+i/2,'lr'[i%2],m)
for i,m in enumerate((68,71,76,80)): tile(64+i/2,'lr'[i%2],m)
tile(66,'L',76); tile(66.5,'R',80); both(67,76,83); both(68,69,81,2)
T.sort(key=lambda t:(t['b'],t['lane']))
levels = [dict(b=0,n=0), dict(b=3.6,n=1), dict(b=19.6,n=2), dict(b=35.6,n=3), dict(b=51.6,n=4), dict(b=70,n=0)]
json.dump(dict(bpm=BPM, beats=BEATS, tiles=T, levels=levels), open(out+'/song.json','w'))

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
def k(b,g=1): put('drum',K,b,.95*g); kicks.append(b)
for b in range(4,68):
    lv = 1 if b<20 else 2 if b<36 else 3 if b<52 else 4
    p = b%4
    fill = b in (19,35,51)
    if lv==3:
        if p in (0,): k(b)
        if p==2: put('drum',C,b,.75,0,.35)
        for s in (0,.5): put('drum',H,b+s,.22,.25)
        if p==3: k(b+.5,.8)
    elif b<66:
        if not fill: k(b)
        if lv>1 and p in (1,3): put('drum',C,b,.7,0,.2)
        put('drum',HO,b+.5,.2 if lv==1 else .27,.2)
        if lv>1:
            for s in (0,.25,.75): put('drum',H,b+s,.16,-.25)
    if fill:
        for s in (0,.25,.5,.75): put('drum',C,b+s,.25+.4*s,0,.2)
k(66);k(66.5);k(67);k(68); put('drum',C,67,.8,0,.4); put('drum',C,68,.8,0,.6)

chords=[(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))]*3+[(45,(57,60,64)),(41,(57,60,65)),(38,(57,62,65)),(40,(56,59,64))]
def bassn(m,d):
    t=tt(d); f=f0(m); x=saw(f,t)*.6+np.sin(2*np.pi*f*t)
    lo=filt(x,'low',320); hi=filt(x,'low',1500); e=np.exp(-9*t); x=lo*(1-e)+hi*e
    return np.tanh(1.5*x)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
def pad(ms,d,fc):
    t=tt(d); x=sum(saw(f0(m)*2**(c/1200),t,ph) for m in ms for c,ph in ((-9,.3),(8,1.7)))
    return filt(x,'low',fc)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)
for i,(r,ms) in enumerate(chords):
    b0=4+i*4; lv=i//4+1
    if lv==3: put('music',bassn(r-12,4*B*.95),b0,.42)
    else:
        for b in range(4):
            if b0+b>=66: continue
            put('music',bassn(r-12,.2),b0+b+.5,.5)
            if lv>1: put('music',bassn(r,.1),b0+b+.75,.3)
    if b0!=64: put('music',pad(ms,4*B,(700,1500,1100,2300)[lv-1]),b0,.05,0,.3)
    if lv in (2,4) and b0!=64:                                        # arpeggio glitter
        for s in range(16):
            t=tt(.12); put('music',np.sign(np.sin(2*np.pi*f0(ms[s%3]+12+12*(s%4==3))*t))*np.exp(-28*t),b0+s/4,.035,.6*(-1)**s,.4)
put('music',pad((57,64,69),2*B,2300),68,.06,0,.5); put('music',bassn(33,2*B),68,.5)
put('music',pad((52,55,59),4*B,600),0,.045,0,.4); put('music',pad((52,55,59),2*B,600),70,.045,0,.4)
for b in (19,35,51):                                                   # risers into each level
    t=tt(2*B); n=rng.normal(size=len(t)); x=filt(n,'band',(2500,9000))*(t/t[-1])**2; put('music',x,b-1,.16,0,.3)
for b in (4,20,36,52,68):
    t=tt(1.6); put('music',filt(rng.normal(size=len(t)),'high',4000)*np.exp(-3.2*t),b,.16,0,.3)

def pluck(m,bright):                                                   # rubbery mallet: the "toe" sound
    t=tt(.7); f=f0(m); bend=1+.035*np.exp(-45*t); ph=2*np.pi*f*np.cumsum(bend)/SR
    x=np.sin(ph+bright*np.exp(-16*t)*np.sin(2*ph))+.35*np.sin(2*ph)*np.exp(-9*t)+.2*np.sin(4*ph)*np.exp(-22*t)
    click=filt(rng.normal(size=len(t)),'band',(1200,5000))*np.exp(-220*t)*.5
    return (x*np.exp(-5.5*t)+click)*np.minimum(1,t/.0015)
def held(m,d):
    t=tt(d); f=f0(m)*(1+.006*np.sin(2*np.pi*5.6*t)*np.clip(t/.4,0,1)); ph=2*np.pi*np.cumsum(f)/SR
    x=sum(np.sin(k*ph)/k*(1 if k%2 else .5) for k in range(1,9)); fc=.55+.45*t/d
    return filt(x,'low',3200)*fc*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.03)
for t in T:
    pan=-.45 if t['lane'] in 'Ll' else .45                             # left foot in the left ear
    big=t['lane'] in 'lr'
    put('lead',pluck(t['m'],2.6 if big else 1.7),t['b'],.40,pan,.28)
    put('lead',pluck(t['m']+12,1),t['b'],.12,pan*1.4,.4)
    if t['d']: put('lead',held(t['m'],t['d']*B),t['b'],.17,pan,.35)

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

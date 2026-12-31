"""python songs.py NAME : 40-beat loop, chart + tune -> build/NAME"""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../week-one')); from songlib import *
Am,Dm,Em,F,C,G,E,Bb,Gm,A,D,B7=[(45,(57,60,64)),(38,(57,62,65)),(40,(59,64,67)),(41,(57,60,65)),(36,(55,60,64)),(43,(59,62,67)),(40,(56,59,64)),(46,(58,62,65)),(43,(58,62,67)),(45,(57,61,64)),(38,(57,62,66)),(35,(57,59,63))]
def seq(s):                                       # one token per beat from beat 2; comma = halves, + = both, digit = hold length
    q=s.replace('|',' ').split(); assert len(q)==34,len(q); T=[]
    for i,beat in enumerate(q):
        h=beat.split(',')
        for j,cell in enumerate(h):
            if cell in '._': continue
            n=[int(x) for x in cell if x.isdigit()]
            for p in cell.split('+'): T.append(dict(b=2+i+j/len(h),lane=p[0],k='x',d=n[0]-.25 if n else 0))
    return T
def fx(*ev):
    def f(put,B):
        for fn,b,g in ev: put('lead',fn(),b,g,0,.35)
    return f
boing=lambda:slide(50,74,.35)*np.exp(-5*tt(.35))
hoot=lambda m=62,d=.45:theremin(m,d)
def flute(m,d):                                    # breathy flute with a plucked start, so the hit is clear
    p=epiano(m)*1.1; t=theremin(m+12,max(d,.28))*.35; n=max(len(p),len(t)); return np.pad(p,(0,n-len(p)))+np.pad(t,(0,n-len(t)))
Z=dict(end=36,lv=lambda b:1+(int(b)-4)//8,fills=(12,20,28,36),hits=(4,12,20,28),rank=dict(L=.15,R=.85))
S={}
S['owl']=dict(Z,bpm=116,swing=.2,chords=[Am,Dm,Am,E,F,Dm,E,E],home=Am,final=[('L','x'),('R','x')],
 tiles=seq('L R|L R L R|L L R R|L2 _ R2 _|L+R . L+R .|L R L,R L|R L R,L R|L+R2 _ L R|L,R L,R L+R .'),
 kit=dict(k=(kick,.85,0),s=(rim,.55,.1),h=(shaker,.35,.25)),drums={1:dict(k='x...x...',h='..x...x.'),2:dict(k='x...x...',s='....x...',h='x.x.x.x.'),3:dict(k='x..x..x.',s='....x...',h='x.xxx.xx'),4:dict(k='x...x...',s='....x..x',h='xxxxxxxx')},
 bass={1:'0.......5.......',2:'0...5...0...5...',3:'0...3...5...7...',4:'0.0.5.0.0.3.5.7.'},comp={1:'..x...x...x...x.',2:'..x...x...x...x.',3:'..x..xx...x..xx.',4:'..x.x.x...x.x.x.'},
 compfn=harpsi,clen=.12,cg=.13,lead={'*':epiano},lg=.5,fx=fx((hoot,36.5,.35),(lambda:hoot(62,.2),37.2,.3),(lambda:hoot(62,.6),37.6,.35),(boing,39,.35)))
S['chipmunk']=dict(Z,bpm=126,chords=[C,G,F,C,Am,F,G,G],home=C,final=[('L','x'),('R','x')],
 tiles=seq('L+R L+R|L+R . L+R .|L R L R|L2 _ R2 _|L+R . L+R L+R|L R L,R L|R L R,L R|L+R3 _ _ .|L,R L,R L,R L+R'),
 kit=dict(k=(kick,.85,0),s=(snare,.4,.1),h=(hat,.25,.25)),drums={1:dict(k='x...x...',h='..x...x.'),2:dict(k='x...x...',s='..x...x.',h='x.x.x.x.'),3:dict(k='x...x...',s='..x...x.',h='xxxxxxxx'),4:dict(k='x...x...',s='..x...xx',h='xxxxxxxx')},
 bass={k:'0...5...0...5...' for k in (1,2,3,4)},comp={k:'..x...x...x...x.' for k in (1,2,3,4)},bassfn=lambda m,d:brass(m,d)*.9,bg=.45,compfn=banjo,clen=.12,cg=.16,lead={'*':marimba},lg=.7,
 fx=fx((lambda:slide(50,86,1.5),36.2,.2),(boing,39,.4),*[(rim,39+i*.1,.35) for i in range(6)]))
S['donkey']=dict(Z,bpm=120,chords=[D,D,G,D,Em,G,A,A],home=D,final=[('L','x'),('R','x')],
 tiles=seq('L R|L R L R|L L R R|L+R . L+R .|L2 _ R2 _|L,L R L,L R|L,R L L,R R|L+R2 _ L R|L,R L,R L+R L+R'),
 kit=dict(k=(kick,.9,0),s=(clap,.45,0),h=(shaker,.35,.25)),drums={1:dict(k='x...x...',h='x.x.x.x.'),2:dict(k='x...x...',s='....x...',h='x.xxx.xx'),3:dict(k='x...x...',s='....x...',h='xxxxxxxx'),4:dict(k='x..xx...',s='....x..x',h='xxxxxxxx')},
 bass={k:'0...5...0...5...' for k in (1,2,3,4)},comp={1:'..x...x...x...x.',2:'..xx..xx..xx..xx',3:'x.xxx.xxx.xxx.xx',4:'xxxxx.xxxxxxx.xx'},compfn=banjo,clen=.12,cg=.13,lead={'*':brass},lg=.45,
 fx=fx(*[(lambda i=i:slide(48+i,54+i,.09),36.3+i*.2,.28) for i in range(12)],(boing,39,.4)))
S['alpaca']=dict(Z,bpm=112,swing=.15,chords=[Am,G,Am,Em,F,G,Am,E],home=Am,final=[('L','x')],
 tiles=seq('L R|L R L R|L . R .|L2 _ R2 _|L R L,R L|R L R,L R|L3 _ _ R|L,R L R,L R|L,R L,R L R'),
 kit=dict(k=(kick,.9,0),s=(rim,.5,0),h=(shaker,.4,.25),g=(lambda:conga(230),.35,-.3)),drums={1:dict(k='x...x...',h='x.xxx.xx'),2:dict(k='x...x...',s='....x...',h='x.xxx.xx',g='...x..xx'),3:dict(k='x...x...',s='....x...',h='x.xxx.xx',g='x..x..x.'),4:dict(k='x...x...',s='....x..x',h='xxxxxxxx',g='..xx..xx')},
 bass={1:'0.......5.......',2:'0.....0.5.....5.',3:'0...3...5...7...',4:'0..00...5..57...'},comp={k:'..x...x...x...x.' for k in (1,2,3,4)},compfn=organ,clen=.14,cg=.13,lead={'*':flute},lg=.55,
 fx=fx((lambda:slide(50,82,1.),36.5,.2),(lambda:slide(82,50,.5),38.4,.2),(boing,39.1,.35)))
n=sys.argv[1]; o=f'build/{n}'; os.makedirs(o,exist_ok=True); c=S[n]; c['name']=n; build(o,c)

"""python songs.py NAME OUTDIR"""
import sys; from songlib import *
Am,Dm,Em,F,C,G,E,Bb,Gm,A,D,B7=[(45,(57,60,64)),(38,(57,62,65)),(40,(59,64,67)),(41,(57,60,65)),(36,(55,60,64)),(43,(59,62,67)),(40,(56,59,64)),(46,(58,62,65)),(43,(58,62,67)),(45,(57,61,64)),(38,(57,62,66)),(35,(57,59,63))]
Cm,Fm,Ab,Eb=(36,(55,60,63)),(41,(56,60,65)),(44,(56,60,63)),(39,(55,58,63))
def bar(n,s): return s*n
def fx(*ev):
    def f(put,B):
        for fn,b,g in ev: put('lead',fn(),b,g,0,.35)
    return f
boing=lambda:slide(50,74,.35)*np.exp(-5*tt(.35))
S={}
S['hands']=dict(bpm=120,chords=[Dm,Gm,Dm,Bb,Gm,A,F,C,Bb,A,Dm,Bb,Gm,A],home=Dm,rank=dict(L=.1,R=.9),      # disco
 rows=dict(L='r.r.|r.p.s.r. p.s.r.p.|r...p...s...r...p...s...r.p.s...|r.p.r.p.s.r.s.r.p.s.p.s.r.s.p.r.|r.p.r.p.s.p.s.p.r.s.r.s.r.p.s.r.',
           R='r.r.|r.p.s.r. p.s.r.p.|..r...p...s...r...p...s.......p.|p.r.p.r.r.s.r.s.s.p.s.p.p.r.s.p.|p.r.p.r.p.s.p.s.s.r.s.r.p.s.r.p.'),
 final=[('L','r'),('R','p')],kit=dict(k=(kick,.95,0),c=(clap,.6,0),o=(ohat,.25,.2),h=(hat,.16,-.2)),
 drums={1:dict(k='x...x...',o='..x...x.'),2:dict(k='x...x...',c='....x...',o='..x...x.',h='x.xxx.xx'),3:dict(k='x.....x.',c='....x...',h='x.x.x.x.'),4:dict(k='x...x...',c='....x..o',o='..x...x.',h='xxxxxxxx')},
 bass={1:'0.8.0.8.0.8.0.8.',2:'0.8.0.8.0.8.5.8.',3:'0.....0.5.....8.',4:'0.8.0.8.0.8.5.78'},comp={1:'..x...x...x...x.',2:'x..x..x...x..x..',3:'x.......x.......',4:'x..x..x.x..x..x.'},
 compfn=epiano,clen=.2,lead={'r':marimba,'p':epiano,'s':harpsi},fx=fx((lambda:slide(60,92,1.45,'arc'),60.1,.12),(boing,63,.3)))
S['ears']=dict(bpm=108,swing=.33,chords=[C,F,C,Am,F,G,Am,F,C,G,C,F,G,G],home=C,rank=dict(L=.1,X=.5,R=.9),      # reggae
 rows=dict(L='x.x.|x...x...x...x.x.|x...x...x.x.....x...x...x...x...|o--.....o--.....o------.o------.|x.......x.......o--.....x.......',
           R='x.x.|x...x...x...x.x.|..x...x.....x.x...x...x...x...x.|....o--.....o--.o------...x.x.x.|x.......x.......o--.....x.......',
           X='....|................|................................|................................|....x.......x.x.....x.x.....x.x.'),
 final=[('L','x'),('R','x'),('X','x')],kit=dict(k=(kick,.9,0),s=(rim,.45,.1),h=(shaker,.35,.3),g=(lambda:conga(230),.3,-.4)),
 drums={1:dict(k='....x...',h='x.x.x.x.'),2:dict(k='....x...',s='....x...',h='x.xxx.xx'),3:dict(k='........',s='....x...',g='..x..x.x'),4:dict(k='x...x...',s='....x..o',h='xxxxxxxx',g='..x..x.x')},
 bass={1:'0..0..5.0...3.5.',2:'0..0..5.0...3.5.',3:'0.......5.......',4:'0..0..5.8..5.3..'},comp={1:'..x...x...x...x.',2:'..x...x...x...x.',3:'..x.......x.....',4:'..xo..xo..xo..xo'},
 compfn=organ,clen=.11,cg=.17,blen=.3,bg=.65,lead={'X':brass,'*':steelpan},fx=fx((lambda:slide(55,79,1.6,'arc'),60.1,.13),(lambda:conga(120),63,.6)))
S['nose']=dict(bpm=138,chords=[F,C,F,Bb,C,F,Dm,Gm,Bb,C,F,Bb,C,C],home=F,rank=dict(L=.1,X=.5,R=.9),            # ska
 rows=dict(L='x.x.|x.x.x.x.x.x.x...|x...x...x...x...x...x...x...x...|o--.....o--.....o--.....o------.|x.x.....x...x...x.x.....x...x...',
           R='x.x.|x.x.x.x.x.x.x...|x...x...x...x...x...x...x...x...|o--.....o--.....o--.....o------.|....x.x...x...x.....x.x...x.....',
           X='....|................|..x...x...x...x...x...x...x.x.x.|....o--.....o--.....o--.........|......................x.......x.'),
 final=[('L','x'),('R','x'),('X','x')],kit=dict(k=(kick,.85,0),s=(snare,.55,0),h=(hat,.2,.25),o=(ohat,.2,-.2)),
 drums={1:dict(k='x.......',s='....x...',h='x.x.x.x.'),2:dict(k='x.......',s='....x...',h='x.xxx.xx'),3:dict(k='x.......',s='........',h='..x...x.'),4:dict(k='x...x...',s='....x..x',o='..x...x.')},
 bass={1:'0...3...5...3...',2:'0...3...5...8...',3:'0.......5.......',4:'0.3.5.8.5.3.0.5.'},comp={1:'..x...x...x...x.',2:'..x...x...x...x.',3:'..x...x...x...x.',4:'..x...x...x..xx.'},
 compfn=lambda m,d:brass(m,.12),cg=.1,lead={'X':lambda m,d:brass(m-12,d),'*':brass},
 fx=lambda put,B:(put('lead',slide(58,70,1.6*B)*.6+0,58.2,.12,0,.2),put('lead',noise(tt(.9),'band',(700,6500))*np.exp(-5*tt(.9)),60,.6,0,.5),[put('lead',steelpan(m),60.5+i*.25,.12,(-1)**i*.6,.6) for i,m in enumerate((77,81,84,89,84,89,93))],put('drum',kick(),63,.5)))
S['eyes']=dict(bpm=112,chords=[Em,B7,Em,C,Am,B7,Em,C,Am,B7,Em,Am,B7,B7],home=Em,rank=dict(L=.05,U=.65,D=.35,R=.95),motif=(0,1,2,1), # haunted harpsichord
 rows=dict(L='x...|x...x...x...x...|........x...............x...x...|o--.............o------.........|x...x...x...x...x...x...x...x...',
           R='..x.|..x...x...x...x.|............x...............x...|....o--.................o------.|..x...x...x...x...x...x...x...x.',
           U='....|................|x...x.....x.....x...x.....x.....|........o--.....................|.x...x...x...x...x...x...x...x..',
           D='....|................|..x...x.......x...x...x.......x.|............o--.................|...x...x...x...x...x...x...x....'),
 final=[('U','x')],kit=dict(k=(kick,.8,0),s=(rim,.4,.2),h=(shaker,.25,-.2),g=(lambda:conga(95),.4,0)),
 drums={1:dict(k='x.......',s='....x...'),2:dict(k='x.....x.',s='....x...',h='x.x.x.x.'),3:dict(g='x.....xx'),4:dict(k='x...x...',s='....x..x',h='xxxxxxxx')},
 bass={1:'0.......5.......',2:'0...5...8...5...',3:'0...............',4:'0.0.5.0.8.0.5.3.'},comp={1:'....x.......x...',2:'..x.x...x...x...',3:'x.......x.......',4:'..x...x...x...x.'},
 compfn=harpsi,clen=.3,cg=.12,pads=(2,3,4),lead={'U':theremin,'D':lambda m,d:theremin(m-12,d),'*':harpsi},fx=fx((lambda:theremin(76,1.2),60.1,.25),(lambda:marimba(60)+0,62,.3),(lambda:marimba(67),62.5,.3),(lambda:marimba(72),63,.35)))
S['shoulders']=dict(bpm=140,chords=[Cm,Cm,Cm,Ab,Cm,Bb,Ab,Bb,Cm,G,Cm,Ab,Fm,G],home=Cm,rank=dict(L=.15,R=.85),lo=67,       # cowbell phonk
 rows=dict(L='x.x.|x...x...x...x...|x...x...x...x...x.....x.x...x...|o------.........o------.o------.|p...p...p.p.....p...p...p.p.p...',
           R='x.x.|x...x...x...x...|..x...x...x...x...x.x.....x...x.|........o------...x.x.x.o------.|..p...p.....p.p...p...p......p..'),
 final=[('L','x'),('R','x')],kit=dict(k=(kick808,.95,0),c=(clap,.7,0),h=(hat,.22,.2)),
 drums={1:dict(k='x.....x...x.....',c='........x.......',h='x.x.x.x.'),2:dict(k='x.....x...x...x.',c='........x.......',h='x.xxx.xx'),3:dict(k='x...............',c='........x.......',h='x...x...'),4:dict(k='x..x..x...x..x..',c='........x.....o.',h='xxxxxxxx')},
 bass={1:'0.....0...0.....',2:'0.....0...3...5.',3:'0.......0.......',4:'0..0..8...0..3..'},comp={1:'................',2:'x...............',3:'x.......x.......',4:'x.....x.........'},
 bassfn=sub,blen=.42,bg=.5,compfn=pad,clen=.5,cg=.12,lead={'*':cowbell,'p':lambda m,d:cowbell(m,.2)+.0},lg=.5,fx=fx((boing,60.1,.5),(lambda:slide(60,84,1.1,'arc'),60.1,.1),(kick808,63,.6)))
S['neck']=dict(bpm=128,chords=[G,C,G,Em,C,D,G,C,Em,D,G,C,D,D],home=G,rank=dict(L=.1,X=.5,R=.9),                # hoedown
 rows=dict(L='x...|x...x...x...x...|x.......x...x...x.......x...x...|o--.....o--.........o--.o------.|x...x.....x...x.x...x.....x...x.',
           R='..x.|..x...x...x...x.|....x.....x.........x.....x.....|....o--.....o--.o--.............|..x...x.....x.....x...x...x.....',
           X='....|................|..x...x.......x...x...x.......x.|................................|........x.......x.......x...x...'),
 final=[('X','x')],kit=dict(k=(kick,.85,0),s=(snare,.4,0),h=(shaker,.3,.3),c=(clap,.35,0)),
 drums={1:dict(k='x...x...',s='..x...x.'),2:dict(k='x...x...',s='..xo..xo',h='x.x.x.x.'),3:dict(k='x.......',c='....x...'),4:dict(k='x...x...',s='.ox.oxxo',c='....x...',h='xxxxxxxx')},
 bass={1:'0...5...0...5...',2:'0...5...0...5...',3:'0.......5.......',4:'0...5...0.3.5.3.'},comp={1:'..x...x...x...x.',2:'x.oxx.oxx.oxx.ox',3:'..x...x...x...x.',4:'xooxoxoxxooxoxox'},
 compfn=banjo,clen=.2,cg=.12,pads=(),lead={'X':lambda m,d:brass(m,.25),'*':banjo},lg=.5,fx=fx((lambda:slide(57,93,1.3,'arc'),60.1,.13),(rim,62.5,.3),(boing,63,.4)))
S['belly']=dict(bpm=118,chords=[A,D,A,(42,(57,61,66)),D,E,A,D,B7,E,A,D,E,E],home=A,rank=dict(L=.25,R=.75),              # cha-cha
 rows=dict(L='....|................|x...x...x...x...x...x...x...x...|o------.o------.o--.o--.o------.|x...x.x.x...x.x.x.x.x...x.x.x.x.',
           R='x.x.|x...x...x...x.x.|..x...x...x.x.....x...x...x...x.|................................|..x....x..x....x.....xx...x.....'),
 final=[('R','x')],kit=dict(k=(kick,.85,0),s=(rim,.4,.2),h=(shaker,.35,.3),g=(lambda:conga(240),.35,-.35),j=(lambda:conga(170),.4,-.2)),
 drums={1:dict(k='x.......',h='x.x.x.x.',g='......xx'),2:dict(k='x...x...',s='x.....x...x.x...',h='x.xxx.xx',g='..x...xx'),3:dict(j='x..x..x.',h='x...x...'),4:dict(k='x...x...',s='x.....x...x.x...',h='xxxxxxxx',g='..x...xx',j='....x...')},
 bass={1:'0.....5.....8...',2:'0.....5.....8...',3:'0...............',4:'0.....5...8.5...'},comp={1:'x...x...x...x.x.',2:'x...x.x.x...x.x.',3:'x...............',4:'x.xx.x.xx.xx.x.x'},
 compfn=marimba,clen=.3,cg=.13,lead={'L':lambda m,d:theremin(m,min(d,.35)) if d<.35 else marimba(m),'R':brass},lg=.44,fx=fx((lambda:conga(400),60,.6),(lambda:conga(500),60.25,.5),(lambda:conga(620),60.5,.5),(lambda:slide(60,86,1.3,'arc'),60.1,.1)))
Dr={1:dict(k='x...x...',h='..x...x.'),2:dict(k='x...x...',s='....x...',h='x.x.x.x.'),3:dict(k='x.......',s='....x...',h='..x...x.'),4:dict(k='x...x...',s='....x..o',h='xxxxxxxx')}
LR=dict(L=.1,X=.5,R=.9); q=sequence
S['knees']=dict(bpm=144,swing=.33,chords=[F,D,Gm,C,F,D,Gm,C,Dm,A,Dm,Gm,C,C],home=F,rank=LR,                       # charleston
 tiles=q('L R','L R L R L R L R','L R X . L R X . R L X . L,R L X .','L2 _ R2 _ L2 _ R2 _ X3 _ _ . L2 _ R2 _','L X R X L X R X L,R X L,R X L X,R L,R X'),final=[('X','x')],
 kit=dict(k=(kick,.8,0),s=(snare,.4,.1),h=(hat,.25,.25)),drums=Dr,bass={1:'0...5...0...5...',2:'0...3...5...7...',3:'0.......5.......',4:'0...3...5...7...'},comp={1:'x.....x.........',2:'x.....x.........',3:'x...............',4:'x.....x...x...x.'},
 compfn=brass,clen=.2,cg=.12,lead={'X':piano,'*':brass},fx=fx((lambda:slide(60,90,1.2,'arc'),60.1,.12),(boing,63,.4)))
S['lips']=dict(bpm=124,chords=[Am,F,Am,F,C,G,F,G,Am,E,Am,F,C,G],home=Am,rank=LR,                                    # house
 tiles=q('X X','X X X X X X X X','L R X . L R X . R X L X R X L X','X3 _ _ . L2 _ R2 _ X3 _ _ . R2 _ L2 _','L,R X L,R X R,L X R,L X L,R X X . L,R L,R X X'),final=[('X','x')],
 kit=dict(k=(kick,.95,0),s=(clap,.55,0),h=(ohat,.24,.2)),drums={1:dict(k='x...x...',h='..x...x.'),2:dict(k='x...x...',s='....x...',h='..x...x.'),3:dict(k='x.......',s='....x...'),4:dict(k='x...x...',s='....x...',h='..x...xx')},
 bass={1:'..0...0...0...0.',2:'..0..00...0..07.',3:'0...............',4:'..0..00...3..57.'},comp={1:'x..x..x.........',2:'x..x..x...x..x..',3:'x...............',4:'x..x..x...x..x..'},
 compfn=pad,clen=.2,cg=.2,bassfn=acid,bg=.5,lead={'X':lambda m,d:marimba(m)+.0,'*':epiano},fx=fx((lambda:slide(64,95,.25),60.1,.25),(lambda:slide(64,95,.25),61,.2),(boing,63,.4)))
S['thumbs']=dict(bpm=132,chords=[E,Am,E,Am,F,E,Am,E,Dm,E,Am,F,E,E],home=Am,rank=dict(L=.15,R=.85),motif=(0,1,2,0),    # wrestling-ring trumpets
 tiles=q('U+u U+u','U+u D+d U+u D+d U+u D+d U+u D+d','U u D d U u D d U D u d U D u d','U+d D+u U+d D+u U+d . D+u . U+u D+d U+d D+u U+d D+u D+d U+u','U,u D,d U,u D,d U+d D+u U+d D+u U,u D,d U+d D+u U+u D+u U+d D+d',dict(U=('L','u'),D=('L','d'),u=('R','u'),d=('R','d'))),
 final=[('L','u'),('R','u')],kit=dict(k=(kick,.9,0),s=(snare,.5,0),h=(shaker,.35,.2),c=(clap,.4,0)),drums={1:dict(k='x..x..x.',c='....x...'),2:dict(k='x..x..x.',c='....x...',h='x.xxx.xx'),3:dict(k='x.......',s='..x.x.x.'),4:dict(k='x..x..x.',c='....x...',s='......xx',h='xxxxxxxx')},
 bass={1:'0.....0.5...5...',2:'0.....0.5...5...',3:'0...0...0...0...',4:'0..0..0.5..5..3.'},comp={1:'..xx..xx..xx..xx',2:'..xx..xx..xx..xx',3:'x...x...x...x...',4:'x.xx..xxx.xx..xx'},
 compfn=uke,clen=.2,cg=.15,lead={'d':lambda m,d:brass(m-12,d),'u':brass},fx=fx((lambda:slide(60,88,1.3,'arc'),60.1,.12),(lambda:cowbell(79),61,.3),(lambda:cowbell(79),61.5,.3),(lambda:cowbell(79),62,.3)))
S['elbows']=dict(bpm=116,swing=.2,chords=[E,E,A,E,A,E,B7,E,A,E,E,A,B7,B7],home=E,rank=LR,                            # chicken funk
 tiles=q('L+R L+R','L+R L+R L+R L+R L+R L+R L+R,L+R L+R','L R L R L L R R L R L,R L R L R,L R','L2 _ R2 _ L+R2 _ L R L+R3 _ _ . L2 _ R2 _','L+R X L+R X L X R X L+R X,X L+R X,X L,R X L,R X'),final=[('L','x'),('R','x'),('X','x')],
 kit=dict(k=(kick,.95,0),s=(snare,.6,0),h=(hat,.25,.2)),drums={1:dict(k='x.....x...x.....',s='....x.......x...',h='x.x.x.x.'),2:dict(k='x.....x...x..x..',s='....x..o....x...',h='xxxxxxxx'),3:dict(k='x.......',h='x.x.x.x.',s='....x...'),4:dict(k='x..x..x...x..x..',s='....x..o.o..x..o',h='xxxxxxxx')},
 bass={1:'0..0..7.8.......',2:'0..0..7.8..0..7.',3:'0.......0.....7.',4:'0.80..7.8.00.57.'},comp={1:'....x.......x...',2:'..xo..xo..xo..xo',3:'x...............',4:'..xo.xxo..xo.xxo'},
 compfn=harpsi,clen=.09,cg=.13,lead={'X':lambda m,d:slide(m-7,m+5,.16)*.8,'*':epiano},fx=fx((lambda:slide(70,82,.18),60.4,.4),(lambda:slide(70,82,.18),60.8,.4),(lambda:slide(68,88,.5),61.2,.35),(lambda:marimba(88),62.4,.4)))
S['hips']=dict(bpm=112,swing=.3,chords=[C,G,C,A,D,G,F,C,F,C,C,A,D,G],home=C,rank=LR,                                 # ukulele
 tiles=q('L R','L R L R L R L R','L L R R L R L R L,R L R . L,R L R .','L2 _ R2 _ L2 _ R2 _ L3 _ _ . R3 _ _ .','L R X . R L X . L,R X L,R X L X R X'),final=[('X','x')],
 kit=dict(k=(kick,.8,0),s=(rim,.4,0),h=(shaker,.35,.25),g=(lambda:conga(260),.3,-.3)),drums={1:dict(k='x...x...',h='x.x.x.x.'),2:dict(k='x...x...',s='....x...',h='x.xxx.xx',g='...x..xx'),3:dict(h='x.x.x.x.',g='x..x..x.'),4:dict(k='x...x...',s='....x...',h='xxxxxxxx',g='..xx..xx')},
 bass={1:'0.......5.......',2:'0.....0.5.....5.',3:'0.......5.......',4:'0.....0.5...3.5.'},comp={1:'x..xx.xxx..xx.xx',2:'x..xx.xxx..xx.xx',3:'x...x...x...x...',4:'x.xxx.xxx.xxx.xx'},
 compfn=uke,clen=.2,cg=.14,lead={'X':lambda m,d:steelpan(m-12),'*':steelpan},fx=fx((lambda:slide(55,86,1.4,'arc'),60.1,.13),(boing,63,.4)))
S['feet']=dict(bpm=138,swing=.33,chords=[Dm,Dm,Gm,Dm,Gm,A,Dm,A,Dm,Gm,Dm,Gm,A,A],home=Dm,rank=dict(A=.05,B=.35,C=.65,D=.95), # tap jazz
 tiles=q('A D','A D A D A D A D','B C B C A B C D B C B C D C B A','A+D . B+C . A+D . B+C . A+B C+D A+B C+D A+D B+C A+D B+C','A,B D,C A,B D,C A,B C,D A,B C,D D,C B,A D,C B,A A+D B+C A,B C,D'),final=[('A','x'),('D','x')],
 kit=dict(k=(kick,.6,0),s=(rim,.55,.2),h=(hat,.3,.2)),drums={1:dict(h='x...x.x.',k='x.......'),2:dict(h='x...x.x.',k='x...x...',s='....x...'),3:dict(h='....x...'),4:dict(h='x.x.x.x.',k='x...x...',s='....x..x')},
 bass={1:'0...3...5...7...',2:'0...3...5...8...',3:'0...............',4:'0...3...5...7...'},comp={1:'......x.........',2:'......x.......x.',3:'x...............',4:'x.....x...x...x.'},
 compfn=piano,clen=.2,cg=.13,lead={'A':marimba,'D':marimba,'*':lambda m,d:piano(m)},fx=fx((rim,60.5,.6),(rim,60.75,.6),(rim,61,.6),(rim,61.5,.6),(rim,61.75,.6),(rim,63,.9)))
S['fingers']=dict(bpm=126,chords=[C,G,C,F,G,C,Am,E,F,C,Am,F,G,G],home=C,rank=dict(A=.05,B=.35,C=.65,D=.95),motif=(0,1,2,1),  # toy classical
 tiles=q('A B','A B A B A B A B','A B C D D C B A A C B D A D B C','C . C . D . C . C D C D C . C .','A,B C,D D,C B,A A,C B,D A,C B,D A,B C,D D,C B,A A,D B,C A,D B,C'),final=[('C','x')],
 kit=dict(k=(kick,.6,0),s=(rim,.3,0),h=(shaker,.25,.2)),drums=Dr,bass={1:'0.......5.......',2:'0.......5.......',3:'0...............',4:'0...5...8...5...'},comp={1:'..x...x...x...x.',2:'..x.x.x...x.x.x.',3:'x...x...x...x...',4:'x.x.x.x.x.x.x.x.'},
 compfn=piano,clen=.3,cg=.1,pads=(),lead={'*':piano},lg=.5,fx=fx(*[(lambda i=i:piano(72+[0,4,7,12,16,19,24][i]),60.25+i*.3,.3) for i in range(7)]))
S['headbelly']=dict(bpm=120,chords=[Am,F,C,G,Am,F,C,G,F,G,Am,F,E,E],home=Am,rank=dict(L=.85,R=.2),                    # chiptune
 tiles=q('P P','P P P P P P P P','r2 _ r2 _ P P r2 _ P P r2 _ P,P P r2 _','P+r4 P P P P+r4 P P P P+r4 P P,P P P+r4 P,P P P','R4+p p p p R4+p p p p P+r4 P P P R4+p p p,p p',dict(P=('L','p'),r=('R','r'),R=('L','r'),p=('R','p'))),
 final=[('L','p'),('R','p')],kit=dict(k=(kick,.8,0),s=(snare,.4,0),h=(hat,.2,.2)),drums=Dr,bass={1:'0.8.0.8.0.8.0.8.',2:'0.8.0.8.0.8.0.8.',3:'0.8.0.8.0.8.0.8.',4:'0.8.3.8.5.8.7.8.'},comp={1:'x...x...x...x...',2:'x.x.x.x.x.x.x.x.',3:'x...x...x...x...',4:'xxxxxxxxxxxxxxxx'},
 bassfn=chip,bg=.4,compfn=chip,clen=.1,cg=.07,pads=(),lead={'p':chip,'r':lambda m,d:theremin(m,d)*.7},lg=.55,fx=fx(*[(lambda i=i:chip(72+[0,7,12,3,10,15,19,24][i]),60.25+i*.25,.3) for i in range(8)]))
S['wink']=dict(bpm=118,swing=.33,chords=[Dm,C,Dm,F,C,Dm,Dm,A,F,C,Dm,F,C,A],home=Dm,rank=LR,                         # sea shanty
 tiles=q('L+R L+R','L+R L+R L+R L+R L+R L+R L+R L+R','L R L R L L R R L R L R R R L L','L2 _ R2 _ L2 _ R2 _ L3 _ _ . R3 _ _ .','L X R X L X R X L,R X L,R X L R L+R X'),final=[('L','x'),('X','x')],
 kit=dict(k=(kick,.9,0),s=(clap,.5,0),h=(shaker,.3,.2)),drums=Dr,bass={1:'0.......5.......',2:'0...5...0...5...',3:'0.......5.......',4:'0...5...0...3.5.'},comp={1:'....x.......x...',2:'..x.x.x...x.x.x.',3:'x.......x.......',4:'..x.x.x...x.x.x.'},
 compfn=accordion,clen=.18,cg=.2,lead={'X':lambda m,d:brass(m-12,.3),'*':accordion},lg=.6,fx=fx((lambda:slide(82,90,.15),60.6,.3),(lambda:slide(84,92,.15),61,.3),(lambda:slide(82,94,.25),61.4,.3),(kick,63,.5)))
S['voice']=dict(bpm=108,chords=[Dm,A,Dm,Gm,C,F,Bb,A,Gm,A,Dm,Bb,Gm,A],home=Dm,rank=dict(A=.1,O=.5,E=.9),               # opera
 tiles=q('A A','A . A . A . A .','A . O . A O A O A . O . O A O .','A3 _ _ . O3 _ _ . E3 _ _ . A2 _ E2 _','A O E . E O A . A,O E A,O E E3 _ _ .'),final=[('E','x')],
 kit=dict(k=(kick,.9,0),s=(snare,.4,0),h=(hat,.12,.2)),drums={1:dict(k='x.......'),2:dict(k='x.......',s='....x...'),3:dict(k='x.......'),4:dict(k='x...x...',s='..x.x.xx')},
 bass={1:'0.......0.......',2:'0...0...5...5...',3:'0.......0.......',4:'0.0.0.0.5.5.5.5.'},comp={1:'x...x...x...x...',2:'x.xxx.xxx.xxx.xx',3:'x...x...x...x...',4:'xxxxxxxxxxxxxxxx'},
 compfn=accordion,clen=.13,cg=.12,pads=(1,2,3,4),lead={'A':vowel(760,1150),'O':vowel(380,750),'E':vowel(320,2300)},lg=.8,fx=fx(*[(lambda i=i:marimba(90+i*2%9),60.1+i*.12,.25) for i in range(9)],(crash,60.1,.3)))
S['arms']=dict(bpm=130,chords=[Cm,Ab,Cm,Ab,Eb,Bb,Cm,Bb,Ab,Bb,Cm,Ab,Eb,Bb],home=Cm,rank=LR,lo=67,                     # rave
 tiles=q('L+R L+R','L+R L+R L+R L+R L+R L+R L+R L+R','L R L R L L R R L,R L L,R L R L R L','L2 _ R2 _ L+R2 _ L2 _ R2 _ L+R3 _ _ . X2 _','L X R X L+R X L+R X L,R X L,R X L+R X,X L+R X'),final=[('L','x'),('R','x')],
 kit=dict(k=(kick,1,0),s=(clap,.5,0),h=(ohat,.28,.15)),drums={1:dict(k='x...x...',h='..x...x.'),2:dict(k='x...x...',s='....x...',h='..x...x.'),3:dict(s='....x...'),4:dict(k='x...x...',s='....x...',h='x.x.x.x.')},
 bass={1:'..00..00..00..00',2:'..08..08..08..07',3:'0...............',4:'.008.007.008.035'},comp={1:'x..x..x...x..x..',2:'x..x..x...x..x..',3:'x..x..x...x..x..',4:'x..x..x.x.x.x.xx'},
 bassfn=acid,bg=.5,compfn=lambda m,d:pad(m,d)+chip(m,d)[:len(tt(d))]*.4,clen=.17,cg=.2,lead={'X':lambda m,d:acid(m-12),'*':lambda m,d:chip(m)*.6+marimba(m)[:len(chip(m))]},lg=.5,fx=fx((lambda:slide(84,40,1.2),60.1,.2),(lambda:slide(50,84,.45),62.1,.2)))
S['jaw']=dict(bpm=134,swing=.2,chords=[Em,C,Em,B7,Em,Am,Em,B7,C,G,Am,Em,B7,B7],home=Em,rank=LR,                       # skeleton xylophone
 tiles=q('X X','X X X X X X,X X X,X','L R L R X L R X L R X L R X X,X X','X3 _ _ . L2 _ R2 _ X3 _ _ . X2 _ X2 _','X,X L X,X R L R X,X X X,X L X,X R L,R L,R X,X X'),final=[('X','x')],
 kit=dict(k=(kick,.85,0),s=(rim,.55,0),h=(shaker,.3,.2),b=(lambda:cowbell(76),.18,-.3)),drums={1:dict(k='x...x...',b='..x...x.'),2:dict(k='x...x...',s='....x...',h='x.x.x.x.'),3:dict(k='x.......',s='..x...x.'),4:dict(k='x..xx...',s='....x..x',h='xxxxxxxx',b='..x...x.')},
 bass={1:'0...5...0...5...',2:'0...5...0...3.5.',3:'0.......0.......',4:'0.0.5.0.0.0.3.5.'},comp={1:'..x...x...x...x.',2:'..x...x...x...x.',3:'x.......x.......',4:'..x.x.x...x.x.x.'},
 compfn=accordion,clen=.12,cg=.13,lead={'*':lambda m,d:marimba(m+12)*.9+rim()[:1].sum()*0},lg=.75,fx=fx(*[(rim,60.2+i*.14,.5) for i in range(9)],(lambda:slide(88,60,.6),60.6,.15)))
S['wrists']=dict(bpm=122,chords=[Dm,C,Bb,A,Dm,C,Bb,A,Gm,A,Dm,Bb,A,A],home=Dm,rank=dict(L=.2,R=.8),motif=(0,2,1,3),     # flamenco
 tiles=q('L R','L R L R L R L R','L L R R L,L R L,L R L+R . L+R . L,R L,R L+R .','L3 _ _ . R3 _ _ . L+R3 _ _ . L2+R . L+R2 .','L,R L+R L,R L+R L,L R,R L,L R,R L+R . L+R . L,R L,R L,R L+R'),final=[('L','x'),('R','x')],
 kit=dict(k=(kick,.7,0),s=(clap,.5,.2),h=(rim,.35,-.2),g=(lambda:conga(200),.4,0)),drums={1:dict(g='x..x..x.',s='....x...'),2:dict(g='x..x..x.',s='..x...x.',h='x.xxx.xx'),3:dict(g='x.......',h='x.xxx.xx'),4:dict(k='x..x..x.',s='..x..xx.',h='xxxxxxxx',g='x..x..xx')},
 bass={1:'0.......0.......',2:'0.....0.5...5...',3:'0.......0.......',4:'0..0..0.5..5..3.'},comp={1:'x..x..x.x..x..x.',2:'x.xx.xx.x.xx.xx.',3:'x...x...x...x...',4:'x.xxxxx.x.xxxxxx'},
 compfn=uke,clen=.2,cg=.17,lead={'L':uke,'R':lambda m,d:uke(m)+marimba(m)*.3},lg=.75,fx=fx(*[(rim,60.1+i*.2,.45) for i in range(8)],(clap,63,.4)))
S['breath']=dict(bpm=104,chords=[Em,C,G,D,Em,C,G,D,Am,B7,Em,C,Am,B7],home=Em,rank=dict(L=.15,R=.85),                   # mock-epic dragon brass
 tiles=q('R R','R . R . R . R .','L2 _ R . L2 _ R . L2 _ R . L2 _ R R','L3 _ _ R L3 _ _ R L3 _ _ R L3 _ _ R','L R,R L R,R L R,R L R,R R,R R,R L R L3 _ _ R'),final=[('R','x')],
 kit=dict(k=(kick,1,0),s=(snare,.5,0),t=(lambda:conga(95),.7,0),h=(shaker,.25,.2)),drums={1:dict(k='x.......',t='....x.x.'),2:dict(k='x...x...',t='..x...xx',h='x.x.x.x.'),3:dict(k='x.......',t='x.x.x.xx'),4:dict(k='x..xx...',s='....x..x',t='..x..xx.',h='xxxxxxxx')},
 bass={1:'0...0...0...0...',2:'0.0.0.0.0.0.5.5.',3:'0...............',4:'0.000.000.005.5.'},comp={1:'x...............',2:'x.....x.x.....x.',3:'x...............',4:'x..x..x.x..x..x.'},
 compfn=brass,clen=.25,cg=.14,pads=(1,2,3,4),lead={'L':lambda m,d:theremin(m-12,d)*.6,'R':brass},lg=.6,fx=fx((lambda:slide(48,84,.7),60.1,.2),(crash,61.2,.4),(lambda:slide(90,96,.12),62.5,.3)))
c=S[sys.argv[1]]; c['name']=sys.argv[1]; build(sys.argv[2],c)

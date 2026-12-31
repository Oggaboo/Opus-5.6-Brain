"""python animals.py NAME stills b1 b2.. | video : warps one public-domain photo in time with the chart and joins it under the game half"""
import cv2,json,sys,subprocess as sp,numpy as np
W,H=1080,960; f32=np.float32
cl=lambda v,a=0.,b=1.: min(b,max(a,v))
def ss(v): v=np.clip(v,0,1); return v*v*(3-2*v)
def back(v): q=cl(v)-1; return 1+2.7*q**3+1.7*q*q
def act(b,lane):
    v=0
    for o in S['tiles']:
        d=b-o['b']; h=o['d'] or .1
        if o['lane']!=lane or d<-.42 or d>h+.45: continue
        q=-.16*np.sin(np.pi*cl((d+.42)/.26)) if d<-.16 else ss((d+.16)/.16) if d<0 else 1 if d<h else 1-back((d-h)/.45)
        if abs(q)>abs(v): v=float(q)
    return v
def grid(x0,y0,w,oh=H): s=w/W; X,Y=np.meshgrid(np.arange(W,dtype=f32),np.arange(oh,dtype=f32)); return X*s+x0,(Y-(oh-H))*s+y0
def rm(im,X,Y,m=cv2.INTER_CUBIC): return cv2.remap(im,X.astype(f32),Y.astype(f32),m,borderMode=cv2.BORDER_REFLECT)
def bulge(X,Y,c,R,a):                              # a>0 swells, a<0 shrinks, nothing moves beyond R
    dx,dy=X-c[0],Y-c[1]; r2=(dx*dx+dy*dy)/(R*R); w=np.where(r2<1,(1-r2)**2,0)*a; return X-dx*w,Y-dy*w
def over(base,fg,a): return base*(1-a)+fg*a
class Owl:
    def __init__(s):
        s.im=cv2.imread('photos/owl.jpg').astype(f32); s.g=grid(555,150,1050); Y,X=np.mgrid[0:s.im.shape[0],0:s.im.shape[1]].astype(f32); s.E=[]
        for c,rx,ry,brow,off in (((887,500),66,64,((835,412),(950,487)),(105,-175)),((1284,512),86,78,((1200,496),(1362,433)),(-70,-190))):
            x0,x1,y0,y1=c[0]-110,c[0]+110,c[1]-100,c[1]+110; x,y=X[y0:y1,x0:x1],Y[y0:y1,x0:x1]; (ax,ay),(bx,by)=brow; bl=ay+(x-ax)*(by-ay)/(bx-ax)
            r=np.sqrt(((x-c[0])/rx)**2+((y-c[1])/ry)**2); m=cv2.GaussianBlur((ss((1.03-r)/.06)*ss((y-bl+2)/5)).astype(f32),(0,0),1.2)
            tex=s.im[y0+off[1]:y1+off[1],x0+off[0]:x1+off[0]]; tex=.62*tex+.38*cv2.GaussianBlur(tex,(0,0),14); u=(x-c[0])/rx
            bot=c[1]+ry*(.06+.42*np.sqrt(np.clip(1-u*u,0,1))); s.E.append(((x0,x1,y0,y1),m[...,None],tex,y,np.maximum(bl,c[1]-ry),bot,r))
        h=np.zeros(s.im.shape[:2],np.uint8); cv2.fillPoly(h,[np.array([(1080,228),(960,248),(860,300),(780,365),(722,430),(705,560),(712,650),(735,735),(800,790),(900,815),(1010,832),(1130,832),(1270,812),(1390,770),(1480,700),(1512,620),(1518,520),(1490,440),(1430,350),(1350,290),(1230,240)],np.int32)],255); s.head=cv2.GaussianBlur(h.astype(f32)/255,(0,0),7)
        # what is behind the head: plain grey, and the body carried up under it as a dome of feathers
        X,Y=s.g; q=s.im[60:400,20:520].reshape(-1,3).mean(0); q2=s.im[60:400,1700:2030].reshape(-1,3).mean(0); t=np.clip(X/2048,0,1)[...,None]; bg=q*(1-t)+q2*t+cv2.GaussianBlur(np.random.RandomState(1).randn(H,W).astype(f32),(0,0),.8)[...,None]*3
        body=rm(s.im,X,Y+190*np.exp(-((X-1085)/520)**4)); dome=ss((Y-(610+.00052*(X-1085)**2+.0000000016*(X-1085)**4))/16)[...,None]; s.plate=over(bg,body,dome)
        side=ss((np.abs(X-1085)-490)/50)[...,None]; s.plate=over(s.plate,rm(s.im,X,Y),side*1.0)
    def frame(s,b):
        im=s.im.copy(); k=[cl(act(b,'L')),cl(act(b,'R'))]; X,Y=s.g
        if b>39.2: k=[max(q,cl(1-abs(b-39.45)/.18)) for q in k]
        for ((x0,x1,y0,y1),m,tex,y,top,bot,r),q in zip(s.E,k):
            if q<=.01: continue
            e=top-6+(bot-top+6)*q; a=(ss((e-y)/3+.5))[...,None]*m; sh=(.86+.16*ss((e-y)/60))*(1.02-.20*ss((r-.7)/.35))
            lo=r*0+y0+400; lo=bot+(1-q)*95; al=(ss((y-lo)/3+.5))[...,None]*m; low=tex[::-1]*(.80+.16*ss((y-lo)/30))[...,None]*np.array([.95,.98,1.0])
            lid=tex*sh[...,None]*np.array([.93,.97,1.0]); roi=im[y0:y1,x0:x1]; roi[:]=over(roi,low,al); roi[:]=over(roi,lid,a)
            lash=np.exp(-((y-e)/4.2)**2)[...,None]*m*cl(q*3)*.95; roi[:]=over(roi,np.array([26,32,42.]),lash)
            crease=np.exp(-((y-(top+(e-top)*.42))/2.4)**2)[...,None]*m*q*.35; roi[:]=over(roi,np.array([40,50,64.]),crease)
        for c,q in zip(((887,560),(1284,580)),k):                              # cheek pushes up, brow comes down
            w=np.exp(-((X-c[0])/90)**2-((Y-c[1]-30)/60)**2)*q; Y=Y+16*w; w=np.exp(-((X-c[0])/110)**2-((Y-c[1]+150)/45)**2)*q; Y=Y-9*w
        f=rm(im,X,Y); u=(b-36.7)/2.4
        if 0<u<1:                                                              # owls really can turn their heads
            th=2*np.pi*ss(u); cx,cy=1085,520; dx,dy=X-cx,Y-cy; Xr,Yr=cx+dx*np.cos(th)+dy*np.sin(th),cy-dx*np.sin(th)+dy*np.cos(th)
            m=cv2.remap(s.head,Xr.astype(f32),Yr.astype(f32),1)[...,None]; g=over(s.plate,rm(im,Xr,Yr),m); f=over(f,g,float(ss(min(u,1-u)/.06)))
        return f
class Chipmunk:
    def __init__(s):
        im=cv2.imread('photos/chipmunk.jpg'); im=cv2.fastNlMeansDenoisingColored(im,None,4,6,5,15); im=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4); g=cv2.GaussianBlur(im,(0,0),2.2)
        s.im=np.clip(im.astype(f32)*1.7-g.astype(f32)*.7,0,255); s.g=grid(330,122,640)
    def frame(s,b):
        X,Y=s.g; u=(b-36.4)/2.5; G=0; pop=b-38.9
        if 0<u<1: G=ss(u)*(1+.05*np.sin(b*22)*u)
        for c,h in (((478,478),'L'),((818,478),'R')):
            q=act(b,h); a=-.42+.92*q
            if 0<u<1: a=-.42+1.15*G
            if 0<=pop<1.1: a=-.62*(1-ss(pop/1.0)*.32)+.12*np.exp(-pop*5)*np.sin(pop*38)
            X,Y=bulge(X,Y,c,200,a)
        if 0<u<1:
            X,Y=bulge(X,Y,(648,470),420,.42*G)
            for c in ((555,320),(735,318)): X,Y=bulge(X,Y,c,70,.55*G)
        f=rm(s.im,X*2+.5,Y*2+.5)
        if 0<=pop<1.1:
            t=pop*60/S['bpm']; r=np.random.RandomState(4)
            for i in range(16):
                a=-np.pi*r.rand(); v=500+900*r.rand(); x,y=540+np.cos(a)*v*t,610+np.sin(a)*v*t+1900*t*t; p=(int(x),int(y)); z=int(17+11*r.rand()); an=float(r.rand()*360+t*500)
                for col,e in (((43,18,21),6),((64,129,201),0)): cv2.ellipse(f,p,(z+e,int(z*1.3)+e),an,0,360,col,-1,cv2.LINE_AA)
                cv2.ellipse(f,p,(z+3,int(z*1.3)+3),an,180,360,(36,74,122),-1,cv2.LINE_AA)
        return f
class Donkey:
    def __init__(s):
        im=cv2.imread('photos/donkey.jpg').astype(f32)[:1560]; P=360; s.P=P; h,w=im.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(f32); d=im[...,0]-im[...,2]
        a=1-ss((d-18)/52); hard=(a>.35).astype(np.uint8); ff=(1-hard).copy(); n,lab=cv2.connectedComponents(ff); keep=np.zeros_like(ff)
        for i in range(1,n):
            if (lab==i).sum()>60000: keep|=(lab==i).astype(np.uint8)
        inside=cv2.erode(1-keep,np.ones((9,9),np.uint8)); a=np.maximum(a,inside).astype(f32)
        q=(a<.02)&(Y<1450); A=lambda x,y: np.stack([np.ones_like(x),x,y,x*y,x*x,y*y],-1); xs,ys=X[q][::97]/1000,Y[q][::97]/1000; C=np.linalg.lstsq(A(xs,ys),im[q][::97],rcond=None)[0]
        Y2,X2=np.mgrid[0:h+P,0:w+2*P].astype(f32); s.sky=np.clip(A((np.clip(X2-P,-120,w+120))/1000,np.maximum(Y2-P,-60)/1000)@C,0,255).astype(f32)
        pad=lambda z:cv2.copyMakeBorder(z,P,0,P,P,cv2.BORDER_CONSTANT,value=0); sk=s.sky[P:,P:P+w]; fg=np.clip((im-(1-a[...,None])*sk)/np.maximum(a[...,None],.12),0,255); fg=np.where(a[...,None]>.95,im,np.minimum(fg,np.array([150,150,165]))).astype(f32)
        def poly(pts,bl):
            m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.array(pts,np.int32)],255); return cv2.GaussianBlur(m.astype(f32)/255,(0,0),bl)
        L=poly([(280,-9),(520,-9),(560,300),(585,520),(560,585),(505,612),(462,612),(420,560),(300,420)],4); R=poly([(990,-9),(1010,560),(960,640),(885,640),(800,612),(722,590),(745,510),(800,360),(860,150)],4)
        s.fg=pad(fg); s.head=pad(a*(1-L)*(1-R)); LL=poly([(280,-9),(520,-9),(560,300),(600,520),(600,640),(500,680),(450,640),(420,560),(300,420)],3); RR=poly([(990,-9),(1010,560),(985,640),(900,690),(790,690),(712,600),(745,500),(800,360),(860,150)],3); s.ears=[(pad(a*LL),(512+P,600+P),-1),(pad(a*RR),(832+P,612+P),1)]; s.g=grid(-95+P,-52+P,1680)
    def frame(s,b):
        X,Y=s.g; u=(b-36.7)/2.3; fly=0<u<1; lift=np.sin(np.pi*cl(u))*85 if fly else 0; Yh=Y+lift+(np.sin(b*40)*3 if fly else 0); f=rm(s.sky,X,Y,cv2.INTER_LINEAR)
        fgs=[]
        for (al,p,sd),h in zip(s.ears,'LR'):
            q=act(b,h); reps=[0]
            if fly: th=sd*2*np.pi*9*ss(u); reps=[-.16,0,.16]
            else: th=sd*(1.42*q)
            acc=0;al_=0
            for o in reps:                                                     # three copies when spinning = motion blur
                t=th+o; dx,dy=X-p[0],Yh-p[1]; Xs,Ys=p[0]+dx*np.cos(t)+dy*np.sin(t),p[1]-dx*np.sin(t)+dy*np.cos(t); m=cv2.remap(al,Xs.astype(f32),Ys.astype(f32),1)[...,None]/len(reps); acc=acc+rm(s.fg,Xs,Ys)*m; al_=al_+m
            f=f*(1-al_)+acc
        m=cv2.remap(s.head,X.astype(f32),Yh.astype(f32),1)[...,None]; return over(f,rm(s.fg,X,Yh),m)
class Alpaca:
    def __init__(s):
        im=cv2.imread('photos/alpaca.jpg'); h,w=im.shape[:2]; m=np.full((h,w),cv2.GC_PR_BGD,np.uint8); m[:640]=0; m[:,:180]=0; m[:,1080:]=0; cv2.fillPoly(m,[np.array([(480,880),(500,690),(560,690),(600,740),(820,740),(900,740),(950,740),(945,900),(900,1010),(900,1080),(955,1180),(960,2047),(330,2047),(350,1200),(480,1090)])],cv2.GC_PR_FGD); cv2.fillPoly(m,[np.array([(520,800),(860,800),(880,980),(850,1090),(925,1210),(925,2040),(375,2040),(385,1230),(520,1120),(530,980)])],cv2.GC_FGD)
        z=np.zeros((1,65)); cv2.grabCut(im,m,None,z,z.copy(),4,cv2.GC_INIT_WITH_MASK); a=((m==1)|(m==3)).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(a); a=(lab==1+np.argmax(st[1:,4])).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); s.a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)).astype(f32),(0,0),2.0)
        s.im=im.astype(f32); big=cv2.dilate(a,np.ones((75,75),np.uint8)); sm=cv2.resize(im,None,fx=.25,fy=.25); s.bg=cv2.resize(cv2.GaussianBlur(cv2.inpaint(sm,cv2.resize(big,(sm.shape[1],sm.shape[0]),interpolation=0),9,cv2.INPAINT_TELEA),(0,0),1.2),(w,h)).astype(f32); keep=cv2.GaussianBlur(1-big.astype(f32),(0,0),8)[...,None]; s.bg=over(s.bg,s.im,keep); s.g=grid(125,640,1050,1920)
    def full(s,b,game):
        X,Y=s.g; d=cl(act(b,'R'),-.2,1.1)-cl(act(b,'L'),-.2,1.1); u=(b-36.6)/2.6; up=0; tw=0
        if 0<u<1: up=(ss(u/.32)*(1-ss((u-.8)/.2)))*470+0*u; tw=np.sin(cl((u-.36)/.42)*2*np.pi)*.95; d=d+tw
        k=1-ss((Y+up-1190)/230)
        Xs=X-d*135*k; Ys=Y+up; t=d*.07; cx,cy=690,1230; hx,hy=Xs-cx,Ys-cy; Xs,Ys=Xs+(hy*np.sin(t))*k*1.0,Ys-(hx*np.sin(t))*k
        f=np.empty((1920,W,3),f32); f[:H]=game; f[H:]=rm(s.bg,X[H:],Y[H:],1); y0=0 if up>1 else H; Xs,Ys=Xs[y0:],Ys[y0:]
        m=cv2.remap(s.a,Xs.astype(f32),Ys.astype(f32),1,borderValue=0)[...,None]; f[y0:]=over(f[y0:],rm(s.im,Xs,Ys),m); return f
n,mode,*ts=sys.argv[1:]; S=json.load(open(f'build/{n}/song.json')); A=dict(owl=Owl,chipmunk=Chipmunk,donkey=Donkey,alpaca=Alpaca)[n]()
def comp(b,game): return np.clip(A.full(b,game) if n=='alpaca' else np.vstack([game,A.frame(b)]),0,255).astype(np.uint8)
if mode=='stills':
    sp.run(['node','render.js',n,'stills',*ts],check=True); L=[cv2.resize(comp(float(b),cv2.imread(f'build/{n}/s{i}.jpg')),None,fx=.28,fy=.28,interpolation=3) for i,b in enumerate(ts)]; cv2.imwrite(f'build/{n}/sheet.jpg',np.hstack(L))
else:
    ps=[l.split()[1] for l in open(f'build/{n}/parts.txt')]; open(f'build/{n}/p2.txt','w').write('\n'.join('file '+p for p in ps)); r=sp.Popen(['ffmpeg','-v','error','-f','concat','-i',f'build/{n}/p2.txt','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE)
    w=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-vf','scale=out_range=tv:out_color_matrix=bt709','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'build/{n}/full.mp4'],stdin=sp.PIPE); i=0
    while True:
        q=r.stdout.read(W*H*3)
        if len(q)<W*H*3: break
        w.stdin.write(comp(i/60*S['bpm']/60,np.frombuffer(q,np.uint8).reshape(H,W,3)).tobytes()); i+=1
    w.stdin.close(); w.wait(); print(n,i,'frames')

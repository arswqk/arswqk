"""AVM ve akvaryum. Kullanim: python harita.py doku_klasoru gecici_klasor"""
import sys,json,math,numpy as np
from kit import *
D,T=sys.argv[1:3]; K=Kit(); K.atlas=json.load(open(f'{D}/atlas.json')); r=K.R
FL,AK=('dff4ff','ffd9a0')
u=lambda a,b:float(r.uniform(a,b))
# ---------------- esyalar
def floresan(o,x,y,z,uz=1.2,eks='x',g=5,kat='B',renk='dceaff',lam=True):
    h=(uz/2,.03,.09) if eks=='x' else (.09,.03,uz/2); K.kut(o,'metal',(x,y-.03,z),h,'b8bcbc'); i=(uz/2-.04,.012,.055) if eks=='x' else (.055,.012,uz/2-.04); K.kut(o,'isik'+kat,(x,y-.068,z),i,renk,yuv=.004)
    if lam: K.lamba((x,y-.16,z),renk,g,kat,.12)
def acil(o,p,n,renk='ff2010',g=2.2): p=np.array(p,float);n=np.array(n,float); K.sil(o,'metal',p+n*.03,.075,.03,'707070',R=yone(n)); K.torna(o,'isikA',p+n*.05,[(.055,0),(.055,.05),(.035,.09),(0,.1)],renk,12,yone(n)); K.lamba(p+n*.25,renk,g,'A',.06)
def masa(o,x,z,w=1.4,d=.7,h=.75,r_='6a4a30',mat='ahsap',carp=True,don=0):
    R=rot(y=don); c=v3(x,0,z); K.kut(o,mat,c+v3(0,h-.025,0),(w/2,.025,d/2),r_,R=R)
    for a in(-1,1):
        for b in(-1,1): K.kut(o,'metal',c+R@v3(a*(w/2-.06),h/2-.025,b*(d/2-.06)),(.022,h/2-.025,.022),'50545a',R=R)
    if carp: q=max(w,d) if don%180 else 0; K.carp(x-w/2,z-d/2,x+w/2,z+d/2,h-.1 if h>1 else 0,h)
def sandalye(o,x,z,don=0,r_='c83c50',dev=False):
    R=rot(y=don); 
    if dev: R=R@rot(x=88)
    c=v3(x,.24 if dev else 0,z); f=lambda *a:c+R@v3(*a); K.kut(o,'vinil',f(0,.44,0),(.2,.025,.2),r_,R=R,yuv=.02); K.kut(o,'vinil',f(0,.72,-.19),(.19,.13,.02),r_,R=R@rot(x=-8),yuv=.02)
    for a in(-1,1): K.boru(o,'metal',[f(a*.18,0,.18),f(a*.17,.42,.17)],.012,'9a9ea0',6); K.boru(o,'metal',[f(a*.18,0,-.2),f(a*.17,.45,-.18),f(a*.17,.84,-.2)],.012,'9a9ea0',6)
def bank(o,x,z,don=0,r_='7a5432'):
    R=rot(y=don)
    for i in range(4): K.kut(o,'ahsap',v3(x,.45,z)+R@v3(0,0,-.18+i*.12),(.9,.02,.05),r_,R=R)
    for a in(-1,1): K.kut(o,'metal',v3(x,.215,z)+R@v3(a*.7,0,0),(.03,.215,.2),'3c4046',R=R)
    w=(.9,.25) if don%180==0 else (.25,.9); K.carp(x-w[0],z-w[1],x+w[0],z+w[1],0,.5)
def saksi(o,x,z,b=1.,dal=9):
    K.torna(o,'beton',(x,0,z),[(.28*b,0),(.36*b,.5*b),(.42*b,.55*b),(.42*b,.6*b),(.34*b,.6*b),(.32*b,.5*b),(0,.5*b)],'c8bfae',14,carp=.4*b); K.boru(o,'ahsap',[(x,.45*b,z),(x+.05,1.1*b,z+.03),(x-.02,1.7*b,z)],[.05*b,.03*b],'5a4228',6,4)
    for i in range(dal):
        a=i/dal*6.28+u(0,.4);L_=u(.6,1.)*b;y=1.6*b;P=[(x,y,z),(x+math.cos(a)*L_*.45,y+.32*b,z+math.sin(a)*L_*.45),(x+math.cos(a)*L_*.85,y+.05*b,z+math.sin(a)*L_*.85),(x+math.cos(a)*L_,y-.45*b,z+math.sin(a)*L_)]; Y=yumusat(np.array(P,float),3); n=len(Y); w=np.sin(np.linspace(.25,3.0,n))*.11*b; s=np.array([-math.sin(a),0,math.cos(a)]); V=np.concatenate([Y-s*w[:,None]-(0,.03,0),Y,Y+s*w[:,None]-(0,.03,0)]); I=[]
        for j in range(n-1):
            for q in(0,n): A=q+j;I+=[(A,A+n,A+n+1),(A,A+n+1,A+1),(A,A+n+1,A+n),(A,A+1,A+n+1)]
        K.ag(o,'pelus',V,np.tile((0,1,0),(len(V),1)),V[:,[0,2]],I,'5a5a24' if i%3 else '6e4a20')
def cop(o,x,z,dev=False): K.torna(o,'metal',(x,.0 if not dev else .28,z),[(0,.01),(.24,.01),(.27,.75),(.29,.78),(.26,.8),(.22,.75),(.2,.1),(0,.1)],'5a7a72',14,rot(x=90,z=30) if dev else None,carp=.27)
def dolap(o,x,z,don=0,n=3,r_='4a7a86'):
    R=rot(y=don)
    for i in range(n):
        c=v3(x,.95,z)+R@v3((i-(n-1)/2)*.46,0,0); K.kut(o,'metal',c,(.225,.95,.24),r_,R=R,yuv=.01); K.kut(o,'metal',c+R@v3(0,0,.245),(.2,.9,.008),r_,R=R,yuv=.004); K.kut(o,'metal',c+R@v3(.14,.0,.262),(.012,.06,.012),'c8c8c8',R=R)
        for j in range(4): K.kut(o,'isik0',c+R@v3(0,.62+j*.045,.256),(.1,.007,.002),'050505',R=R,yuv=.001)
    w=n*.23; a=(w,.25) if don%180==0 else (.25,w); K.carp(x-a[0],z-a[1],x+a[0],z+a[1],0,1.9)
def monitor(o,p,don=0,b=.5,mat='ekran',uv=(0,0,1,1),egik=0):
    R=rot(y=don)@rot(x=egik); p=np.array(p,float); K.kut(o,'vinil',p,(b/2+.03,b*.375+.03,b*.3),'2a2c30',R=R,yuv=.03); K.yuzey(o,mat,p+R@v3(-b/2,b*.375,b*.3+.004),R@v3(b,0,0),R@v3(0,-b*.75,0),uv=uv,lm=False)
def atari(o,x,z,don,r_,i):
    R=rot(y=don);c=v3(x,0,z);f=lambda *a:c+R@v3(*a)
    for a in(-1,1): 
        pr=[(.0,0),(.62,0),(.62,.85),(.5,.95),(.36,1.05),(.42,1.65),(.55,1.72),(.55,1.95),(.0,1.95)]; P=[f(a*.33,y,zz-.3) for zz,y in pr]; k=len(P); I=[(0,j,j+1) for j in range(1,k-1)]; I+=[(q[0],q[2],q[1]) for q in I]; K.ag(o,'vinil',P,np.tile(R@v3(a,0,0),(k,1)),[(zz,y) for zz,y in pr],I,r_)
    K.kut(o,'vinil',f(0,.42,-.0),(.32,.42,.28),r_,R=R); K.kut(o,'vinil',f(0,.9,.16),(.32,.03,.16),'222228',R=R@rot(x=12)); K.kut(o,'vinil',f(0,1.0,-.28),(.32,.95,.02),'18181c',R=R); K.kut(o,'vinil',f(0,1.95,-.02),(.33,.02,.27),r_,R=R); K.yuzey(o,'ekran',f(-.3,1.62,-.02),R@v3(.6,0,0),R@v3(0,-.52,.06),uv=(.5,0,1,.5) if i%2 else (0,.5,.5,1),lm=False); K.yuzey(o,'isikB' if i%2 else 'isikA',f(-.31,1.93,.225),R@v3(.62,0,0),R@v3(0,-.19,0),L(r_)*.8+.1,lm=False)
    for q in(-.18,.05,.12,.19): K.sil(o,'vinil',f(q,.965 if q>0 else 1.0,.18),.022 if q>0 else .012,.012 if q>0 else .05,'e03030' if q!=.12 else 'f0c020',8)
    K.carp(*(x-.35,z-.35,x+.35,z+.35),0,1.95)
def otomat(o,x,z,don): R=rot(y=don);c=v3(x,0,z); K.kut(o,'metal',c+v3(0,.95,0),(.45,.95,.38),'1f5f8f',R=R,yuv=.03); K.yuzey(o,'isikA',c+R@v3(-.4,1.75,.385),R@v3(.55,0,0),R@v3(0,-1.15,0),'2a6a86',lm=False); [K.kut(o,'vinil',c+R@v3(-.33+i*.1,1.6-j*.23,.40),(.03,.06,.012),('d03030','e0b020','30a060','e0e0e0')[(i*3+j)%4],R=R) for i in range(5) for j in range(5) if r.random()<.6]; K.kut(o,'metal',c+R@v3(-.1,.35,.385),(.28,.1,.01),'101010',R=R); K.lamba(c+R@v3(-.1,1.2,.8),'50b0ff',1.6,'A'); K.carp(x-.45,z-.45,x+.45,z+.45,0,1.9)
def balonlar(o,x,z,n=6,y=2.2,ip=0):
    for i in range(n):
        a=i/n*6.28+u(0,.5);q=u(.1,.38);yy=y+u(-.35,.35);c=v3(x+math.cos(a)*q,yy,z+math.sin(a)*q);s=u(.14,.19); K.torna(o,'vinil',c,[(0,-s*1.25),(s*.35,-s*1.05),(s*.8,-s*.45),(s,.1*s),(s*.85,s*.65),(s*.45,s*1.02),(0,s*1.12)],('d8283c','f0b820','2a9ab0','8a3aa0','e8702a','e85a90')[i%6],12); K.boru(o,'isik0',[c-(0,s*1.2,0),(x+u(-.05,.05),(ip+yy)/2,z+u(-.05,.05)),(x,ip,z)],.0025,'c0c0c0',3,4)
def flama(o,a,b,n=14,sark=.6):
    a,b=np.array(a,float),np.array(b,float); P=[a+(b-a)*t-v3(0,4*sark*t*(1-t),0) for t in np.linspace(0,1,n+1)]; K.boru(o,'isik0',P,.006,'c8c0b0',4); d=(b-a);d[1]=0;d/=np.linalg.norm(d);nn=np.cross(d,(0,1,0))
    for i in range(n): c=(P[i]+P[i+1])/2;w=np.linalg.norm(b-a)/n*.36; V=[c-d*w,c+d*w,c-v3(0,w*2.3,0)+nn*u(-.08,.08)]; K.ag(o,'kadife',V+V,[nn]*3+[-nn]*3,[(0,0),(.3,0),(.15,.4)]*2,[(0,2,1),(3,4,5)] if np.cross(V[2]-V[0],V[1]-V[0])@nn>0 else [(0,1,2),(3,5,4)],('d8283c','f0b820','2a9ab0','8a3aa0','e8702a')[i%5])
def raf(o,x,z,don,w=2.4,h=2.,kat=4,r_='e8c040',oyuncak=True,tek=False):
    R=rot(y=don);c=v3(x,0,z);f=lambda *a:c+R@v3(*a); K.kut(o,'ahsap',f(0,h/2,-.0 if not tek else -.2),(w/2,h/2,.015),r_,R=R)
    for a in(-1,1): K.kut(o,'ahsap',f(a*w/2,h/2,0),(.02,h/2,.42 if not tek else .21),r_,R=R)
    for j in range(kat):
        y=.08+j*(h-.15)/kat
        for s in((1,) if tek else (1,-1)):
            zz=.21*s if not tek else 0; K.kut(o,'ahsap',f(0,y,zz),(w/2-.02,.014,.2),'c8b090',R=R)
            if not oyuncak: continue
            q=-w/2+.18
            while q<w/2-.15:
                t=r.integers(6); s_=u(.07,.13); renk=('d8283c','f0b820','2a9ab0','8a3aa0','e8702a','58a848','e85a90','e8e0d0')[r.integers(8)]; p=f(q,y+.015,zz+u(-.04,.05)*s)
                if r.random()<.2: q+=.2;continue
                if t<=1: K.kut(o,'vinil',p+v3(0,s_*1.1,0),(s_*.9,s_*1.1,s_*.7),renk,R=R@rot(y=u(-20,20)),yuv=.006)
                elif t==2: K.torna(o,'vinil',p+v3(0,s_,0),[(0,-s_)]+[(math.sin(a)*s_,-math.cos(a)*s_) for a in np.linspace(.4,2.7,6)]+[(0,s_)],renk,10)
                elif t==3: [K.kut(o,'ahsap',p+v3(0,.05+i*.09,0),(.045,.045,.045),('d8283c','f0b820','2a9ab0')[i],R=rot(y=u(0,90))) for i in range(int(r.integers(1,4)))]
                elif t==4: K.torna(o,'vinil',p,[(0,0),(s_*.9,0),(s_*.75,.03),(s_*.7,.06),(s_*.5,.07),(s_*.45,.1),(s_*.25,.11),(0,.16)],renk,10)
                else: PEL_=K.yer.setdefault('ayi',K.yontul(ayi(),420)); K.yontu(o,'pelus',None,0,p,R@rot(y=0 if s>0 else 180)@rot(x=-8),s_*1.5,once=PEL_)
                q+=s_*2+.05
    a=(w/2,.42 if not tek else .22) if don%180==0 else (.42 if not tek else .22,w/2); K.carp(x-a[0],z-a[1],x+a[0],z+a[1],0,h)
def ayi():
    p=Parca('ayi',0,0,.035); B='9a6a40'; p.el((0,.45,0),(.34,.4,.3),B,k=.1).el((0,1.0,.02),(.32,.28,.28),B,k=.08).el((0,.93,.25),(.14,.11,.1),'d8b088',k=.05)
    for k in(1,-1): p.el((k*.25,1.24,0),.1,B,k=.05).kap((k*.28,.62,.05),(k*.45,.3,.2),.12,.11,B,k=.05).kap((k*.16,.15,.1),(k*.24,.1,.42),.14,.13,B,k=.05).el((k*.11,1.06,.27),.035,'050505',k=.005)
    return p.el((0,.98,.35),(.05,.035,.03),'100808',k=.01)
def kasa_kutu(o,x,z,b=.5,r_='8a6a42',don=0,y=0,carp=True):
    R=rot(y=don); K.kut(o,'ahsap',(x,y+b/2,z),(b/2,b/2,b/2),r_,R=R,yuv=.01)
    for s in(-1,1):
        for a in(0,90): K.kut(o,'ahsap',v3(x,y+b/2,z)+R@rot(y=a)@v3(0,s*(b/2-.04),b/2+.008),(b/2+.01,.04,.012),'5a4024',R=R@rot(y=a)); K.kut(o,'ahsap',v3(x,y+b/2,z)+R@rot(y=a)@v3(0,s*(b/2-.04),-b/2-.008),(b/2+.01,.04,.012),'5a4024',R=R@rot(y=a))
    if carp: K.carp(x-b*.55,z-b*.55,x+b*.55,z+b*.55,y,y+b)
def borular(o,P,r_,renk,kel=2.2):
    P=[np.array(p,float) for p in P]; K.boru(o,'metal',P,r_,renk,10)
    for a,b in zip(P[:-1],P[1:]):
        n=int(np.linalg.norm(b-a)//kel)
        for i in range(1,n+1): K.sil(o,'metal',a+(b-a)*i/(n+1),r_*1.35,.02,renk,12,R=yone(b-a))
def kablolar(o,a,b,n=5,sark=.8,ka=.022,dag=.3):
    for i in range(n): p=np.array(a,float)+r.normal(0,dag,3)*(1,.2,1);q=np.array(b,float)+r.normal(0,dag,3)*(1,.2,1);m=(p+q)/2-v3(0,sark*u(.6,1.4),0); K.boru(o,'vinil',[p,p*.7+m*.3-(0,sark*.15,0),m,q*.7+m*.3-(0,sark*.15,0),q],ka*u(.6,1.4),('101014','18181c','4a0c10','14243a','3a3010')[i%5],6,4)
def cerceve(o,mat,a,b,y0,y1,e=.05,r_='303438',dik=0,d=.04):   # cam cercevesi a-b duvar cizgisinde
    a,b=np.array(a,float),np.array(b,float);W=np.linalg.norm(b-a);t=(b-a)/W;c=(a+b)/2;hh=lambda L_:(L_ if abs(t[0])>.5 else d,None,L_ if abs(t[1])>.5 else d)
    for y in(y0+e,y1-e): h=hh(W/2);K.kut(o,mat,(c[0],y,c[1]),(h[0],e,h[2]),r_)
    for i in range(dik+2): q=a+t*(e+(W-2*e)*i/(dik+1)); h=hh(e); K.kut(o,mat,(q[0],(y0+y1)/2,q[1]),(h[0],(y1-y0)/2,h[2]),r_)
def cam(o,p,U,V,iki=True):
    K.yuzey(o,'cam',p,U,V,lm=False,bol=3); p=np.array(p,float);U=np.array(U,float)
    if iki: K.yuzey(o,'cam',p+U,-U,V,lm=False,bol=3)
    q=p+U+np.array(V,float); x0,x1,z0,z1=min(p[0],q[0]),max(p[0],q[0]),min(p[2],q[2]),max(p[2],q[2]); K.carp(x0-.05,z0-.05,x1+.05,z1+.05,min(p[1],q[1]),max(p[1],q[1]))
def mercan(tur,s=0):
    q=np.random.default_rng(s);p=Parca('m',0,0,.05)
    if tur==0:
        def dal(a,d,L_,w,n):
            b=a+d*L_; p.kap(a,b,w,w*.72,'d8574a',k=w*.8,mat=DERI,desen=5,r2='f0a080',f2=.5)
            if n: [dal(b,(lambda e:e/np.linalg.norm(e))(d+q.normal(0,.55,3)+(0,.25,0)),L_*.78,w*.72,n-1) for _ in range(int(q.integers(2,4)))]
            else: p.el(b,w*1.15,'f8d8b0',k=w*.6,mat=DERI)
        dal(v3(0,0,0),v3(0,1,0),.6,.17,3)
    elif tur==1:
        for i in range(9): a=q.uniform(0,6.28);d=q.uniform(0,.5);h=q.uniform(.4,1.2)*(1.2-d); p.kap((math.cos(a)*d,0,math.sin(a)*d),(math.cos(a)*d*1.5,h,math.sin(a)*d*1.5),.13,.17,'3aa088',k=.1,mat=DERI,desen=5,r2='a8d870').el((math.cos(a)*d*1.5,h+.12,math.sin(a)*d*1.5),(.1,.12,.1),'0a2020',op=EKS,k=.04)
    else: p.el((0,.2,0),(.75,.5,.7),'b8788a',k=.1,mat=DERI); [p.el(q.normal(0,.35,3)*(1,.4,1)+(0,.45,0),q.uniform(.12,.26),'c88a9a',k=.12,mat=DERI) for _ in range(14)]
    return p
def kayalar(s):
    q=np.random.default_rng(s);p=Parca('k',0,0,.09); [p.el(q.normal(0,.6,3)*(1,.45,1)+(0,.35,0),q.uniform(.35,.95,3),'6a7068',k=.18,R=rot(*q.uniform(0,90,3)),mat=DERI) for _ in range(8)]; return p
KAYA=[K.yontul(kayalar(i),700) for i in range(3)]; MERC=[K.yontul(mercan(t,t+3),n) for t,n in((0,2600),(1,1300),(2,700),(0,2200))]
def kaya(o,x,y,z,b): K.yontu(o,'kaya',None,0,(x,y,z),rot(y=u(0,360)),b,once=KAYA[r.integers(3)])
def mer(o,x,y,z,b,t=None): K.yontu(o,'deri',None,0,(x,y,z),rot(y=u(0,360)),b,once=MERC[r.integers(4) if t is None else t])
def hoparlor(o,p,n): n=np.array(n,float); K.torna(o,'metal',np.array(p,float),[(.05,0),(.06,.12),(.17,.3),(.18,.31),(.14,.28),(0,.16)],'8a8a86',12,yone(n))
# ---------------- GIRIS
o='giris'; K.oda(o,-5,5,30,38,3.2,'beton','siva','tavan',dict(k=[(-.7,.7,0,2.2)]),('panel',1.15,'5aa0a0'),rd='c8c4b0',yog=16)
K.yuzey(o,'kepenk',(2.2,2.9,37.93),(-4.4,0,0),(0,-2.9,0),'b0b8b8'); K.kut(o,'metal',(0,2.98,37.85),(2.4,.12,.16),'50555a'); [K.kut(o,'metal',(s*2.28,1.45,37.88),(.07,1.45,.09),'50555a') for s in(-1,1)]
masa(o,-4.3,33.6,.8,2.6,.78,'5a5048'); 
for i,(z,y) in enumerate(((32.7,1.02),(33.35,1.02),(34.0,1.02),(32.95,1.5),(33.6,1.5))): monitor(o,(-4.62,y,z),90,.48,uv=(0,0,.5,.5) if i%2 else (.5,.5,1,1))
K.lamba((-3.9,1.4,33.4),'60d8ff',2.4,'A',.2); K.kut(o,'vinil',(-4.15,.80,33.4),(.09,.012,.24),'303236'); K.sil(o,'vinil',(-4.0,.83,34.5),.04,.05,'e0e0d8',12); sandalye(o,-3.2,33.7,-70,'3a3e44')
dolap(o,4.7,35.5,-90,4); masa(o,4.35,32.0,.8,1.8,.78,'6a5a48'); kasa_kutu(o,-4.4,37.1,.6,don=12); kasa_kutu(o,-3.6,37.4,.45,don=-8); kasa_kutu(o,-4.35,37.15,.4,y=.6,don=30,carp=False); cop(o,3.0,30.5)
floresan(o,-1.6,3.2,34,1.6,'x',9,'B'); floresan(o,2.2,3.2,34,1.6,'x',3.5,'B',lam=True); acil(o,(0,2.55,30.03),(0,0,1),'ff2818',2.6)
for ad,p,n,b,d in(('balik',(-1.9,1.85,30),(0,0,1),1.0,3),('balina',(5,1.95,33.3),(-1,0,0),1.25,-4),('yildiz',(3.6,1.85,38),(0,0,-1),1.1,5),('balon',(-5,1.9,36),(1,0,0),1.1,-3),('sayi',(3.3,1.7,30),(0,0,1),1.0,-4)): K.resim(o,ad,p,n,b,d)
K.resim(o,'a_kayip',(5,1.75,31.2),(-1,0,0),.62,2); K.resim(o,'a_kural',(-3.6,1.9,30),(0,0,1),.8,-1); K.resim(o,'t_cikis',(0,2.62,30),(0,0,1),0.01); K.resim(o,'el',(2.4,1.2,37.93),(0,0,-1),.5,-8,of=.02); K.resim(o,'iz',(.4,0,31.6),(0,1,0),1.3,8); K.resim(o,'gol',(1.2,0,33.2),(0,1,0),1.2,30)
borular(o,[(-5,2.95,30.25),(5,2.95,30.25)],.06,'7a5a4a'); K.kut(o,'metal',(1.15,1.35,30.03),(.10,.15,.03),'3a3e44'); K.yer['tus']=[1.15,1.35,30.07]
for i in range(26): K.yuzey(o,'afis' if i%6==0 else 'vinil',(u(-3,3),.004+i*.0004,u(31,37)),v3(math.cos(i),0,math.sin(i))*.21,v3(-math.sin(i),0,math.cos(i))*.29,'d8d4c8',lm=False,uv=(0,.25,.24,.5) if i%6==0 else None)
# ---------------- SERVIS KORIDORU
K.esik('servis',-.7,.7,29.6,30,2.2,'z'); o='servis'; K.oda(o,-1.6,1.6,20.4,29.6,3,'beton','siva','beton',dict(g=[(-.7,.7,0,2.2)],k=[(-1.4,1.4,0,2.6)],b=[(24.5,26,0,2.2)]),('panel',1.15,'c8a040'),rd='b8b8a8',yog=16)
for x,q,rr in((-1.35,.07,'8a4a3a'),(-1.12,.05,'5a6a6a'),(1.3,.1,'9a9a90')): borular(o,[(x,2.78,29.5),(x,2.78,20.5)],q,rr)
K.kut(o,'metal',(.35,2.75,25),(.32,.2,4.4),'9aa0a0',yuv=.01); floresan(o,-.5,2.98,23,1.2,'z',5,'B'); floresan(o,-.5,2.98,27.6,1.2,'z',2.2,'A','b8ffd8'); acil(o,(1.6,2.3,21),(-1,0,0),'ff2010',1.6)
K.resim(o,'iz',(0,0,27.4),(0,1,0),1.4,2); K.resim(o,'iz',(-.1,0,25.8),(0,1,0),1.4,-4); K.resim(o,'iz',(-.1,0,22.6),(0,1,0),1.4,4); K.resim(o,'y_gul',(1.6,1.75,25.6),(-1,0,0),2.1,-2); K.resim(o,'gunes',(-1.6,1.55,27.9),(1,0,0),.9,3); K.resim(o,'t_personel',(-1.6,2.42,25.25),(1,0,0),1.3,mat='tabelaA'); K.resim(o,'gidik',(-1.6,1.5,22.3),(1,0,0),1.15,-2); K.resim(o,'el',(1.6,1.1,22.4),(-1,0,0),.6,20); kasa_kutu(o,1.2,28.9,.55,don=5); cop(o,1.25,23.9)
# ---------------- PANO
K.esik('pano',-2,-1.6,24.5,26,2.2,'x'); o='pano'; K.oda(o,-11,-2,22,29,3.4,'metal','siva','beton',dict(d=[(24.5,26,0,2.2)]),('panel',1.4,'8a9298'),rz='7a8080',rd='a8a898',yog=14)
K.kut(o,'metal',(-10.8,1.35,25.4),(.2,1.15,1.7),'5a7078',yuv=.02,carp=True)
for i in range(3): K.kut(o,'metal',(-10.58,1.5,24.3+i*1.1),(.02,.85,.5),'6a828a',yuv=.008); K.kut(o,'isik0',(-10.555,2.1,24.3+i*1.1),(.004,.12,.3),'060606'); K.sil(o,'isikA',(-10.55,1.9,24.05+i*1.1),.02,.012,('ff3018','ff3018','ffb020')[i],8,R=rot(z=90))
K.yer['sigorta_yuva']=[-10.54,1.25,24.3]; K.yer['salter']=[-10.54,1.35,26.5]; K.lamba((-10.1,1.9,25),'ff5030',1.3,'A')
for x in(-8.2,-6.6): K.kut(o,'metal',(x,1.1,28.3),(.6,1.1,.5),'4a5a50',yuv=.03,carp=True); [K.kut(o,'metal',(x-.45+i*.1,1.1,27.79),(.02,.8,.02),'3a4a42') for i in range(10)]; [K.torna(o,'fayans',(x+s*.3,2.2,28.3),[(0,0),(.08,0),(.05,.05),(.09,.1),(.05,.15),(.08,.2),(.04,.26),(0,.27)],'8a4a30',10) for s in(-1,1)]; borular(o,[(x+.3,2.45,28.3),(x+.3,3.3,28.3)],.03,'303030')
masa(o,-3.6,28.4,1.9,.8,.86,'5a4632'); K.yer['kol']=[-3.7,.95,28.35]; K.kut(o,'metal',(-2.9,1.02,28.5),(.2,.12,.12),'b03a2a'); floresan(o,-6.5,3.38,25.2,1.6,'x',10,'B'); floresan(o,-3.6,3.38,27,1.2,'x',3.4,'A','c8ffe8')
# kafes: tel orgu arkasinda sigorta
for i in range(17): K.kut(o,'metal',(-9.2+i*.25,1.7,23.2),(.012,1.7,.012),'8a9090',yuv=.003)
for y in(.05,1.1,2.2,3.3): K.kut(o,'metal',(-7.2,y,23.2),(2.05,.03,.03),'8a9090')
K.carp(-9.3,23.1,-5.1,23.3,0,3.4); K.carp(-5.25,22,-5.1,23.2,0,3.4); [K.kut(o,'metal',(-5.17,1.7,22.1+i*.25),(.012,1.7,.012),'8a9090',yuv=.003) for i in range(5)]; [K.kut(o,'metal',(-9.25,1.7,22.1+i*.25),(.012,1.7,.012),'8a9090',yuv=.003) for i in range(5)]; K.carp(-9.35,22,-9.2,23.2,0,3.4)
raf(o,-7.2,22.35,0,3.4,2,3,'6a7478',False,True); K.yer['sigorta']=[-7.1,1.5,22.45]; K.lamba((-7.1,2.7,22.6),'ffb040',1.5,'A'); K.torna(o,'isikA',(-7.1,2.85,22.6),[(0,-.08),(.06,-.05),(.07,0),(0,.05)],'ffb040',10)
K.resim(o,'kikir',(-2,1.8,23.3),(-1,0,0),1.2,3); K.resim(o,'goz',(-4.2,2.0,22),(0,0,1),1.3,-3); K.resim(o,'sic1',(-5.2,0,26.6),(0,1,0),1.6); kablolar(o,(-10.6,3.3,25),(-6.5,3.3,28),5,.5); hoparlor(o,(-2.05,2.9,28.4),(-1,-.3,-.3))
# ---------------- ATRIUM
o='atrium'; K.oda(o,-16,16,-20,20,11,'karo','siva',None,dict(g=[(-1.4,1.4,0,2.6)],b=[(8,12,0,3),(-10,-6,0,3)],d=[(7,11,0,3),(-9.5,-6.5,0,2.8)],k=[(-3,3,0,4)]),('fayans',1.3,'78b8b8'),rd='c0b4a4',yog=8.5)
K.esik(o,-1.4,1.4,20,20.4,2.6,'z'); 
for x0,x1,z0,z1 in((-16,-5,-20,20),(5,16,-20,20),(-5,5,-20,-9),(-5,5,9,20)): K.tavan(o,'beton',x0,x1,z0,z1,11,'8a8a88')
for a,b in(((-5,-9),(5,-9)),((5,-9),(5,9)),((5,9),(-5,9)),((-5,9),(-5,-9))): K.duvar(o,'beton',a,b,11,12.2,(),'8a8a88')
for i in range(6): K.kut(o,'metal',(0,12.1,-9+i*3.6),(5,.09,.06),'3a4450')
for i in range(5): K.kut(o,'metal',(-5+i*2.5,12.1,0),(.05,.08,9),'3a4450')
for z in(-15,-9.4,9.4,15): K.kut(o,'metal',(0,10.75,z),(16,.24,.12),'4a4e54')
for s in(-1,1):   # balkon
    x0,x1=(-16,-12) if s<0 else (12,16); K.kut(o,'beton',((x0+x1)/2,4.8,0),(2,.2,20),'a8a49a',yuv=.03); K.yuzey(o,'siva',(x1 if s<0 else x0,5.05,-20 if s<0 else 20),(0,0,40*(1 if s<0 else -1)),(0,-.5,0),'d85a70') if 0 else None
    xx=s*12; [K.kut(o,'metal',(xx,5.5,-19+i*2),(.02,.5,.02),'c8b070') for i in range(20)]; K.kut(o,'metal',(xx,6.02,0),(.04,.03,20),'c8b070'); K.kut(o,'metal',(xx,5.25,0),(.015,.015,20),'c8b070')
    for z in(-15.2,-3.2,4.6,14.6): K.sil(o,'fayans',(s*12.2,2.3,z),.34,2.3,'e0d8c8',18,carp=.36); K.torna(o,'siva',(s*12.2,0,z),[(.46,0),(.46,.22),(.36,.3)],'3a5a60',18); K.torna(o,'siva',(s*12.2,4.2,z),[(.34,0),(.5,.3),(.5,.4)],'c8b070',18)
    for i in range(5): z=-16+i*8; K.yuzey(o,'kepenk',(-15.97 if s<0 else 15.97,8.4,z+2.4 if s<0 else z-2.4),(0,0,-4.8 if s<0 else 4.8),(0,-3.4,0),('9aa8a8','a89a9a','a8a890')[i%3]); K.kut(o,'metal',(s*15.9,8.6,z),(.12,.2,2.5),('b03a50','3a8a90','c89030','6a4a90','c86a30')[i])
    for i in range(7): floresan(o,s*14,4.58,-18+i*6,1.4,'z',4.5,'B',AK)
K.kut(o,'beton',(9,4.8,-18),(3,.2,2),'a8a49a',yuv=.03); [K.kut(o,'metal',(6.3+i*.8,5.5,-16),(.02,.5,.02),'c8b070') for i in range(8)]
for x in(6.9,9.4):   # yuruyen merdiven
    an=math.degrees(math.atan2(4.7,8.4)); R=rot(x=an); c=v3(x,2.45,-11.6); K.kut(o,'metal',c-(0,.35,0),(.85,.28,4.95),'6a7074',R=R,yuv=.03); [K.kut(o,'metal',c+v3(s*.72,.32,0),(.05,.36,4.9),'2a2e32',R=R,yuv=.03) for s in(-1,1)]; [K.kut(o,'kepenk',(x,.16+i*.21,-7.6-i*.376),(.62,.1,.2),'9a9ea2',yuv=.006) for i in range(22)]; K.carp(x-.9,-16,x+.9,-7,0,4.7)
K.kut(o,'kepenk',(8.15,1.0,-6.9),(2.2,.5,.05),'c8a020',R=rot(z=4)); K.resim(o,'y_cikis',(8.15,1.25,-6.84),(0,0,1),1.6,4)
# cesme
K.torna(o,'fayans',(0,0,0),[(4.3,0),(4.3,.42),(4.35,.5),(4.3,.58),(3.75,.58),(3.7,.5),(3.7,.12),(0,.12)],'4a9aa0',40,carp=0); K.kart.append(('daire',0,0,4.35,0,.6)); K.torna(o,'su_kan',(0,.36,0),[(3.72,0),(0,.001)],'3a0408',32)
K.torna(o,'fayans',(0,.1,0),[(1.6,0),(1.5,.7),(1.2,.9),(0,.9)],'c86a5a',24)
def cesme():
    p=Parca('c',0,0,.09); q=np.random.default_rng(12)
    def dal(a,d,L_,w,n):
        b=a+d*L_; p.kap(a,b,w,w*.75,'e06a5a',k=w*.9,desen=5,r2='f8b8a0',f2=1.5)
        if n: [dal(b,(lambda e:e/np.linalg.norm(e))(d+v3(math.cos(t),.35,math.sin(t))*q.uniform(.45,.8)),L_*.8,w*.72,n-1) for t in np.arange(3)*2.09+q.uniform(0,6)]
        else: p.el(b,w*1.2,'fff0d8',k=w*.5)
    dal(v3(0,.7,0),v3(0,1,0),1.5,.42,3); return p
K.yontu(o,'vinil',cesme(),9000,(0,0,0),ol=1.)
def yunusb():   # cesmenin cevresinde donen balina heykeli
    p=Parca('y',0,0,.06); a=np.linspace(0,1.9,6); P=[(math.cos(t)*2.3,2.3+math.sin(t*1.7)*1.2,math.sin(t)*2.3) for t in a]; w=[.12,.38,.62,.72,.62,.42]
    p.zin(P,w,'3a7aa8',k=.2); p.el(np.array(P[-1])+(-.25,-.1,.2),(.55,.5,.5),'3a7aa8',k=.2); p.el(np.array(P[4])+(0,-.55,0),(.7,.4,.7),'e0e8e0',op=BOYA,k=.08); q=np.array(P[0]); [p.el(q+(s*.35,.0,-.35),(.42,.07,.26),'3a7aa8',k=.1,R=rot(y=s*30)) for s in(1,-1)]
    p.el(np.array(P[4])+(.62,.1,.45),.09,'101010',k=.01); return p
K.yontu(o,'vinil',yunusb(),3800,(0,.3,0))
K.resim(o,'iz',(-.3,0,-5.4),(0,1,0),1.8,3); K.resim(o,'iz',(-.2,0,-7.2),(0,1,0),1.8,-5); K.resim(o,'iz',(0,0,-9.0),(0,1,0),1.8,3); K.resim(o,'iz',(0,0,-11),(0,1,0),1.8,-2); K.resim(o,'iz',(.1,0,-13),(0,1,0),1.8,2); K.resim(o,'iz',(0,0,-15),(0,1,0),1.8,0); K.resim(o,'iz',(0,0,-17),(0,1,0),1.8,3); K.resim(o,'gol',(.4,0,-4.9),(0,1,0),2.2)
# sahne
K.kut(o,'ahsap',(-8.6,.3,-16.6),(3.3,.3,2.6),'8a3a30',yuv=.03,carp=True); K.kut(o,'metal',(-8.6,.56,-13.98),(3.32,.05,.03),'d8b050')
for i in range(12): K.torna(o,'isikB',(-11.6+i*.55,.42,-13.95),[(0,-.05),(.04,-.03),(.05,0),(.04,.03),(0,.05)],'ffd890',8)
def perde(o,a,b,y0,y1,renk,kiv=9,mat='kadife',dal=.12):
    a,b=np.array(a,float),np.array(b,float);n=kiv*8;d=(b-a)/np.linalg.norm(b-a);nn=np.array([-d[1],d[0]]); V=[];N=[];U=[];I=[]
    for j in range(5):
        y=y1+(y0-y1)*j/4
        for i in range(n+1): t=i/n;s=math.sin(t*kiv*6.283)*dal*(.5+.5*j/4); q=a+(b-a)*t+nn*s; V.append((q[0],y,q[1])); c=math.cos(t*kiv*6.283)*dal*kiv*6.283/np.linalg.norm(b-a); m=nn-d*c;m/=np.linalg.norm(m);N.append((m[0],0,m[1]));U.append((t*3,y/2))
    for j in range(4):
        for i in range(n): k=j*(n+1)+i; I+=[(k,k+n+1,k+n+2),(k,k+n+2,k+1)]
    V=np.array(V);N=np.array(N); K.ag(o,mat,V,N,U,I,renk); K.ag(o,mat,V-N*.01,-N,U,[(q[0],q[2],q[1]) for q in I],renk)
perde(o,(-11.9,-19.2),(-5.3,-19.2),.6,4.4,'9a1428',12); perde(o,(-11.9,-18.8),(-11.0,-14.4),.6,4.4,'9a1428',6); perde(o,(-6.2,-14.4),(-5.3,-18.8),.6,4.4,'9a1428',6); K.kut(o,'ahsap',(-8.6,4.55,-14.2),(3.5,.3,.12),'d8a830',yuv=.03); K.resim(o,'t_gul',(-8.6,4.55,-14.07),(0,0,1),3.6,mat='tabelaB'); K.yer['sahne']=[-8.6,.6,-16.4]
K.isik.append([-8.6,4.3,-13.6,.1,*(L('ffe0b0')*70),1,0,-.72,-.69,math.cos(math.radians(30))]); balonlar(o,-11,-14.2,7,3.2,.6); balonlar(o,-6.1,-14.0,6,3.0,.6)
# balina agizli kapi
def kapi_balina():
    p=Parca('kb',0,0,.11,((-6.2,0,-1),(6.2,8.2,3.2))); B='2f6f98'
    p.el((0,3.6,-.6),(5.7,4.1,2.7),B,k=.4).el((0,5.9,.6),(3.8,1.6,1.7),B,k=.8)
    p.kut((0,1.9,1),(3.05,2.1,4),'5a0e18',op=EKS,k=.12,pu=.3,yuv=.5) if 0 else p.ekle(KUT,(0,1.6,1),[3.05,2.4,4,.6],'6a101c',0,op=EKS,k=.15)
    for i in range(21): t=(i-10)/10; x=t*3.35; y=4.1-1.2*abs(t)**3.2; p.el((x,y,1.62-1.0*t*t),(.32,.26,.34),'b84a58',k=.12)
    for k in(1,-1):
        for i in range(6): p.el((k*3.32,.3+i*.5,.95-.0*i),(.3,.36,.36),'b84a58',k=.12)
        p.el((k*3.0,5.7,1.55),(.82,.86,.6),'f0ead0',k=.06); p.el((k*2.85,5.65,2.05),(.4,.44,.3),'101418',op=BOYA,k=.03); p.kap((k*2.0,6.75,1.6),(k*3.9,6.5,1.1),.24,.2,'1c4a68',k=.2)
        p.el((k*4.6,3.4,.9),(.5,.5,.6),'e86a7a',op=BOYA,k=.1)
    p.duz((0,0,-.05),(0,0,-1),op=KES,k=.02); return p
K.yontu(o,'vinil',kapi_balina(),9000,(0,0,-19.95)); K.carp(-6,-20,-3.25,-18.4,0,6); K.carp(3.25,-20,6,-18.4,0,6)
K.resim(o,'t_akv',(0,8.4,-19.9),(0,0,1),7,mat='tabelaA'); K.lamba((0,8.1,-18.6),'3ab0ff',9,'A',.6); [K.lamba((s*2.2,3.6,-17.4),'ff4048',2.2,'A',.2) for s in(-1,1)]
K.yer['yuvalar']=[[3.9+i*.62,1.5,-18.3] for i in range(3)]; K.kut(o,'metal',(4.5,1.5,-18.38),(1.05,.42,.07),'3a4a52',yuv=.03)
# dukkan onleri
def dukkan(z0,z1,s,tab,renk,h=3.):
    x=s*16; c=(z0+z1)/2; K.resim(o,tab,(x-s*.06,h+.68,c),(-s,0,0),4.4,mat='tabelaB'); K.kut(o,'ahsap',(x-s*.03,h+.68,c),(.02,.46,2.4),'15121a'); K.lamba((x-s*.9,h+.6,c),renk,5,'B',.3)
    for z,a in((z0-.12,1),(z1+.12,-1)): K.kut(o,'ahsap',(x-s*.05,h/2,z),(.07,h/2,.12),renk,yuv=.02)
dukkan(8,12,-1,'t_kikir','ffb040'); dukkan(-10,-6,-1,'t_vitrin','ff60b0'); dukkan(7,11,1,'t_parti','ff8040'); dukkan(-9.5,-6.5,1,'t_atolye','90ff80',2.8)
for s,z0,z1 in((-1,13,17.4),(-1,-4.6,6.6),(1,-5,5.4),(1,-18,-11)): # kapali vitrinler
    x=s*15.96; K.yuzey(o,'kepenk',(x,3.2,z1 if s<0 else z0),(0,0,(z0-z1) if s<0 else (z1-z0)),(0,-3.1,0),('a8a8a0','98a0a8')[s>0]); K.kut(o,'ahsap',(s*15.9,3.5,(z0+z1)/2),(.1,.3,(z1-z0)/2),('6a3a50','3a5a6a')[s>0],yuv=.02)
K.resim(o,'y_mutlu',(-15.94,1.7,1),(1,0,0),2.6,-3); K.resim(o,'a_gidik',(15.94,1.75,2.6),(-1,0,0),1.5,2); K.resim(o,'a_balina',(15.94,1.75,-.2),(-1,0,0),1.5,-1); K.resim(o,'a_teb',(15.94,1.75,-3),(-1,0,0),1.5,1); K.resim(o,'ak1',(15.93,2.2,2.2),(-1,0,0),1.5); K.resim(o,'aile',(-7,1.5,20),(0,0,-1),1.9,2); K.resim(o,'a_gece',(5.6,1.9,20),(0,0,-1),1.6,-2); K.resim(o,'a_gece',(7.4,1.9,20),(0,0,-1),1.6,3); K.resim(o,'y_214',(-10.6,1.9,20),(0,0,-1),1.6,4); K.resim(o,'maske',(10.5,1.7,20),(0,0,-1),1.7,-3); K.resim(o,'el',(-1.9,1.3,20),(0,0,-1),.6,10); K.resim(o,'ye',(-15.94,1.5,-1.9),(1,0,0),1.7,2); K.resim(o,'t_cikis',(0,3.0,19.96),(0,0,-1),1.9,mat='tabelaA'); K.lamba((0,2.9,19.2),'40ff90',2.6,'A',.2)
# meydan esyalari
for x,z,d in((-7.5,5,90),(7.5,5,90),(-7.5,-5,90),(7.3,-2.2,90),(-3.2,12.6,0)): bank(o,x,z,d)
for x,z in((-5.6,8),(5.6,8),(-5.6,-8),(11,-1),(-11,1.4),(3.4,18.6),(-14.6,19)): saksi(o,x,z,u(1.1,1.5))
cop(o,-8.7,7.2);cop(o,9.3,2.2,True); otomat(o,14.9,18.9,180) ; [atari(o,15.4,12.6+i*1.05,-90,('c02a48','2a6ac0','d89020','6a2a90')[i],i) for i in range(4)]
K.kut(o,'ahsap',(5.6,.55,13),(1.5,.55,.35),'2a7a80',yuv=.04,carp=True); K.kut(o,'ahsap',(5.6,1.13,13),(1.6,.03,.45),'e0d8c8'); K.kut(o,'metal',(5.6,1.9,12.5),(1.3,.75,.05),'2a2e34',yuv=.02); K.resim(o,'a_harita',(5.6,1.92,12.55),(0,0,1),1.4); monitor(o,(4.6,1.36,13.05),15,.42)
# fotomatik (saklanma yeri)
K.kut(o,'metal',(-9.6,1.05,14.6),(.05,1.05,.75),'c84a60',yuv=.02); K.kut(o,'metal',(-7.9,1.05,14.6),(.05,1.05,.75),'c84a60',yuv=.02); K.kut(o,'metal',(-8.75,1.05,15.3),(.85,1.05,.05),'c84a60',yuv=.02); K.kut(o,'metal',(-8.75,2.14,14.6),(.9,.05,.78),'e0d8c8',yuv=.02); K.resim(o,'t_foto',(-8.75,2.42,13.86),(0,0,-1),1.8,mat='tabelaA'); K.kut(o,'metal',(-8.75,2.42,13.9),(.92,.18,.03),'14141a'); K.carp(-9.7,13.9,-7.8,15.4,0,2.2); perde(o,(-9.5,13.95),(-8.75,13.95),.5,2.05,'2a4a90',4,dal=.04); K.lamba((-8.75,2.3,13.4),'ffe8c0',1.6,'A'); K.yer['foto']=[-8.75,0,14.5]; K.sil(o,'vinil',(-8.75,.3,14.8),.2,.3,'303036')
for a,b in(((-12,8.5,-12),(12,8.5,-4)),((-12,8.5,12),(12,8.2,4)),((-12,8.0,2),(-5,9.5,-9)),((12,8.3,-9),(5,9.4,9))): flama(o,a,b,22,1.4)
for x,z in((-8,12),(8,12),(-8,0),(8.4,0),(-8,-10),(3.5,-12)): K.boru(o,'metal',[(x,11,z),(x,7.45,z)],.015,'303030',5); K.torna(o,'metal',(x,7.2,z),[(.42,-.02),(.36,.12),(.12,.26),(0,.28)],'c89a40',18); K.torna(o,'isikB',(x,7.14,z),[(0,-.18),(.13,-.12),(.17,0),(.1,.1),(0,.12)],AK,14); K.lamba((x,6.85,z),AK,30,'B',.18)
hoparlor(o,(-11.9,5.0,8),(1,-.4,0)); hoparlor(o,(11.9,5.0,-6),(-1,-.4,0)); K.kut(o,'vinil',(0,8.2,15.4),(2.3,1.35,.12),'1a1c22',yuv=.05); K.yuzey(o,'ekran_yuz',(2.15,9.42,15.27),(-4.3,0,0),(0,-2.44,0),uv=(0,0,1,1),lm=False); K.yuzey(o,'ekran_yuz',(-2.15,9.42,15.53),(4.3,0,0),(0,-2.44,0),uv=(0,0,1,1),lm=False); [K.boru(o,'metal',[(s*1.8,9.5,15.4),(s*1.8,11,15.4)],.03,'303030',6) for s in(-1,1)]; K.lamba((0,8,14.2),'ff4a60',7,'A',1.); K.lamba((0,8,16.6),'ff4a60',4,'A',1.)
balonlar(o,-13.4,13.0,6,2.6); balonlar(o,2.8,13.2,5,2.5); sandalye(o,3.2,15.4,40,dev=True); [K.resim(o,a,p,(0,1,0),b,d) for a,p,b,d in(('ayak',(-4.6,0,10.4),1.5,30),('ayak',(-5.6,0,12.0),1.5,30),('sic2',(6,0,9.3),1.6,0),('gol',(-10.4,0,-8.6),1.6,60),('sic1',(10.6,0,8.6),1.4,0),('ayak',(-9.4,0,-12.6),1.4,190))]
for i in range(60): K.yuzey(o,'vinil',(u(-11,11),.004,u(-18,19)),v3(math.cos(i),0,math.sin(i))*u(.05,.2),v3(-math.sin(i),0,math.cos(i))*u(.05,.28),('d8d4c8','c84a60','e0b040','4a9aa0')[i%4],lm=False)
# ---------------- KIKIR KUTUSU
K.esik('oyuncak',-16.4,-16,8,12,3,'x','ahsap'); o='oyuncak'; K.oda(o,-30,-16.4,4,16,4.2,'hali','siva','tavan',dict(d=[(8,12,0,3)]),('ahsap',1.0,'e8a030'),rd='c86a8a',rt='b0a8b8',yog=12)
raf(o,-20.5,5,0,5,2.1,4,'d84a60',tek=True); raf(o,-26,4.35,0,4.6,2.1,4,'3a9aa0',tek=True); raf(o,-20.5,15.6,180,5,2.1,4,'3a9aa0',tek=True); raf(o,-26,15.6,180,4.6,2.1,4,'e0a030',tek=True); raf(o,-21.2,8.0,0,3.2,1.5,3,'8a4aa0'); raf(o,-21.2,12.2,0,3.2,1.5,3,'e0a030')
K.torna(o,'ahsap',(-28.2,0,10),[(2.0,0),(2.0,.22),(1.9,.28),(0,.28)],'d84a60',30); K.kart.append(('daire',-28.6,10,1.55,0,.6)); K.torna(o,'ahsap',(-28.6,.28,10),[(1.3,0),(1.3,.2),(1.22,.26),(0,.26)],'f0c040',26)
K.yer['koro']=[[-26.35+.12*abs(i-1.5)**2*-1,.62,8.2+i*1.2] for i in range(4)]
for i in range(4): x,y,z=K.yer['koro'][i]; K.torna(o,'vinil',(x,0,z),[(.3,0),(.26,.08),(.17,.14),(.17,.5),(.27,.56),(.27,.62),(0,.62)],('d8283c','f0b820','2a9ab0','58a848')[i],18,carp=.28)
K.yontu(o,'pelus',ayi(),5000,(-28.2,.0,5.6),rot(y=60),1.5,vurgu=.9); K.carp(-29.2,4.8,-27.3,6.6,0,2); K.kut(o,'ahsap',(-18,.5,14.9),(.9,.5,.35),'3a9aa0',yuv=.04,carp=True); K.kut(o,'metal',(-18.2,1.12,14.9),(.2,.12,.16),'e0e0d8',yuv=.02)
for i,(ch,rr) in enumerate((('A','d8283c'),('V','f0b820'),('M','2a9ab0'))): K.kut(o,'ahsap',(-24.6+i*.62,.25,12.2+(i%2)*.1),(.25,.25,.25),rr,R=rot(y=8*i),yuv=.03,carp=True)
for x,z in((-19,10),(-23,7),(-23,13),(-27.5,10)): K.boru(o,'metal',[(x,4.2,z),(x,3.45,z)],.012,'303030',5); K.torna(o,'isikB',(x,3.3,z),[(0,-.2),(.14,-.14),(.2,0),(.14,.14),(0,.18)],'ffc890',14); K.lamba((x,3.0,z),'ffc890',9,'B',.2)
K.lamba((-28.4,3.4,10),'b050ff',5,'A',.3); [K.kut(o,'isikA',(-29.96,3.6,z),(.02,.03,1.6),'9040ff') for z in(6.5,10,13.5)]; flama(o,(-30,3.9,4.6),(-16.6,3.9,9),16,.5); flama(o,(-30,3.9,15.4),(-16.6,3.9,11),16,.5)
K.resim(o,'kikir',(-30,2.1,7.2),(1,0,0),1.7,3); K.resim(o,'gunes',(-30,2.1,13.2),(1,0,0),1.7,-3); K.resim(o,'a_gidik',(-16.4,2.0,14),(-1,0,0),1.3); K.resim(o,'y_sus',(-16.4,2.1,5.9),(-1,0,0),1.8); K.resim(o,'sic1',(-24.3,0,9.4),(0,1,0),1.7); K.resim(o,'iz',(-23.2,0,10.2),(0,1,0),1.6,88); K.resim(o,'g_ok',(-16.4,2.5,12.9),(-1,0,0),1.1,mat='gizli'); hoparlor(o,(-29.9,3.6,4.3),(1,-.5,.6)); balonlar(o,-17.4,5,6,2.6)
# ---------------- VITRIN MODA
K.esik('vitrin',-16.4,-16,-10,-6,3,'x','ahsap'); o='vitrin'; K.oda(o,-32,-16.4,-16,0,4.2,'ahsap','siva','tavan',dict(d=[(-10,-6,0,3)]),('ahsap',.9,'3a2230'),rz='b8a6a0',rd='c08aa4',rt='b0a8b4',yog=11)
def aski(x,z,don,n=11,w=1.5):
    R=rot(y=don);c=v3(x,0,z);f=lambda *a:c+R@v3(*a); [K.boru(o,'metal',[f(s*w/2,0,0),f(s*w/2,1.5,0)],.018,'b8a878',8) for s in(-1,1)]; K.boru(o,'metal',[f(-w/2,1.5,0),f(w/2,1.5,0)],.018,'b8a878',8); [K.kut(o,'metal',f(s*w/2,.03,0),(.03,.02,.28),'b8a878',R=R) for s in(-1,1)]
    for i in range(n): q=-w/2+.1+i*(w-.2)/(n-1);L_=u(.35,.5);R2=R@rot(y=u(-12,12)); K.kut(o,'kadife',f(q,1.42-L_,0),(.028,L_,.21),('6a1a30','20304a','8a7a60','3a1a40','c8c0b0','1a1a1e')[r.integers(6)],R=R2,yuv=.025); K.boru(o,'metal',[f(q,1.42,0),f(q,1.5,0)],.004,'909090',4)
    a=(w/2,.25) if don%180==0 else (.25,w/2); K.carp(x-a[0],z-a[1],x+a[0],z+a[1],0,1.55)
for x,z,d in((-19.6,-4.2,0),(-22.2,-2.2,90),(-23.8,-11.2,90),(-20.6,-13.4,0),(-26.6,-4.6,0),(-27.6,-12.4,90),(-25.4,-8.4,90)): aski(x,z,d)
for x,z in((-18.2,-1.6),(-24,-14.4),(-29.2,-2.2),(-29.4,-14),(-22.5,-6.6)): K.torna(o,'ahsap',(x,0,z),[(.7,0),(.7,.2),(.65,.24),(0,.24)],'1c1418',26,carp=.62)
K.torna(o,'ahsap',(-18.6,0,-12.2),[(.32,0),(.28,.05),(.12,.1),(.1,.85),(.3,.95),(.3,1.0),(0,1.0)],'d8b050',20,carp=.3); K.yer['maske']=[-18.6,1.08,-12.2]; K.isik.append([-18.6,4,-12.2,.06,*(L('ffe8c8')*26),0,0,-1,0,math.cos(math.radians(17))])
for i in range(4): z=-15+i*1.5;perde(o,(-31.6,z),(-31.6,z+1.3),.15,2.5,'5a1030',5,dal=.05); K.kut(o,'ahsap',(-31.0,1.3,z+1.4),(.95,1.3,.04),'4a2a38')
K.carp(-32,-15.8,-30.4,-9.2,0,2.6)
K.kut(o,'ahsap',(-31.4,1.1,-5),(.55,1.1,1.2),'2a1a24',yuv=.03,carp=True); K.kut(o,'metal',(-30.83,1.45,-5),(.03,.62,.62),'c8a040',yuv=.02); K.yer['kasa']=[-30.8,1.45,-5]
for z in(-13,-2.8): K.kut(o,'metal',(-16.5,1.7,z),(.04,1.1,.7),'c8a040',yuv=.02); K.yuzey(o,'ayna',(-16.55,2.7,z-.6),(0,0,1.2),(0,-2.0,0),'d0d8e0',lm=False)
for x,z in((-19.5,-8),(-24,-4),(-24,-12.5),(-29,-8)): K.torna(o,'metal',(x,4.12,z),[(.12,-.12),(.14,0),(.1,.08)],'20181c',14); K.torna(o,'isikB',(x,4.02,z),[(0,0),(.1,.001)],'fff0e0',14); K.isik.append([x,3.95,z,.08,*(L('ffe8e0')*85),1,0,-1,0,math.cos(math.radians(52))])
K.lamba((-28.5,2.9,-8),'ff3a90',11,'A',.3); K.lamba((-20,3.2,-14.5),'ff4a98',7,'A',.3); K.lamba((-24,3.4,-3.4),'ffd8c8',9,'B',.3); K.lamba((-24,3.4,-12),'ffd8c8',9,'B',.3); K.kut(o,'isikA',(-24,4.14,-15.9),(7,.02,.03),'ff2a80'); K.resim(o,'g_yuz',(-24.4,1.9,-16),(0,0,1),1.8,mat='gizli'); K.resim(o,'g_maske',(-16.4,2.0,-14.6),(-1,0,0),1.5,mat='gizli'); K.resim(o,'y_bak',(-26,2.1,0),(0,0,-1),2.6,2); K.resim(o,'el',(-31.9,1.2,-7.6),(1,0,0),.6); K.resim(o,'goz',(-20.2,2.2,0),(0,0,-1),1.7,-2); K.resim(o,'ak2',(-29.6,2.2,-16),(0,0,1),1.8); K.resim(o,'gol',(-22.4,0,-9),(0,1,0),1.6); K.resim(o,'ayak',(-20.4,0,-8.4),(0,1,0),1.4,85); K.resim(o,'g_ok',(-28.2,2.2,0),(0,0,-1),1.2,mat='gizli')
# ---------------- DOGUM GUNU
K.esik('parti',16,16.4,7,11,3,'x','ahsap'); o='parti'; K.oda(o,16.4,32,2,16,4.2,'karo','siva','tavan',dict(b=[(7,11,0,3)]),('ahsap',1.0,'c84a60'),rz='e0b0c0',rd='c8a860',rt='b8b0a0',yog=11)
K.kut(o,'ahsap',(23.5,.74,9.2),(3.4,.03,.62),'e8e0d0'); perde(o,(20.1,8.56),(26.9,8.56),.12,.76,'e8d8e0',18,'kadife',.03); perde(o,(26.9,9.84),(20.1,9.84),.12,.76,'e8d8e0',18,'kadife',.03); K.carp(20.1,8.6,26.9,9.8,.7,1.0); K.kart.append(('masaalti',20.2,8.6,26.8,9.8))
for i in range(6): sandalye(o,20.7+i*1.1,8.0,0,('d84a60','3a9aa0','f0c040')[i%3],i==4); sandalye(o,20.7+i*1.1,10.4,180,('3a9aa0','f0c040','d84a60')[i%3],i==1)
for i in range(8): x=20.6+i*.85;z=9.2+(-1)**i*.4; K.torna(o,'vinil',(x,.77,z),[(0,.0),(.09,.0),(.12,.015),(.11,.018),(0,.01)],'f0ece0',14); K.torna(o,'vinil',(x+.17,.77,z),[(.03,0),(.036,.1),(.03,.1),(.026,.01),(0,.01)],('d84a60','3a9aa0','f0c040')[i%3],10); (i%2) and K.torna(o,'kadife',(x,.78,z),[(.07,0),(0,.2)],('d8283c','2a9ab0')[i//2%2],10)
K.resim(o,'gol',(22,.772,9.2),(0,1,0),.8); K.resim(o,'sic1',(25.4,.772,9.1),(0,1,0),.8)
c=v3(23.6,.77,9.2); K.torna(o,'vinil',c,[(.42,0),(.42,.02),(0,.02)],'d8d8d8',22); K.torna(o,'vinil',c,[(.36,.02),(.37,.04),(.36,.24),(.33,.27),(0,.27)],'e88aa0',24); K.torna(o,'vinil',c,[(.24,.27),(.25,.29),(.24,.45),(.21,.48),(0,.48)],'f4e8d0',22); [K.torna(o,'vinil',c+v3(math.cos(a)*.35,.27,math.sin(a)*.35),[(0,0),(.035,.0),(.03,.03),(0,.05)],'d8283c',8) for a in np.arange(0,6.28,.52)]; K.yer['pasta']=[23.6,1.25,9.2]; K.yer['mumlar']=[[23.6+math.cos(a)*.15,1.25,9.2+math.sin(a)*.15] for a in np.arange(5)*1.2566]
# top havuzu
K.duvar(o,'vinil',(27.8,7),(32,7),0,.7,(),'3a9aa0'); K.duvar(o,'vinil',(26,2),(26,7),0,.7,(),'3a9aa0') ; K.kut(o,'vinil',(29.95,.36,7.08),(2.2,.36,.1),'f0c040',yuv=.06); K.kut(o,'vinil',(25.92,.36,4.9),(.1,.36,2.2),'d84a60',yuv=.06); K.carp(27.75,7,32,7.2,0,.72); K.carp(25.8,2.8,26,7,0,.72); K.kart.append(('havuz',26,2,32,7))
TOP=[(0,-1)]+[(math.sin(a),-math.cos(a)) for a in np.linspace(.6,2.54,4)]+[(0,1)]
for i in range(430): s=.1; x,z=u(26.15,31.85),u(2.15,6.85); K.torna(o,'vinil',(x,.40+u(-.05,.09),z),[(a*s,b*s) for a,b in TOP],('d8283c','f0b820','2a9ab0','58a848','e85a90')[i%5],7)
K.zemin(o,'vinil',26,32,2,7,.38,'604858',lm=False)
for x,z,b,rr in((30.6,14.4,1.1,'d8283c'),(29.4,14.9,.8,'2a9ab0'),(31.2,13.1,.7,'f0b820'),(30.5,14.4,.55,'8a3aa0')):
    y=1.1 if b==.55 else 0; K.kut(o,'vinil',(x,y+b/2,z),(b/2,b/2,b/2),rr,R=rot(y=b*40),yuv=.02,carp=y==0); [K.kut(o,'kadife',(x,y+b/2,z),(b/2+.006,b/2+.006,.05),'f0e0c0',R=rot(y=b*40+a)) for a in(0,90)]
K.kut(o,'metal',(17.6,.55,14.6),(.55,.55,.45),'c89020',yuv=.04,carp=True); K.kut(o,'metal',(17.6,1.35,14.7),(.35,.25,.2),'50585e',yuv=.02); [K.sil(o,'metal',(17.35+i*.25,1.7,14.7),.025,.1,'c87a40',10) for i in range(3)]; K.yer['jenerator']=[17.6,1.72,14.7]; K.lamba((17.8,2.1,13.9),'40c0ff',2.2,'A'); K.resim(o,'pasta',(18.9,2.0,16),(0,0,-1),1.6,2)
for x,z in((19.5,6),(19.5,12),(25,5),(25,13),(30,10)): K.boru(o,'metal',[(x,4.2,z),(x,3.5,z)],.012,'303030',5); K.torna(o,'isikB',(x,3.32,z),[(0,-.2),(.15,-.14),(.2,0),(.14,.14),(0,.18)],'ffd8a0',14); K.lamba((x,3.0,z),'ffd0a0',9,'B',.2)
K.lamba((29,2.8,4.4),'ff4a90',4,'A',.3); K.kut(o,'isikA',(31.96,3.3,8),(.02,.03,5),'ff3a80'); flama(o,(16.6,3.9,3),(31.8,3.9,8),16,.6); flama(o,(16.6,3.9,15),(31.8,3.9,9),16,.6); balonlar(o,18.2,3.2,8,2.7); balonlar(o,27.6,9.2,6,2.4,.77); balonlar(o,31,11.6,6,2.6)
K.resim(o,'saklan',(16.4,1.9,4.6),(1,0,0),1.8,-2); K.resim(o,'gidik',(24,2.0,2),(0,0,1),2.0,2); K.resim(o,'y_mutlu',(23,2.3,16),(0,0,-1),3.2,-2); K.resim(o,'aile',(32,2.2,12),(-1,0,0),1.8,3); K.resim(o,'gunes',(20,2.1,2),(0,0,1),1.6,-4); K.resim(o,'iz',(18.4,0,9.2),(0,1,0),1.5,92); K.resim(o,'ak2',(27.6,2.2,16),(0,0,-1),1.8)
# ---------------- ATOLYE
K.esik('atolye',16,16.4,-9.5,-6.5,2.8,'x','ahsap'); o='atolye'; K.oda(o,16.4,26,-14,-2,3.6,'ahsap','siva','tavan',dict(b=[(-9.5,-6.5,0,2.8)]),('ahsap',.8,'5a8a50'),rd='c8c0a0',yog=13)
for x,z in((20,-11),(23,-11.4),(20.2,-4.6),(23.4,-5)):
    K.torna(o,'ahsap',(x,0,z),[(.05,0),(.05,.52),(.62,.54),(.62,.58),(0,.58)],'c89858',18,carp=.55); [K.yuzey(o,'vinil',(x+u(-.35,.15),.585+i*.001,z+u(-.35,.1)),v3(math.cos(a),0,math.sin(a))*.21,v3(-math.sin(a),0,math.cos(a))*.28,'f0ece0',lm=False) for i,a in enumerate(r.uniform(-1,1,4))]; [K.boru(o,'vinil',[(x+a,.6,z+b),(x+a+.06,.6,z+b+.05)],.008,('d8283c','f0b820','2a9ab0','58a848')[i%4],6) for i,(a,b) in enumerate(r.uniform(-.4,.4,(9,2)))]
    for a in range(3): t=a*2.1+x; K.sil(o,'vinil',(x+math.cos(t)*.95,.16,z+math.sin(t)*.95),.16,.16,('d84a60','3a9aa0','f0c040')[a],12)
for x,z,d,ad in((18,-12.9,20,'kardes'),(25,-8.4,-80,'maske'),(24.6,-13,-35,'balina')): R=rot(y=d);c=v3(x,0,z); [K.boru(o,'ahsap',[c+R@v3(a,0,b),c+R@v3(a*.2,1.7,0)],.02,'8a6238',6) for a,b in((-.4,.25),(.4,.25),(0,-.5))]; K.kut(o,'vinil',c+R@v3(0,1.2,.1),(.36,.42,.012),'f0ece0',R=R@rot(x=-8)); K.resim(o,ad,c+R@v3(0,1.2,.115),R@v3(0,.14,1),.64); K.carp(x-.35,z-.35,x+.35,z+.35,0,1.6)
K.kut(o,'kadife',(25.3,.32,-3.6),(.5,.18,1.1),'5a3a6a',yuv=.09,carp=True); K.kut(o,'kadife',(25.75,.7,-3.6),(.14,.32,1.1),'5a3a6a',yuv=.09)
raf(o,21.4,-13.7,0,3.4,1.5,3,'c89858',True,True); K.boru(o,'metal',[(25.5,.0,-5.4),(25.5,1.5,-5.4)],.02,'303030',8); K.torna(o,'isikA',(25.5,1.5,-5.4),[(.2,0),(.13,.25),(0,.25)],'ffcf80',16); K.lamba((25.3,1.75,-5.4),'ffc070',8,'A',.18); floresan(o,20,3.58,-8,1.6,'x',8,'B'); floresan(o,23.5,3.58,-8,1.6,'x',8,'B')
ds=list(('kardes','aile','goz','gunes','balina','gidik','saklan','ye','maske','yildiz','balon','sayi','kikir','balik'))
for i in range(6): K.resim(o,ds[i],(17.4+i*1.55,2.0+(.25 if i%2 else -.1),-2),(0,0,-1),1.15,u(-7,7))
for i in range(5): K.resim(o,ds[(i+6)%14],(26,2.1+(.2 if i%2 else -.15),-13+i*1.4),(-1,0,0),1.15,u(-7,7))
for i in range(4): K.resim(o,ds[(i+11)%14],(16.4,2.05,-13.4+i*.95),(1,0,0),.9,u(-7,7))
K.resim(o,'g_deniz',(20.8,2.4,-14),(0,0,1),1.5,mat='gizli'); K.resim(o,'a_kayip',(18.8,2.2,-14),(0,0,1),.8,3); K.yer['radyo']=[23.4,.62,-5]; hoparlor(o,(16.5,3.2,-3),(1,-.4,-.4))
# ---------------- AKVARYUM GIRISI
K.esik('akvaryum',-3,3,-20.6,-20,4,'z'); o='akvaryum'; K.oda(o,-5,5,-30,-20.6,4.2,'karo','beton','beton',dict(g=[(-3,3,0,4)],k=[(-2,2,0,2.7)],b=[(-29.2,-26.2,.9,3),(-25.2,-22.2,.9,3)],d=[(-29.2,-26.2,.9,3),(-25.2,-22.2,.9,3)]),('fayans',.9,'3a7a90'),rz='6a90a8',rd='4a6a7a',rt='303a44',yog=14)
for s in(-1,1):
    for i,(z0,z1) in enumerate(((-29.2,-26.2),(-25.2,-22.2))):
        x0,x1=(5,6.6) if s>0 else (-6.6,-5); ck=('28b0d8','30d0a0','6a60ff','d84a90')[i*2+(s>0)]
        K.zemin(o,'kum',x0,x1,z0,z1,.9); K.tavan(o,'isikA',x0,x1,z0,z1,3,L(ck)*.45,lm=False); K.duvar(o,'kaya',((x1,z0) if s>0 else (x0,z1)),((x1,z1) if s>0 else (x0,z0)),.9,3); K.duvar(o,'kaya',(x0,z0),(x1,z0),.9,3); K.duvar(o,'kaya',(x1,z1),(x0,z1),.9,3)
        K.lamba((s*5.8,2.8,(z0+z1)/2),ck,7,'A',.2); K.lamba((s*4.3,1.8,(z0+z1)/2),ck,2.4,'A',.4); [mer(o,s*u(5.4,6.2),.88,u(z0+.4,z1-.4),u(.4,.75)) for _ in range(4)]; kaya(o,s*6.1,.8,(z0+z1)/2+u(-1,1),.4)
        cerceve(o,'metal',(s*5,z0),(s*5,z1),.9,3,.06,'2a3a44',1); cam(o,(s*5,3,z0 if s>0 else z1),(0,0,(z1-z0)*(1 if s>0 else -1)),(0,-2.1,0),False)
K.resim(o,'t_akv',(0,3.4,-29.97),(0,0,1),3.4,mat='tabelaA'); K.resim(o,'y_duyar',(4.99,1.9,-21.4),(-1,0,0),1.3); K.resim(o,'ye',(-4.99,2.0,-25.7),(1,0,0),.9); K.resim(o,'iz',(0,0,-22),(0,1,0),1.7); K.resim(o,'iz',(.1,0,-23.7),(0,1,0),1.7,4); K.resim(o,'iz',(0,0,-25.4),(0,1,0),1.7,-3); K.resim(o,'iz',(0,0,-27.2),(0,1,0),1.7); floresan(o,0,4.18,-25,2,'z',6,'B','90d0ff'); bank(o,-3.6,-24,90); cop(o,4.3,-29.4)
# ---------------- TUNEL ve BUYUK TANK
o='tunel'; K.odalar[o]=dict(k=(-2,2,-58.6,-30,2.7),yog=12); K.zemin(o,'metal',-2,2,-58,-30,0,'70787c')
for s in(-1,1): K.duvar(o,'metal',(s*2,-58 if s>0 else -30),(s*2,-30 if s>0 else -58),0,.55,(),'4a5a62'); K.kut(o,'metal',(s*1.97,.58,-44),(.07,.05,14),'8a9296'); K.boru(o,'metal',[(s*1.8,.95,-57.6),(s*1.8,.95,-30.4)],.03,'c8a040',8); K.engel.append([s*2-(.5 if s<0 else 0),-58,s*2+(.5 if s>0 else 0),-30,0,3]); K.kut(o,'isikB',(s*1.9,.08,-44),(.02,.02,14),'50c8ff')
for i in range(14): K.boru(o,'metal',[(s*1.8,.55,-31+-i*2) for s in(0,)]+[(0,.56,-31-i*2)],.001,'000000',3) if 0 else None
yay=lambda R_,n,z,cy=.55:[(math.cos(a)*R_,cy+math.sin(a)*R_*1.02,z) for a in np.linspace(0,math.pi,n)]
for i in range(11): z=-30.15-i*2.77; K.boru(o,'metal',yay(2.03,17,z),.075,'5a6a72',8)
A=np.linspace(0,math.pi,17)
for ic in(1,0):
    V=[];N=[];U=[];I=[]
    for j,z in enumerate(np.linspace(-30,-58,15)):
        for a in A: V.append((math.cos(a)*2.0,.55+math.sin(a)*2.04,z));N.append((-math.cos(a),-math.sin(a),0) if ic else (math.cos(a),math.sin(a),0));U.append((a*2,z))
    for j in range(14):
        for i in range(16): k=j*17+i;q=[(k,k+1,k+18),(k,k+18,k+17)]; I+=[(b[0],b[2],b[1]) for b in q] if ic else q
    if ic: K.ag(o,'cam_tunel',V,N,U,I)
K.lamba((0,2.3,-36),'60d0ff',3,'B',.2);K.lamba((0,2.3,-44),'60d0ff',3,'B',.2);K.lamba((0,2.3,-52),'60d0ff',3,'B',.2)
K.duvar(o,'beton',(-22,-58),(22,-58),-5,13,[(20,24,-5,2.75)],'3a4a50',lm=True) if 0 else None
K.resim(o,'el',(1.2,0,-40),(0,1,0),.6,40); K.resim(o,'iz',(0,0,-31.5),(0,1,0),1.6); K.resim(o,'iz',(0,0,-33.3),(0,1,0),1.6,3)
o='tank'; K.odalar[o]=dict(k=(-24,24,-58,-30,14),yog=3); K.zemin(o,'kum',-24,24,-58,-30,-5,'9ab0a0'); K.duvar(o,'kaya',(-24,-58),(24,-58),-5,14,[(21.4,26.6,0 -5,3.2)],'6a8a90'); K.duvar(o,'kaya',(24,-58),(24,-30),-5,14,(),'6a8a90'); K.duvar(o,'kaya',(24,-30),(-24,-30),-5,14,[(21.4,26.6,-5,3.2)],'6a8a90'); K.duvar(o,'kaya',(-24,-30),(-24,-58),-5,14,(),'6a8a90')
K.yuzey(o,'su_yuz',(-24,12.4,-30),(48,0,0),(0,0,-28),lm=False,bol=99); K.kut(o,'beton',(0,-.35,-44),(2.3,.33,14),'5a6468'); [K.kut(o,'beton',(0,-2.9,z),(1.2,2.3,.5),'5a6468') for z in(-34,-44,-54)]
for i in range(46):
    x=u(3.6,22)*(-1 if i%2 else 1);z=u(-57,-31); (kaya if i%3==0 else mer)(o,x,-5.05,z,u(1.2,3.2) if i%3==0 else u(1.,2.4))
for x,z,b in((-9,-38,4.),(10,-50,4.6),(-14,-52,5),(13,-35,4)): kaya(o,x,-5.4,z,b); mer(o,x+1,-5+b*.7,z,2.); mer(o,x-1.6,-5+b*.5,z+1,1.6)
for x,z in((-10,-42),(10,-40),(-9,-54),(12,-55),(0,-37),(0,-50),(17,-46),(-18,-46)): K.lamba((x,11.5,z),'1a90b8',150,'A',1.2)
for x,z in((-6,-46),(7,-33),(5,-56)): K.lamba((x,-3.6,z),'20c0a0',9,'A',.4)
# ---------------- IZLEME SALONU
K.esik('izleme',-2,2,-58.6,-58,2.7,'z','metal','metal'); o='izleme'; K.oda(o,-14,14,-80,-58.6,9,'karo','beton','beton',dict(g=[(-2,2,0,2.7)],k=[(-10,10,.8,7.8)],d=[(-71.5,-68.5,0,3)]),('fayans',1.2,'3a7088'),rz='7aa4b4',rd='7a94a4',rt='4a565e',yog=9); K.carp(-14,-80.5,14,-79.9,0,9)
cerceve(o,'metal',(-10,-79.95),(10,-79.95),.8,7.8,.16,'4a5a62',4,.22); 
for i in range(5): x0=-10+i*4; cam(o,(x0,7.8,-80.05),(4,0,0),(0,-7,0),False)
K.kut(o,'metal',(0,.4,-79.6),(10.2,.4,.4),'3a4a52',yuv=.05)
for i,z in enumerate((-66,-68.4,-70.8)): 
    for x in(-5,5): K.kut(o,'ahsap',(x,.24,z),(2.6,.24,.35),'6a4a34',yuv=.03,carp=True)
K.yer['vanalar']=[[-13.7,1.35,-64],[13.7,1.35,-63],[-13.7,1.35,-76.4]]; 
for (x,y,z),rr in zip(K.yer['vanalar'],('d8283c','f0b820','2a6ac0')):
    s=-1 if x<0 else 1; K.sil(o,'metal',(s*13.75,1.35,z),.16,.2,rr,14,R=rot(z=90)); borular(o,[(s*13.8,0,z),(s*13.8,9,z)],.17,rr); K.kut(o,'metal',(s*13.86,2.35,z),(.08,.3,.42),'30383c',yuv=.02); acil(o,(s*13.78,2.95,z),(-s,0,0),rr,2.4)
def iskelet():
    p=Parca('i',0,0,.07); a=np.linspace(0,1,15); P=[(0,6.6+.8*math.sin(t*2.6),-62-t*11) for t in a]; p.zin(P,list(np.interp(a,[0,.1,.8,1],[.12,.2,.16,.05])),'d8ccb0',k=.05,mat=DIS)
    for i in range(1,11):
        q=np.array(P[i]);w=1.7*math.sin(.35+i*.24)
        for s in(1,-1): p.zin([q,q+(s*w*.75,-.35,.1),q+(s*w,-1.25,.2),q+(s*w*.55,-2.1,.35)],[.09,.085,.07,.035],'d8ccb0',k=.04,mat=DIS)
    c=np.array(P[0]); p.el(c+(0,.05,1.0),(.75,.5,1.1),'d8ccb0',k=.2).kap(c+(0,-.05,1.6),c+(0,-.35,3.6),.42,.12,'d8ccb0',k=.3); [p.zin([c+(s*.55,-.4,.7),c+(s*.7,-.8,2.0),c+(s*.12,-.75,3.6)],[.12,.11,.06],'d8ccb0',k=.05) for s in(1,-1)]; [p.el(c+(s*.5,.1,1.5),.2,'201810',op=EKS,k=.05) for s in(1,-1)]; return p
K.yontu(o,'kaya',iskelet(),9000,(0,0,0)); [K.boru(o,'metal',[(s*.3,9,z),(0,7,z)],.012,'202020',4) for s in(-1,1) for z in(-60.5,-64,-68,-71)]
for z in(-62,-68,-74): floresan(o,-9,8.98,z,2.4,'x',42,'B','a8d8ff'); floresan(o,9,8.98,z,2.4,'x',42,'B','a8d8ff')
K.lamba((0,5,-77.6),'2a98c8',60,'A',1.6);K.lamba((-7,4,-77.8),'2a98c8',38,'A',1.2);K.lamba((7,4,-77.8),'2a98c8',38,'A',1.2);K.lamba((0,3.4,-66.5),'3088b0',14,'A',.6)
K.resim(o,'y_duyar',(-8,3.0,-58.6),(0,0,-1),4.2,1); K.resim(o,'t_derin',(0,8.4,-79.9),(0,0,1),6,mat='tabelaA'); K.resim(o,'g_vana',(8.4,2.3,-58.6),(0,0,-1),2.6,mat='gizli'); K.resim(o,'a_balina',(14,2.3,-60.6),(-1,0,0),1.6); K.resim(o,'balina',(-14,2.2,-70.4),(1,0,0),2.2,3); K.resim(o,'ye',(-14,2.2,-73.4),(1,0,0),2.0,-3); K.resim(o,'gol',(0,0,-74),(0,1,0),3.2); K.resim(o,'sic2',(3,0,-72.6),(0,1,0),2.2); K.resim(o,'iz',(1.4,0,-61),(0,1,0),1.8,10); K.resim(o,'t_bakim',(13.96,3.5,-70),(-1,0,0),2.2,mat='tabelaA'); K.resim(o,'y_kac',(11.6,2.2,-58.6),(0,0,-1),1.8); saksi(o,-12.8,-59.8,1.4); saksi(o,12.6,-79,1.4); cop(o,3.2,-59.3)
o='derin'; K.odalar[o]=dict(k=(-26,26,-112,-80.4,18),yog=2.5); K.zemin(o,'kum',-26,26,-112,-80.1,-6,'8aa0a0'); K.duvar(o,'kaya',(-26,-112),(26,-112),-6,18,(),'5a7a88'); K.duvar(o,'kaya',(26,-112),(26,-80.1),-6,18,(),'5a7a88'); K.duvar(o,'kaya',(-26,-80.1),(-26,-112),-6,18,(),'5a7a88')
K.yuzey(o,'su_yuz',(-26,15.5,-80.1),(52,0,0),(0,0,-31.9),lm=False,bol=99)
for i in range(30): x=u(-24,24);z=u(-111,-84); (kaya if i%3==0 else mer)(o,x,-6.05,z,u(1.5,4) if i%3==0 else u(1.4,3))
K.sil(o,'metal',(-12,-4.6,-90),1.6,3.2,'8a6a3a',18,R=rot(x=80,z=20)); kablolar(o,(8,16,-92),(12,-5,-96),4,0,.09,.8)
for x,z in((-14,-90),(14,-90),(0,-100),(0,-86),(-16,-104),(16,-104)): K.lamba((x,15,z),'1468a0',220,'A',1.5)
# ---------------- BAKIM KORIDORU
K.esik('bakim',14,14.6,-71.5,-68.5,3,'x','metal','metal'); o='bakim'; K.oda(o,14.6,40,-73,-67,4.6,'metal','beton','beton',dict(b=[(-71.5,-68.5,0,3)],d=[(-71.2,-68.8,0,2.6)]),('panel',1.5,'8a6a4a'),rz='606a6a',rd='6a6a64',yog=11)
for z,y,q,rr in((-72.6,3.9,.2,'8a3a2a'),(-72.7,3.3,.12,'4a6a70'),(-67.4,4.1,.16,'7a7a40'),(-67.3,3.5,.1,'8a8a86')): borular(o,[(14.7,y,z),(39.9,y,z)],q,rr)
for x,z0,z1 in((19,-73,-69.6),(24,-70.4,-67),(29.5,-73,-69.8),(34.5,-70,-67)):   # engeller
    zc=(z0+z1)/2; K.kut(o,'metal',(x,1.0,zc),(.5,1.0,(z1-z0)/2),('5a7a70','7a5a40')[int(x)%2],yuv=.05,carp=True); [K.sil(o,'metal',(x,2.35,zc+s*.8),.35,.35,'9a4a2a',14) for s in(-1,1)]
for x in(16.5,22,27.5,33,38): floresan(o,x,4.58,-70,1.4,'x',7,'B','d8f0ff'); acil(o,(x+1.5,3.0,-67.02),(0,0,-1),'ff2010',5)
K.resim(o,'y_kac',(21.5,2.3,-73),(0,0,1),2.4); K.resim(o,'ak1',(27,2.5,-67),(0,0,-1),2.2); K.resim(o,'el',(32,1.8,-73),(0,0,1),.8,-15); K.resim(o,'g_ok',(17,2.2,-73),(0,0,1),1.8,mat='gizli'); K.resim(o,'iz',(20,0,-68.6),(0,1,0),1.7,90); kablolar(o,(26,4.5,-72),(31,4.5,-68),6,1.0)
for X,ad in((40,'bakim'),(81.4,'depo')):  # asansor kabini
    x0,x1=(40.4,42.8) if X==40 else (81.2,83.6); q=ad; K.zemin(q,'metal',x0,x1,-71.2+(0 if X==40 else 70),-68.8+(0 if X==40 else 70),0,'909898'); zc=-70 if X==40 else 0; K.tavan(q,'metal',x0,x1,zc-1.2,zc+1.2,2.6,'909898'); K.duvar(q,'panel',(x0,zc-1.2),(x1,zc-1.2),0,2.6,(),'a8b0b0'); K.duvar(q,'panel',(x1,zc+1.2),(x0,zc+1.2),0,2.6,(),'a8b0b0')
    if X==40: K.duvar(q,'ayna',(x1,zc-1.2),(x1,zc+1.2),0,2.6,(),'b0b8c0',lm=False); K.esik(q,40,40.4,-71.2,-68.8,2.6,'x','metal','metal')
    else: K.duvar(q,'ayna',(x0,zc+1.2),(x0,zc-1.2),0,2.6,(),'b0b8c0',lm=False); K.esik(q,83.6,84,-1.2,1.2,2.6,'x','metal','metal')
    floresan(q,(x0+x1)/2,2.58,zc,.9,'x',4,'A','ffe8c8'); K.engel+= [[x0,zc-1.7,x1,zc-1.2,0,3],[x0,zc+1.2,x1,zc+1.7,0,3],[x1,zc-1.2,x1+.5,zc+1.2,0,3] if X==40 else [x0-.5,zc-1.2,x0,zc+1.2,0,3]]; K.resim(q,'y_gul',((x0+x1)/2,1.6,zc-1.2),(0,0,1),1.3)
# ---------------- KOSTUM DEPOSU
o='depo'; K.oda(o,84,100,-3,3,3.6,'beton','siva','beton',dict(b=[(-1.2,1.2,0,2.6)],d=[(-1.6,1.6,0,3)]),('panel',1.2,'6a5a70'),rd='8a8490',yog=12)
for s in(-1,1): K.boru(o,'metal',[(84.2,3.0,s*1.9),(99.8,3.0,s*1.9)],.035,'9aa0a0',8); [K.boru(o,'metal',[(85.4+i*2.4,3.6,s*1.9),(85.4+i*2.4,3.0,s*1.9)],.015,'9aa0a0',5) for i in range(7)]
for i,x in enumerate((87,92,97)): floresan(o,x,3.58,0,1.2,'x',2.4 if i!=1 else 3.2,'A','c8b0ff' if i!=1 else 'ff6050')
K.resim(o,'y_bak',(92,1.8,-3),(0,0,1),2.4); K.resim(o,'sayi',(89,1.8,3),(0,0,-1),1.7); K.resim(o,'kardes',(95,1.7,3),(0,0,-1),1.6); K.resim(o,'g_deniz',(97.4,1.8,-3),(0,0,1),1.5,mat='gizli'); K.resim(o,'iz',(91,0,0),(0,1,0),1.7,90); K.resim(o,'iz',(94,0,0),(0,1,0),1.7,88); [kasa_kutu(o,x,z,b,don=d) for x,z,b,d in((85,2.5,.7,8),(98.8,-2.5,.7,-9),(98.9,2.4,.6,15),(93.2,2.6,.5,30))]; kablolar(o,(96,3.5,-1),(99.9,3.5,1),6,.5)
# ---------------- CEKIRDEK
o='cekirdek'; CX,RR=115,15; K.odalar[o]=dict(k=(99.6,130.4,-15.4,15.4,14),yog=7); NN=24; pt=lambda R_,a:(CX+math.cos(a)*R_,math.sin(a)*R_)
K.esik(o,100,CX-14.75,-1.6,1.6,3,'x','metal','metal') 
def halka(m,r0,r1,y,yon,renk,lm=True):
    V=[];U=[];I=[]
    for i in range(NN*2+1):
        a=i/NN/2*6.28319
        for q in np.linspace(r0,r1,7): x,z=pt(q,a);V.append((x,y,z));U.append((x/OLC[m],z/OLC[m]))
    for i in range(NN*2):
        for j in range(6): k=i*7+j;q=[(k,k+7,k+8),(k,k+8,k+1)];I+=q if yon<0 else [(b[0],b[2],b[1]) for b in q]
    K.ag(o,m,V,np.tile((0,yon,0),(len(V),1)),U,I,renk)
halka('metal',4.6,15,0,1,'8a90a0'); halka('beton',0.1,15,14,-1,'50505c'); K.torna(o,'metal',(CX,0,0),[(4.6,-.25),(4.75,0),(4.75,.06),(4.6,.06)],'c8a040',48); K.torna(o,'kablo',(CX,-9,0),[(4.6,9),(4.6,0),(0,0)][::-1],'8a8a90',40,R=None) if 0 else None
for i in range(NN):
    a0,a1=(i-.5)/NN*6.28319+math.pi,(i+.5)/NN*6.28319+math.pi; A0,A1=pt(RR,a0),pt(RR,a1); W=math.dist(A0,A1); dl=[(W/2-1.6,W/2+1.6,0,3)] if i==0 else []; K.duvar(o,'panel',A0,A1,0,4.5,dl,'9a9ab0'); K.duvar(o,'kablo' if i%2 else 'panel',A0,A1,4.5,14,(),'b0b0c0' if i%2 else '8a8a9c')
    m=pt(RR,(a0+a1)/2); am=(a0+a1)/2
    if i: K.engel.append([m[0]+math.cos(am)*.3,m[1]+math.sin(am)*.3,.3,W/2+.05,-am,0,14])
    if i%2==0 and i: R=rot(y=-math.degrees(am)-90); monitor(o,(CX+math.cos(am)*14.4,6.2+(i%4)*.6,math.sin(am)*14.4),-math.degrees(am)-90,2.6,'ekran_yuz',(0,0,1,1),12)
    K.kut(o,'metal',(CX+math.cos(a0)*14.9,7,math.sin(a0)*14.9),(.16,7,.2),'30303a',R=rot(y=-math.degrees(a0)))
for i in range(3): q=pt(RR-.4,(i+.5)*2.0944+math.pi/3+.3)
for i in range(30):   # orta kablo gövdesi
    a=i/30*6.28;R0=u(1.2,3.4);P=[(CX+math.cos(a+k*.25)*R0*f,y,math.sin(a+k*.25)*R0*f) for k,(y,f) in enumerate(((-9,1.),(-3,.8),(1.5,.55),(5.5,.5),(9.5,.8),(14,1.6)))]; K.boru(o,'kablo' if i%3 else 'vinil',P,u(.1,.32),('5a5a60','3a1418','1a2a3a')[i%3],8,5)
K.torna(o,'isikA',(CX,-6,0),[(4.4,0),(0,.001)],'5a0408',24); K.lamba((CX,-3.5,0),'ff1c0c',130,'A',1.5); [K.lamba((CX+math.cos(a)*5.6,1.2,math.sin(a)*5.6),'ff2814',5,'A',.4) for a in np.arange(6)*1.047]; K.torna(o,'beton',(CX,-6,0),[(4.6,6),(4.6,0)],'50505a',30)
K.kart.append(('daire',CX,0,4.8,0,1))
GA=[math.radians(q) for q in(-105,0,105)]; K.yer['guc']=[]
for a in GA:
    x,z=pt(12.6,a); K.yer['guc'].append([x,1.5,z,a]); K.torna(o,'metal',(x,0,z),[(.9,0),(.9,.3),(.6,.5),(.6,.8),(.75,.9),(.75,1.0),(0,1.0)],'50565e',20,carp=.85); K.torna(o,'metal',(x,2.1,z),[(0,0),(.75,0),(.75,.12),(.55,.3),(.3,3),(.3,11.9)],'50565e',20); K.lamba((x,1.6,z),'40d0ff',22,'A',.4); kablolar(o,(x,3,z),(CX+math.cos(a)*3,9,math.sin(a)*3),4,1.5,.05)
for i,q in enumerate((-150,-62,-35,35,62,150,-128,128)):   # siper: sunucu dolaplari
    a=math.radians(q);R_=9.2 if i<6 else 8.2;x,z=pt(R_,a);R=rot(y=-q); K.kut(o,'metal',(x,1.25,z),(.42,1.25,.95),'22242a',R=R,yuv=.03); K.engel.append([x,z,.46,1.0,-a,0,2.5])
    for s in(1,-1):
        for j in range(9): K.kut(o,'isik0',v3(x,.35+j*.24,z)+R@v3(s*.425,0,0),(.004,.08,.82),'0a0a0c',R=R,yuv=.002); [K.kut(o,'isikA',v3(x,.35+j*.24,z)+R@v3(s*.43,.03,u(-.7,.7)),(.004,.012,.016),('30ff70','ff3020','30a0ff')[r.integers(3)],R=R,yuv=.002) for _ in range(3)]
for a in np.arange(8)*.785+.4: x,z=pt(13.8,a);acil(o,(x,4.4,z),(-math.cos(a),0,-math.sin(a)),'ff2414',26)
for i in range(8): a=i*.785;K.lamba((CX+math.cos(a)*9,12.5,math.sin(a)*9),'9aa0ff',95,'B',.5)
for i in range(9): a=u(0,6.28);b=a+u(.6,1.8);kablolar(o,(CX+math.cos(a)*14,u(9,13),math.sin(a)*14),(CX+math.cos(b)*u(2,14),13.5,math.sin(b)*8),3,2.5,.06)
K.resim(o,'y_gul',(CX+7,0,.0),(0,1,0),3.6,90); K.resim(o,'gol',(CX-8,0,3),(0,1,0),3); K.resim(o,'sic2',(CX+2,0,8.5),(0,1,0),2.4); K.resim(o,'sic1',(CX-1,0,-8.5),(0,1,0),2.4)
K.torna(o,'metal',(CX,11.4,0),[(7.0,0),(7.3,0),(7.3,.2),(7.0,.2),(7.0,0)],'6a7078',48)
# ---------------- NESNELER (hareketli)
def nes(ad): K.hedef='n:'+ad
nes('kapi'); K.kut('','metal',(.65,1.08,0),(.65,1.08,.03),'4a7a80',yuv=.012); [K.kut('','metal',(.65,y,s*.034),(.5,.36,.006),'5a8a90',yuv=.005) for y in(.6,1.6) for s in(1,-1)]; [K.boru('','metal',[(1.18,1.02,s*.03),(1.18,1.02,s*.08),(1.05,1.02,s*.08)],.012,'d0d0c8',6) for s in(1,-1)]; K.resim('','t_personel',(.65,1.9,.03),(0,0,1),.8)
nes('kepenk'); K.yuzey('','kepenk',(-1.6,3,.02),(3.2,0,0),(0,-3,0)); K.yuzey('','kepenk',(1.6,3,-.02),(-3.2,0,0),(0,-3,0)); K.kut('','metal',(0,.05,0),(1.6,.05,.04),'c8a020')
nes('salter'); K.sil('','metal',(0,0,0),.05,.05,'70757a',12,R=rot(z=90)); K.kut('','metal',(.03,.16,0),(.012,.16,.02),'c0c4c4'); K.boru('','vinil',[(.03,.32,-.09),(.03,.32,.09)],.024,'d02a20',10)
nes('sigorta'); K.sil('','vinil',(0,0,0),.045,.09,'f0e8d0',14); [K.sil('','metal',(0,s*.1,0),.05,.02,'c88a30',14) for s in(1,-1)]; K.sil('','isikA',(0,0,0),.047,.02,'40ffb0',14)
nes('gulucuk'); K.torna('','metal',(0,0,0),[(0,-.025),(.15,-.025),(.17,-.012),(.17,.012),(.15,.025),(.135,.018),(0,.018)],'f0b820',28,R=rot(x=90)); [K.sil('','metal',(s*.05,.04,.02),.02,.008,'201008',12,R=rot(x=90)) for s in(1,-1)]; K.boru('','metal',[(math.cos(a)*.09,.01-math.sin(a)*.09,.022) for a in np.linspace(.25,2.9,12)],.011,'201008',6)
nes('disust'); [K.kut('','vinil',(-2.6+i*.65,-.62+.1*abs(i-4),0),(.31,.68-.07*abs(i-4),.16),'e8dcb8',yuv=.12) for i in range(9)]
nes('disalt'); [K.kut('','vinil',(-2.6+i*.65,.62-.1*abs(i-4),0),(.31,.68-.07*abs(i-4),.16),'dccfa4',yuv=.12) for i in range(9)]
nes('dugme'); K.torna('','vinil',(0,0,0),[(.21,0),(.21,.05),(.17,.11),(.09,.14),(0,.15)],'ffffff',20)
nes('vana'); K.boru('','metal',[(math.cos(a)*.24,math.sin(a)*.24,0) for a in np.linspace(0,6.28319,25)],.026,'ffffff',8); [K.boru('','metal',[(0,0,-.03),(math.cos(a)*.24,math.sin(a)*.24,0)],.018,'ffffff',6) for a in np.arange(5)*1.2566]; K.sil('','metal',(0,0,-.03),.055,.05,'909090',12,R=rot(x=90))
nes('askapi'); K.kut('','metal',(.6,1.3,0),(.6,1.3,.03),'8a9498',yuv=.01); K.resim('','a_teb',(.6,1.5,.03),(0,0,1),.7)
nes('guc'); K.sil('','isikA',(0,0,0),.26,.42,'50d8ff',18); [K.torna('','metal',(0,y,0),[(.27,-.05),(.33,-.05),(.33,.05),(.27,.05)],'c8a040',18) for y in(-.42,0,.42)]; [K.kut('','metal',(math.cos(a)*.31,0,math.sin(a)*.31),(.025,.42,.025),'707880') for a in np.arange(4)*1.5708]; K.boru('','metal',[(-.14,.47,0),(-.14,.6,0),(.14,.6,0),(.14,.47,0)],.025,'e0e0e0',8)
nes('kaset'); K.kut('','vinil',(0,0,0),(.055,.035,.008),'d8b040',yuv=.004); [K.sil('','vinil',(s*.022,0,.008),.012,.003,'ffffff',10,R=rot(x=90)) for s in(1,-1)]; K.kut('','isikA',(0,.02,.0085),(.04,.008,.001),'ffe090',yuv=.0005)
nes('fener'); K.torna('','metal',(0,0,0),[(0,-.1),(.02,-.1),(.02,.03),(.034,.06),(.034,.1),(.028,.1),(0,.085)],'d0a020',14,R=rot(x=90)); K.torna('','isikA',(0,0,.092),[(.027,0),(0,.001)],'fff0c0',12,R=rot(x=90))
nes('kamera'); K.kut('','vinil',(0,0,.06),(.07,.06,.16),'d8d4c8',yuv=.02); K.sil('','vinil',(0,0,.24),.045,.03,'14141a',12,R=rot(x=90)); K.torna('','isikA',(0,0,.272),[(.022,0),(0,.004)],'ff1408',10,R=rot(x=90)); K.torna('','isikA',(.045,.045,.222),[(.008,0),(0,.004)],'ff1408',6,R=rot(x=90))
nes('sandik'); 
K.hedef=None
import kaydet; kaydet.yaz(K,D,T)

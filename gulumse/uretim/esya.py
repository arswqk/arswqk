"""Esya kitabi: AVM'de kullanilan butun esyalar. harita.py yerlestirir."""
import sys,json,math,numpy as np
from kit import *
D=sys.argv[1]; K=Kit(); K.atlas=json.load(open(f'{D}/atlas.json')); r=K.R
FL,AK=('dff4ff','ffd9a0'); RN=('d8283c','f0b820','2a9ab0','8a3aa0','e8702a','58a848','e85a90','e8e0d0')
u=lambda a,b:float(r.uniform(a,b))
rs=lambda *a,**k:K.resim(*a,**k)
def perde(o,a,b,y0,y1,renk,kiv=9,mat='kadife',dal=.12):
    a,b=np.array(a,float),np.array(b,float);n=kiv*8;d=(b-a)/np.linalg.norm(b-a);nn=np.array([-d[1],d[0]]); V=[];N=[];U=[];I=[]
    for j in range(5):
        y=y1+(y0-y1)*j/4
        for i in range(n+1): t=i/n;s=math.sin(t*kiv*6.283)*dal*(.5+.5*j/4); q=a+(b-a)*t+nn*s; V.append((q[0],y,q[1])); c=math.cos(t*kiv*6.283)*dal*kiv*6.283/np.linalg.norm(b-a); m=nn-d*c;m/=np.linalg.norm(m);N.append((m[0],0,m[1]));U.append((t*3,y/2))
    for j in range(4):
        for i in range(n): k=j*(n+1)+i; I+=[(k,k+n+1,k+n+2),(k,k+n+2,k+1)]
    V=np.array(V);N=np.array(N); K.ag(o,mat,V,N,U,I,renk); K.ag(o,mat,V-N*.01,-N,U,[(q[0],q[2],q[1]) for q in I],renk)
# ---------------- temel esyalar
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

# ---------------- 2. surum esyalari
def fi(x,z,don,y=0): R=rot(y=don);c=v3(x,y,z); return R,(lambda *a:c+R@v3(*a))
def crp(x,z,w,d,h,don=0,y=0): w,d=(w,d) if don%180==0 else (d,w) if don%90==0 else (max(w,d),max(w,d)); K.carp(x-w,z-d,x+w,z+d,y,h)
def telefon(o,x,z,don):
    R,f=fi(x,z,don); K.kut(o,'metal',f(0,1.35,.06),(.17,.30,.06),'7a2030',R=R,yuv=.02); K.kut(o,'metal',f(0,2.0,.16),(.42,.05,.2),'d8b050',R=R); [K.kut(o,'metal',f(s*.40,1.45,.16),(.02,.55,.18),'5a6a72',R=R) for s in(-1,1)]; K.kut(o,'vinil',f(-.09,1.42,.14),(.028,.13,.028),'101014',R=R,yuv=.02); [K.kut(o,'vinil',f(.045+i*.04,1.46-j*.042,.125),(.014,.014,.006),'d8d8d0',R=R,yuv=.003) for i in range(3) for j in range(4)]; K.boru(o,'metal',[f(-.09,1.28,.15),f(-.12,1.0,.2),f(.02,.95,.16),f(.08,1.1,.1)],.008,'9a9a9a',5,5); K.yuzey(o,'isikA',f(-.10,1.63,.123),R@v3(.24,0,0),R@v3(0,-.07,0),'60ff90',lm=False)
def pence(o,x,z,don,dolu=True):
    R,f=fi(x,z,don); K.kut(o,'metal',f(0,.42,0),(.5,.42,.48),'c83a78',R=R,yuv=.03); K.kut(o,'metal',f(0,2.0,0),(.52,.14,.5),'f0c040',R=R,yuv=.03); [K.kut(o,'metal',f(a*.47,1.35,b*.45),(.025,.52,.025),'d0d0d0',R=R) for a in(-1,1) for b in(-1,1)]; K.kut(o,'metal',f(0,.95,.52),(.5,.03,.1),'2a2c34',R=R); K.sil(o,'metal',f(-.2,1.03,.54),.012,.06,'c0c0c0',8); K.torna(o,'vinil',f(-.2,1.09,.54),[(0,-.03),(.026,0),(0,.03)],'e03030',8); K.kut(o,'isikA',f(0,1.83,0),(.44,.01,.42),'fff0c8'); K.lamba(f(0,1.6,.75),'ffd0a0',1.6,'A')
    if dolu: [K.torna(o,'pelus',f(u(-.4,.4),.92+u(0,.12),u(-.38,.38)),[(0,-.1),(.08,-.06),(.1,0),(.08,.06),(0,.1)],RN[i%7],8) for i in range(22)]
    K.boru(o,'metal',[f(.1,1.8,0),f(.1,1.42,0)],.01,'d0d0d0',5); [K.boru(o,'metal',[f(.1,1.42,0),f(.1+math.cos(a)*.1,1.34,math.sin(a)*.1),f(.1+math.cos(a)*.05,1.25,math.sin(a)*.05)],.008,'d0d0d0',4) for a in(0,2.1,4.2)]; crp(x,z,.52,.5,2.1,don)
    for a,b in((f(-.46,1.86,.47),R@v3(.92,0,0)),(f(.49,1.86,.43),R@v3(0,0,-.86)),(f(-.49,1.86,-.43),R@v3(0,0,.86))): K.yuzey(o,'cam',a,b,(0,-.95,0),lm=False,bol=3)
def falci(o,x,z,don):   # Madame Vesper: cam kutuda yarim beden
    R,f=fi(x,z,don); K.kut(o,'ahsap',f(0,.5,0),(.48,.5,.45),'5a1440',R=R,yuv=.03); K.kut(o,'ahsap',f(0,2.12,0),(.52,.18,.49),'d8a830',R=R,yuv=.03); [K.kut(o,'ahsap',f(a*.45,1.48,b*.42),(.03,.48,.03),'d8a830',R=R) for a in(-1,1) for b in(-1,1)]; perde(o,f(-.42,0,-.40)[[0,2]],f(.42,0,-.40)[[0,2]],1.0,1.95,'3a1050',6,dal=.03)
    K.torna(o,'kadife',f(0,1.0,-.1),[(.24,0),(.22,.2),(.16,.36),(.07,.44)],'6a2a90',14); K.torna(o,'vinil',f(0,1.58,-.1),[(0,-.15),(.08,-.11),(.105,0),(.09,.09),(0,.13)],'e8d0b0',14); K.torna(o,'kadife',f(0,1.63,-.1),[(.115,-.03),(.12,.03),(.08,.12),(0,.15)],'c02a50',14); [K.torna(o,'isikA',f(s*.038,1.59,-.005),[(0,-.012),(.012,0),(0,.012)],'60ff90',6) for s in(-1,1)]; [K.boru(o,'kadife',[f(s*.2,1.3,-.08),f(s*.26,1.12,.1),f(s*.1,1.1,.2)],.045,'6a2a90',7) for s in(-1,1)]; K.torna(o,'isikA',f(0,1.13,.16),[(0,-.09),(.065,-.06),(.09,0),(.065,.06),(0,.09)],'b070ff',14); K.lamba(f(0,1.35,.5),'b070ff',2.6,'A'); K.kut(o,'metal',f(.25,.86,.46),(.06,.05,.012),'d8b050',R=R); crp(x,z,.5,.48,2.2,don)
    rs(o,'t_fal',f(0,2.12,.50),R@v3(0,0,1),.98,mat='tabelaA'); K.yuzey(o,'cam',f(-.42,1.94,.43),R@v3(.84,0,0),(0,-.92,0),lm=False,bol=3)
def fotokabin(o,x,z,don,ad='foto'):
    R,f=fi(x,z,don); [K.kut(o,'metal',f(s*.85,1.05,0),(.05,1.05,.75),'c84a60',R=R,yuv=.02) for s in(-1,1)]; K.kut(o,'metal',f(0,1.05,-.72),(.85,1.05,.05),'c84a60',R=R,yuv=.02); K.kut(o,'metal',f(0,2.14,0),(.9,.05,.78),'e0d8c8',R=R,yuv=.02); rs(o,'t_foto',f(0,2.42,.77),R@v3(0,0,1),1.8,mat='tabelaA'); K.kut(o,'metal',f(0,2.42,.72),(.92,.18,.03),'14141a',R=R); a,b=f(-.8,0,.65),f(0,0,.65); perde(o,a[[0,2]],b[[0,2]],.5,2.05,'2a4a90',4,dal=.04); K.lamba(f(0,2.3,1.3),'ffe8c0',1.6,'A'); K.sil(o,'vinil',f(0,.3,-.25),.2,.3,'303036'); crp(x,z,.92,.8,2.2,don); K.yer[ad]=[float(v) for v in(x,0,z)]
def sakizlik(o,x,z,c='d83a30'): K.torna(o,'metal',(x,0,z),[(.16,0),(.16,.03),(.03,.06),(.03,.7),(.13,.74),(.13,.95),(.10,.97)],c,14,carp=.18); K.torna(o,'vinil',(x,1.13,z),[(0,-.16),(.11,-.12),(.16,0),(.11,.12),(0,.16)],'f0d8c0',14); K.torna(o,'metal',(x,1.28,z),[(.09,0),(.06,.05),(0,.06)],c,12); [K.torna(o,'vinil',(x+math.cos(i)*.145,1.06+(i%4)*.04,z+math.sin(i)*.145),[(0,-.025),(.025,0),(0,.025)],RN[i%7],6) for i in range(22)]
def arabacik(o,x,z,don,r_='2a4a78',dev=False):   # bebek arabasi
    R,f=fi(x,z,don); 
    if dev: R=R@rot(z=82); f=(lambda *a:v3(x,.32,z)+R@v3(*a)-R@v3(0,.3,0))
    K.torna(o,'kadife',f(0,.62,0),[(.02,-.2),(.24,-.16),(.27,0),(.24,.04)],r_,12,R); K.torna(o,'kadife',f(0,.66,-.1),[(.28,0),(.26,.16),(.16,.28),(0,.32)],r_,12,R@rot(x=-28),a0=math.pi,a1=6.283); [K.boru(o,'metal',[f(s*.2,.5,.2),f(s*.22,.12,-.24)],.011,'b0b0b0',5) for s in(-1,1)]; [K.boru(o,'metal',[f(s*.2,.5,-.2),f(s*.22,.12,.24)],.011,'b0b0b0',5) for s in(-1,1)]; [K.torna(o,'vinil',f(s*.24,.11,q*.24),[(0,-.02),(.10,-.02),(.11,0),(.10,.02),(0,.02)],'1a1a1c',12,R@rot(z=90)) for s in(-1,1) for q in(-1,1)]; K.boru(o,'metal',[f(-.2,.62,-.2),f(-.2,1.0,-.46),f(.2,1.0,-.46),f(.2,.62,-.2)],.013,'b0b0b0',5)
def valiz(o,x,z,don,r_='6a3a24',b=1.,acik=False,yat=True):
    R,f=fi(x,z,don); h=(.36*b,.11*b,.25*b) if yat else (.36*b,.25*b,.11*b); K.kut(o,'deri',f(0,h[1],0),h,r_,R=R,yuv=.03); [K.kut(o,'deri',f(s*.2*b,h[1],0),(.025*b,h[1]+.006,h[2]+.006),'c8a050',R=R,yuv=.01) for s in(-1,1)]; K.boru(o,'deri',[f(-.08*b,h[1],h[2]),f(-.07*b,h[1],h[2]+.05),f(.07*b,h[1],h[2]+.05),f(.08*b,h[1],h[2])],.01,'3a2010',5)
def ayakkabi(o,x,z,don,r_='c03040'):
    for s in(-1,1): R,f=fi(x+u(-.06,.06),z+u(-.06,.06),don+s*u(5,30)); K.kut(o,'deri',f(s*.07,.022,0),(.035,.022,.08),r_,R=R,yuv=.018); K.kut(o,'deri',f(s*.07,.055,-.04),(.032,.03,.04),r_,R=R,yuv=.018)
def ayaklik(o,x,z,don,ad,b=.95): R,f=fi(x,z,don); [K.kut(o,'ahsap',f(0,.62,s*.16),(.36,.62,.012),'3a3030',R=R@rot(x=-s*13)) for s in(1,-1)]; rs(o,ad,f(0,.70,.158),R@v3(0,.22,1),.66); K.carp(x-.3,z-.3,x+.3,z+.3,0,1.2)
def serit(o,P,r_='a01830'):   # halatli direkler
    for x,z in P: K.torna(o,'metal',(x,0,z),[(.16,0),(.15,.03),(.025,.05),(.025,.92),(.045,.95),(.03,1.0),(0,1.02)],'d8b050',12)
    for (a,b),(c,d) in zip(P[:-1],P[1:]): K.boru(o,'kadife',[(a,.9,b),(a*.75+c*.25,.72,b*.75+d*.25),((a+c)/2,.66,(b+d)/2),(a*.25+c*.75,.72,b*.25+d*.75),(c,.9,d)],.02,r_,7,3); K.carp(min(a,c)-.04,min(b,d)-.04,max(a,c)+.04,max(b,d)+.04,.4,1.0)
def tezgah(o,x,z,don,w=2.4,r_='2a7a80',ust='e0d8c8',d=.42,h=1.05): R,f=fi(x,z,don); K.kut(o,'ahsap',f(0,h/2,0),(w/2,h/2,d),r_,R=R,yuv=.04); K.kut(o,'ahsap',f(0,h+.03,0),(w/2+.08,.03,d+.08),ust,R=R); [K.kut(o,'ahsap',f(-w/2+(i+.5)*w/int(w/.6),h/2,d+.012),(w/int(w/.6)/2-.04,h/2-.12,.012),ust,R=R,yuv=.008) for i in range(int(w/.6))]; crp(x,z,w/2,d,h,don)
def bufe(o,x,z,don,r1='d83a50',r2='f0e8d8',ad='misir'):   # tenteli araba
    R,f=fi(x,z,don); K.kut(o,'ahsap',f(0,.62,0),(.85,.38,.45),r1,R=R,yuv=.04); K.kut(o,'ahsap',f(0,1.03,0),(.9,.03,.5),r2,R=R); [K.boru(o,'metal',[f(a*.82,1.0,b*.42),f(a*.82,2.15,b*.42)],.018,'d8b050',7) for a in(-1,1) for b in(-1,1)]; [K.kut(o,'kadife',f(-.875+.25*i,2.24,0),(.125,.015,.62),r1 if i%2 else r2,R=R) for i in range(8)]; [K.kut(o,'kadife',f(-.875+.25*i,2.14,s*.62),(.125,.1,.01),r1 if i%2 else r2,R=R) for i in range(8) for s in(-1,1)]; [K.torna(o,'metal',f(s*.6,.36,.5),[(.30,-.02),(.34,-.02),(.34,.02),(.30,.02),(.30,-.02)],'d8b050',20,R@rot(x=90)) for s in(-1,1)]; [K.boru(o,'metal',[f(s*.6+math.cos(a)*.32,.36+math.sin(a)*.32,.5),f(s*.6-math.cos(a)*.32,.36-math.sin(a)*.32,.5)],.01,'d8b050',4) for s in(-1,1) for a in np.arange(4)*.785]; [K.torna(o,'vinil',f(-.6+i*.3,1.06,.1),[(.06,0),(.08,.2),(.07,.2),(0,.17)],(r1,r2)[i%2],10) for i in range(5)]; crp(x,z,.9,.5,1.1,don)
def silgi(o,x,z,n,al=1.,Y=0): 
    for i in range(n):
        a=u(0,6.28);d=u(0,al);p=(x+math.cos(a)*d,z+math.sin(a)*d);t=int(r.integers(7))
        if t==0: ayakkabi(o,*p,u(0,360),RN[r.integers(7)])
        elif t==1: K.kut(o,'vinil',(p[0],Y+.05,p[1]),(.05,.05,.05),RN[r.integers(7)],R=rot(y=u(0,90)),yuv=.008)
        elif t==2: K.torna(o,'vinil',(p[0],Y+.035,p[1]),[(.035,-.07),(.045,.07),(.04,.07),(.03,-.06)],RN[r.integers(8)],10,rot(z=90,y=u(0,360)))
        elif t==3: K.torna(o,'vinil',(p[0],Y+.07,p[1]),[(0,-.07),(.05,-.05),(.07,0),(.05,.05),(0,.07)],RN[r.integers(7)],10)
        elif t==4: K.kut(o,'vinil',(p[0],Y+.012,p[1]),(.10,.012,.07),RN[r.integers(8)],R=rot(y=u(0,180)),yuv=.004)
        elif t==5: K.torna(o,'kadife',(p[0],Y,p[1]),[(.13,0),(.08,.05),(.08,.10),(0,.11)],RN[r.integers(7)],12)
        else: K.kut(o,'kadife',(p[0],Y+.02,p[1]),(.2,.02,.14),RN[r.integers(7)],R=rot(y=u(0,180)),yuv=.018)
def koltuklar(o,x,z0,z1,don=90,bos=(),h=.95):   # sinema koltugu sirasi, x sabit, doguya bakar
    n=int((z1-z0)/.62); 
    for i in range(n):
        z=z0+.31+i*.62
        if i in bos: continue
        dus=r.random()<.45; K.kut(o,'kadife',(x-.22,.62,z),(.055,.33,.27),'7a1020',R=rot(z=8),yuv=.05); K.kut(o,'kadife',(x+(.02 if dus else -.13),.42 if dus else .56,z),(.24,.05,.25) if dus else (.05,.23,.25),'8a1426',yuv=.045); K.kut(o,'ahsap',(x-.02,.32,z-.30),(.22,.32,.025),'2a1610',yuv=.015); K.kut(o,'ahsap',(x,.65,z-.30),(.22,.02,.035),'b88a40',yuv=.01)
    K.kut(o,'ahsap',(x-.02,.32,z1-.3),(.22,.32,.025),'2a1610',yuv=.015); K.carp(x-.32,z0,x+.26,z1,0,h)
def bant_govde(o,x0,x1,z,y=.9):   # urun bandi govdesi
    K.kut(o,'metal',((x0+x1)/2,y-.16,z-.52),((x1-x0)/2,.12,.05),'c8a020',yuv=.02); K.kut(o,'metal',((x0+x1)/2,y-.16,z+.52),((x1-x0)/2,.12,.05),'c8a020',yuv=.02); n=int((x1-x0)/2); [K.kut(o,'metal',(x0+.5+i*(x1-x0-1)/n,(y-.28)/2,z+s*.45),(.05,(y-.28)/2,.05),'4a5058') for i in range(n+1) for s in(-1,1)]; m=int((x1-x0)/.32); [K.sil(o,'metal',(x0+.16+i*.32,y-.1,z),.055,.46,'8a9096',8,R=rot(x=90)) for i in range(m)]; K.carp(x0,z-.6,x1,z+.6,0,y+.35)
def istasyon(o,x,z,r_,sim):   # bandin ustundeki kutu
    K.kut(o,'metal',(x,2.35,z),(.95,.55,.85),r_,yuv=.05); [K.kut(o,'metal',(x+a*.85,1.0,z+b*.75),(.07,1.0,.07),'4a5058') for a in(-1,1) for b in(-1,1)]; K.kut(o,'metal',(x,1.76,z),(.9,.05,.8),'2a2e34'); [K.boru(o,'metal',[(x+a*.5,2.9,z),(x+a*.5,3.6,z-.3),(x+a*.5+.4,5.2,z-1.2),(x+a*.5+.4,7,z-1.2)],.09,'7a8a90',9,4) for a in(-1,1)]; K.torna(o,'isikA',(x,3.0,z+.4),[(.1,0),(.1,.1),(0,.16)],r_,10)
    if sim=='boya': [K.sil(o,'metal',(x-.55+i*.37,3.15,z-.25),.15,.25,c,12) for i,c in enumerate(('e8546e','f0b820','3a9ad0','60b850'))]
    elif sim=='goz': [K.torna(o,'vinil',(x-.45+i*.45,3.1,z-.1),[(0,-.17),(.12,-.12),(.17,0),(.12,.12),(0,.17)],'f4ecd8',14) or K.torna(o,'vinil',(x-.45+i*.45,3.1,z+.03),[(0,0),(.08,0),(.05,.06),(0,.07)],('3ac0a0','e0402c','8a50d0')[i],10,rot(x=90)) for i in range(3)]
    else: [K.boru(o,'metal',[(x+math.cos(a)*.3,3.2+math.sin(a)*.3,z) for a in np.linspace(0,6.283,17)],.05,'d8b050',7),K.boru(o,'metal',[(x,2.9,z),(x,3.5,z)],.05,'d8b050',7)]
def kostum(t):   # askida bos kostum
    q=np.random.default_rng(t+30); p=Parca('ks',0,0,.045); B=('8a5a3a','6a7a9a','9a4a5a','4a7a5a','b09040')[t%5]
    p.el((0,.95,0),(.30,.42,.17),B,k=.12).el((0,.62,.02),(.27,.25,.16),B,k=.1); p.el((0,1.52,.03),(.22,.22,.18),B,k=.05); p.el((0,1.50,.17),(.15,.15,.08),'100c10',op=EKS,k=.02)
    for s in(1,-1):
        p.zin([(s*.27,1.18,0),(s*.40,.85,.02),(s*.42,.50,.05)],[.09,.075,.10],B,k=.05).zin([(s*.13,.52,0),(s*.15,.25,.02),(s*.16,.06,.06)],[.11,.09,.11],B,k=.05)
        if t%3==0: p.zin([(s*.10,1.68,0),(s*.14,1.92,-.02),(s*.20,2.02,.04)],[.06,.055,.03],B,k=.03)
        elif t%3==1: p.el((s*.17,1.70,0),.075,B,k=.03)
        else: p.zin([(s*.12,1.66,.02),(s*.22,1.80,.02)],[.045,.012],'e0d0a0',k=.02)
    return p
_KS=[]
def askili(o,x,z,don,y,no):
    if not _KS: _KS.extend(K.yontul(kostum(i),330) for i in range(5))
    R=rot(y=don)@rot(x=u(-6,6),z=u(-4,4)); K.yontu(o,'pelus',None,0,(x,y-2.0,z),R,1.,once=_KS[no%5]); K.boru(o,'metal',[(x,y-.24,z),(x,y+.02,z)],.012,'9aa0a0',4)
def dosya(o,x,z,don,n=3,r_='6a7468',acik=None):
    R,f=fi(x,z,don)
    for i in range(n):
        q=(i-(n-1)/2)*.5; K.kut(o,'metal',f(q,.68,0),(.24,.68,.3),r_,R=R,yuv=.012); 
        for j in range(4): e=.28 if acik==(i,j) else 0; K.kut(o,'metal',f(q,.18+j*.33,.302+e),(.21,.145,.012+e*.0),r_,R=R,yuv=.006); K.kut(o,'metal',f(q,.20+j*.33,.325+e),(.05,.012,.012),'c8c8c0',R=R); e and (K.kut(o,'metal',f(q,.12+j*.33,.44),(.2,.08,.15),r_,R=R),[K.kut(o,'kadife',f(q,.24+j*.33,.34+k*.035),(.19,.09,.004),('e0d0a0','d8c890')[k%2],R=R) for k in range(7)])
    crp(x,z,n*.26,.32,1.4,don)
def saat(o,x,y,z,don,b=.5):   # hep 3:07
    R,f=fi(x,z,don,y); K.torna(o,'metal',f(0,0,0),[(0,0),(b*1.1,0),(b*1.1,.08),(b,.1),(b,.07)],'c8a040',26,R@rot(x=90)); K.torna(o,'vinil',f(0,0,.065),[(b,0),(0,.001)],'f4ecd8',26,R@rot(x=90)); [K.kut(o,'vinil',f(math.sin(a)*b*.84,math.cos(a)*b*.84,.075),(.012*b*2,.05*b*1.6,.004),'201820',R=R@rot(z=-math.degrees(a)),yuv=.001) for a in np.arange(12)*.5236]
    for a,L_,w in((math.radians(93.5),.5,.035),(math.radians(42),.74,.022)): K.kut(o,'vinil',f(math.sin(a)*b*L_/2,math.cos(a)*b*L_/2,.085),(w*b,b*L_/2,.005),'201820',R=R@rot(z=-math.degrees(a)),yuv=.001)
def sanduka(o,x,z,don,r1,r2,b=1.1,y=0): R,f=fi(x,z,don,y); K.kut(o,'vinil',f(0,b/2,0),(b/2,b/2,b/2),r1,R=R,yuv=.02); [K.kut(o,'kadife',f(0,b/2,0),(b/2+.006,b/2+.006,.06*b) if a else (.06*b,b/2+.006,b/2+.006),r2,R=R) for a in(0,1)]; [K.torna(o,'kadife',f(s*.13*b,b+.05*b,0),[(.02,-.1*b),(.09*b,-.06*b),(.11*b,.0),(.06*b,.07*b),(0,.08*b)],r2,8,R@rot(z=s*60)) for s in(-1,1)]; y or crp(x,z,b/2,b/2,b,don)
def afisli(o,x,y,z,don,ad,b=2.4):   # tavandan sarkan bez afis
    R,f=fi(x,z,don,y); K.boru(o,'metal',[f(-b/2-.1,b/2+.03,0),f(b/2+.1,b/2+.03,0)],.025,'c8a040',6); [K.boru(o,'metal',[f(s*b*.45,b/2,0),f(s*b*.45,b/2+4,0)],.006,'303030',4) for s in(-1,1)]; [rs(o,ad,f(0,0,s*.01),R@v3(0,0,s),b,of=.0) for s in(1,-1)]
def avize(o,x,y,z,ust,b=1.,g=40): 
    K.boru(o,'metal',[(x,y+.3*b,z),(x,ust,z)],.03,'8a6a30',6); [K.boru(o,'metal',[(x+math.cos(a)*b*q,y+h*b,z+math.sin(a)*b*q) for a in np.linspace(0,6.283,25)],.03*b,'c8a040',7) for q,h in((1.,0),(.6,.35))]; [K.torna(o,'isikB',(x+math.cos(a)*b,y+.14*b,z+math.sin(a)*b),[(0,-.08*b),(.05*b,-.04*b),(.05*b,.04*b),(0,.14*b)],AK,7) for a in np.arange(10)*.628]; [K.boru(o,'metal',[(x,y+.6*b,z),(x+math.cos(a)*b*.5,y+.2*b,z+math.sin(a)*b*.5),(x+math.cos(a)*b,y,z+math.sin(a)*b)],.018*b,'c8a040',5,2) for a in np.arange(5)*1.2566]; K.lamba((x,y-.1,z),AK,g,'B',.5*b)
def sutun(o,x,z,h,r_='e0d8c8',b=.36): K.sil(o,'fayans',(x,h/2,z),b,h/2,r_,18,carp=b+.03); K.torna(o,'siva',(x,0,z),[(b*1.35,0),(b*1.35,.24),(b,.34)],'3a5a60',18); K.torna(o,'siva',(x,h-.42,z),[(b,0),(b*1.5,.32),(b*1.5,.42)],'c8b070',18)
def sarkit(o,x,y,z,ust,g=9,renk='ffd0a0',kat='B',b=.2): K.boru(o,'metal',[(x,ust,z),(x,y+.2*b/.2,z)],.012,'303030',5); K.torna(o,'isik'+kat,(x,y,z),[(0,-b),(b*.7,-b*.7),(b,0),(b*.7,b*.7),(0,b*.9)],renk,14); K.lamba((x,y-.3,z),renk,g,kat,.2)
def spot(o,x,y,z,g,renk='ffe8c0',aci=40,yon=(0,-1,0),kat=1): yon=np.array(yon,float);yon/=np.linalg.norm(yon); K.torna(o,'metal',(x,y+.12,z),[(.12,-.12),(.14,0),(.1,.08)],'20181c',14); K.torna(o,'isik'+('A' if not kat else 'B'),(x,y+.02,z),[(0,0),(.1,.001)],renk,14); K.isik.append([x,y-.05,z,.08,*(L(renk)*g),kat,*yon,math.cos(math.radians(aci))])
def neon(o,p,h,renk,g=4): K.kut(o,'isikA',p,h,renk,yuv=.004); K.lamba(v3(*p)+v3(0,-.35,0),renk,g,'A',.3)
def kutup(o,x,z,R_,h,cam_=True):   # silindir akvaryum
    K.torna(o,'fayans',(x,0,z),[(R_+.35,0),(R_+.35,.55),(R_+.25,.65),(R_,.65)],'2a6a80',30); K.torna(o,'metal',(x,h,z),[(R_,0),(R_+.3,0),(R_+.3,.5),(R_,.6),(0,.6)],'3a4a54',30); K.torna(o,'kum',(x,.62,z),[(R_,0),(0,.02)],'c0c8b0',24); [mer(o,x+math.cos(a)*q,.6,z+math.sin(a)*q,u(.5,1.1)) for a,q in((.3,R_*.5),(1.9,R_*.55),(3.4,R_*.4),(4.8,R_*.6),(5.6,.2))]; kaya(o,x,.4,z,R_*.4); K.torna(o,'isikA',(x,h-.03,z),[(R_*.95,0),(0,.001)],'2a90b0',24); [K.lamba((x+math.cos(a)*R_*.5,h-.5,z+math.sin(a)*R_*.5),'30c0f0',26,'A',.4) for a in(0,2.1,4.2)]; K.lamba((x,1.3,z),'20e0b0',5,'A',.4)
    K.torna(o,'cam_tunel',(x,0,z),[(R_,h),(R_,.65)][::-1],BEY,30); K.kart.append(('daire',float(x),float(z),float(R_+.38),0,h))
def cesme():
    p=Parca('c',0,0,.09); q=np.random.default_rng(12)
    def dal(a,d,L_,w,n):
        b=a+d*L_; p.kap(a,b,w,w*.75,'e06a5a',k=w*.9,desen=5,r2='f8b8a0',f2=1.5)
        if n: [dal(b,(lambda e:e/np.linalg.norm(e))(d+v3(math.cos(t),.35,math.sin(t))*q.uniform(.45,.8)),L_*.8,w*.72,n-1) for t in np.arange(3)*2.09+q.uniform(0,6)]
        else: p.el(b,w*1.2,'fff0d8',k=w*.5)
    dal(v3(0,.7,0),v3(0,1,0),1.5,.42,3); return p
def yunusb():   # cesmenin cevresinde donen balina heykeli
    p=Parca('y',0,0,.06); a=np.linspace(0,1.9,6); P=[(math.cos(t)*2.3,2.3+math.sin(t*1.7)*1.2,math.sin(t)*2.3) for t in a]; w=[.12,.38,.62,.72,.62,.42]
    p.zin(P,w,'3a7aa8',k=.2); p.el(np.array(P[-1])+(-.25,-.1,.2),(.55,.5,.5),'3a7aa8',k=.2); p.el(np.array(P[4])+(0,-.55,0),(.7,.4,.7),'e0e8e0',op=BOYA,k=.08); q=np.array(P[0]); [p.el(q+(s*.35,.0,-.35),(.42,.07,.26),'3a7aa8',k=.1,R=rot(y=s*30)) for s in(1,-1)]
    p.el(np.array(P[4])+(.62,.1,.45),.09,'101010',k=.01); return p
def kapi_balina():
    p=Parca('kb',0,0,.11,((-6.2,0,-1),(6.2,8.2,3.2))); B='2a5f92'
    p.el((0,3.6,-.6),(5.7,4.1,2.7),B,k=.4).el((0,5.9,.6),(3.8,1.6,1.7),B,k=.8)
    p.kut((0,1.9,1),(3.05,2.1,4),'5a0e18',op=EKS,k=.12,pu=.3,yuv=.5) if 0 else p.ekle(KUT,(0,1.6,1),[3.05,2.4,4,.6],'6a101c',0,op=EKS,k=.15)
    for i in range(21): t=(i-10)/10; x=t*3.35; y=4.1-1.2*abs(t)**3.2; p.el((x,y,1.62-1.0*t*t),(.32,.26,.34),'b84a58',k=.12)
    for k in(1,-1):
        for i in range(6): p.el((k*3.32,.3+i*.5,.95-.0*i),(.3,.36,.36),'b84a58',k=.12)
        p.el((k*3.0,5.7,1.55),(.82,.86,.6),'f0ead0',k=.06); p.el((k*2.85,5.65,2.05),(.4,.44,.3),'101418',op=BOYA,k=.03); p.kap((k*2.0,6.75,1.6),(k*3.9,6.5,1.1),.24,.2,'1c4a68',k=.2)
        p.el((k*4.6,3.4,.9),(.5,.5,.6),'e86a7a',op=BOYA,k=.1)
    p.duz((0,0,-.05),(0,0,-1),op=KES,k=.02); return p
def iskelet():
    p=Parca('i',0,0,.07); a=np.linspace(0,1,15); P=[(0,6.6+.8*math.sin(t*2.6),-103-t*13) for t in a]; p.zin(P,list(np.interp(a,[0,.1,.8,1],[.12,.2,.16,.05])),'d8ccb0',k=.05,mat=DIS)
    for i in range(1,11):
        q=np.array(P[i]);w=1.7*math.sin(.35+i*.24)
        for s in(1,-1): p.zin([q,q+(s*w*.75,-.35,.1),q+(s*w,-1.25,.2),q+(s*w*.55,-2.1,.35)],[.09,.085,.07,.035],'d8ccb0',k=.04,mat=DIS)
    c=np.array(P[0]); p.el(c+(0,.05,1.0),(.75,.5,1.1),'d8ccb0',k=.2).kap(c+(0,-.05,1.6),c+(0,-.35,3.6),.42,.12,'d8ccb0',k=.3); [p.zin([c+(s*.55,-.4,.7),c+(s*.7,-.8,2.0),c+(s*.12,-.75,3.6)],[.12,.11,.06],'d8ccb0',k=.05) for s in(1,-1)]; [p.el(c+(s*.5,.1,1.5),.2,'201810',op=EKS,k=.05) for s in(1,-1)]; return p
def aski(o,x,z,don,n=11,w=1.5):
    R=rot(y=don);c=v3(x,0,z);f=lambda *a:c+R@v3(*a); [K.boru(o,'metal',[f(s*w/2,0,0),f(s*w/2,1.5,0)],.018,'b8a878',8) for s in(-1,1)]; K.boru(o,'metal',[f(-w/2,1.5,0),f(w/2,1.5,0)],.018,'b8a878',8); [K.kut(o,'metal',f(s*w/2,.03,0),(.03,.02,.28),'b8a878',R=R) for s in(-1,1)]
    for i in range(n): q=-w/2+.1+i*(w-.2)/(n-1);L_=u(.35,.5);R2=R@rot(y=u(-12,12)); K.kut(o,'kadife',f(q,1.42-L_,0),(.028,L_,.21),('6a1a30','20304a','8a7a60','3a1a40','c8c0b0','1a1a1e')[r.integers(6)],R=R2,yuv=.025); K.boru(o,'metal',[f(q,1.42,0),f(q,1.5,0)],.004,'909090',4)
    a=(w/2,.25) if don%180==0 else (.25,w/2); K.carp(x-a[0],z-a[1],x+a[0],z+a[1],0,1.55)

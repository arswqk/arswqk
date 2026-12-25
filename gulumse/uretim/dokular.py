"""Zemin ve duvar dokularini uretir. Renk: ad_c.webp, normal(xy)+puruz(b): ad_n.webp. Kullanim: python dokular.py cikti_klasoru"""
import sys, numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter, map_coordinates
from PIL import Image
N=1024
Y,X=np.mgrid[0:N,0:N].astype(np.float32)/N
def rg(s): return np.random.default_rng(s)
def gurultu(s,egim=1.8,lo=1,hi=400,ax=1,ay=1):
    f=np.fft.fftfreq(N)*N; fy,fx=np.meshgrid(f*ay,f*ax,indexing='ij'); r=np.hypot(fx,fy); r[0,0]=1
    a=np.where((r>=lo)&(r<=hi),r**-egim,0); a[0,0]=0
    z=np.fft.ifft2(a*np.exp(2j*np.pi*rg(s).random((N,N)))).real; z=(z-z.mean())/z.std(); return z.astype(np.float32)
def n01(z): return np.clip(z*.22+.5,0,1)
def yumusak(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def hucre(s,n,k=2):
    p=rg(s).random((n,2)); t=cKDTree(p,boxsize=1); d,i=t.query(np.stack([X.ravel(),Y.ravel()],1)%1,k=k); return d.reshape(N,N,k).astype(np.float32)*n**.5,i.reshape(N,N,k)
def catlak(s,n,kal=.02):
    bx=gurultu(s+1,1.6,2,60)*.012; by=gurultu(s+2,1.6,2,60)*.012
    p=rg(s).random((n,2)); t=cKDTree(p,boxsize=1); d,_=t.query(np.stack([(X+bx).ravel()%1,(Y+by).ravel()%1],1),k=2); d=d.reshape(N,N,2)*n**.5
    m=1-yumusak(0,kal,d[...,1]-d[...,0]); return m*yumusak(.45,.65,n01(gurultu(s+3,1.8,1,12)))
def normal(h,g=1.0):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*g*N/512; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*g*N/512
    l=np.sqrt(dx*dx+dy*dy+1); return -dx/l,dy/l
def kaydet(ad,c,h,r,g=1.0):
    c=np.clip(c,0,1); nx,ny=normal(h,g); n=np.stack([nx*.5+.5,ny*.5+.5,np.clip(r,0.04,1)],-1)
    for boy,yol,q in((N,'',88),(512,'k/',84)):
        for son,d in(('_c',c),('_n',n)):
            im=Image.fromarray((d*255+.5).astype(np.uint8)); im=im if boy==N else im.resize((boy,boy),Image.LANCZOS); im.save(f'{K}/{yol}{ad}{son}.webp',quality=q,method=4)
def R(*c): return np.array(c,np.float32)
def kar(a,b,m): return a*(1-m[...,None])+b*m[...,None]
def lekeler(s): return yumusak(.5,.85,n01(gurultu(s,1.7,1,200)))
def karo():
    n=4; u=X*n;v=Y*n; iu=u.astype(int);iv=v.astype(int); fu=np.abs(u%1-.5);fv=np.abs(v%1-.5); derz=yumusak(.478,.492,np.maximum(fu,fv))
    k=((iu+iv)%2).astype(np.float32); ton=rg(1).random((n,n))[iv,iu]*.1-.05
    c=kar(R(.78,.74,.64),R(.11,.27,.30),k)+ton[...,None]
    d,i=hucre(2,5200,2); ben=(1-yumusak(.22,.3,d[...,0]))*(rg(3).random(5200)[i[...,0]]>.55); renk=rg(4).random((5200,3))*.5+.25
    c=kar(c,renk[i[...,0]]*(1.15-.5*k[...,None]),ben*.55)
    cat=catlak(5,26,.018); kir=lekeler(9); ince=n01(gurultu(12,1.1,20,500))
    ayak=yumusak(.6,.9,n01(gurultu(13,1.5,1,80,ax=1,ay=6)))
    c=c*(1-.55*kir[...,None])*(1-.25*ayak[...,None]); c=kar(c,R(.05,.045,.04),np.maximum(derz*.9,cat*.9))
    h=-derz*.9-cat*1.2+ince*.05+ton*2*0; r=.16+.42*kir+.25*ayak+.6*derz+.5*cat+ince*.08
    kaydet('karo',c,gaussian_filter(h,.8,mode='wrap'),r,1.6)
def siva():
    a=n01(gurultu(20,1.3,4,400)); lek=lekeler(21); akin=yumusak(.55,.9,n01(gurultu(22,1.5,1,120,ax=1,ay=.12))); dok=yumusak(.70,.74,n01(gurultu(23,1.9,2,300)))
    c=np.ones((N,N,3),np.float32)*(.80+a[...,None]*.08); c*=1-(lek*.24)[...,None]*R(.8,.95,1.15); c*=1-(akin*.17)[...,None]*R(.8,.95,1.1)
    alt=np.stack([.60+a*.12]*3,-1)*R(1,.96,.9); c=kar(c,alt,dok*.85); cat=catlak(26,18,.016); c=kar(c,R(.12,.11,.1),cat*.8)
    h=a*.35-dok*1.3-cat*1.0+n01(gurultu(27,1.0,60,500))*.14; kaydet('siva',c,h,.62+.2*dok+.12*a-akin*.22,1.4)
def hali():
    r=rg(30); c=np.ones((N,N,3),np.float32)*R(.055,.05,.13); pal=[R(.95,.25,.45),R(.1,.75,.8),R(.98,.72,.12),R(.45,.25,.85),R(.2,.8,.4)]
    for i in range(70):
        px,py=r.random(2); dx=(X-px+.5)%1-.5; dy=(Y-py+.5)%1-.5; a=r.random()*6.28; u=dx*np.cos(a)+dy*np.sin(a); v=-dx*np.sin(a)+dy*np.cos(a); s=.02+.035*r.random(); t=i%5
        if t==0: d=np.abs(np.hypot(u,v)-s)-.006
        elif t==1: q=np.arctan2(v,u); d=np.hypot(u,v)-s*(.62+.38*np.cos(5*q))
        elif t==2: d=np.maximum(np.abs(v-np.sin(u*130)*.012)-.006,np.abs(u)-s*1.8)
        elif t==3: d=np.minimum(np.hypot(u/1.7,v)-s*.55,np.maximum(np.abs(v)-(-u-s*.5)*.9,np.abs(u+s*1.0)-s*.4))
        else: d=np.maximum(np.abs(np.hypot(u,v)-s*1.2)-.006,-v)
        c=kar(c,pal[r.integers(5)],1-yumusak(-.0015,.0015,d))
    il=n01(gurultu(31,.4,80,512)); as_=yumusak(.45,.9,n01(gurultu(32,1.7,1,60))); c*=(.55+.75*il)[...,None]; c=kar(c,R(.13,.11,.1),as_*.55)
    kaydet('hali',c,il*.9+n01(gurultu(33,1.2,8,100))*.3,.93+0*il,1.1)
def metal(ad='metal',s=40):
    a=n01(gurultu(s,1.4,2,300)); ciz=yumusak(.8,.97,n01(gurultu(s+1,.9,10,512,ax=.08,ay=2))); pas=yumusak(.62,.72,n01(gurultu(s+2,1.7,2,400)))
    c=np.ones((N,N,3),np.float32)*(.72+.1*a[...,None]); c=kar(c,R(.9,.9,.9),ciz*.35); p=np.stack([.36+a*.22,.17+a*.12,.07+a*.05],-1); c=kar(c,p,pas)
    c*=1-.3*lekeler(s+3)[...,None]; kaydet(ad,c,a*.12-ciz*.14+pas*(.3+n01(gurultu(s+4,.9,40,512))*.7),.34+.5*pas+.15*a,1.2)
def panel():
    a=n01(gurultu(50,1.4,2,300)); u=np.abs((X*2)%1-.5);v=np.abs((Y*1)%1-.5); d=np.minimum(.5-u,(.5-v)*2); yar=1-yumusak(.004,.014,d); kab=yumusak(.012,.035,d)
    pu=((X*2)%1);pv=(Y%1); vida=np.zeros((N,N),np.float32)
    for vx in(.06,.94):
        for vy in(.03,.35,.65,.97): vida=np.maximum(vida,1-yumusak(.012,.02,np.hypot(pu-vx,(pv-vy)*2)))
    pas=yumusak(.6,.75,n01(gurultu(52,1.6,2,300))+(1-kab)*.16); ak=yumusak(.6,.95,n01(gurultu(53,1.5,1,150,ax=1,ay=.1)))
    c=np.ones((N,N,3),np.float32)*(.62+.12*a[...,None]); c*=1-ak[...,None]*.35*R(.7,1,1.2); c=kar(c,np.stack([.34+a*.2,.16+a*.1,.07+a*.03],-1),pas); c=kar(c,R(.03,.03,.03),yar)
    kaydet('panel',c,kab*1.2+vida*1.4-yar+a*.1+pas*n01(gurultu(54,.9,40,500))*.5,.36+.45*pas+.12*a,1.5)
def ahsap():
    n=8; u=Y*n; i=u.astype(int); f=u%1; kay=rg(60).random(n)[i]; bx=(X+kay)%1; e=np.abs((bx*2)%1-.5); derz=np.maximum(1-yumusak(.0,.03,np.minimum(f,1-f)),yumusak(.493,.498,e))
    dm=gurultu(61,1.5,2,400,ax=1,ay=.07); hal=np.sin((n01(gurultu(62,1.9,1,40,ax=1,ay=.25))*30+dm*.8)); ton=rg(63).random((n,2))[i,((bx*2)%2).astype(int)]
    g=n01(dm)*.6+(hal*.5+.5)*.4; c=kar(np.ones((N,N,3),np.float32)*R(.20,.115,.06),R(.48,.31,.18),g)*(.7+.5*ton[...,None]); k=lekeler(64); c*=1-.45*k[...,None]; c=kar(c,R(.03,.02,.015),derz)
    kaydet('ahsap',c,g*.4-derz*1.4,.38+.3*k+.2*g+.3*derz,1.3)
def beton():
    a=n01(gurultu(70,1.4,2,500)); d,_=hucre(71,900,1); goz=(1-yumusak(.08,.2,d[...,0]))*(n01(gurultu(72,1.5,2,40))>.55); cat=catlak(73,12,.014); is_=lekeler(74); ak=yumusak(.6,.95,n01(gurultu(75,1.5,1,150,ax=1,ay=.1)))
    c=np.stack([.46+a*.2]*3,-1)*R(1,.97,.92); c*=1-(.45*is_+.35*ak)[...,None]; c=kar(c,R(.08,.075,.07),np.maximum(cat,goz*.6)); kaydet('beton',c,a*.6-goz-cat*1.2+n01(gurultu(76,.9,60,512))*.25,.78+.15*a-.35*ak,1.4)
def fayans():
    n=12; u=X*n;v=Y*n; iu=u.astype(int);iv=v.astype(int); e=np.maximum(np.abs(u%1-.5),np.abs(v%1-.5)); derz=yumusak(.44,.475,e); r=rg(80); ton=r.random((n,n))[iv,iu]; kirik=(r.random((n,n))[iv,iu]>.955).astype(np.float32)
    k=lekeler(81); ak=yumusak(.55,.95,n01(gurultu(82,1.5,1,150,ax=1,ay=.1))); c=np.ones((N,N,3),np.float32)*(.74+.13*ton[...,None])*R(.93,1,.98); c*=1-(.5*k+.4*ak)[...,None]*R(.7,.85,1.1); c=kar(c,R(.17,.14,.1),derz*.95); c=kar(c,R(.3,.27,.23),kirik)
    ex=r.random((n,n))[iv,iu]-.5; ey=r.random((n,n))[iv,iu]-.5; h=(1-derz)*1.1-kirik*1.0+(ex*(u%1)+ey*(v%1))*.35*(1-derz)+n01(gurultu(83,1.2,8,300))*.08; kaydet('fayans',c,h,.12+.3*k+.55*derz+.6*kirik,1.5)
def kepenk():
    n=10; f=(Y*n)%1; h=np.sin(f*np.pi)**.6; yar=1-yumusak(.0,.06,np.minimum(f,1-f)); a=n01(gurultu(90,1.4,2,300)); pas=yumusak(.6,.74,n01(gurultu(91,1.6,2,300))+yar*.1)
    c=np.ones((N,N,3),np.float32)*(.60+.12*a[...,None]); c=kar(c,np.stack([.34+a*.2,.16+a*.1,.07+a*.03],-1),pas); c*=1-.8*yar[...,None]; c*=1-.35*lekeler(92)[...,None]; kaydet('kepenk',c,h*3+a*.1,.38+.4*pas+.1*a,1.6)
def tavan():
    n=2; e=np.maximum(np.abs((X*n)%1-.5),np.abs((Y*n)%1-.5)); cita=yumusak(.468,.474,e); g=yumusak(.45,.468,e)*(1-cita); a=n01(gurultu(100,.5,60,512)); d,_=hucre(101,2600,1); del_=1-yumusak(.1,.17,d[...,0]); su=n01(gurultu(102,1.9,1,60)); halka=np.exp(-((su-.62)/.02)**2)*.7+yumusak(.6,.75,su)*.4
    c=np.ones((N,N,3),np.float32)*(.72+.1*a[...,None]); c*=1-del_[...,None]*.5; c*=1-halka[...,None]*R(.25,.45,.7); c=kar(c,R(.5,.5,.5),cita); c*=1-.7*g[...,None]; kaydet('tavan',c,a*.3-del_*.7+cita*1.4-g*1.5,.88-.4*cita,1.3)
def deri():
    a=n01(gurultu(110,1.6,2,400)); d,_=hucre(111,2400,2); pul=yumusak(0,.25,d[...,1]-d[...,0]); kir=n01(gurultu(112,1.5,2,300,ax=1.0,ay=.22)); ciz=yumusak(.86,.93,n01(gurultu(113,1.2,4,300,ax=.12,ay=1.4)))
    c=np.stack([.50+a*.3]*3,-1); c*=(.75+.25*pul)[...,None]; c=kar(c,R(.92,.86,.82),ciz*.6); kaydet('deri',c,pul*.5+kir*1.6-ciz*.7,.30+.25*a+.2*(1-pul),1.5)
def pelus():
    a=n01(gurultu(120,.7,40,512,ax=1.8,ay=.5)); b=n01(gurultu(121,1.4,6,120)); c=np.stack([.45+.55*a*(.6+.6*b)]*3,-1); kaydet('pelus',c,a*1.3+b*.8,.92+0*a,1.5)
def kadife():
    f=np.sin(X*np.pi*2*5+gurultu(130,2,1,8)*.8); a=n01(gurultu(131,.6,100,512)); c=np.stack([.45+.35*(f*.5+.5)+a*.15]*3,-1); c*=1-.3*lekeler(132)[...,None]; kaydet('kadife',c,f*9+a*.25,.86+0*a,1.0)
def kum():
    a=n01(gurultu(140,.5,60,512)); f=np.sin((Y*14+gurultu(141,2.1,1,20)*.35)*2*np.pi); c=np.stack([.6+.18*a+f*.05]*3,-1)*R(1,.9,.72); d,_=hucre(142,300,1); tas=1-yumusak(.06,.12,d[...,0]); c=kar(c,R(.3,.3,.28),tas*.8); kaydet('kum',c,f*2.4+a*.3+tas*1.2,.9-.2*tas,1.2)
def vinil():
    k=gurultu(150,1.6,2,40); kiv=np.exp(-(np.abs(gurultu(151,1.7,2,60))/.08)**2); a=n01(gurultu(152,.8,60,512)); l=lekeler(153); c=np.ones((N,N,3),np.float32)*(.84+.08*a[...,None]); c*=1-(kiv*.25+l*.4)[...,None]; kaydet('vinil',c,k*.9-kiv*.9+a*.06,.32+.3*l+.15*kiv,1.2)
def kablo():
    r=rg(160); h=np.full((N,N),-1.,np.float32); c=np.ones((N,N,3),np.float32)*.02; pal=[R(.05,.05,.06)]*6+[R(.35,.04,.05),R(.08,.1,.2),R(.3,.24,.06)]
    for i in range(46):
        x0=r.random(); w=.010+.018*r.random(); o=sum(r.normal()*.03/k*np.sin(2*np.pi*k*Y+r.random()*6.28) for k in(1,2,3)); d=((X-x0-o+.5)%1-.5)/w; ic=np.abs(d)<1; hh=np.where(ic,np.sqrt(np.maximum(0,1-d*d))*w*40+r.random()*.8,-9); m=hh>h; h=np.where(m,hh,h); c=np.where(m[...,None],pal[r.integers(len(pal))]*(.7+.6*np.sqrt(np.maximum(0,1-d*d)))[...,None],c)
    c*=(.7+.5*n01(gurultu(161,1.4,2,300)))[...,None]; kaydet('kablo',c,h*4,.42+.2*n01(gurultu(162,1.3,4,300)),1.5)
def kaya():
    d,_=hucre(170,40,2); a=n01(gurultu(171,1.5,2,500)); y=yumusak(0,.3,d[...,1]-d[...,0]); c=np.stack([.34+.3*a]*3,-1)*R(.9,1,.98); yos=yumusak(.5,.8,n01(gurultu(172,1.7,2,200))); c=kar(c,R(.12,.2,.13),yos*.6); kaydet('kaya',c,a*4+y*1.5,.8+.1*a,1.4)
ISLER=[karo,siva,hali,metal,panel,ahsap,beton,fayans,kepenk,tavan,deri,pelus,kadife,kum,vinil,kablo,kaya]
K=sys.argv[1]
def yap(i): ISLER[i]()
SEC=[i for i,f in enumerate(ISLER) if len(sys.argv)<3 or f.__name__ in sys.argv[2:]]
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e: list(e.map(yap,SEC))

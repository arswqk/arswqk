"""Duvar cizimleri, kan ve tabela atlaslari. Kullanim: python cizimler.py doku_klasoru yazi_klasoru"""
import sys,io,json,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
from scipy.ndimage import gaussian_filter
D,F=sys.argv[1:3]; H=512
def rg(s): return np.random.default_rng(s)
def gurultu(n,s,egim=1.2,lo=1,hi=9999):
    f=np.fft.fftfreq(n)*n; fy,fx=np.meshgrid(f,f,indexing='ij'); r=np.hypot(fx,fy); r[0,0]=1; a=np.where((r>=lo)&(r<=hi),r**-egim,0); a[0,0]=0
    z=np.fft.ifft2(a*np.exp(2j*np.pi*rg(s).random((n,n)))).real; return ((z-z.mean())/z.std()).astype(np.float32)
def ys(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
class Yazi:
    def __init__(s,ad,kal):
        s.t=[]
        for alt in('latin','latin-ext'):
            f=TTFont(f'{F}/{ad}-{alt}-{kal}-normal.woff2'); f.flavor=None; b=io.BytesIO(); f.save(b); s.t.append((b.getvalue(),set(f.getBestCmap())))
        s.c={}
    def f(s,ch,b):
        i=0 if ord(ch) in s.t[0][1] else 1
        if (i,b) not in s.c: s.c[i,b]=ImageFont.truetype(io.BytesIO(s.t[i][0]),b)
        return s.c[i,b]
    def en(s,m,b,a=0): return sum(s.f(c,b).getlength(c)+a for c in m)-a
    def yaz(s,d,x,y,m,b,r,orta=True,a=0,en=None,**k):
        while en and s.en(m,b,a)>en: b=int(b*.95)
        if orta: x-=s.en(m,b,a)/2
        for c in m: d.text((x,y),c,font=s.f(c,b),fill=r,anchor='ls',**k); x+=s.f(c,b).getlength(c)+a
G=Yazi('grandstander',800); W=Yazi('rubik-wet-paint',400); T=Yazi('figtree',600)
# ---- pastel boya
class Pastel:
    def __init__(s,t): s.im=np.zeros((H,H,4),np.float32); s.r=rg(t); s.g=(gurultu(H,t+50,.5,20)*.5+gurultu(H,t+51,1.2,4)*.5); s.S=2
    def surt(s,m,renk,g=1.0):
        a=np.asarray(m.resize((H,H),Image.LANCZOS),np.float32)/255; a=ys(.25,.75,a*1.15-(s.g*.16+.18)*(1.25-a)*g)*.95; c=np.array(renk,np.float32)/255*(1+s.g[...,None]*.05)
        o=a+s.im[...,3]*(1-a); s.im[...,:3]=(c*a[...,None]+s.im[...,:3]*(s.im[...,3]*(1-a))[...,None])/np.maximum(o,1e-4)[...,None]; s.im[...,3]=o
    def c(s,p,renk,w=9,kere=2,tit=2.2):
        m=Image.new('L',(H*s.S,H*s.S)); d=ImageDraw.Draw(m); p=np.array(p,np.float32)
        q=[p[0]]
        for a,b in zip(p[:-1],p[1:]):
            n=max(1,int(np.hypot(*(b-a))/12)); q+=[a+(b-a)*k/n for k in range(1,n+1)]
        q=np.array(q)
        for _ in range(kere):
            j=np.cumsum(s.r.normal(0,tit*.5,q.shape),0); j-=np.linspace(0,1,len(q))[:,None]*j[-1]; z=(q+j*.6+s.r.normal(0,tit*.5,2))*s.S
            d.line([tuple(k) for k in z],fill=255,width=int(w*s.S*s.r.uniform(.75,1.1)),joint='curve')
            for k in(z[0],z[-1]): e=w*s.S*.45; d.ellipse([k[0]-e,k[1]-e,k[0]+e,k[1]+e],fill=255)
        s.surt(m,renk)
    def e(s,x,y,rx,ry,renk,w=8,a0=0,a1=6.45,don=0,**k):
        t=np.linspace(a0,a1,40); u=np.cos(t)*rx; v=np.sin(t)*ry; s.c(np.stack([x+u*math.cos(don)-v*math.sin(don),y+u*math.sin(don)+v*math.cos(don)],1),renk,w,**k)
    def dol(s,x,y,rx,ry,renk,w=9,aci=.5):
        n=int(2*ry/(w*.95)); P=[]
        for i in range(n+1):
            t=-1+2*i/n; g=math.sqrt(max(0,1-t*t))*rx; yy=t*ry; P+=[(x-g if i%2 else x+g,yy+y+s.r.normal(0,2)),(x+g if i%2 else x-g,yy+y+w*.5)]
        s.c(P,renk,w,kere=1,tit=1.5)
    def yazi(s,x,y,m,b,renk,en=480):
        i=Image.new('L',(H*s.S,H*s.S)); d=ImageDraw.Draw(i)
        while G.en(m,b)>en: b=int(b*.95)
        X=x-G.en(m,b)/2
        for ch in m:
            k=Image.new('L',(b*4,b*4)); G.yaz(ImageDraw.Draw(k),b*2,b*2.7,ch,b*2,255); k=k.rotate(s.r.normal(0,7),center=(b*2,b*2)); g=G.f(ch,b).getlength(ch); i.paste(255,(int((X+g/2)*2-b*2),int((y+s.r.normal(0,b*.05))*2-b*2.7)),k); X+=g
        s.surt(i,renk,.7)
    def gulus(s,x,y,r,renk=(30,25,30),dis=True):
        s.c([(x+math.cos(t)*r,y+math.sin(t)*r*.8) for t in np.linspace(.15,2.99,16)],renk,7)
        if dis:
            s.c([(x-r*.98,y+r*.12),(x+r*.98,y+r*.12)],renk,5)
            for k in np.linspace(-.7,.7,7): s.c([(x+k*r,y+r*.12),(x+k*r*.92,y+math.sqrt(1-k*k)*r*.78)],renk,3,1)
    def cocuk(s,x,y,b,renk,kol=0,yuz=True):
        s.e(x,y,b*.2,b*.2,(40,30,30),6); s.c([(x,y+b*.2),(x,y+b*.62)],renk,8); s.c([(x-b*.3,y+b*(.34-kol*.3)),(x,y+b*.32),(x+b*.3,y+b*(.34-kol*.3))],renk,7); s.c([(x-b*.2,y+b),(x,y+b*.62),(x+b*.2,y+b)],renk,7)
        if yuz: s.c([(x-b*.07,y-b*.05),(x-b*.06,y-b*.04)],(30,20,20),6); s.c([(x+b*.07,y-b*.05),(x+b*.06,y-b*.04)],(30,20,20),6); s.c([(x+math.cos(t)*b*.11,y+b*.02+math.sin(t)*b*.09) for t in np.linspace(.2,2.94,8)],(180,20,30),4)
KIR=(205,28,36);SI=(28,26,32);MA=(38,96,190);YE=(40,150,80);SA=(245,190,30);MO=(130,60,170);PE=(235,90,150);TU=(240,120,30);TK=(20,160,170)
def balik(p,x,y,r,renk,yon=1):
    p.dol(x,y,r,r*.55,renk,8); p.e(x,y,r,r*.55,SI,5); p.c([(x-r*yon,y),(x-r*1.6*yon,y-r*.5),(x-r*1.55*yon,y+r*.5),(x-r*yon,y)],renk,8); p.e(x+r*.5*yon,y-r*.12,4,4,SI,6)
def balinac(p,x,y,r,renk=MA):
    p.dol(x,y,r,r*.6,renk,11); p.e(x,y,r,r*.6,SI,7); p.c([(x-r,y),(x-r*1.45,y-r*.55),(x-r*1.15,y-r*.1),(x-r*1.5,y+r*.3),(x-r*.95,y+r*.1)],renk,12); p.gulus(x+r*.42,y+r*.02,r*.46); p.e(x+r*.45,y-r*.24,r*.07,r*.07,KIR,7)
def yildiz(p,x,y,r,renk=SA): p.c([(x+math.sin(i*4*math.pi/5)*r,y-math.cos(i*4*math.pi/5)*r) for i in range(6)],renk,9)
def palyaco(p,x,y,b,kotu=False):
    for dx,dy in((-1,-.3),(1,-.3),(0,-1)): p.e(x+dx*b*.24,y+dy*b*.2,b*.12,b*.12,KIR,8); p.dol(x+dx*b*.24,y+dy*b*.2,b*.1,b*.1,KIR,8)
    p.e(x,y,b*.22,b*.25,SI,6); p.dol(x,y,b*.05,b*.05,KIR,7); p.gulus(x,y+b*.03,b*.17)
    for k in(-1,1): p.e(x+k*b*.09,y-b*.08,b*.035,b*.05,SI,7)
    p.c([(x-b*.16,y+b*.3),(x-b*.2,y+b*.8),(x+b*.2,y+b*.8),(x+b*.16,y+b*.3),(x-b*.16,y+b*.3)],MO,9); p.dol(x,y+b*.55,b*.15,b*.24,TK,9)
    u=1.5 if kotu else .75
    for k in(-1,1): p.c([(x+k*b*.17,y+b*.36),(x+k*b*.42,y+b*(.4+.2*u)),(x+k*b*.38,y+b*(.45+.45*u))],MO,8); p.c([(x+k*b*.1,y+b*.8),(x+k*b*.14,y+b*1.05),(x+k*b*.3,y+b*1.07)],SI,8)
def c_aile(p):
    p.c([(60,300),(60,110),(256,50),(452,110),(452,300)],MO,8); p.yazi(256,150,'AVM',56,PE)
    for i,(x,r) in enumerate(((110,MA),(190,KIR),(280,YE))): p.cocuk(x,300,130 if i<2 else 90,r)
    palyaco(p,390,290,150,True); p.c([(20,455),(490,450)],YE,10); p.yazi(256,500,'EN GÜZEL GÜN',40,SI)
def c_balik(p): balik(p,130,130,70,TU); balik(p,350,230,80,KIR,-1); balik(p,170,380,85,YE)
def c_balina(p): balinac(p,290,260,170); [p.c([(250+k*20,140),(240+k*45,70),(230+k*70,95)],TK,7) for k in(-1,0,1)]
def c_yildiz(p): [yildiz(p,*q) for q in((130,130,75),(370,110,65),(180,350,80),(390,340,85))]
def c_balon(p):
    for x,y,r in((160,150,KIR),(350,120,MA)): p.dol(x,y,68,82,r,11); p.e(x,y,70,84,SI,5); p.c([(x,y+84),(x+15,y+170),(x-8,y+240),(250,470)],SI,4)
def c_gidik(p): palyaco(p,256,150,300,True); p.yazi(256,505,'GIDIK',46,KIR)
def c_goz(p):
    r=rg(5)
    for i in range(15):
        x,y=60+(i%4)*130+r.normal(0,12),70+(i//4)*105+r.normal(0,12); s=r.uniform(.6,1.1); p.e(x,y,46*s,26*s,SI,6); p.dol(x,y,13*s,13*s,KIR,7)
    p.yazi(380,430,'BAKIYOR',44,SI,220)
def c_maske(p):
    for x in(130,200,256,310,385): p.c([(x,0),(x+6,60),(256+(x-256)*.6,130)],SI,5)
    p.e(256,250,125,150,SI,9); p.dol(200,205,30,40,SI,9); p.dol(312,205,30,40,SI,9); p.gulus(256,265,88,KIR); p.yazi(256,480,'TEBESSÜM',54,SI)
def c_saklan(p):
    p.c([(60,190),(450,185)],TU,16); p.c([(90,190),(85,430)],TU,12); p.c([(425,190),(430,430)],TU,12); p.cocuk(240,300,110,MA,yuz=False); p.yazi(256,480,'ONA KADAR SAYAR',40,SI); p.yazi(256,150,'1 2 3 4 5',60,KIR)
def c_kardes(p):
    p.cocuk(170,170,190,MA); p.cocuk(330,215,150,PE); yildiz(p,60,70,34); yildiz(p,440,80,40); p.yazi(256,470,'DENİZ + BEN',56,KIR)
def c_ye(p):
    balinac(p,300,190,160,(50,60,90)); p.dol(360,260,90,40,KIR,10)
    for x in(80,170,260,350,440): p.cocuk(x,380,80,SI,1)
    for i in range(9): p.c([(320+i*14,270),(310+i*17,330+i%3*25)],KIR,7,1)
    p.yazi(256,505,'AÇ KALMASIN',38,KIR)
def c_gunes(p):
    for t in np.linspace(0,6.28,15)[:-1]: p.c([(256+math.cos(t)*140,220+math.sin(t)*140),(256+math.cos(t)*195,220+math.sin(t)*195)],SA,11)
    p.dol(256,220,110,110,SA,12); p.e(256,220,115,115,TU,8); p.gulus(256,225,75); p.dol(215,190,10,18,SI,7); p.dol(297,190,10,18,SI,7); p.yazi(256,485,'HERKES MUTLU',50,TU)
def c_gyuz(p):
    yildiz(p,256,110,70,SA); p.e(256,290,140,150,TK,9)
    for k in(-1,1): t=np.linspace(0,15,60); p.c(np.stack([256+k*58+np.cos(t)*t*2.1,255+np.sin(t)*t*2.1],1),PE,7,1,1)
    p.gulus(256,320,80,TK)
def c_gok(p): p.c([(60,256),(430,256)],TK,20); p.c([(330,160),(440,256),(330,350)],TK,20)
def c_gvana(p):
    for i,(n,r) in enumerate(((3,KIR),(1,SA),(2,MA))):
        y=95+i*160; p.e(95,y,50,50,r,10); p.c([(45,y),(145,y)],r,8); p.c([(95,y-50),(95,y+50)],r,8)
        for k in range(n): balik(p,230+k*105,y,34,r)
def c_gdeniz(p): p.cocuk(256,90,170,PE); p.yazi(256,360,'ONU KAPATINCA',50,TK); p.yazi(256,425,'BEN DE',56,TK); p.yazi(256,490,'KAPANIRIM',56,PE)
def c_gmaske(p): p.e(256,170,100,120,TK,9); p.gulus(256,185,64,TK); p.dol(215,140,16,22,TK,7); p.dol(297,140,16,22,TK,7); p.yazi(256,375,'GÜLÜYORSAN',52,PE); p.yazi(256,445,'SENİ GÖRMEZ',52,PE)
def c_kikir(p):
    for x,y,r in((90,120,PE),(200,90,YE),(120,230,MA),(60,330,TU)): p.dol(x,y,38,38,r,9); p.gulus(x,y,24)
    p.c([(480,330),(260,230)],SA,12); p.c([(480,350),(280,400)],SA,12); p.dol(470,340,24,18,SI,8); p.yazi(256,490,'IŞIĞI SEVMEZLER',44,SI)
def c_pasta(p):
    p.dol(256,350,150,60,PE,12); p.dol(256,250,105,45,SA,12); [p.c([(256+k*40,205),(256+k*40,160)],MA,9) for k in(-1.5,-.5,.5,1.5)]; p.c([(400,30),(340,100),(385,100),(320,190)],SA,14); p.yazi(256,480,'ELEKTRİKLİ!',54,MO)
def c_sayi(p): [p.c([(60+i*28+(i//5)*20,120+i//10*150),(58+i*28+(i//5)*20,220+i//10*150)],SI,8) for i in range(10)]; p.c([(40,210),(210,130)],SI,8); p.c([(200,210),(370,130)],SI,8); p.yazi(256,400,'214 KİŞİ',70,KIR); p.yazi(256,470,'HÂLÂ BURADAYIZ',44,SI)
CIZ=dict(aile=c_aile,balik=c_balik,balina=c_balina,yildiz=c_yildiz,balon=c_balon,gidik=c_gidik,goz=c_goz,maske=c_maske,saklan=c_saklan,kardes=c_kardes,ye=c_ye,gunes=c_gunes,g_yuz=c_gyuz,g_ok=c_gok,g_vana=c_gvana,g_deniz=c_gdeniz,g_maske=c_gmaske,kikir=c_kikir,pasta=c_pasta,sayi=c_sayi)
# ---- kan
def kan_isle(m,s,kalin=1.):
    n=m.shape[0]; a=ys(.42,.56,m+gurultu(n,s,1.6,6,200)*.03); ic=np.clip(gaussian_filter(m,6),0,1); k=np.clip(.35+.65*ic+gurultu(n,s+1,1.5,2,120)*.08,0,1); c=np.stack([.30*(1.25-k*.7),.012*np.ones_like(k),.016*np.ones_like(k)],-1); return np.dstack([c,a*np.clip(.72+.3*k,0,1)])
def damla(d,r,x,y,s,akis):
    d.ellipse([x-s,y-s*.94,x+s,y+s*.94],fill=255)
    if akis:
        w=s*.55; L=r.uniform(2,9)*s; d.line([(x,y),(x+r.normal(0,1),y+L)],fill=255,width=max(2,int(w))); d.ellipse([x-w*.8,y+L-w*.8,x+w*.8,y+L+w],fill=255)
def k_sic(s,akis,yon=None):
    n=H*2; im=Image.new('L',(n,n)); d=ImageDraw.Draw(im); r=rg(s); cx,cy=n/2,n*(.3 if akis else .5)
    for i in range(16): t=r.random()*6.28; q=abs(r.normal(0,.07))*n; z=r.uniform(.03,.085)*n; d.ellipse([cx+math.cos(t)*q-z,cy+math.sin(t)*q-z,cx+math.cos(t)*q+z,cy+math.sin(t)*q+z],fill=255)
    for i in range(170):
        t=r.random()*6.28; q=(.1+.36*r.random()**1.4)*n; z=max(1.5,n*.022*r.random()**3*(1.3-q/n*1.6)); x,y=cx+math.cos(t)*q,cy+math.sin(t)*q*(.6 if akis else 1)
        if 20<x<n-20 and 20<y<n-20: d.ellipse([x-z,y-z,x+z,y+z],fill=255); (z>4 and r.random()<.5) and d.line([(x,y),(x-math.cos(t)*z*3,y-math.sin(t)*z*3)],fill=255,width=int(z))
    if akis:
        for i in range(17): x=cx+r.normal(0,.11)*n; w=r.uniform(4,15); L=min(r.uniform(.12,.62)*n,n-cy-30); d.line([(x,cy),(x+r.normal(0,4),cy+L)],fill=255,width=int(w)); d.ellipse([x-w*.8,cy+L-w,x+w*.8,cy+L+w],fill=255)
    return kan_isle(np.asarray(im.filter(ImageFilter.GaussianBlur(2)).resize((H,H),Image.LANCZOS),np.float32)/255,s)
def k_el(s):
    n=H*2; im=Image.new('L',(n,n)); d=ImageDraw.Draw(im); r=rg(s)
    def el(cx,cy,b,ac,sur):
        o=Image.new('L',(n,n)); e=ImageDraw.Draw(o); e.ellipse([cx-b*.5,cy-b*.45,cx+b*.5,cy+b*.6],fill=235)
        for i,(a,L) in enumerate(((-.42,1.12),(-.14,1.3),(.12,1.26),(.38,1.05),(1.15,.85))):
            q=np.array([cx+math.sin(a)*b*.42,cy-math.cos(a)*b*.35]); u=q+np.array([math.sin(a),-math.cos(a)])*b*L*.75; e.line([tuple(q),tuple(u)],fill=240,width=int(b*.2)); e.ellipse([u[0]-b*.12,u[1]-b*.13,u[0]+b*.12,u[1]+b*.13],fill=255)
        if sur:
            for i in range(5): x=cx+(i-2)*b*.2; e.line([(x,cy),(x+r.normal(0,8),cy+b*r.uniform(1.6,3))],fill=int(r.uniform(150,235)),width=int(b*r.uniform(.1,.19)))
        im.paste(255,(0,0),o.rotate(ac,center=(cx,cy)))
    el(330,390,150,14,True); el(690,330,150,-10,True)
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(3)).resize((H,H),Image.LANCZOS),np.float32)/255; a=a*np.clip(1.02+gurultu(H,s+9,.8,10)*.2,0,1.2); return kan_isle(a,s)
def k_iz(s):
    x=np.linspace(-1,1,H,dtype=np.float32)[None]; y=np.linspace(0,1,H,dtype=np.float32)[:,None]; f=np.fft.fftfreq(H)*H; g=gurultu(H,s,1.0,2,200); r=rg(s); t=np.repeat(gaussian_filter(r.normal(size=H),5)[None]*3,H,0); m=ys(.62,.2,np.abs(x+np.sin(y*5)*.05))*.75+t*.12+g*.07; m*=ys(0,.05,y)*ys(1,.95,y); return kan_isle(m.astype(np.float32),s)
def k_yazi(s,sat):
    n=H*2; im=Image.new('L',(n,n)); d=ImageDraw.Draw(im); r=rg(s); b=min(300,int(n*.8/len(sat))); 
    for i,m in enumerate(sat):
        bb=b
        while W.en(m,bb)>n*.92: bb=int(bb*.95)
        y=n*.5+(i-(len(sat)-1)/2)*bb*1.05+bb*.33; W.yaz(d,n/2,y,m,bb,255)
        for k in range(5): x=n/2+(r.random()-.5)*W.en(m,bb)*.9; w=r.uniform(4,10); L=r.uniform(20,150); d.line([(x,y-10),(x,min(n-24,y+L))],fill=255,width=int(w)); d.ellipse([x-w*.8,min(n-24,y+L)-w,x+w*.8,min(n-24,y+L)+w],fill=255)
    return kan_isle(np.asarray(im.filter(ImageFilter.GaussianBlur(2)).resize((H,H),Image.LANCZOS),np.float32)/255,s)
def k_ayak(s):
    n=H*2; im=Image.new('L',(n,n)); d=ImageDraw.Draw(im)
    for i in range(4):
        cx=n*.5+(-1)**i*n*.13; cy=n*(.13+.24*i); d.ellipse([cx-52,cy-95,cx+52,cy+40],fill=255-i*26); d.ellipse([cx-36,cy+40,cx+36,cy+108],fill=255-i*26)
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(3)).resize((H,H)),np.float32)/255*np.clip(1.0+gurultu(H,s,.8,6)*.24,0,1.2); return kan_isle(a,s)
KAN=dict(sic1=lambda:k_sic(1,0),sic2=lambda:k_sic(2,0),gol=lambda:kan_isle(ys(1,.35,np.hypot(*np.mgrid[-1:1:H*1j,-1:1:H*1j]).astype(np.float32)+gurultu(H,77,1.8,2,30)*.13),77),ak1=lambda:k_sic(4,1),ak2=lambda:k_sic(5,1),el=lambda:k_el(6),iz=lambda:k_iz(7),ayak=lambda:k_ayak(8),y_gul=lambda:k_yazi(9,['GÜLÜMSE']),y_duyar=lambda:k_yazi(10,['O SENİ','DUYUYOR']),y_cikis=lambda:k_yazi(11,['ÇIKIŞ','YOK']),y_bak=lambda:k_yazi(12,['ARKANA','BAKMA']),y_kac=lambda:k_yazi(13,['KAÇ']),y_mutlu=lambda:k_yazi(14,['MUTLU','MUSUN?']),y_214=lambda:k_yazi(15,['214']),y_sus=lambda:k_yazi(16,['SUS']))
# ---- afis ve tabela
def afis(zemin):
    im=Image.new('RGB',(1024,1024),zemin); return im,ImageDraw.Draw(im)
def oval(d,x,y,rx,ry,r,**k): d.ellipse([x-rx,y-ry,x+rx,y+ry],fill=r,**k)
def yay_dis(d,x,y,rx,ry,ic=(60,8,16),dis=(248,240,220),n=11,kal=10,cer=(20,12,20)):
    P=[(x+math.cos(t)*rx,y+math.sin(t)*ry) for t in np.linspace(0,math.pi,40)]; U=[(x+k*rx,y+(1-k*k)*ry*.28) for k in np.linspace(-1,1,30)]; d.polygon(P+U,fill=dis)
    for k in np.linspace(-.85,.85,n): d.line([(x+k*rx,y+(1-k*k)*ry*.28),(x+k*rx*.94,y+math.sqrt(1-k*k)*ry)],fill=(120,90,80),width=4)
    d.line([(x+k*rx*.97,y+(1-k*k)*ry*.64) for k in np.linspace(-1,1,20)],fill=(120,90,80),width=5); d.line(P+U+[P[0]],fill=cer,width=kal,joint='curve')
def g_yuz(d,x,y,b):
    for dx,dy in((-.95,-.35),(.95,-.35),(0,-1.12)): oval(d,x+dx*b,y+dy*b,b*.42,b*.4,(214,40,70)); oval(d,x+dx*b*1.12,y+dy*b*1.05,b*.26,b*.25,(240,80,100))
    oval(d,x,y,b*.88,b,(250,243,232),outline=(20,12,20),width=10)
    for k in(-1,1): d.polygon([(x+k*b*.36,y-b*.72),(x+k*b*.2,y-b*.2),(x+k*b*.36,y+b*.1),(x+k*b*.52,y-b*.2)],fill=(30,140,160)); oval(d,x+k*b*.36,y-b*.24,b*.15,b*.2,(16,10,16)); oval(d,x+k*b*.32,y-b*.3,b*.045,b*.05,(255,230,120)); oval(d,x+k*b*.6,y+b*.16,b*.14,b*.11,(245,130,140))
    yay_dis(d,x,y+b*.22,b*.6,b*.5); oval(d,x,y+b*.04,b*.15,b*.14,(214,30,50),outline=(20,12,20),width=6)
def a_gidik():
    im,d=afis((250,198,40)); [d.polygon([(512,520),(512+math.cos(t)*1000,520+math.sin(t)*1000),(512+math.cos(t+.2)*1000,520+math.sin(t+.2)*1000)],fill=(240,120,30)) for t in np.arange(0,6.28,.4)]; g_yuz(d,512,500,280); G.yaz(d,512,150,'GIDIK SENİ',120,(120,20,60),stroke_width=8,stroke_fill=(255,250,235)); G.yaz(d,512,960,'BULACAK!',170,(120,20,60),stroke_width=10,stroke_fill=(255,250,235)); return im
def a_balina():
    im,d=afis((8,60,110)); [d.arc([-100+i*40,880-i*70,1124-i*40,1300-i*70],180,360,fill=(20,100+i*8,150+i*6),width=14) for i in range(9)]
    d.pieslice([140,250,980,900],150,390,fill=(60,150,200)); oval(d,540,560,400,260,(60,150,200)); d.polygon([(190,540),(40,350),(170,420),(230,300),(290,500)],fill=(60,150,200)); d.chord([200,470,900,850],10,170,fill=(210,235,235)); yay_dis(d,640,590,260,170,n=13); oval(d,640,470,34,40,(16,10,16)); oval(d,650,455,11,12,(255,255,255)); G.yaz(d,512,170,'BALİNA',170,(255,235,160)); G.yaz(d,512,250,'Türkiye\'nin en büyük dostu',62,(255,255,255)); G.yaz(d,512,970,'Besleme saati 00.00',80,(255,235,160)); return im
def a_teb():
    im,d=afis((236,230,218)); oval(d,512,430,250,300,(252,250,245),outline=(30,28,34),width=8)
    for k in(-1,1): oval(d,512+k*100,350,52,66,(14,12,18)); oval(d,512+k*100,356,14,16,(220,30,40))
    d.line([(512+math.cos(t)*160,470+math.sin(t)*110) for t in np.linspace(.12,3.02,30)],fill=(30,28,34),width=12); G.yaz(d,512,850,'TEBESSÜM',150,(30,28,34)); T.yaz(d,512,930,'Nasıl hissediyorsun?',64,(170,30,40)); return im
def a_kural():
    im,d=afis((28,92,96)); G.yaz(d,512,140,'MASKOT KURALLARI',96,(255,226,130),en=940)
    for i,m in enumerate(('1. Maskotlara gülümseyin.','2. Karanlıkta koşmayın.','3. Mankenlere arkanızı dönmeyin.','4. Akvaryumda sessiz olun.','5. Gıdık sayarken saklanın.','6. Maskenizi çıkarmayın.')): T.yaz(d,80,270+i*112,m,62,(255,255,250) if i!=5 else (255,150,140),orta=False,en=870)
    return im
def a_harita():
    im,d=afis((240,234,214)); G.yaz(d,512,90,'MERCAN AVM',90,(20,110,120))
    def o(x0,y0,x1,y1,r,m,b=36): d.rounded_rectangle([x0,y0,x1,y1],18,fill=r,outline=(60,50,50),width=5); T.yaz(d,(x0+x1)/2,(y0+y1)/2+12,m,b,(30,24,30),en=x1-x0-20)
    o(390,330,634,760,(250,214,130),'MERCAN MEYDANI'); o(120,350,380,520,(214,170,220),'VİTRİN MODA'); o(120,560,380,710,(250,160,160),'KIKIR KUTUSU'); o(644,350,860,500,(170,214,170),'ATÖLYE'); o(644,560,900,710,(250,190,110),'DOĞUM GÜNÜ'); o(330,120,694,320,(120,190,220),'AKVARYUM',50); o(420,780,604,900,(210,206,196),'PERSONEL'); oval(d,512,835,14,14,(200,20,30)); T.yaz(d,512,960,'Buradasınız ve hep buradaydınız',42,(200,20,30)); return im
def a_kayip():
    im,d=afis((244,240,228)); T.yaz(d,512,150,'KAYIP',170,(190,24,30)); d.rectangle([300,200,724,640],fill=(170,190,200)); oval(d,512,370,92,110,(232,196,170)); d.pieslice([410,250,614,430],180,360,fill=(60,40,30)); d.pieslice([350,480,674,860],180,360,fill=(220,110,120)); d.rectangle([300,640,724,860],fill=(244,240,228)); d.line([(470,365),(478,365)],fill=(40,30,30),width=14); d.line([(548,365),(556,365)],fill=(40,30,30),width=14); d.line([(512+math.cos(t)*70,390+math.sin(t)*46) for t in np.linspace(.1,3.04,20)],fill=(170,20,30),width=9); T.yaz(d,512,740,'DENİZ, 9 YAŞINDA',72,(40,36,40)); T.yaz(d,512,820,'Son görüldüğü yer: Mercan AVM',50,(40,36,40)); T.yaz(d,512,900,'Gülümsüyordu.',60,(190,24,30)); return im
def a_gece():
    im,d=afis((40,16,60)); r=rg(3); [oval(d,*r.integers(0,1024,2),4,4,(255,240,200)) for _ in range(120)]; G.yaz(d,512,300,'GÜLÜMSEME',150,(255,200,60)); G.yaz(d,512,450,'GECESİ',170,(255,90,140)); T.yaz(d,512,560,'Büyük açılış, 24 Aralık',64,(255,255,255)); yay_dis(d,512,640,300,200,n=15); T.yaz(d,512,940,'Giriş serbest. Çıkış yok.',56,(255,200,60)); return im
AF=dict(gidik=a_gidik,balina=a_balina,teb=a_teb,kural=a_kural,harita=a_harita,kayip=a_kayip,gece=a_gece)
TAB=[('t_avm','MERCAN AVM',(70,240,255)),('t_kikir','KIKIR KUTUSU',(255,190,50)),('t_vitrin','VİTRİN MODA',(255,90,190)),('t_parti','DOĞUM GÜNÜ',(255,120,60)),('t_atolye','RESİM ATÖLYESİ',(140,255,130)),('t_akv','AKVARYUM',(60,180,255)),('t_cikis','ÇIKIŞ',(60,255,120)),('t_personel','YALNIZ PERSONEL',(255,70,60)),('t_derin','DERİN HAVUZ',(60,200,255)),('t_gul','GÜLÜMSE!',(255,60,90)),('t_bakim','BAKIM',(255,200,60)),('t_foto','FOTOMATİK',(255,240,200))]
def tabela(m,r):
    g=Image.new('L',(1024,256)); G.yaz(ImageDraw.Draw(g),512,175,m,150,255,en=920); a=np.asarray(g,np.float32)/255; i=gaussian_filter(a,3); ic=ys(.6,1,i); h=gaussian_filter(a,16)*.9+gaussian_filter(a,40)*.9; c=np.array(r,np.float32)/255; return np.clip(a[...,None]*(c*.75+.25)+ic[...,None]*.35+h[...,None]*c*.35+.012,0,1)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    yer={}
def yapc(i): ad=list(CIZ)[i]; p=Pastel(100+i); CIZ[ad](p); return p.im
def yapk(i): return KAN[list(KAN)[i]]()
def yayvan(im):  # saydam yerlerde renk tasmasi
    a=im[...,3:]; b=gaussian_filter(im[...,:3]*a,(6,6,0)); w=gaussian_filter(a,(6,6,0)); return np.dstack([np.where(a>.02,im[...,:3],b/np.maximum(w,1e-3)),a])
def kay(a,yol,w,h,q=90): 
    im=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)); im.save(f'{D}/{yol}.webp',quality=q,method=4,exact=True); im.resize((w//2,h//2),Image.LANCZOS).save(f'{D}/k/{yol}.webp',quality=q-4,method=4,exact=True)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e: C=list(e.map(yapc,range(len(CIZ)))); K=list(e.map(yapk,range(len(KAN))))
    a=np.zeros((2560,2048,4),np.float32)
    for i,ad in enumerate(CIZ): x,y=i%4*512,i//4*512; a[y:y+512,x:x+512]=yayvan(C[i]); yer[ad]=['cizim',x/2048,y/2560,(x+512)/2048,(y+512)/2560]
    kay(a,'cizim',2048,2560)
    a=np.zeros((2048,2048,4),np.float32)
    for i,ad in enumerate(KAN): x,y=i%4*512,i//4*512; a[y:y+512,x:x+512]=yayvan(K[i]); yer[ad]=['kan',x/2048,y/2048,(x+512)/2048,(y+512)/2048]
    kay(a,'kan',2048,2048)
    a=np.zeros((2048,2048,3),np.float32)
    for i,ad in enumerate(AF): x,y=i%4*512,i//4*512; a[y:y+512,x:x+512]=np.asarray(AF[ad]().resize((512,512),Image.LANCZOS),np.float32)/255; yer['a_'+ad]=['afis',x/2048,y/2048,(x+512)/2048,(y+512)/2048]
    for i,(ad,m,r) in enumerate(TAB): x,y=i%2*1024,1024+i//2*170; t=tabela(m,r); a[y:y+168,x:x+1024]=np.asarray(Image.fromarray((t*255).astype(np.uint8)).resize((1024,168),Image.LANCZOS),np.float32)/255; yer[ad]=['afis',x/2048,y/2048,(x+1024)/2048,(y+168)/2048]
    kay(a,'afis',2048,2048); json.dump(yer,open(f'{D}/atlas.json','w'))

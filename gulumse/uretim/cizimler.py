"""Duvar cizimleri, kan ve tabela atlaslari. Yazilar burada yok: doku/yazi.json yerlerini tutar, oyun secilen dilde basar. Kullanim: python cizimler.py doku_klasoru"""
import sys,json,math,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter
D=sys.argv[1]; H=512
def rg(s): return np.random.default_rng(s)
def gurultu(n,s,egim=1.2,lo=1,hi=9999):
    f=np.fft.fftfreq(n)*n; fy,fx=np.meshgrid(f,f,indexing='ij'); r=np.hypot(fx,fy); r[0,0]=1; a=np.where((r>=lo)&(r<=hi),r**-egim,0); a[0,0]=0
    z=np.fft.ifft2(a*np.exp(2j*np.pi*rg(s).random((n,n)))).real; return ((z-z.mean())/z.std()).astype(np.float32)
def ys(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
# ---- pastel boya
class Pastel:
    def __init__(s,t): s.im=np.zeros((H,H,4),np.float32); s.r=rg(t); s.g=(gurultu(H,t+50,.5,20)*.5+gurultu(H,t+51,1.2,4)*.5); s.S=2; s.Y=[]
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
    def yazi(s,x,y,k,b,renk,en=440,don=0): s.Y.append([x,y,k,b,'%02x%02x%02x'%tuple(renk),en,don])
    def gulus(s,x,y,r,renk=(30,25,30),dis=True):
        s.c([(x+math.cos(t)*r,y+math.sin(t)*r*.8) for t in np.linspace(.15,2.99,16)],renk,7)
        if dis:
            s.c([(x-r*.98,y+r*.12),(x+r*.98,y+r*.12)],renk,5)
            for k in np.linspace(-.7,.7,7): s.c([(x+k*r,y+r*.12),(x+k*r*.92,y+math.sqrt(1-k*k)*r*.78)],renk,3,1)
    def cocuk(s,x,y,b,renk,kol=0,yuz=True):
        s.e(x,y,b*.2,b*.2,(40,30,30),6); s.c([(x,y+b*.2),(x,y+b*.62)],renk,8); s.c([(x-b*.3,y+b*(.34-kol*.3)),(x,y+b*.32),(x+b*.3,y+b*(.34-kol*.3))],renk,7); s.c([(x-b*.2,y+b),(x,y+b*.62),(x+b*.2,y+b)],renk,7)
        if yuz: s.c([(x-b*.07,y-b*.05),(x-b*.06,y-b*.04)],(30,20,20),6); s.c([(x+b*.07,y-b*.05),(x+b*.06,y-b*.04)],(30,20,20),6); s.c([(x+math.cos(t)*b*.11,y+b*.02+math.sin(t)*b*.09) for t in np.linspace(.2,2.94,8)],(180,20,30),4)

KIR=(214,30,44);SI=(30,26,36);MA=(44,104,200);YE=(46,156,84);SA=(248,196,40);MO=(118,62,176);PE=(240,104,158);TU=(244,128,36);TK=(24,168,176);KR=(250,240,222);GR=(120,124,136)
def balik(p,x,y,r,renk,yon=1):
    p.dol(x,y,r,r*.55,renk,8); p.e(x,y,r,r*.55,SI,5); p.c([(x-r*yon,y),(x-r*1.6*yon,y-r*.5),(x-r*1.55*yon,y+r*.5),(x-r*yon,y)],renk,8); p.e(x+r*.5*yon,y-r*.12,4,4,SI,6); p.c([(x+r*.25*yon,y+r*.18),(x+r*.5*yon,y+r*.28),(x+r*.8*yon,y+r*.1)],SI,4,1)
def balinac(p,x,y,r,renk=MA,isik=True):   # BRINEMAW: kaptan sapkali, lombozlu
    p.dol(x,y,r,r*.6,renk,11); p.e(x,y,r,r*.6,SI,7); p.c([(x-r,y),(x-r*1.45,y-r*.55),(x-r*1.15,y-r*.1),(x-r*1.5,y+r*.3),(x-r*.95,y+r*.1)],renk,12); p.gulus(x+r*.42,y+r*.06,r*.46); p.e(x+r*.5,y-r*.22,r*.10,r*.09,SI,5); p.c([(x+r*.45,y-r*.22),(x+r*.55,y-r*.22)],(240,240,232),9)
    for k in range(3): p.dol(x-r*(.12+k*.27),y+r*.02,r*.09,r*.09,SA if isik else SI,6); p.e(x-r*(.12+k*.27),y+r*.02,r*.11,r*.11,SI,4)
    p.dol(x+r*.12,y-r*.72,r*.30,r*.13,KR,8); p.c([(x-r*.2,y-r*.62),(x+r*.5,y-r*.56)],SI,9); p.c([(x+r*.6,y-r*.5),(x+r*.95,y-r*.9),(x+r*1.18,y-r*.7)],SI,5); p.dol(x+r*1.2,y-r*.6,r*.10,r*.12,SA,7)
def yildiz(p,x,y,r,renk=SA): p.c([(x+math.sin(i*4*math.pi/5)*r,y-math.cos(i*4*math.pi/5)*r) for i in range(6)],renk,9)
def soytari(p,x,y,b,kotu=False):   # HARROWQUIN: ikiye bolunmus yuz, elli boynuzlar
    p.dol(x-b*.10,y,b*.10,b*.24,KR,7); p.dol(x+b*.10,y,b*.10,b*.24,SI,7); p.e(x,y,b*.21,b*.25,SI,6); p.c([(x,y-b*.25),(x,y+b*.25)],KIR,7)
    p.e(x-b*.09,y-b*.06,b*.035,b*.05,SI,7); p.e(x+b*.09,y-b*.06,b*.035,b*.05,KR,7); p.c([(x+t*b*.15,y+b*(.13-.09*t*t)) for t in np.linspace(-1,1,12)],KIR,7)
    for k,r in((-1,KR),(1,MO)):
        P=[(x+k*b*.12,y-b*.22),(x+k*b*.34,y-b*.46),(x+k*b*.52,y-b*.30),(x+k*b*.50,y-b*.05)]; p.c(P,SI,17); p.c(P,r,9,1); [p.c([P[-1],(P[-1][0]+math.cos(a)*b*.09,P[-1][1]+math.sin(a)*b*.09)],r,6) for a in(.5,1.2,1.9,2.6)]
    p.dol(x-b*.09,y+b*.54,b*.09,b*.24,MO,9); p.dol(x+b*.09,y+b*.54,b*.09,b*.24,SA,9); p.c([(x-b*.17,y+b*.3),(x-b*.2,y+b*.78),(x+b*.2,y+b*.78),(x+b*.17,y+b*.3),(x-b*.17,y+b*.3)],SI,6)
    u=1.5 if kotu else .75
    for k in(-1,1): p.c([(x+k*b*.17,y+b*.36),(x+k*b*.42,y+b*(.4+.2*u)),(x+k*b*.38,y+b*(.45+.45*u))],SI,8); p.c([(x+k*b*.1,y+b*.8),(x+k*b*.14,y+b*1.05),(x+k*b*.3,y+b*1.07)],SI,8)
def inky(p,x,y,b,renk=MO):   # ahtapot kostumlu cocuk
    p.dol(x,y,b*.27,b*.27,renk,9); p.e(x,y,b*.28,b*.28,SI,5); [p.dol(x+k*b*.1,y-b*.03,b*.05,b*.07,KR,5) for k in(-1,1)]; [p.e(x+k*b*.1,y-b*.02,2,3,SI,5) for k in(-1,1)]; p.gulus(x,y+b*.08,b*.1,SI,False)
    for k in np.linspace(-1,1,6): p.c([(x+k*b*.2,y+b*.24),(x+k*b*.32,y+b*.48),(x+k*b*.24,y+b*.68),(x+k*b*.40,y+b*.86)],renk,10)
def solac(p,x,y,b):
    for t in np.linspace(0,6.283,13)[:-1]: p.c([(x+math.cos(t)*b*.52,y+math.sin(t)*b*.52),(x+math.cos(t)*b*.70,y+math.sin(t)*b*.70)],SA,8)
    p.e(x,y,b*.50,b*.50,SA,8); p.dol(x,y,b*.32,b*.42,KR,12); p.e(x,y,b*.33,b*.43,SI,7); [p.dol(x+k*b*.13,y-b*.10,b*.075,b*.10,SI,8) for k in(-1,1)]; p.gulus(x,y+b*.10,b*.20,KIR)
def kivir(p,x,y,r,renk):
    p.dol(x,y,r,r*.92,renk,9); [p.c([(x+math.cos(a)*r*.9,y+math.sin(a)*r*.86),(x+math.cos(a)*r*1.18,y+math.sin(a)*r*1.12)],renk,6,1) for a in np.linspace(0,6.28,22)]; p.dol(x,y-r*.18,r*.40,r*.42,KR,6); p.dol(x+r*.05,y-r*.15,r*.13,r*.14,SI,6); p.gulus(x,y+r*.34,r*.52)
def mumlu(p,x,y,b):
    [p.c([(x+k*b*.09,y-b*.26),(x+k*b*.09,y-b*.44)],KR,9) for k in(-1.5,-.5,.5,1.5)]; [p.dol(x+k*b*.09,y-b*.50,b*.02,b*.04,TU,6) for k in(-1.5,-.5,.5,1.5)]
    p.dol(x,y-b*.06,b*.17,b*.20,KR,9); p.e(x,y-b*.06,b*.18,b*.21,SI,5); p.c([(x-b*.17,y),(x-b*.2,y+b*.2)],KR,14); [p.dol(x+k*b*.07,y-b*.09,b*.025,b*.035,SI,5) for k in(-1,1)]; p.dol(x,y+b*.03,b*.04,b*.06,KIR,6)
    p.c([(x,y+b*.17),(x-b*.36,y+b*.86),(x+b*.36,y+b*.86),(x,y+b*.17)],KIR,10); p.dol(x,y+b*.62,b*.24,b*.24,KIR,12); [p.c([(x+k*b*.05,y+b*.3),(x+k*b*.40,y+b*(.36-.1*k))],KR,8) for k in(-1,1)]
def aynali(p,x,y,b):
    p.dol(x,y,b*.16,b*.21,(206,222,236),8); p.e(x,y,b*.18,b*.23,SA,10); p.gulus(x,y+b*.05,b*.09,KIR,False); [p.c([(x+k*b*.06-4,y-b*.08-4),(x+k*b*.06+4,y-b*.08+4)],KIR,5) or p.c([(x+k*b*.06+4,y-b*.08-4),(x+k*b*.06-4,y-b*.08+4)],KIR,5) for k in(-1,1)]
    p.c([(x,y+b*.24),(x,y+b*.42)],SI,7); p.c([(x-b*.10,y+b*.4),(x+b*.10,y+b*.4),(x+b*.24,y+b*.74),(x-b*.24,y+b*.74),(x-b*.10,y+b*.4)],PE,10); p.c([(x-b*.36,y+b*.62),(x-b*.1,y+b*.42)],SI,6); p.c([(x+b*.36,y+b*.2),(x+b*.1,y+b*.42)],SI,6); [p.c([(x+k*b*.1,y+b*.74),(x+k*b*.1,y+b)],SI,6) for k in(-1,1)]
def nota(p,x,y,r=SI): p.dol(x,y,13,10,r,8); p.c([(x+12,y),(x+14,y-54),(x+34,y-42)],r,7)
def c_kod(p): # gece, balina, kiz ve uc balik: kapi sifresi
    p.dol(420,82,40,40,KR,9); p.e(420,82,42,42,GR,5); [yildiz(p,*q,14) for q in((60,60),(170,40),(300,70),(350,150))]; p.c([(20,190),(90,176),(160,192),(230,176),(300,192),(370,178),(495,190)],MA,8); balinac(p,210,310,125); p.cocuk(430,268,100,PE,1); balik(p,90,440,32,TU); balik(p,235,462,30,KIR,-1); balik(p,390,440,34,YE); p.yazi(256,40,'c.kod',30,SI,330)
def c_aile(p):
    p.c([(60,300),(60,110),(256,50),(452,110),(452,300)],MO,8); p.yazi(256,150,'c.avm',50,PE,300)
    for x,b,r in((105,130,MA),(190,130,KIR),(268,90,YE)): p.cocuk(x,300,b,r)
    inky(p,335,335,100); soytari(p,430,300,140,True); p.c([(20,455),(490,450)],YE,10); p.yazi(256,498,'c.aile',36,SI)
def c_balina(p): balinac(p,240,270,165); [p.c([(200+k*20,130),(195+k*45,70),(190+k*70,95)],TK,7) for k in(-1,0,1)]; p.yazi(256,480,'c.balina',44,MA)
def c_harrow(p): soytari(p,256,170,290,True); p.yazi(256,505,'n.harrow',44,KIR)
def c_solace(p):
    for x in(130,200,256,310,385): p.c([(x,0),(x+6,40),(256+(x-256)*.6,90)],SI,5)
    solac(p,256,240,270); p.yazi(256,485,'c.solace',42,SI)
def c_goz(p):
    r=rg(5)
    for i in range(14):
        x,y=70+(i%4)*125+r.normal(0,10),70+(i//4)*105+r.normal(0,10); s=r.uniform(.6,1.1); p.e(x,y,46*s,26*s,SI,6); p.dol(x,y,13*s,13*s,KIR,7)
    p.yazi(370,430,'c.goz',40,SI,240)
def c_saklan(p): p.c([(60,190),(450,185)],TU,16); p.c([(90,190),(85,430)],TU,12); p.c([(425,190),(430,430)],TU,12); inky(p,250,300,130); p.yazi(256,482,'c.saklan',36,SI); p.yazi(256,140,'c.say',60,KIR)
def c_kardes(p): p.cocuk(165,170,190,SA); p.cocuk(330,190,170,PE); p.c([(222,235),(280,250)],KR,8); [yildiz(p,*q) for q in((60,70,30),(440,80,34),(250,60,22))]; p.yazi(165,440,'n.odile',40,TU,220); p.yazi(345,440,'c.ben',40,PE,220)
def c_ye(p):
    balinac(p,290,190,155,(52,64,104)); p.dol(350,262,80,36,KIR,10)
    for x in(80,170,260,350,440): p.cocuk(x,380,80,SI,1)
    for i in range(9): p.c([(310+i*14,270),(300+i*17,330+i%3*25)],KIR,7,1)
    p.yazi(256,505,'c.ye',34,KIR)
def c_gunes(p):
    for t in np.linspace(0,6.28,15)[:-1]: p.c([(256+math.cos(t)*140,215+math.sin(t)*140),(256+math.cos(t)*190,215+math.sin(t)*190)],SA,11)
    p.dol(256,215,110,110,SA,12); p.e(256,215,115,115,TU,8); p.gulus(256,220,75); p.dol(215,185,10,18,SI,7); p.dol(297,185,10,18,SI,7); p.yazi(256,485,'c.gunes',44,TU)
def c_tallow(p): mumlu(p,220,190,290); [nota(p,*q) for q in((400,150),(440,240),(390,320))]; p.yazi(256,490,'c.tallow',36,KIR)
def c_mirth(p):
    for x,y,r in((90,130,PE),(210,95,YE),(140,250,MA),(70,350,TU)): kivir(p,x,y,42,r)
    p.c([(480,310),(260,210)],SA,12); p.c([(480,330),(280,380)],SA,12); p.dol(468,320,24,18,SI,8); p.yazi(256,485,'c.mirth',40,SI)
def c_pasta(p): p.dol(256,350,150,60,PE,12); p.dol(256,250,105,45,SA,12); p.dol(256,330,150,14,KR,8); [p.c([(256+k*40,205),(256+k*40,160)],MA,9) for k in(-1.5,-.5,.5,1.5)]; [p.dol(256+k*40,142,7,13,TU,6) for k in(-1.5,-.5,.5,1.5)]; soytari(p,440,150,90); p.yazi(256,480,'c.pasta',44,MO)
def c_sayi(p): [p.c([(50+i*28+(i//5)*20,90+i//10*130),(48+i*28+(i//5)*20,180+i//10*130)],SI,8) for i in range(10)]; p.c([(30,170),(200,100)],SI,8); p.c([(190,170),(360,100)],SI,8); inky(p,440,140,120); p.yazi(256,360,'c.214',52,KIR); p.yazi(256,440,'c.arti1',44,MO)
def c_poised(p): aynali(p,170,170,250); aynali(p,350,170,250); p.yazi(256,480,'c.poised',38,SI)
def c_ninni(p):
    [p.c([(40,110+i*34),(475,104+i*34)],GR,4,1) for i in range(5)]; [nota(p,70+i*52,y,(MA,KIR,TU,YE,MO)[i%5]) for i,y in enumerate((150,185,168,205,185,168,150,235))]; p.cocuk(256,310,90,SA); p.yazi(256,470,'c.ninni',38,MA)
def c_zincir(p): # kim kimi yer
    for i,(x,y,r,c) in enumerate(((60,110,10,YE),(140,112,18,PE),(240,116,28,TU),(385,120,50,MO))): balik(p,x,y,r,c,-1) if i else [p.dol(x+a,y+b,5,5,c,5) for a,b in((-14,0),(6,-12),(10,12),(-4,18))]
    balinac(p,200,320,135); p.cocuk(425,300,80,KIR,1); p.c([(350,420),(420,410)],SI,6); p.yazi(256,480,'c.zincir',38,SI)
def c_simge(p): balinac(p,120,140,72); [p.c([(384+math.cos(t)*62,128+math.sin(t)*62),(384+math.cos(t)*92,128+math.sin(t)*92)],SA,9) for t in np.linspace(0,6.28,13)[:-1]]; p.dol(384,128,52,52,SA,10); p.e(384,128,54,54,TU,6); balik(p,140,384,66,TU); p.cocuk(384,300,160,PE)
def g_yuz(p):
    p.e(256,280,140,150,TK,9); [p.c(np.stack([256+k*58+np.cos(t)*t*2.1,245+np.sin(t)*t*2.1],1),PE,7,1,1) for k in(-1,1) for t in(np.linspace(0,15,60),)]; p.gulus(256,320,80,TK); p.yazi(256,90,'g.yuz',54,PE)
def g_ok(p): p.c([(60,256),(430,256)],TK,20); p.c([(330,160),(440,256),(330,350)],TK,20)
def g_ines(p): inky(p,256,130,190,PE); p.yazi(256,390,'g.ines1',58,TK); p.yazi(256,465,'g.ines2',58,TK)
def g_deniz(p): p.cocuk(256,80,170,SA); p.yazi(256,340,'g.odile1',46,TK); p.yazi(256,405,'g.odile2',46,TK); p.yazi(256,470,'g.odile3',46,PE)
def g_vana(p):
    for i,(n,r) in enumerate(((1,KIR),(3,SA),(2,MA))):
        y=95+i*160; p.e(95,y,50,50,r,10); p.c([(45,y),(145,y)],r,8); p.c([(95,y-50),(95,y+50)],r,8); [balik(p,230+k*105,y,34,r) for k in range(n)]
def g_soz(p): p.yazi(256,150,'g.soz1',50,PE); p.yazi(256,230,'g.soz2',50,PE); p.yazi(256,310,'g.soz3',50,TK); nota(p,160,420,TK); nota(p,250,400,PE); nota(p,330,430,TK)
CIZ=dict(kod=c_kod,aile=c_aile,balina=c_balina,harrow=c_harrow,solace=c_solace,goz=c_goz,saklan=c_saklan,kardes=c_kardes,ye=c_ye,gunes=c_gunes,tallow=c_tallow,mirth=c_mirth,pasta=c_pasta,sayi=c_sayi,poised=c_poised,ninni=c_ninni,zincir=c_zincir,simge=c_simge,g_yuz=g_yuz,g_ok=g_ok,g_ines=g_ines,g_deniz=g_deniz,g_vana=g_vana,g_soz=g_soz)
KAGIT=((250,244,228),(252,232,170),(214,236,240),(248,214,214),(222,238,206),(236,222,244))
def kagitla(im,s):   # yirtik kenarli renkli kagit, bant ve golge
    r=rg(s); y,x=np.mgrid[0:H,0:H].astype(np.float32); g=gurultu(H,s+7,1.1,3,200); u=np.minimum(np.minimum(x-12,H-12-x),np.minimum(y-12,H-12-y))+g*2.2; a=ys(0,2.5,u); c=np.array(KAGIT[s%6],np.float32)/255*(1+gurultu(H,s+8,.6,20)[...,None]*.018-ys(.5,2.6,gurultu(H,s+9,1.7,1,12))[...,None]*.16); c*=(1-.10*ys(10,0,u))[...,None]
    for cx in((256,) if s%2 else (70,442)):
        b=np.exp(-((np.abs(x-cx)/46)**12+(np.abs(y-20)/17)**12)); c=c*(1-b[...,None]*.55)+np.array((.93,.88,.62))*b[...,None]*.55; a=np.maximum(a,b*.9)
    o=im[...,3:]*.97; return np.dstack([im[...,:3]*o+c*(1-o),a])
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
def k_ayak(s):
    n=H*2; im=Image.new('L',(n,n)); d=ImageDraw.Draw(im)
    for i in range(4):
        cx=n*.5+(-1)**i*n*.13; cy=n*(.13+.24*i); d.ellipse([cx-52,cy-95,cx+52,cy+40],fill=255-i*26); d.ellipse([cx-36,cy+40,cx+36,cy+108],fill=255-i*26)
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(3)).resize((H,H)),np.float32)/255*np.clip(1.0+gurultu(H,s,.8,6)*.24,0,1.2); return kan_isle(a,s)
KAN=dict(sic1=lambda:k_sic(1,0),sic2=lambda:k_sic(2,0),gol=lambda:kan_isle(ys(1,.35,np.hypot(*np.mgrid[-1:1:H*1j,-1:1:H*1j]).astype(np.float32)+gurultu(H,77,1.8,2,30)*.13),77),ak1=lambda:k_sic(4,1),ak2=lambda:k_sic(5,1),el=lambda:k_el(6),iz=lambda:k_iz(7),ayak=lambda:k_ayak(8))

# ---- afisler: cocuk atolyesinde pastel ve guajla elde boyanmis; yazilar da elde
KOY=(74,52,110);LAC=(24,58,120);ACM=(134,204,238);CIM=(120,190,70);KAH=(134,84,48);TEN=(250,206,170)
class Boya(Pastel):
    def __init__(s,t,zemin): s.H2=0; super().__init__(t); s.z=zemin; s.t=t
    def dol(s,x,y,rx,ry,renk,w=9,aci=.5):   # kucuk lekeler icten disa donerek dolar, buyukler tarama kalir
        if min(rx,ry)>w*2.6: return Pastel.dol(s,x,y,rx,ry,renk,w,aci)
        w=min(w,min(rx,ry)*1.3); n=max(1,int(np.ceil(max(rx,ry)/(w*.55)))); P=[]
        for k in range(n):
            q=max(0,1-(k+.5*w/max(rx,ry)*n)/n) if n>1 else 0
            for a in np.linspace(0,6.5,14): P.append((x+math.cos(a)*max(0,rx-w/2)*q,y+math.sin(a)*max(0,ry-w/2)*q))
        s.c(P+[(x-max(0,rx-w)*.6,y),(x+max(0,rx-w)*.6,y)],renk,w,kere=2,tit=.7)
    def zem(s,renk,w=26,aci=.35,y0=-20,y1=532,x0=-30,x1=542):   # genis firca ile taranmis arka plan, aralardan kagit gorunur
        P=[];y=y0;k=0
        while y<y1: P+=[(x0 if k%2 else x1,y+s.r.normal(0,4)),(x1 if k%2 else x0,y+(x1-x0)*aci*.12+s.r.normal(0,4))]; y+=w*.74; k+=1
        s.c(P,renk,w,kere=1,tit=2.4)
    def isin(s,x,y,renk,n=14,r0=60,w=15):
        for i in range(n): a=i*6.283/n+.1; s.c([(x+math.cos(a)*r0,y+math.sin(a)*r0),(x+math.cos(a)*420,y+math.sin(a)*420)],renk,w,kere=2,tit=3)
    def cerceve(s,renk,w=10): s.c([(18,20),(494,16),(497,494),(16,497),(18,18)],renk,w)
    def kalp(s,x,y,r,renk=KIR): s.dol(x-r*.5,y,r*.55,r*.55,renk,6); s.dol(x+r*.5,y,r*.55,r*.55,renk,6); s.c([(x-r*.9,y+r*.3),(x,y+r*1.3),(x+r*.9,y+r*.3)],renk,7); s.dol(x,y+r*.5,r*.5,r*.5,renk,6)
    def cicek(s,x,y,renk): s.c([(x,y),(x+4,y+38)],YE,5); [s.dol(x+math.cos(a)*10,y+math.sin(a)*10,6,6,renk,6) for a in np.linspace(0,5.2,5)]; s.dol(x,y,5,5,SA,5)
    def bant(s,x,y,b,renk,en): s.c([(x-en/2,y-b*.34),(x+en/2,y-b*.38)],renk,b*1.15,kere=2,tit=3)      # yazinin altina firca darbesi
    def el(s,x,y,b,renk): s.dol(x,y,b*.42,b*.46,renk,7); [s.c([(x+math.sin(a)*b*.35,y-math.cos(a)*b*.35),(x+math.sin(a)*b*L,y-math.cos(a)*b*L)],renk,b*.2) for a,L in((-.5,.95),(-.18,1.1),(.14,1.08),(.46,.92),(1.35,.85))]   # parmak boyasi el izi
    def harf(s,x,y,k,b,renk,en=440,don=0,f='el',hiza='center'): s.Y.append([x,y,k,b,'%02x%02x%02x'%tuple(renk),en,don,f,None,hiza])
    def bit(s):   # kagit + boya + kir + igne ve bant
        o=s.im[...,3:]*.98; g=gurultu(H,s.t+60,.7,16); c=np.array(s.z,np.float32)/255*(1+g[...,None]*.02); c=s.im[...,:3]*o+c*(1-o); y,x=np.mgrid[-1:1:512j,-1:1:512j]
        c*=(1-.20*np.clip(x*x+y*y-.75,0,1))[...,None]; k=ys(1.5,2.7,gurultu(H,s.t+61,1.7,2,40))[...,None]; c=c*(1-k*.26);
        for cx,cy in((.04,.04),(.96,.04),(.04,.96),(.96,.96)): d=np.hypot((x+1)/2-cx,(y+1)/2-cy); c=np.where((d<.014)[...,None],np.array((.75,.12,.14))*(1.2-d*25)[...,None],c*(1-.35*np.exp(-((d-.018)/.008)**2))[...,None])
        return c
def yzharrow(p,x,y,b):   # soytari portresi: ikiye bolunmus yuz, elli boynuzlar
    for k,r in((-1,KR),(1,MO)):
        P=[(x+k*b*.5,y-b*.7),(x+k*b*.95,y-b*1.28),(x+k*b*1.5,y-b*1.0),(x+k*b*1.58,y-b*.35)]; p.c(P,SI,b*.44); p.c(P,r,b*.33); [p.c([(x+k*b*1.58,y-b*.32),(x+k*b*1.58+math.cos(a)*b*.36,y-b*.30+math.sin(a)*b*.36)],SI if k<0 else KR,b*.12) for a in(.3,.95,1.6,2.25,2.85)]
        for t in(.35,.75): p.c([(x+k*b*(.5+.45*t)-b*.13,y-b*(.7+.58*t)-b*.06),(x+k*b*(.5+.45*t)+b*.13,y-b*(.7+.58*t)+b*.06)],KIR if k<0 else SA,b*.07)
    p.dol(x-b*.42,y,b*.42,b*.95,KR,9); p.dol(x+b*.42,y,b*.42,b*.95,SI,9); p.e(x,y,b*.88,b*1.02,SI,9); p.c([(x,y-b*1.0),(x+3,y+b*1.0)],KIR,7); [p.c([(x-b*.10,y-b*.9+i*b*.29),(x+b*.10,y-b*.86+i*b*.29)],KIR,5) for i in range(7)]
    p.dol(x-b*.38,y-b*.22,b*.17,b*.23,SI,7); p.e(x+b*.38,y-b*.22,b*.17,b*.23,KR,7); p.dol(x-b*.36,y-b*.18,b*.06,b*.08,SA,6); p.dol(x+b*.40,y-b*.18,b*.07,b*.09,KIR,6); p.dol(x-b*.62,y+b*.14,b*.14,b*.12,PE,6)
    genis(p,x,y+b*.22,b*.66,b*.50)
def genis(p,x,y,rx,ry,n=8):   # disli buyuk gulus
    p.dol(x,y+ry*.42,rx*.86,ry*.52,KIR,8); p.c([(x-rx,y-ry*.08)]+[(x+k*rx,y+ry*.16*(1-k*k)) for k in np.linspace(-.9,.9,9)]+[(x+rx,y-ry*.08)],SI,8); p.c([(x+math.cos(t)*rx,y+math.sin(t)*ry) for t in np.linspace(.05,3.09,16)],SI,9)
    for i in range(n): k=-.8+1.6*i/(n-1); p.dol(x+k*rx,y+ry*.16*(1-k*k)+ry*.17,rx*.68/n,ry*.17,KR,6); p.c([(x+(k+.8/n)*rx,y+ry*.12),(x+(k+.8/n)*rx,y+ry*.42)],SI,3,1)
def yzbrine(p,x,y,b):   # kaptan sapkali balina, bebeksiz gozler
    p.c([(x-b*1.15,y+b*.05),(x-b*1.75,y-b*.55),(x-b*1.55,y),(x-b*1.8,y+b*.5),(x-b*1.1,y+b*.25)],LAC,b*.24); p.dol(x,y,b*1.32,b*.82,MA,16); p.dol(x+b*.08,y+b*.48,b*1.0,b*.32,KR,11); p.e(x,y,b*1.36,b*.86,SI,9); genis(p,x+b*.44,y+b*.02,b*.74,b*.62,9)
    for i in range(3): q=x-b*(.32+i*.36); p.dol(q,y-b*.12,b*.13,b*.13,SA,7); p.e(q,y-b*.12,b*.15,b*.15,KAH,7); p.c([(q,y-b*.02),(q,y-b*.14)],SI,6)
    p.dol(x+b*.66,y-b*.34,b*.17,b*.15,(250,252,250),6); p.e(x+b*.66,y-b*.34,b*.19,b*.17,SI,7); p.c([(x+b*.46,y-b*.58),(x+b*.9,y-b*.46)],SI,8)
    p.dol(x+b*.10,y-b*1.02,b*.44,b*.20,KR,10); p.c([(x-b*.32,y-b*.82),(x+b*.58,y-b*.80)],SI,b*.12); p.dol(x+b*.12,y-b*1.0,b*.09,b*.10,SA,6); p.c([(x+b*.95,y-b*.60),(x+b*1.25,y-b*1.15),(x+b*1.62,y-b*.95)],SI,9); p.c([(x+b*1.62,y-b*.95),(x+b*1.62,y-b*.72)],SI,5); p.dol(x+b*1.62,y-b*.52,b*.15,b*.19,SA,8); p.e(x+b*1.62,y-b*.52,b*.17,b*.21,KAH,6)
def yzinky(p,x,y,b,renk=MO):
    for i,q in enumerate(np.linspace(-1,1,6)): p.c([(x+q*b*.7,y+b*.6),(x+q*b*1.15,y+b*1.1),(x+q*b*.88,y+b*1.45),(x+q*b*1.32,y+b*1.72)],renk,b*.27); [p.e(x+q*b*(1.02+.08*j),y+b*(1.0+.25*j),b*.05,b*.05,PE,4,kere=1) for j in range(2)]
    p.dol(x,y,b*.95,b*.92,renk,12); p.e(x,y,b,b*.97,SI,8); [p.dol(x+k*b*.36,y-b*.12,b*.23,b*.28,KR,7) for k in(-1,1)]; [p.e(x+k*b*.36,y-b*.12,b*.24,b*.29,SI,5) for k in(-1,1)]; [p.dol(x+k*b*.32,y-b*.06,b*.09,b*.12,SI,6) for k in(-1,1)]; [p.dol(x+k*b*.66,y+b*.22,b*.12,b*.09,PE,6) for k in(-1,1)]; p.c([(x+math.cos(a)*b*.34,y+b*.22+math.sin(a)*b*.26) for a in np.linspace(.15,2.99,12)],SI,8)
def yzmum(p,x,y,b):   # MADAME TALLOW
    for k in range(5): q=x+(k-2)*b*.30; h=b*(.55+.14*(k%2)); p.c([(q,y-b*.72),(q,y-b*.72-h)],KR,b*.17); p.dol(q,y-b*.80-h,b*.06,b*.13,TU,6); p.dol(q,y-b*.77-h,b*.03,b*.06,SA,5)
    p.dol(x,y,b*.68,b*.86,(248,232,190),10); p.e(x,y,b*.72,b*.90,SI,8); [p.c([(x+q*b,y+b*.5),(x+q*b*1.04,y+b*(1.0+w))],(248,232,190),b*.15) for q,w in((-.62,.25),(-.48,-.05),(.58,.1))]
    [p.dol(x+k*b*.27,y-b*.16,b*.13,b*.19,SI,7) for k in(-1,1)]; [p.c([(x+k*b*.27,y+b*.02),(x+k*b*.30,y+b*.42)],LAC,6) for k in(-1,1)]; p.dol(x,y+b*.42,b*.15,b*.24,KIR,7); p.e(x,y+b*.42,b*.17,b*.26,SI,6)
def a_harrow(): p=Boya(311,(252,214,110)); p.zem((250,196,50)); p.isin(256,250,TU,13,70,19); yzharrow(p,256,268,112); p.bant(256,82,54,KR,400); p.harf(256,82,'n.harrow',56,(130,18,44),390,-3); p.bant(256,472,40,KR,430); p.harf(256,470,'a.harrow',38,(30,26,36),420,1); [yildiz(p,*q) for q in((52,400,22,KIR),(462,410,22,MO),(62,150,16,KIR),(452,140,16,MO))]; return p
def a_brine():
    p=Boya(312,(190,226,240)); p.zem(ACM,24,.2,-20,190); p.zem(MA,30,-.2,180,540); p.zem((36,140,190),22,.3,330,540); [p.c([(x,196+math.sin(x*.05)*9) for x in range(-10,530,18)],KR,7) for _ in(0,)]; yzbrine(p,236,300,112); [balik(p,*q) for q in((70,440,20,TU),(400,452,18,PE,-1))]; [p.e(x,y,r,r,KR,5) for x,y,r in((440,330,9),(456,300,6),(430,290,5))]
    p.harf(256,76,'n.brine',72,LAC,430,-2); p.bant(256,470,58,KR,430); p.harf(256,452,'a.brine1',30,LAC,420); p.harf(256,486,'a.brine2',26,KIR,420,1); return p
def a_solace():
    p=Boya(313,(250,238,214)); [p.c([(256+math.cos(a)*158,212+math.sin(a)*158),(256+math.cos(a+.10)*206,212+math.sin(a+.10)*206),(256+math.cos(a+.2)*158,212+math.sin(a+.2)*158)],TU if i%2 else SA,13) for i,a in enumerate(np.arange(16)*.3927)]; p.dol(256,212,150,150,SA,16); p.e(256,212,153,153,TU,8); p.dol(256,214,94,124,(252,250,244),11); p.e(256,214,98,128,SI,8)
    [p.dol(256+k*38,184,17,24,SI,7) for k in(-1,1)]; [p.dol(256+k*37,188,5,6,KIR,5) for k in(-1,1)]; [p.dol(256+k*62,232,14,10,PE,6) for k in(-1,1)]; p.c([(256+math.cos(a)*56,238+math.sin(a)*48) for a in np.linspace(.1,3.04,14)],SI,10); [p.cocuk(x,372,54,r) for x,r in((52,KIR),(108,MA),(404,YE),(460,MO))]; p.c([(10,434),(502,430)],CIM,14)
    p.harf(256,418,'n.solace',64,KIR,250,-2); p.bant(256,484,34,SA,440); p.harf(256,482,'a.solace',32,SI,430); return p
def a_poised():
    p=Boya(314,(252,218,226)); p.zem((250,190,206),24,.5); p.isin(300,170,(255,226,234),12,120,14); x=300; p.c([(x-34,268),(x-100,350),(x-86,420)],SI,17); p.c([(x-34,268),(x-100,350),(x-86,420)],KR,11); p.c([(x+34,268),(x+104,226),(x+90,140)],SI,17); p.c([(x+34,268),(x+104,226),(x+90,140)],KR,11)
    p.c([(x-36,258),(x+36,258),(x+30,320),(x+112,508),(x-112,508),(x-30,320),(x-36,258)],SI,8); p.dol(x,290,34,34,(150,20,60),10); p.dol(x,460,88,130,(150,20,60),13); [p.c([(x-70+i*28,500),(x-22+i*9,340)],(210,60,104),6) for i in range(6)]; p.c([(x,250),(x,222)],KR,24)
    p.dol(x,146,56,74,(204,228,240),9); [p.dol(x+math.cos(a)*66,146+math.sin(a)*84,10,10,SA,6) for a in np.arange(18)*.349]; p.c([(x-30,120),(x+4,96)],(255,255,255),7); [p.c([(x+k*22-8,130+q*8),(x+k*22+8,130-q*8)],KIR,6) for k in(-1,1) for q in(-1,1)]; p.c([(x+math.cos(a)*28,160+math.sin(a)*24) for a in np.linspace(.2,2.94,10)],KIR,7)
    p.harf(118,84,'n.poise',46,(130,18,60),180,-6); p.bant(256,474,42,KR,440); p.harf(256,470,'a.poised',34,(130,18,60),430,1); [p.kalp(*q) for q in((70,150,16),(120,210,11),(460,330,13))]; return p
def a_mirth():
    p=Boya(315,(214,242,232)); p.zem((150,220,206),24,-.3); [p.dol(*p.r.uniform(20,492,2),9,9,r,6) for r in(KIR,SA,MO,TU,MA,PE)*5]
    for x,y,r,c in((142,214,78,PE),(372,196,86,SA),(256,326,86,MA)):
        for k in(-1,1): p.c([(x+k*r*.35,y-r*.8),(x+k*r*.6,y-r*1.25)],SI,6); p.dol(x+k*r*.6,y-r*1.32,9,9,SA,6)
        p.dol(x,y,r*.92,r*.88,c,12); [p.c([(x+math.cos(a)*r*.86,y+math.sin(a)*r*.82),(x+math.cos(a+.05)*r*1.14,y+math.sin(a+.05)*r*1.08)],c,8) for a in np.linspace(0,6.28,30)]; p.dol(x,y-r*.24,r*.40,r*.42,KR,8); p.e(x,y-r*.24,r*.42,r*.44,SI,6); p.dol(x+r*.07,y-r*.2,r*.17,r*.18,TK,6); p.dol(x+r*.08,y-r*.19,r*.08,r*.09,SI,6); genis(p,x,y+r*.26,r*.56,r*.40,6)
    p.harf(256,70,'n.mirth',58,KIR,440,-2); p.bant(256,476,42,KR,440); p.harf(256,472,'a.mirth',34,LAC,430,-1); return p
def a_tallow():
    p=Boya(316,(120,30,54)); p.zem((74,14,40),26,.1); [p.c([(256+t*30,120),(256+t*150,505)],(116,34,58),30) for t in(-1,-.5,0,.5,1)]
    for k in(-1,1): [p.c([(256+k*(176+i*24),-5),(256+k*(186+i*24),250),(256+k*(176+i*25),515)],(198,26,50) if i%2 else (150,14,40),25) for i in range(4)]
    p.c([(256,230),(168,462),(344,462),(256,230)],SI,10); p.dol(256,400,66,78,KIR,13); p.dol(256,300,30,60,KIR,11); [p.c([(256+k*24,290),(256+k*88,336-k*26)],KR,12) for k in(-1,1)]; yzmum(p,256,206,66); [nota(p,x,y,SA) for x,y in((140,170),(364,150),(380,270))]
    p.harf(256,56,'n.tallow',50,(255,216,110),430,-2); p.bant(256,482,36,KR,400); p.harf(256,480,'a.tallow',32,(120,14,40),390); return p
def a_inky(): p=Boya(317,(255,232,150)); p.zem((255,214,90),24,.4); p.isin(256,220,(255,244,200),12,110,16); yzinky(p,256,214,92); p.c([(-5,408),(516,402)],CIM,22); [p.cicek(x,392,c) for x,c in((44,PE),(92,KIR),(430,MO),(476,TU))]; p.harf(256,72,'n.inky',72,KOY,420,-3); p.bant(256,474,64,KR,440); p.harf(256,456,'a.inky1',34,KOY,430); p.harf(256,490,'a.inky2',26,KIR,430,1); return p
def a_kural():
    p=Boya(318,(252,244,222)); p.cerceve(TK,13); p.bant(256,82,58,KIR,440); p.harf(256,78,'a.kural',46,(255,248,230),420,-1)
    for i,c in enumerate((PE,SA,MA,YE,MO,KIR)): y=140+i*59; p.dol(62,y,21,21,c,8); p.e(62,y,23,23,SI,5); p.harf(62,y+11,'='+str(i+1),30,(255,250,240),40); p.harf(98,y+10,f'a.k{i+1}',29,(200,24,40) if i>4 else (36,32,46),370,0,'el','left')
    p.el(448,440,44,(236,130,150)); return p
def a_harita():
    p=Boya(319,(240,228,196)); p.zem((226,214,176),30,.2)
    def o(x0,y0,x1,y1,r,m,b=18): p.dol((x0+x1)/2,(y0+y1)/2,(x1-x0)*.62,(y1-y0)*.62,r,13) if 0 else [p.c([(x0+6,y),(x1-6,y+p.r.normal(0,2))],r,13,1) for y in np.arange(y0+8,y1-4,10)]; p.c([(x0,y0),(x1,y0+2),(x1+1,y1),(x0-1,y1),(x0,y0-2)],SI,6); p.harf((x0+x1)/2,(y0+y1)/2+7,m,b,(30,24,36),x1-x0-12)
    o(184,166,328,380,(255,222,120),'n.avlu',24); o(38,166,174,250,(236,170,220),'t.poised'); o(38,258,174,296,(170,220,150),'t.atolye',17); o(38,304,174,380,(250,160,150),'t.fabrika'); o(338,166,474,250,(236,110,110),'t.tiyatro'); o(338,258,474,296,(120,214,214),'t.atari',17); o(338,304,474,380,(255,190,90),'t.parti'); o(146,62,366,156,(110,180,232),'t.akv',30); o(206,390,306,446,(206,204,214),'t.personel',16)
    balinac(p,104,100,40); p.c([(256,470),(256,452)],KIR,9); p.c([(244,462),(256,450),(268,462)],KIR,7); p.harf(256,46,'a.harita1',30,(130,18,60),440,-1); p.harf(256,496,'a.harita2',22,KIR,420); return p
def a_kayip(): p=Boya(320,(250,246,234)); p.c([(118,92),(396,88),(400,352),(116,354),(118,90)],SI,8); p.zem((206,222,230),20,.2,104,346,130,386); yzinky(p,256,190,64); p.harf(256,70,'a.kayip',64,KIR,430,-2); p.harf(256,398,'n.ines',44,SI,430); p.harf(256,438,'a.kayip2',25,SI,440); p.harf(256,476,'a.kayip3',25,KIR,440,1); [p.kalp(*q) for q in((62,200,15),(452,214,15))]; return p
def a_gece():
    p=Boya(321,(60,34,96)); p.zem((40,20,76),28,.2); [yildiz(p,x,y,b) for x,y,b in((44,40,11),(24,150,8),(60,236,10),(36,300,12),(130,30,8),(300,32,10),(492,190,9),(470,262,12),(396,296,8),(190,300,9),(290,306,11),(96,318,7),(484,340,9))]; p.dol(430,92,34,34,KR,8); p.dol(418,84,26,28,(40,20,76),8); p.zem((96,40,120),24,-.2,386,540); yzharrow(p,112,376,40); yzbrine(p,262,410,44); yzinky(p,424,376,34)
    p.harf(236,96,'a.gece1',54,SA,400,-3); p.harf(256,156,'a.gece2',33,(255,250,236),440); p.harf(256,206,'a.gece3',33,(255,130,160),440,1); p.harf(256,252,'a.gece4',24,SA,440); return p
def a_ay():
    p=Boya(322,(250,240,216)); p.cerceve(SA,22); p.cerceve(TU,6); p.c([(150,142),(362,140),(364,356),(148,358),(150,140)],SI,8); p.zem((170,196,214),18,.2,154,350,160,352); p.dol(256,248,58,80,(252,250,244),10); p.e(256,248,61,83,SI,7); [p.dol(256+k*24,232,10,15,SI,6) for k in(-1,1)]; p.c([(256+math.cos(a)*34,264+math.sin(a)*28) for a in np.linspace(.1,3.04,12)],SI,7)
    [yildiz(p,x,y,20,c) for x,y,c in((92,190,KIR),(422,196,MA),(92,310,YE),(424,316,MO))]; p.harf(256,104,'a.ay1',38,(130,18,60),390,-1); p.harf(256,404,'n.solace',42,(130,18,60),390); p.harf(256,446,'a.ay2',25,KIR,390); return p
AF=dict(harrow=a_harrow,brine=a_brine,solace=a_solace,poised=a_poised,mirth=a_mirth,tallow=a_tallow,inky=a_inky,kural=a_kural,harita=a_harita,kayip=a_kayip,gece=a_gece,ay=a_ay)
TAB=[('t_avlu','n.avlu','46f0ff'),('t_fabrika','t.fabrika','ffbe32'),('t_poised','t.poised','ff5abe'),('t_parti','t.parti','ff783c'),('t_tiyatro','t.tiyatro','ff4650'),('t_atari','t.atari','50f0dc'),('t_atolye','t.atolye','8cff82'),('t_akv','t.akv','3cb4ff'),('t_cikis','t.cikis','3cff78'),('t_personel','t.personel','ff463c'),('t_derin','t.derin','3cc8ff'),('t_gul','t.gul','ff3c5a'),('t_bakim','t.bakim','ffc83c'),('t_foto','t.foto','fff0c8'),('t_bilet','t.bilet','ffd25a'),('t_depo','t.depo','c896ff'),('t_arsiv','t.arsiv','a0dcff'),('t_fal','t.fal','ff8cf0')]
KY=dict(y_gul=['k.gul'],y_duyar=['k.duyar'],y_cikis=['k.cikis'],y_bak=['k.bak'],y_kac=['k.kac'],y_mutlu=['k.mutlu'],y_214=['=215'],y_sus=['k.sus'])
def yapc(i): ad=list(CIZ)[i]; p=Pastel(100+i); CIZ[ad](p); return (p.im if ad[:2] in('g_','si') else kagitla(p.im,i)),p.Y
def yapk(i): return KAN[list(KAN)[i]]()
def yapa(i): k=list(AF.values())[i](); return k.bit(),k.Y
def yayvan(im):  # saydam yerlerde renk tasmasi
    a=im[...,3:]; b=gaussian_filter(im[...,:3]*a,(6,6,0)); w=gaussian_filter(a,(6,6,0)); return np.dstack([np.where(a>.02,im[...,:3],b/np.maximum(w,1e-3)),a])
def kay(a,yol,w,h,q=90): 
    im=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)); im.save(f'{D}/{yol}.webp',quality=q,method=4,exact=True); im.resize((w//2,h//2),Image.LANCZOS).save(f'{D}/k/{yol}.webp',quality=q-4,method=4,exact=True)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    yer={};Y=[]   # yazi: [atlas,x,y,anahtar,boy,renk,en,don,yazitipi,kontur,hiza]
    with ProcessPoolExecutor(4) as e: C,K,A=list(e.map(yapc,range(len(CIZ)))),list(e.map(yapk,range(len(KAN)))),list(e.map(yapa,range(len(AF))))
    a=np.zeros((3072,2048,4),np.float32)
    for i,ad in enumerate(CIZ): x,y=i%4*512,i//4*512; a[y:y+512,x:x+512]=yayvan(C[i][0]); yer[ad]=['cizim',x/2048,y/3072,(x+512)/2048,(y+512)/3072]; Y+=[['cizim',x+q[0],y+q[1],*q[2:7],'el',None,'center'] for q in C[i][1]]
    kay(a,'cizim',2048,3072); a=np.zeros((2048,2048,4),np.float32)
    for i,ad in enumerate([*KAN,*KY]):
        x,y=i%4*512,i//4*512; yer[ad]=['kan',x/2048,y/2048,(x+512)/2048,(y+512)/2048]
        if ad in KAN: a[y:y+512,x:x+512]=yayvan(K[i])
        else: Y.append(['kan',x+256,y+256,KY[ad][0],170,'4a0306',470,0,'kan',None,'center'])
    kay(a,'kan',2048,2048); a=np.zeros((3072,2048,3),np.float32)
    for i,ad in enumerate(AF): x,y=i%4*512,i//4*512; a[y:y+512,x:x+512]=A[i][0]; yer['a_'+ad]=['afis',x/2048,y/3072,(x+512)/2048,(y+512)/3072]; Y+=[['afis',x+q[0],y+q[1],*q[2:]] for q in A[i][1]]
    for i,(ad,m,r) in enumerate(TAB): x,y=i%2*1024,1536+i//2*170; yer[ad]=['afis',x/2048,y/3072,(x+1024)/2048,(y+168)/3072]; Y.append(['afis',x+512,y+118,m,104,r,900,0,'neon',None,'center'])
    kay(a,'afis',2048,3072); json.dump(yer,open(f'{D}/atlas.json','w')); json.dump(Y,open(f'{D}/yazi.json','w'),separators=(',',':')); print(len(Y),'yazi',sorted({q[3] for q in Y}))

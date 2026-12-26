"""Ozgun muzikler: notalar burada yazili, FluidR3 (MIT) ornekleriyle calinir, sonra bant/yanki/doygunluk islenir.
Kullanim: python muzik.py ses_klasoru gecici [ad ...]"""
import sys,os,struct,subprocess,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from concurrent.futures import ProcessPoolExecutor
F=44100; SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'; TAU=2*np.pi
CIK,T=(sys.argv+['','',''])[1:3]
rg=np.random.default_rng
# ---------- midi yazici ve calgici
def _vl(n):
    b=[n&127]; n>>=7
    while n: b.append((n&127)|128); n>>=7
    return bytes(b[::-1])
def cal(prog,N,bpm,sn,tail=5.,davul=False,ex=(),ad='x'):
    """N: (vurus, nota, sure, siddet). Stereo dizi doner (sn+tail)."""
    ev=[]; tik=480
    ch=9 if davul else 0
    if not davul: ev.append((0,0,bytes([0xC0|ch,prog])))
    ev.append((0,0,bytes([0xB0|ch,91,0]))); ev.append((0,0,bytes([0xB0|ch,93,0])))
    for v,n,s,g in N:
        a=max(0,int(v*tik)); b=max(a+20,int((v+s)*tik)); g=int(max(1,min(127,g))); ev.append((a,2,bytes([0x90|ch,int(n),g]))); ev.append((b,1,bytes([0x80|ch,int(n),0])))
    for v,c in ex: ev.append((int(v*tik),0,c))
    ev.sort(key=lambda e:(e[0],e[1])); tr=b'\x00\xff\x51\x03'+struct.pack('>I',int(6e7/bpm))[1:]; t=0
    for a,_,m in ev: tr+=_vl(a-t)+m; t=a
    son=int((sn+tail)*bpm/60*tik); tr+=_vl(max(1,son-t))+b'\xff\x2f\x00'
    y=f'{T}/{ad}_{os.getpid()}_{prog}_{id(N)&0xffff}'; open(y+'.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,tik)+b'MTrk'+struct.pack('>I',len(tr))+tr)
    subprocess.run(['fluidsynth','-ni','-q','-g','0.9','-R','0','-C','0','-r',str(F),'-F',y+'.wav',SF,y+'.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    w=wave.open(y+'.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32).reshape(-1,2)/32768; w.close(); os.remove(y+'.wav'); os.remove(y+'.mid')
    n=int((sn+tail)*F); return np.pad(x,((0,max(0,n-len(x))),(0,0)))[:n]
# ---------- isleme
def sz(x,a,b=None,tip=None,n=2): return sosfilt(butter(n,[a,b] if b else a,tip or ('band' if b else 'low'),fs=F,output='sos'),x,axis=0)
def yanki(x,s=2.4,ka=.35,kes=5000,alt=180,t=1):
    n=int(s*F); r=rg(t); h=r.normal(0,1,(n,2))*np.exp(-np.arange(n)/F/s*6.9)[:,None]; h=sz(sz(h,kes),alt,tip='high'); h[:int(.018*F)]*=np.linspace(0,1,int(.018*F))[:,None]; h/=np.sqrt((h**2).sum(0)); y=np.stack([fftconvolve(x[:,i],h[:,i])[:len(x)] for i in(0,1)],1); return x+ka*y
def bant(x,wow=.0022,fl=.0004,hiz=1.,t=2): # eski kaset: perde salinimi
    n=len(x); i=np.arange(n)/F; r=rg(t); f=1+wow*np.sin(TAU*.55*i+r.random()*6)+wow*.6*np.sin(TAU*1.27*i+r.random()*6)+fl*np.sin(TAU*9.1*i); p=np.cumsum(f)*hiz; p=p-p[0]; return np.stack([np.interp(p,np.arange(n),x[:,k],right=0) for k in(0,1)],1)
def doy(x,g=2.): return np.tanh(x*g)/np.tanh(g)
def pan(x,p): l,r=np.cos((p+1)*np.pi/4),np.sin((p+1)*np.pi/4); m=x.mean(1); return np.stack([m*l*1.3,m*r*1.3],1)*.7+x*.3
def pc(x): return x/(np.abs(x).max()+1e-9)
def gurultu(sn,a,b,g,t=3): return sz(rg(t).normal(0,1,(int(sn*F),2)),a,b)*g
def zarf(sn,P): return np.interp(np.arange(int(sn*F))/F,[p[0] for p in P],[p[1] for p in P])[:,None]
class Parca:
    def __init__(s,ad,bpm,vurus,tail=5.): s.ad,s.bpm,s.v,s.sn,s.tail=ad,bpm,vurus,vurus*60/bpm,tail; s.x=np.zeros((int((s.sn+tail)*F),2)); s.r=rg(len(ad)*7+vurus)
    def ekle(s,prog,N,g=1.,p=0.,fx=None,davul=False,ins=.012,ex=()):
        N=[(v+s.r.normal(0,ins),n,d,q+s.r.normal(0,4)) for v,n,d,q in N]; x=cal(prog,N,s.bpm,s.sn,s.tail,davul,ex,s.ad); m=np.abs(x).max(); 
        if fx: x=fx(x); x=x[:len(s.x)]; x=np.pad(x,((0,len(s.x)-len(x)),(0,0)))
        s.x+=pan(x,p)*g; return s
    def ham(s,x,g=1.,t=0.): i=int(t*F); n=min(len(x),len(s.x)-i); s.x[i:i+n]+=x[:n]*g; return s
    def yaz(s,fx=None,seviye=.86,don=True,br='160k'):
        x=fx(s.x) if fx else s.x; n=int(s.sn*F)
        if don: y=x[:n].copy(); k=min(len(x)-n,n); y[:k]+=x[n:n+k]; q=int(.1*F)
        else: y=x
        y=sz(y,28,tip='high'); y=y/(np.sqrt((y**2).mean())+1e-9)*.13; y=np.tanh(y*1.15)/1.15; y=y/max(np.abs(y).max(),1e-9)*min(seviye,np.abs(y).max()*1.6)
        if don: y=np.concatenate([y[-q:],y,y[:q]])
        else: k=int(1.2*F); y[-k:]*=np.linspace(1,0,k)[:,None]
        p=f'{T}/{s.ad}.wav'; w=wave.open(p,'wb'); w.setnchannels(2);w.setsampwidth(2);w.setframerate(F);w.writeframes((np.clip(y,-1,1)*32700).astype('<i2').tobytes());w.close(); subprocess.check_call(['ffmpeg','-loglevel','error','-y','-i',p,'-b:a',br,f'{CIK}/{s.ad}.mp3']); os.remove(p); return s.ad,round(len(y)/F,1)
# ---------- ezgiler
# Odile'in Ninnisi (ozgun): 16 olcu 3/4, re minor
NIN=[(0,69,2),(2,65,1),(3,67,2),(5,64,1),(6,65,1),(7,67,1),(8,69,1),(9,62,3),(12,70,2),(14,67,1),(15,69,2),(17,73,1),(18,74,1),(19,72,1),(20,70,1),(21,69,3),(24,69,2),(26,65,1),(27,67,2),(29,70,1),(30,69,1),(31,67,1),(32,64,1),(33,65,3),(36,67,1),(37,65,1),(38,64,1),(39,62,2),(41,61,1),(42,62,4)]
AK=[(50,57,62,65),(48,55,60,64),(53,57,60,65),(50,57,62,65),(55,58,62,67),(57,61,64,69),(58,62,65,70),(57,61,64,69),(53,57,60,65),(55,58,62,67),(57,61,64,67),(58,62,65,70),(55,58,62,67),(57,61,64,69),(50,57,62,65),(50,57,62,65)]
def nin(ot=0,g=80,s=1.,bos=0.,r=None,kay=0): r=r or rg(4); return [(v*s+kay,n+ot,d*s*.96,g*(1.08 if v%3==0 else .92)) for v,n,d in NIN if r.random()>=bos]
def akor(f): # her olcu icin f(baslangic, akor)
    L=[]; [L.extend(f(i*3,a)) for i,a in enumerate(AK)]; return L
vals=lambda g=60:akor(lambda v,a:[(v,a[0]-12,.9,g+12),(v+1,a[1],.5,g),(v+1,a[2],.5,g),(v+2,a[2],.5,g-6),(v+2,a[3],.5,g-6)])
arp=lambda g=48,ot=12:akor(lambda v,a:[(v+k*.5,a[(0,1,2,3,2,1)[k]]+ot,.9,g+(8 if k==0 else 0)) for k in range(6)])
uzun=lambda g=52,ot=0:akor(lambda v,a:[(v,n+ot,3.05,g) for n in a[1:]])
def tik(vur,adim,n,g,prog=115): return [(i*adim,n if i%2 else n+5,.1,g if i%2 else g+12) for i in range(int(vur/adim))]
# ---------- parcalar
def m_menu():
    p=Parca('m_menu',63,48,8); w=lambda x:yanki(bant(x,.0034),4.5,.65,3800)
    p.ekle(10,nin(12,72),1.0,.15,w).ekle(3,akor(lambda v,a:[(v,a[0]-12,2.8,46),(v+1.5,a[2],1.4,34)]),.8,-.25,lambda x:yanki(bant(sz(x,2400),.005),4,.6)).ekle(49,uzun(44,0),.55,0,lambda x:yanki(sz(x,1700),5,.6)).ekle(43,akor(lambda v,a:[(v,a[0]-24 if a[0]>52 else a[0]-12,3,56)]),.7,0,lambda x:yanki(x,3,.3)).ekle(53,[(24,69,5,44),(29.5,67,3,40),(33,65,3,44),(39,62,6,46)],.55,.35,lambda x:yanki(x,6,1.1,3000))
    p.ekle(115,tik(48,1,72,30),.35,-.5,lambda x:yanki(sz(x,3000),3,.5)); p.ham(gurultu(p.sn+8,900,4000,.0035)); return p.yaz()
def m_avm(): # bos AVM: uzaktan gelen eski asansor muzigi, altinda ugultu
    p=Parca('m_avm',74,96,8); u=lambda x:yanki(sz(sz(bant(x,.006,.0008),1500),260,tip='high'),6,1.5,1800); N=nin(0,56,1,.08,kay=0)+nin(0,50,1,.35,rg(9),48); q=lambda f:f+[(v+48,*k) for v,*k in f]
    p.ekle(11,N,.62,.3,u).ekle(24,q(akor(lambda v,a:[(v+.0,a[0],1,44),(v+1,a[2],.4,36),(v+1.5,a[3],.4,34),(v+2.5,a[1],.4,34)])),.42,-.3,u).ekle(32,q(akor(lambda v,a:[(v,a[0]-12,1.4,50),(v+2,a[1]-12,.8,42)])),.35,0,u)
    r=rg(5); p.ekle(44,[(i*12+r.uniform(0,3),n,9,r.uniform(24,46)) for i in range(8) for n in((38,39),(37,44),(41,42),(36,43))[i%4]],.55,0,lambda x:yanki(sz(x,500),5,.8)).ekle(0,[(r.uniform(4,90),n,6,r.uniform(20,42)) for n in(26,27,33,93,94,88,99,87)],.55,.2,lambda x:yanki(x,7,1.4,2600)); s=p.sn+8; t=np.arange(int(s*F))/F; d=sum(np.sin(TAU*f*t+i)*g*(.6+.4*np.sin(TAU*(i+1)/p.sn*t)) for i,(f,g) in enumerate(((36.7,.5),(55,.34),(58.2,.2),(110.4,.07)))); p.ham(np.stack([d,np.roll(d,900)],1)*.055); return p.yaz(seviye=.8)
def m_harrow(): # Harrowquin yakinda: akordeonla sinsi vals
    p=Parca('m_harrow',104,48,5); B=[50,49,48,47,46,45,44,45]*2; w=lambda x:yanki(x,2.2,.35,3500)
    p.ekle(45,[q for i,b in enumerate(B) for q in((i*3,b-12,.6,88),(i*3+1,b+15-12,.3,58),(i*3+2,b+19-12,.3,54))],1.0,-.2,w).ekle(21,[q for i,b in enumerate(B) for n in(b+12,b+15,b+18) for q in((i*3+1,n,.45,58),(i*3+2,n,.45,52))],.75,.25,lambda x:yanki(bant(x,.004),2,.3,3000)).ekle(70,[(0,62,1,84),(1.5,61,.4,74),(2,62,1,80),(3.5,65,.4,70),(4,64,1.6,84),(6,60,1,80),(7.5,59,.4,74),(8,60,.9,80),(9,57,2.6,84),(12,58,1,84),(13.5,57,.4,72),(14,58,.9,78),(15,61,.9,80),(16,64,1.8,86),(18,67,.9,84),(19,65,.9,80),(20,64,.9,80),(21,61,2.6,86)]+[(24+v,n,d,g) for v,n,d,g in[(0,74,1,82),(1.5,73,.4,74),(2,74,1,80),(3.5,77,.4,72),(4,76,1.6,84),(6,72,1,80),(7.5,71,.4,74),(8,72,.9,78),(9,69,2.6,84),(12,70,.9,80),(13,69,.9,76),(14,68,.9,76),(15,67,.9,80),(16,65,.9,80),(17,64,.9,80),(18,61,2.8,88),(21,62,2.6,80)]],.95,0,w).ekle(9,[(i*3+2.5,b+36,.3,46) for i,b in enumerate(B)],.6,.5,w)
    p.ekle(44,[(i*12,n,11.5,44) for i in range(4) for n in(50,51)],.5,0,lambda x:yanki(sz(x,1400),3,.5)).ekle(115,tik(48,.5,67,34),.3,.6,w); return p.yaz()
def davul(vur,desen,tek=4): # desen: {nota:[(vurus,siddet)..]} her "tek" vurusta
    return [(i*tek+v,n,.1,g) for i in range(int(vur/tek)) for n,L in desen.items() for v,g in L]
def m_kovala(): # yarik gulus: hizli carpik sirk galobu
    p=Parca('m_kovala',172,64,3); sert=lambda x:doy(x,3.2); w=lambda x:yanki(x,1.2,.18); K=[38,38,41,37,38,38,44,43]; L=[]
    for i,k in enumerate(K*2):
        for j,q in enumerate((0,12,0,13,0,12,6,7)): L.append((i*4+j*.5,k-12+q+(0),.42,104 if j%2==0 else 86))
    p.ekle(38,[(v,n,d,g) for v,n,d,g in L],.75,0,lambda x:doy(sz(x,1800),4)).ekle(48,[(v,n+24,.3,g-12) for v,n,d,g in L],.65,-.3,w).ekle(21,[(i*4+v,k+24+n,.35,104) for i,k in enumerate(K*2) for v in(1,1.5,3,3.5) for n in(0,3,6)],.72,.3,lambda x:yanki(sert(bant(x,.003)),1,.2))
    G=[(0,74,.5),(.5,73,.5),(1,74,.5),(1.5,77,.5),(2,76,.5),(2.5,75,.5),(3,76,1),(4,72,.5),(4.5,71,.5),(5,72,.5),(5.5,75,.5),(6,74,.5),(6.5,73,.5),(7,69,1),(8,70,.5),(8.5,69,.5),(9,70,.5),(9.5,73,.5),(10,76,.5),(10.5,79,.5),(11,82,1),(12,81,.5),(12.5,79,.5),(13,76,.5),(13.5,73,.5),(14,70,.5),(14.5,67,.5),(15,61,1)]
    p.ekle(71,[(16+v,n,d*.9,100) for v,n,d in G]+[(48+v,n+0,d*.9,104) for v,n,d in G],.70,.1,lambda x:yanki(sert(x),1,.2)).ekle(82,[(48+v,n+12,d*.9,92) for v,n,d in G],.40,-.1,w).ekle(13,[(v,n+12,d*.6,96) for v,n,d in G]+[(32+v,n+12,d*.6,96) for v,n,d in G],.6,.4,w)
    p.ekle(0,davul(64,{36:[(0,122),(1.5,92),(2,118),(3.5,88)],38:[(1,112),(3,116),(3.75,70)],42:[(k*.5,70 if k%2 else 52) for k in range(8)]}),.95,0,lambda x:doy(x,1.8),True).ekle(116,[(i*4+v,n,1,120) for i in range(16) for v,n in((0,38),(2.5,42),(3.25,40))],.75,0,w).ekle(61,[(i*8+7,n,.8,118) for i in range(8) for n in(50,56,61)],.55,0,lambda x:yanki(sert(x),1.6,.35)).ekle(57,[(i*16,26,3.5,112) for i in range(4)],.7,0,sert); return p.yaz(seviye=.92)
def m_oyuncak(): # Mirthling korosu
    p=Parca('m_oyuncak',116,64,3); w=lambda x:yanki(x,1.4,.25); K=[(48,52,55),(45,48,52),(50,53,57),(43,47,50)]*4
    G=[(0,76,.5),(.5,79,.5),(1,84,1),(2,83,.5),(2.5,79,.5),(3,76,1),(4,72,.5),(4.5,76,.5),(5,81,1),(6,80,1),(7,76,1),(8,77,.5),(8.5,81,.5),(9,86,1),(10,84,.5),(10.5,81,.5),(11,77,1),(12,74,.5),(12.5,79,.5),(13,83,.5),(13.5,82,.5),(14,79,1),(15,78,1)]
    p.ekle(10,[(v+k,n,d,86) for k in(0,32) for v,n,d in G],.9,.2,w).ekle(13,[(v+16,n,d*.5,84) for v,n,d in G]+[(v+48,n-12,d*.5,84) for v,n,d in G],.8,-.3,w).ekle(45,[(i*4+v,a[j]-0,.4,78) for i,a in enumerate(K) for v,j in((0,0),(1,2),(2,1),(3,2))],.9,0,w).ekle(80,[(v+48,n-0,d*.7,50) for v,n,d in G],.18,.4,lambda x:yanki(sz(x,2600),1,.3)).ekle(70,[(i*4,a[0]-12,.8,84) for i,a in enumerate(K)]+[(i*4+2,a[0]-5,.6,74) for i,a in enumerate(K)],.7,0,w).ekle(112,[(i*8+7.5,84,.4,60) for i in range(8)],.4,.6,w).ekle(115,[(i+.5,76,.1,48) for i in range(64)],.4,-.5,w).ekle(76,[(30,74,2,70),(62,73,2,80)],.8,0,lambda x:yanki(x,3,.6)); return p.yaz()
def m_suru():
    p=Parca('m_suru',156,64,3); w=lambda x:yanki(x,1.2,.25); r=rg(3)
    p.ekle(45,[(i*.5,50+(0,1,0,6,0,1,7,6)[i%8]+(0,1,3,2)[i//32%4],.25,92 if i%4==0 else 70) for i in range(128)],1,0,w).ekle(115,[(i*.25,60+int(r.integers(0,14)),.1,r.uniform(30,84)) for i in range(256) if r.random()<.6],.6,.3,w).ekle(13,[(i*4+v,74+n,.2,90) for i in range(16) for v,n in((0,0),(.25,1),(.5,0),(1.5,6))],.6,-.4,w).ekle(44,[(i*16,n+i%2,15.8,70) for i in range(4) for n in(62,63,68)],.7,0,lambda x:yanki(x,2,.4)).ekle(0,davul(64,{36:[(0,112),(2,100)],37:[(1,80),(3,84),(3.5,60)]}),.8,0,None,True).ekle(72,[(i*8+6,98-i%3,1.5,70) for i in range(8)],.35,.5,lambda x:yanki(x,2,.5)); return p.yaz(seviye=.9)
def m_poised(): # aynalar
    p=Parca('m_poised',58,48,8); w=lambda x:yanki(x,5,.8,6500); K=[(57,60,64,71),(56,59,64,68),(55,59,62,69),(54,57,60,68)]*3
    p.ekle(46,[(i*4+k*.25,a[k%4]+12*(k//4),1.6,60-k*2) for i,a in enumerate(K) for k in range(8)],.85,-.3,w).ekle(8,[(1.5,83,1.5,60),(3,80,1,56),(5.5,76,2,60),(9.5,81,1.5,60),(11,78,1,56),(13.5,74,2.4,62),(17.5,83,1,62),(18.5,84,1,62),(19.5,88,2,66),(25,87,1,58),(26,83,1,56),(27,80,2,60),(33.5,81,1.5,58),(35,77,1.5,60),(41,72,1,56),(42,71,3,62)],.95,.3,lambda x:yanki(bant(x,.003),5,.9,7000)).ekle(52,[(i*4,n+12,4.1,40) for i,a in enumerate(K) for n in a[1:]],.42,0,lambda x:yanki(sz(x,2200),6,.8)).ekle(40,[(24,88,7,34),(32,87,7,34),(40,84,7,36)],.35,.2,w).ekle(115,[(v+d,52,.1,70) for v in(7,15,23,31,39,47) for d in(0,.42)],.5,.5,w); return p.yaz(seviye=.8)
def m_parti(): # dogum gunu calliope'si
    p=Parca('m_parti',108,48,4); w=lambda x:yanki(bant(x,.005),1.8,.3,4200); G=[(0,67,1),(1,72,1),(2,76,1),(3,79,2),(5,77,1),(6,76,1),(7,74,1),(8,71,1),(9,72,3),(12,69,1),(13,74,1),(14,77,1),(15,81,2),(17,79,1),(18,78,1),(19,75,1),(20,72,1),(21,71,3)]; K=[(48,52,55),(48,52,55),(43,47,53),(48,52,55),(50,53,57),(50,53,57),(44,48,54),(43,47,53)]
    p.ekle(82,[(v+k,n,d*.85,88-k) for k in(0,24) for v,n,d in G],.62,.15,w).ekle(20,[(k*24+i*3+b,n+12,.4,70) for k in(0,1) for i,a in enumerate(K) for b in(1,2) for n in a],.62,-.3,w).ekle(58,[(k*24+i*3,a[0]-12,.7,86) for k in(0,1) for i,a in enumerate(K)],.7,0,w).ekle(9,[(v+24,n+12,d*.5,70) for v,n,d in G],.55,.45,w).ekle(0,[(i*3+b,42,.1,52) for i in range(16) for b in(1,2)]+[(i*3,35,.1,70) for i in range(16)],.5,0,None,True); return p.yaz()
def m_saklan(): # saklambac: saat, nefes, tek yay
    p=Parca('m_saklan',72,48,6); w=lambda x:yanki(x,3,.6,3000)
    p.ekle(115,[(i*.5,84 if i%2 else 79,.1,62) for i in range(96)],.6,.4,w).ekle(43,[(i*6,28+(0,1,-1,2)[i%4],5.6,92) for i in range(8)],1.1,0,w).ekle(44,[(i*12,n,11.8,46+i*7) for i in range(4) for n in(74,75,81)],.5,-.2,w).ekle(10,[(v,n,1.4,50) for v,n in((3,91),(4.5,88),(15,90),(16.5,87),(27,91),(28.5,88),(39,86),(40.5,85))],.5,.5,lambda x:yanki(bant(x,.01),4,1)).ekle(47,[(i*4+v,38,.5,q) for i in range(12) for v,q in((0,72),(.6,50))],.8,0,w); return p.yaz()
def m_tiyatro(): # Madam Tallow'un Heykel Dansi: oyunun en neseli ve en tekinsiz parcasi
    p=Parca('m_tiyatro',138,96,3); w=lambda x:yanki(x,1.9,.28,4500); A=[(45,57,60,64),(45,57,60,64),(44,56,59,64),(44,56,59,64),(43,55,58,64),(42,54,57,62),(41,53,57,60),(40,52,56,59)]; K=[A[i%8] for i in range(24)]
    p.ekle(45,[(i*4+v,a[0]-(0 if v<2 else 5),.4,96) for i,a in enumerate(K) for v in(0,2)],1.05,-.1,w).ekle(58,[(i*4+v,a[0]-12-(0 if v<2 else 5),.35,86) for i,a in enumerate(K) for v in(0,2) if i>=8],.6,0,w).ekle(21,[(i*4+v,n+(12 if i>=16 else 0),.30,80) for i,a in enumerate(K) for v in(1,3) for n in a[1:]],.70,.3,lambda x:yanki(bant(x,.0028),1.4,.25))
    G=[(0,76,.75),(.75,75,.25),(1,76,.5),(1.5,81,.5),(2,80,.5),(2.5,76,.5),(3,72,1),(4,71,.75),(4.75,70,.25),(5,71,.5),(5.5,76,.5),(6,74,.5),(6.5,72,.5),(7,69,1),(8,71,.75),(8.75,70,.25),(9,71,.5),(9.5,74,.5),(10,77,.5),(10.5,76,.5),(11,71,1),(12,68,.5),(12.5,71,.5),(13,76,.5),(13.5,80,.5),(14,79,1.5),(16,78,.5),(16.5,79,.5),(17,78,.5),(17.5,74,.5),(18,70,1),(19,67,1),(20,69,.5),(20.5,70,.5),(21,69,.5),(21.5,66,.5),(22,62,1.5),(24,65,.5),(24.5,69,.5),(25,72,.5),(25.5,77,.5),(26,76,.5),(26.5,72,.5),(27,69,1),(28,68,.5),(28.5,71,.5),(29,68,.5),(29.5,64,.5),(30,68,.4),(30.5,71,.4),(31,74,.6)]
    p.ekle(71,[(v,n,d*.75,94) for v,n,d in G],.85,.15,w).ekle(9,[(v+32,n+12,d*.5,88) for v,n,d in G],.8,.4,w).ekle(70,[(v+32,n-12,d*.7,84) for v,n,d in G],.6,-.4,w).ekle(10,[(v+64,n+12,d,92) for v,n,d in G],.8,.4,w).ekle(71,[(v+64,n,d*.75,90) for v,n,d in G],.6,.1,w)
    p.ekle(53,[(64+i*4,(76,76,76,74,74,74,72,71)[i],3.8,82) for i in range(8)],.95,-.2,lambda x:yanki(x,3.2,.7)).ekle(0,davul(96,{37:[(1,74),(3,78),(3.5,44)],35:[(0,84),(2,76)],70:[(k*.5,46) for k in range(8)],56:[(3.75,40)]}),.62,0,None,True).ekle(72,[(31.5,93,.3,86),(63.5,95,.3,86),(95.5,92,.3,86)],.5,.5,w).ekle(47,[(i*32,33,2,96) for i in range(3)]+[(31+k*.25,33,.3,60+k*10) for k in range(4)]+[(63+k*.25,33,.3,60+k*10) for k in range(4)],.8,0,w); return p.yaz(seviye=.9)
def m_su(): # camin alti
    p=Parca('m_su',54,48,9); w=lambda x:yanki(sz(x,2200),7,1.3,1800); K=[(38,45,50,57),(36,43,52,55),(41,48,53,57),(37,44,49,56)]*3
    p.ekle(49,[(i*4,n,4.2,56) for i,a in enumerate(K) for n in a],.75,0,w).ekle(46,[(i*4+1+k*.5,a[k%4]+24,2,40) for i,a in enumerate(K) for k in range(4) if i%2==0],.7,.4,lambda x:yanki(x,6,1.2,3500)).ekle(8,nin(12,34,2/2,.45,rg(6)),.5,-.4,lambda x:yanki(bant(x,.008),7,1.6,3000)).ekle(42,[(6,50,5,60),(11,49,4,56),(22,53,5,60),(27,48,5,56),(38,46,7,62)],.75,.1,lambda x:yanki(bant(sz(x,900),.012),6,1.1)); r=rg(8); s=p.sn+9; b=np.zeros((int(s*F),2))
    for _ in range(90):
        f=r.uniform(260,900);L=r.uniform(.04,.13);t=np.arange(int(L*F))/F; i=int(r.uniform(0,p.sn)*F); q=np.sin(TAU*(f*t+f*3*t*t))*np.sin(np.pi*t/L)*r.uniform(.01,.05); a=r.random(); b[i:i+len(t),0]+=q*a; b[i:i+len(t),1]+=q*(1-a)
    p.ham(yanki(b,3,.6)); p.ham(gurultu(s,40,240,.03)*(.6+.4*np.sin(TAU*np.arange(int(s*F))/F*3/p.sn))[:,None]); return p.yaz(seviye=.8)
def m_brine(): # Brinemaw: yarilmis denizci sarkisi
    p=Parca('m_brine',144,72,3); w=lambda x:yanki(x,2,.3); agir=lambda x:doy(x,2.6); K=[38,38,36,36,41,41,37,37,38,38,34,33]
    p.ekle(58,[(i*6+v,k-12,.9,118) for i,k in enumerate(K) for v in(0,3)],1.0,0,agir).ekle(57,[(i*6+v,k,.8,110) for i,k in enumerate(K) for v in(0,2,3,5)],.8,-.2,agir).ekle(43,[(i*6+v,k-12+(7 if v in(2,5) else 0),.5,108) for i,k in enumerate(K) for v in range(6)],.9,.1,agir).ekle(47,[(i*6+v,k,.6,122 if v==0 else 100) for i,k in enumerate(K) for v in(0,2,3,4,5)],1.0,0,w).ekle(116,[(i*6+v,38,1,122) for i in range(12) for v in(0,3)],.9,0,w)
    G=[(0,62,2),(2,65,1),(3,69,2),(5,67,1),(6,65,1),(7,64,1),(8,62,1),(9,57,3),(12,60,2),(14,64,1),(15,67,2),(17,65,1),(18,64,1),(19,60,1),(20,58,1),(21,60,3),(24,65,2),(26,69,1),(27,72,2),(29,74,1),(30,73,1),(31,69,1),(32,64,1),(33,61,3)]
    p.ekle(60,[(v,n,d*.9,112) for v,n,d in G]+[(v+36,n,d*.9,116) for v,n,d in G],.85,.2,lambda x:yanki(agir(x),2,.35)).ekle(19,[(36+v,n+d2,d*.95,96) for v,n,d in G for d2 in(0,-12)],.55,0,w).ekle(21,[(i*6+v,k+24+n,.4,92) for i,k in enumerate(K) for v in(1,2,4,5) for n in(0,3,7 if i%4<2 else 6)],.45,-.4,w).ekle(52,[(i*12,n,11.5,96) for i in range(3,6) for n in(62,65,69)],.5,0,w).ekle(14,[(i*12,50,5,104) for i in range(6)],.7,.3,lambda x:yanki(x,4,.6)); return p.yaz(seviye=.92)
def m_arsiv(): # 214 aski
    p=Parca('m_arsiv',60,48,9); w=lambda x:yanki(bant(sz(x,2600),.007),6,.9,2600)
    p.ekle(0,[(v*1.,n-12,d*1.4,54) for v,n,d in NIN if v%6<3]+[(i*6,a,5,46) for i,a in enumerate((38,34,41,37,43,45,38,33))],.95,0,w).ekle(43,[(i*12,(26,22,25,21)[i],11,56) for i in range(4)],.9,0,w).ekle(54,[(12,62,10,40),(24,61,10,40),(36,58,11,44)],.4,.2,lambda x:yanki(sz(x,1500),7,1.2)); r=rg(4); p.ekle(14,[(r.uniform(2,46),n,4,26) for n in(74,73,68,79)],.4,-.5,lambda x:yanki(x,7,1.5)); p.ham(gurultu(p.sn+9,700,3500,.0045)); t=np.arange(len(p.x)); p.x+=((r.random(len(t))>.99992)*r.uniform(-.1,.1,len(t)))[:,None]; return p.yaz(seviye=.78)
def m_boss(): # Teselli: SOLACE
    p=Parca('m_boss',148,96,3); w=lambda x:yanki(x,2.4,.32); sert=lambda x:doy(x,3.); S=2.; K=[38,36,41,38,43,45,46,45,41,43,45,46,43,45,38,38]
    p.ekle(38,[(i*6+k*.5,b-12+(0,0,12,0,1,0,12,0,0,13,12,1)[k],.4,108 if k%3==0 else 88) for i,b in enumerate(K) for k in range(12)],.75,0,lambda x:doy(sz(x,1500),4)).ekle(19,[(v*S,n+o,d*S*.96,104) for v,n,d in NIN for o in(0,-12)],.75,0,w).ekle(52,[(v*S+3,n+0,d*S*.96,96) for v,n,d in NIN if v*S+3+d*S<96.5],.7,-.3,w).ekle(48,[(i*6+k*.5,b+24+(0,3,7,12,7,3)[k%6],.3,92) for i,b in enumerate(K) for k in range(12)],.62,.35,w).ekle(61,[(i*6+v,b+n,.7,116) for i,b in enumerate(K) if i%2 for v in(3,4.5) for n in(12,18,24)],.5,0,lambda x:yanki(sert(x),1.8,.4))
    p.ekle(0,davul(96,{36:[(0,124),(1.5,96),(3,120),(4.5,92)],40:[(1,104),(4,112)],42:[(k*.5,58) for k in range(12)]},6),.95,0,lambda x:doy(x,2),True).ekle(117,[(i*6+v,38+n,.8,112) for i in range(16) for v,n in((0,0),(2,4),(2.5,2),(5,0),(5.5,-2))],.7,0,w).ekle(14,[(i*12,62,6,112) for i in range(8)],.8,.3,lambda x:yanki(x,4,.6)).ekle(10,nin(24,96,2.),.55,.5,w); return p.yaz(seviye=.92)
def m_son(): # sabah
    p=Parca('m_son',66,48,9); w=lambda x:yanki(x,4,.5); mj={61:62,70:71,65:66,60:61,58:59,53:54}; M=lambda N:[(v,{**mj,72:73,77:78,82:83}.get(n,n),d,g) for v,n,d,g in N]
    p.ekle(0,M(nin(0,72)+akor(lambda v,a:[(v,a[0]-12,2.9,52),(v+1,a[1],1.9,42),(v+2,a[2],.9,40)])),1.0,0,w).ekle(49,M(uzun(50,0)),.62,0,w).ekle(42,M([(v,n-12,d,50) for v,n,d in NIN if v>=24]),.65,-.3,w).ekle(10,M(nin(12,50,1,0,None)[14:]),.6,.4,w); return p.yaz()
def m_ninni(): # yalniz kutu: gizli son ve bulmaca
    p=Parca('m_ninni',76,48,7); w=lambda x:yanki(x,3,.45); p.ekle(10,nin(12,84),1.1,.1,w).ekle(10,akor(lambda v,a:[(v,a[0],2,56),(v+1,a[2],1.5,44)]),.75,-.2,w).ekle(53,[(v,n,d,50) for v,n,d in NIN if v>=24],.6,.2,lambda x:yanki(x,5,.9)); return p.yaz()
def m_atolye(): # guvenli oda radyosu
    p=Parca('m_atolye',78,48,6); r_=lambda x:sz(sz(bant(x,.004),3400),240,tip='high'); p.ekle(24,arp(58,12),.9,-.1,r_).ekle(11,nin(0,66),.9,.2,lambda x:yanki(r_(x),2,.35)).ekle(32,akor(lambda v,a:[(v,a[0]-12,1.7,72),(v+2,a[1]-12,.8,58)]),.9,0,r_).ekle(0,[(i*3+b,n,.1,g) for i in range(16) for b,n,g in((0,35,54),(1,42,34),(2,37,36),(2.5,42,28))],.5,0,r_,True); s=p.sn+6; r=rg(2); c=(r.random((int(s*F),1))>.9997)*r.uniform(-.12,.12,(int(s*F),1)); p.ham(np.repeat(c,2,1)+gurultu(s,1200,6000,.004)); return p.yaz(seviye=.8)
def m_atlikarinca(): # atlikarinca orgu (3B konumlu)
    p=Parca('m_atlikarinca',126,48,3); w=lambda x:yanki(bant(x,.006),1.5,.25); p.ekle(20,nin(12,88),.8,.2,w).ekle(82,nin(12,70),.35,-.1,w).ekle(21,vals(70),.8,-.2,w).ekle(9,[(v,n+24,d*.4,80) for v,n,d in NIN if v>=24],.6,.4,w).ekle(0,[(i*3+b,n,.1,g) for i in range(16) for b,n,g in((0,35,84),(1,38,44),(2,38,44))]+[(45,49,.5,70)],.6,0,None,True).ekle(58,akor(lambda v,a:[(v,a[0]-12,.6,84)]),.6,0,w); return p.yaz()
def m_atari(): # 8 bit
    s=48*60/184; p=Parca('m_atari',184,48,1); x=np.zeros((int((s+1)*F),2)); f=lambda n:440*2**((n-69)/12)
    def nt(v,n,d,g,du=.5,tri=False):
        t=np.arange(int(d*60/184*F*.94))/F; ph=(t*f(n))%1; q=(np.abs(ph*4-2)-1) if tri else np.where(ph<du,1.,-1.); i=int(v*60/184*F); x[i:i+len(t)]+=(q*g*np.exp(-t*(1.5 if tri else 4)))[:,None]
    for v,n,d in NIN: nt(v,n+12,d,.16,.25); nt(v+.12,n+12,d,.05,.12)
    for i,a in enumerate(AK):
        for k in range(6): nt(i*3+k*.5,a[1+k%3]+12,.5,.07,.5)
        nt(i*3,a[0]-0,1,.24,tri=True); nt(i*3+1.5,a[0]-0,.5,.2,tri=True); nt(i*3+2,a[0]+12,.5,.2,tri=True)
    r=rg(1)
    for i in range(48): t=np.arange(int(.05*F))/F; j=int(i*60/184*F); x[j:j+len(t)]+=(np.repeat(r.normal(0,1,len(t)//4+1),4)[:len(t)]*np.exp(-t*90)*(.12 if i%3 else .2))[:,None]
    p.x=x; return p.yaz(seviye=.7,br='96k')
def m_beklenti(): # son maske: buyuk kovalamacadan hemen once
    p=Parca('m_beklenti',60,24,6); w=lambda x:yanki(x,4,.8); p.ekle(44,[(i*.0+k*4,62+k+n,4.2,40+k*12) for k in range(6) for i,n in enumerate((0,1,6))],.8,0,w).ekle(47,[(v*1.,33,.6,60+v*2.4) for v in np.arange(0,24,1)]+[(v+.35,33,.4,40+v*2) for v in range(24)],.9,0,w).ekle(43,[(0,26,24,80)],.9,0,w); return p.yaz()
LISTE=[m_menu,m_avm,m_harrow,m_kovala,m_oyuncak,m_suru,m_poised,m_parti,m_saklan,m_tiyatro,m_su,m_brine,m_arsiv,m_boss,m_son,m_ninni,m_atolye,m_atlikarinca,m_atari,m_beklenti]
def yap(i): return LISTE[i]()
if __name__=='__main__':
    os.makedirs(CIK,exist_ok=True); os.makedirs(T,exist_ok=True); s=sys.argv[3:]; I=[i for i,f in enumerate(LISTE) if not s or f.__name__ in s]
    with ProcessPoolExecutor(3) as e: print(*e.map(yap,I),sep='\n')

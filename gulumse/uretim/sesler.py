"""Butun sesler sifirdan uretilir. Kullanim: python sesler.py ses_klasoru gecici [ad ...]"""
import sys,os,json,subprocess,wave,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve,resample
from concurrent.futures import ProcessPoolExecutor
F=44100; CIK,T=sys.argv[1:3]; t_=lambda s:np.arange(int(s*F))/F; TAU=2*np.pi
def rg(s): return np.random.default_rng(s)
def sz(x,a,b=None,tip=None,n=2):
    w=[max(20,a),min(b,F*.47)] if b else a; return sosfilt(butter(n,w,tip or ('band' if b else 'low'),fs=F,output='sos'),x)
def zarf(n,a=.005,d=.3,us=3.): t=np.arange(n)/F; return np.minimum(1,t/max(a,1e-4))*np.exp(-t/d*us/3)
def gur(s,r): return r.normal(0,1,int(s*F))
def ek(b,x,t,g=1.):
    i=int(t*F); 
    if i<0: x=x[-i:];i=0
    n=min(len(x),len(b)-i)
    if n>0: b[i:i+n]+=x[:n]*g
    return b
def yanki(x,s=1.8,ka=.3,r=None,kes=5000,uz=True):
    r=r or rg(9); n=int(s*F); h=r.normal(0,1,n)*np.exp(-np.arange(n)/F/s*6.5); h=sz(h,kes); h[:int(.012*F)]*=.2; h/=np.sqrt((h**2).sum()); y=fftconvolve(x,h); y=y if uz else y[:len(x)]; y[:len(x)]=y[:len(x)]*ka+x; y[len(x):]*=ka; return y
def yankid(x,s,ka,r=None,kes=4000): # dongusel yanki
    r=r or rg(9); n=min(len(x),int(s*F)); h=np.zeros(len(x)); q=r.normal(0,1,n)*np.exp(-np.arange(n)/F/s*6.5); q=sz(q,kes); h[:n]=q/np.sqrt((q**2).sum()); return x+ka*np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(h),len(x))
def dgur(s,r,f0,f1,eg=0.): # kusursuz donen gurultu
    n=int(s*F); f=np.fft.rfftfreq(n,1/F); A=np.zeros(len(f),complex); m=(f>=f0)&(f<=f1); A[m]=np.exp(1j*r.uniform(0,TAU,m.sum()))*np.maximum(f[m],1)**(-eg); x=np.fft.irfft(A,n); return x/np.sqrt((x**2).mean())
def dsin(s,f): n=int(s*F); return np.sin(TAU*round(f*s)/s*np.arange(n)/F)
def dmod(s,k,r,al=0,us=1.): n=int(s*F); f=np.zeros(n//2+1,complex); f[1:k+1]=np.exp(1j*r.uniform(0,TAU,k)); x=np.fft.irfft(f,n); x=(x-x.min())/(x.max()-x.min()); return al+(1-al)*x**us
DON=('m_','d_ort','l_')
def kay(ad,x,g=.9,don=False,br=None):
    x=np.asarray(x,float); x=x-x.mean(); p=np.abs(x).max()+1e-9; x=np.tanh(x/p*1.15)/np.tanh(1.15)*g
    if don: q=int(.1*F); x=np.concatenate([x[-q:],x,x[:q]])
    else: k=min(len(x)//4,400); x[-k:]*=np.linspace(1,0,k); x=np.pad(x,(0,max(0,int(.25*F)-len(x))))
    y=f'{T}/{ad}.wav'; w=wave.open(y,'wb'); w.setnchannels(1);w.setsampwidth(2);w.setframerate(F);w.writeframes((x*32000).astype('<i2').tobytes());w.close(); subprocess.check_call(['ffmpeg','-loglevel','error','-y','-i',y,'-b:a',br or ('112k' if don else '80k'),f'{CIK}/{ad}.mp3']); os.remove(y)
nota=lambda n:440*2**((n-69)/12)
def kutu(f,s=2.2,r=None,det=.0): # muzik kutusu cini
    t=t_(s); x=0
    for k,a,d in((1,1,.9),(2.01,.35,.5),(3.02,.22,.3),(5.43,.28,.14),(8.9,.12,.06)): x=x+a*np.sin(TAU*f*k*(1+det)*t)*np.exp(-t/d*2.2)
    x[:200]+=rg(int(f)).normal(0,.25,200)*np.linspace(1,0,200); return x
# ozgun ezgi: "Gulumse" ninnisi (3/4), kucuk altili ile burkulan
EZGI=[(0,76,1),(1,79,1),(2,83,1),(3,81,2),(5,79,1),(6,76,1),(7,77,1),(8,72,1),(9,74,3),(12,76,1),(13,79,1),(14,84,1),(15,83,2),(17,79,1),(18,80,1),(19,77,1),(20,74,1),(21,71,3)]
BAS=[(0,52),(3,45),(6,53),(9,50),(12,52),(15,45),(18,41),(21,47)]
def ezgi(viz,oran=1.,det=0,bas=True,bos=0):
    L=24*viz; b=np.zeros(int(L*F)); r=rg(3)
    def koy(x,t,g): i=int(t*F)%len(b); idx=(i+np.arange(len(x)))%len(b); np.add.at(b,idx,x*g)
    for v,n,s in EZGI:
        if r.random()<bos: continue
        koy(kutu(nota(n)*oran,2.6,det=r.normal(0,det)),v*viz+r.normal(0,.008),.5)
    if bas:
        for v,n in BAS:
            for k,(q,g) in enumerate(((0,.4),(7,.2),(12,.2))): koy(kutu(nota(n+q+12)*oran,2.4,det=r.normal(0,det)),(v+k)*viz,g)
    return b
def m_menu(): b=ezgi(.52,.94,.004); n=len(b)/F; r=rg(1); d=sum(dsin(n,f)*dmod(n,3,r,.3) for f in(41.2,61.7,82.6,98.2,123.7))*.12; kay('m_menu',yankid(b*.8,3.5,.7)+d+dgur(n,r,60,300,.6)*.03,.8,True)
def m_kutu(): b=ezgi(.47,1.,.002); kay('m_kutu',yankid(b,1.6,.35),.8,True)
def m_bozuk(): b=ezgi(.62,.71,.013,True,.12); n=len(b); i=np.arange(n); w=(i+np.sin(TAU*3*i/n)*900+np.sin(TAU*7*i/n)*300)%n; kay('m_bozuk',yankid(np.interp(w,i,b),3,.6),.8,True)
def m_atolye():
    b=ezgi(.66,.5,.001); n=len(b)/F; r=rg(4); kay('m_atolye',sz(yankid(b,2.6,.7),2600)+dgur(n,r,100,900,.8)*.015+(r.random(len(b))>.99985)*.3,.7,True)
def m_avm(): s=28; r=rg(5); x=sum(dsin(s,f)*dmod(s,4,r,.1,1.5)*g for f,g in((36.7,.5),(55,.4),(58.3,.25),(73.4,.2),(110.5,.1),(116.5,.09),(155.6,.04)))+dgur(s,r,80,420,.7)*.10*dmod(s,5,r,.3)+dgur(s,r,500,1800,.5)*.012*dmod(s,3,r); kay('m_avm',yankid(x,3,.5),.75,True)
def m_su():
    s=26; r=rg(6); x=dgur(s,r,30,260,1.)*.5*dmod(s,4,r,.4)+dgur(s,r,200,700,.8)*.08*dmod(s,6,r,.2); b=np.zeros(int(s*F))
    for _ in range(70): f=r.uniform(240,900);L_=r.uniform(.04,.12);t=t_(L_); ek(b,np.sin(TAU*(f*t+f*3*t*t))*np.sin(np.pi*t/L_),r.uniform(0,s-.3),r.uniform(.02,.1))
    kay('m_su',yankid(x+b+dsin(s,48)*.25*dmod(s,3,r),2.5,.6),.75,True)
def m_cek(): s=24; r=rg(7); x=sum(dsin(s,50*k)*(.4/k)*dmod(s,3,r,.6) for k in(1,2,3,4,6,8))+dsin(s,33)*.4+dgur(s,r,60,240,.6)*.15; h=dgur(s,r,1500,6000,.2)*(dmod(s,60,r)>.8)*.05; kay('m_cek',yankid(x+h,3,.5),.75,True)
def yay(f,s,r,hiz=5.): t=t_(s); v=f*(1+.006*np.sin(TAU*hiz*t+r.uniform(0,6))); p=TAU*np.cumsum(v)/F; x=sum(np.sin(p*k)*(1/k)*(1 if k%2 else .8) for k in range(1,14)); return sz(x,250,4200)
def m_gerilim():
    s=20; r=rg(8); b=np.zeros(int(s*F)); 
    for i,n in enumerate((62,63,69,70,75,57)): b+=yay(nota(n)*(1+r.normal(0,.004)),s,r,3+r.random()*4)*dmod(s,5,r,0,1.8)*.12
    k=np.zeros_like(b)
    for i in range(20): t=t_(.5); ek(k,np.sin(TAU*(46*t+9*np.exp(-t*30)))*np.exp(-t*9),i,.5); ek(k,np.sin(TAU*(44*t+8*np.exp(-t*30)))*np.exp(-t*11),i+.28 if i<19 else 19.28,.32)
    kay('m_gerilim',yankid(b,2.5,.6)+k,.8,True)
def vur(r,a=70,b=42,d=.35): t=t_(d*2); return np.sin(TAU*(b*t+(a-b)/22*(1-np.exp(-22*t))))*np.exp(-t/d*3)+sz(r.normal(0,1,len(t)),1800)*np.exp(-t*60)*.35
def kovala(ad,bpm,kok,say,seed,agir=False):
    q=60/bpm; s=say*4*q; r=rg(seed); b=np.zeros(int(s*F)); m=np.zeros_like(b)
    def koy(h,x,t,g): i=int(t*F); idx=(i+np.arange(len(x)))%len(h); np.add.at(h,idx,x*g)
    for v in range(say*4):
        koy(b,vur(r,110 if agir else 95,38),v*q,1.)
        if v%2: koy(b,sz(gur(.3,r),700,5200)*zarf(int(.3*F),.001,.12),v*q,.35)
        if agir and v%4==3: koy(b,vur(r,80,36),(v+.5)*q,.9)
        for k in range(4 if not agir else 2): koy(b,sz(gur(.06,r),6000,12000)*zarf(int(.06*F),.001,.03),(v+k/(4 if not agir else 2))*q,.12 if k%2 else .07)
    pat=[0,0,12,0,1,0,12,13] if not agir else [0,0,0,1,0,0,6,1]
    for v in range(say*8):
        f=nota(kok+pat[v%8]+(3 if (v//16)%4==2 else 1 if (v//16)%4==3 else 0)); t=t_(q*.5); x=sum(np.sin(TAU*f*k*t+k)/k for k in range(1,16)); x=np.tanh(sz(x,f*1.5+1400*np.exp(-0*1))*2.2)*zarf(len(t),.003,.25); koy(m,x,v*q/2,.30)
    for i in range(say//2):
        for n in((kok+36,kok+37,kok+42) if i%2 else (kok+36,kok+39,kok+43)): koy(m,yay(nota(n),4*q*1.2,r,7)*np.minimum(1,t_(4*q*1.2)*3)*np.linspace(1,.0,int(4*q*1.2*F)+0)[:len(t_(4*q*1.2))],i*8*q,.11)
    if not agir:
        for i,(v,n,_) in enumerate(EZGI): koy(m,kutu(nota(n+0)*.5**0,1.2,det=r.normal(0,.01)),v*q*say*4/24,.10)
    kay(ad,yankid(b*.8+m,1.,.22),.88,True)
def m_kovala(): kovala('m_kovala',158,33,8,10)
def m_balina(): kovala('m_balina',132,28,8,11,True)
def m_boss(): kovala('m_boss',146,31,8,12,True)
def m_son(): b=ezgi(.8,.5,.0); n=len(b)/F; r=rg(14); p=sum(dsin(n,nota(k))*dmod(n,3,r,.3)*.07 for k in(40,47,52,55,59,64)); kay('m_son',yankid(b*.7+p,4,.8),.75,True)
# dongu efektleri
def l_kalp():
    b=np.zeros(int(1.0*F)); t=t_(.3)
    for a,g in((0.02,1),(.24,.7)): ek(b,np.sin(TAU*(48*t+1.6*(1-np.exp(-30*t))))*np.exp(-t*16),a,g)
    kay('l_kalp',b,.95,True)
def l_nefes(): r=rg(20); s=1.5; n=int(s*F); t=np.arange(n)/F; e=np.maximum(0,np.sin(TAU*t/s))**1.4+.75*np.maximum(0,np.sin(TAU*t/s+np.pi))**2; kay('l_nefes',(dgur(s,r,500,1500,.3)*np.maximum(0,np.sin(TAU*t/s))+dgur(s,r,900,2800,.3)*.8*np.maximum(0,-np.sin(TAU*t/s)))*e,.6,True)
def l_sel(): s=8; r=rg(21); kay('l_sel',dgur(s,r,40,5000,.55)*dmod(s,12,r,.7)+dgur(s,r,30,90,.2)*.6,.9,True)
def l_alarm(): s=2.4; n=int(s*F); t=np.arange(n)/F; f=np.where(t%1.2<.6,620,470); p=TAU*np.cumsum(f)/F; kay('l_alarm',yankid(np.tanh(np.sin(p)*2)*.6+np.sin(p*2)*.2,1.2,.5,kes=2500),.6,True)
def l_flo(): s=4; r=rg(22); x=sum(dsin(s,100*k)/k for k in(1,2,3,5,7,9,12)); kay('l_flo',x*.5+dgur(s,r,3000,9000)*.05*dmod(s,30,r,.1,3),.5,True)
def l_parazit(): s=4; r=rg(23); kay('l_parazit',dgur(s,r,300,9000)*(.3+.7*(dmod(s,50,r)>.5))+dsin(s,1200)*.1*(dmod(s,20,r)>.7),.5,True)
def l_jen(): s=3; r=rg(24); x=np.sign(dsin(s,50))*.4+dsin(s,100)*.4+dgur(s,r,60,900,.4)*.3*(.6+.4*dsin(s,12)); kay('l_jen',sz(x,1800),.6,True)
# kisa efektler
def darbe(r,f=90,d=.25,g0=300,g1=3000,gd=.05,gg=.6): n=int(d*4*F); t=np.arange(n)/F; return np.sin(TAU*(f*t+f*.02*(1-np.exp(-40*t))))*np.exp(-t/d*3)+sz(r.normal(0,1,n),g0,g1)*np.exp(-t/gd*2)*gg
def metalik(r,f,d=.8,n=9,s=1.5): t=t_(s); return sum(np.sin(TAU*f*k*t+r.uniform(0,6))*np.exp(-t/d*(1+k*.35))/(1+i*.4) for i,k in enumerate(1+np.cumsum(r.uniform(.25,1.1,n))))
def adimlar():
    for i in range(4): r=rg(30+i); kay(f'adim_karo{i}',darbe(r,105+r.uniform(-12,12),.05,900,5200,.022,.7)+np.pad(sz(gur(.05,r),2500,7000)*zarf(int(.05*F),.002,.02)*.3,(int(.045*F),10**6))[:int(.2*F)],.5)
    for i in range(3): r=rg(40+i); kay(f'adim_metal{i}',darbe(r,85,.06,600,2600,.03,.5)+metalik(r,310+i*30,.12,7,.24)*.25,.5)
    for i in range(3): r=rg(50+i); kay(f'adim_yumus{i}',sz(darbe(r,70,.06,150,900,.05,.9),900),.5)
    for i in range(3):
        r=rg(60+i); x=sz(gur(.45,r),350,2600)*zarf(int(.45*F),.01,.18)
        for _ in range(6): t=t_(.05);f=r.uniform(400,1100);ek(x,np.sin(TAU*(f*t+f*5*t*t))*np.sin(np.pi*t/.05),r.uniform(.03,.35),.5)
        kay(f'adim_su{i}',x,.6)
    for i in range(3): # palyaco ayakkabisi: gum + lastik cigligi
        r=rg(70+i); x=darbe(r,52,.16,80,700,.07,.9); t=t_(.13); f=720+i*90; ek(x,np.sin(TAU*(f*t+500*np.sin(t*24)/24))*np.sin(np.pi*t/.13)**.6,.05,.28); kay(f'adim_dev{i}',yanki(x,.8,.35),.9)
def mekanik():
    r=rg(80); x=np.zeros(int(1.5*F)); t=t_(1.2); f=190+60*np.sin(t*3)+40*np.sin(t*11); g=sz(np.sign(np.sin(TAU*np.cumsum(f)/F))*(r.random(len(t))>.3),400,2600)*np.sin(np.pi*t/1.2)**.7; ek(x,g,0,.35); ek(x,darbe(r,75,.2,200,2200),1.05,.9); kay('kapi_ac',yanki(x,1.2,.3),.8)
    x=np.zeros(int(.5*F)); [ek(x,metalik(r,420,.06,6,.15),a,.5) for a in(0,.11,.2)]; kay('kilitli',x,.6)
    x=np.sin(TAU*1180*t_(.09))*zarf(int(.09*F),.002,.08)+np.sin(TAU*1770*t_(.09))*.4*zarf(int(.09*F),.002,.05); kay('tus',x,.4)
    t=t_(.5); kay('yanlis',np.sign(np.sin(TAU*146*t))*.5*(t%.25<.18)+np.sin(TAU*155*t)*(t%.25<.18),.5)
    x=np.zeros(int(.9*F)); [ek(x,kutu(nota(n),.7),i*.09,.6) for i,n in enumerate((76,80,83,88))]; kay('dogru',yanki(x,1,.3),.6)
    x=np.zeros(int(1.2*F)); ek(x,darbe(r,60,.3,150,3000,.06),0,1); ek(x,metalik(r,180,.5,8,1.),.01,.5); kay('salter',yanki(x,2.4,.5),.95)
    t=t_(3.6); f=30+90*(1-np.exp(-t*1.2)); x=np.tanh(np.sin(TAU*np.cumsum(f)/F)*2)*.5*np.minimum(1,t*3)*np.exp(-np.maximum(0,t-2.4)*2); [ek(x,darbe(r,58-i*3,.3,200,2600,.05),a,.9) for i,a in enumerate((.3,.9,1.4,1.8))]; kay('guc_gel',yanki(x,3,.5),.95)
    t=t_(2.6); f=120*np.exp(-t*1.3)+18; x=np.tanh(np.sin(TAU*np.cumsum(f)/F)*2.5)*np.exp(-t*.8); ek(x,darbe(r,50,.4),0,1); kay('guc_git',yanki(x,3,.5),.95)
    t=t_(.32); kay('kol_at',sz(gur(.32,r),500,3500)*np.sin(np.pi*t/.32)**1.5+np.sin(TAU*(260*t+700*t*t))*.3*np.sin(np.pi*t/.32),.6)
    x=np.zeros(int(.3*F)); t=t_(.09); ek(x,np.sin(TAU*(900*t-3500*t*t))*np.exp(-t*30),0,1); ek(x,sz(gur(.1,r),300,2000)*zarf(int(.1*F),.001,.04),0,.8); kay('kol_yapis',x,.7)
    t=t_(.4); kay('kol_cek',sz(np.sign(np.sin(TAU*(95*t+60*t*t)))*.5,900)+sz(gur(.4,r),800,2500)*.25*np.linspace(1,0,len(t)),.5)
    x=np.zeros(int(1.1*F)); 
    for _ in range(46): ek(x,sz(gur(.03,r),1500,9000)*zarf(int(.03*F),.0005,.012),r.uniform(0,1),r.uniform(.2,1))
    t=t_(1.1); x+=np.sign(np.sin(TAU*100*t))*.12*(r.random(len(t))>.3); kay('elektrik',x,.75)
    kay('fener',darbe(r,1500,.008,1500,7000,.006,.8)[:int(.05*F)],.45); kay('al',np.concatenate([darbe(r,210,.05,600,4000,.03,.6)[:int(.12*F)],metalik(r,900,.12,5,.3)*.25]),.5)
    x=np.zeros(int(1.8*F)); [ek(x,kutu(nota(n),1.6),i*.1,.6) for i,n in enumerate((79,83,86,91,86.5))]; kay('gulucuk',yanki(x,2,.5),.75)
    x=np.zeros(int(.6*F)); [ek(x,sz(gur(.18,r),1200,8000)*np.hanning(int(.18*F))*r.uniform(.4,1),a) for a in(0,.13,.3)]; kay('kagit',x,.4)
    t=t_(.7); kay('maske_tak',sz(gur(.7,r),200,1600)*np.hanning(len(t))*.7+np.sin(TAU*(180*t-90*t*t))*.5*np.exp(-t*3),.6); kay('maske_cikar',sz(gur(.4,r),400,3500)*np.hanning(int(.4*F)),.5)
    x=np.zeros(int(1.9*F)); t=t_(1.4); f=230+50*np.sin(t*5)+30*np.sin(t*17); ek(x,sz(np.sign(np.sin(TAU*np.cumsum(f)/F)),300,2400)*np.sin(np.pi*t/1.4)**.5*(.6+.4*np.sin(t*60)),0,.5); [ek(x,metalik(r,150,.3,7,.5),a,.4) for a in(.1,.6,1.2)]; kay('vana',yanki(x,2.2,.5),.85)
    t=t_(2.6); x=sz(gur(2.6,r),60,500)*np.sin(np.pi*t/2.6)*.5+np.sin(TAU*62*t)*.4*np.minimum(1,t*2)*np.minimum(1,(2.6-t)*2); ek(x,metalik(r,880,.5,3,.8),0,.35); ek(x,darbe(r,60,.2),2.35,.8); kay('asansor',yanki(x,1.2,.25),.8)
    x=np.zeros(int(2.4*F)); [ek(x,darbe(r,48,.35,80,1400,.1),a,1) for a in(0,1.7)]; t=t_(1.7); ek(x,sz(np.sign(np.sin(TAU*np.cumsum(70+25*np.sin(t*4))/F)),100,900)*.4*np.minimum(1,t*4),0); kay('disler',yanki(x,3,.6),.95)
    x=np.zeros(int(.5*F)); [ek(x,sz(gur(.4,r),700,6000)*zarf(int(.4*F),.004,.15),0,.8)]; t=t_(.3); ek(x,np.sin(TAU*(700*t+900*t*t))*np.exp(-t*12),0,.3); kay('mum',x,.5)
    for i in range(3): x=np.zeros(int(.7*F)); [ek(x,sz(darbe(r,240+r.uniform(-60,90),.03,500,3000,.015,.6),2600),r.uniform(0,.45),r.uniform(.3,1)) for _ in range(6)]; kay(f'manken{i}',yanki(x,.7,.25),.7)
    for i in range(4): x=np.zeros(int(.75*F)); t=t_(.5); f=nota((72,76,79,84)[i]); v=f*(1+.02*np.sin(TAU*9*t)); p=TAU*np.cumsum(v)/F; x[:len(t)]=(sz(np.sign(np.sin(p))*.5+np.sin(p),500,2400)*1.2+np.sin(p)*.4)*np.minimum(1,t*30)*np.minimum(1,(.5-t)*9); kay(f'nota{i}',yanki(x,.9,.25),.7)
def heceli(r,f0,n,hiz,sert=.5,inis=1.,s=.13,fm=(700,1250,2700)):   # gulme sesi: ha-ha-ha
    b=np.zeros(int((n*hiz+.6)*F)); 
    for i in range(n):
        d=s*r.uniform(.8,1.2); t=t_(d); f=f0*(inis**i)*(1+.35*np.exp(-t*18))*(1+.03*np.sin(TAU*30*t)); p=TAU*np.cumsum(f*(1+sert*.05*r.normal(0,1,len(t)).cumsum()/60))/F; k=np.sign(np.sin(p))*.4+np.sin(p)*.2+(p%TAU/np.pi-1)*.6; x=sum(sz(k,q*.86,q*1.16)*g for q,g in zip(fm,(1,.8,.4)))+sz(r.normal(0,1,len(t)),1200,4200)*.22; e=np.sin(np.pi*np.minimum(1,t/d))**.6; ek(b,np.tanh(x*e*(1+sert*3)),i*hiz*r.uniform(.93,1.07),1-.4*i/n)
        ek(b,sz(gur(.05,r),900,3500)*np.hanning(int(.05*F)),max(0,i*hiz-.04),.10)
    return b
def yaratik():
    for i in range(3): r=rg(90+i); kay(f'kikir{i}',yanki(heceli(r,620+i*90,5+i,.095,.1,.985,.07,(1100,2300,3600)),.9,.3),.6)
    r=rg(95); kay('gidik_gul0',yanki(heceli(r,175,7,.19,.8,.965)+.6*np.pad(heceli(rg(95),88,7,.19,.9,.965,.15,(420,900,2100)),(0,20))[:int((7*.19+.6)*F)],2.2,.45),.9); r=rg(96); kay('gidik_gul1',yanki(heceli(r,240,11,.13,.9,1.015,.1),2.2,.45),.9)
    def ciglik(f0,f1,s,r,sert,fm): t=t_(s); f=f0+(f1-f0)*np.minimum(1,t*5)*(1-.35*t/s); f=f*(1+.05*np.sin(TAU*27*t)+.03*sz(r.normal(0,1,len(t)),60)*8); p=TAU*np.cumsum(f)/F; k=(p%TAU/np.pi-1)+.6*((p*.5)%TAU/np.pi-1)+.7*((p*.503)%TAU/np.pi-1); x=sum(sz(k,q*.8,q*1.25)*g for q,g in zip(fm,(1,.9,.6)))+sz(r.normal(0,1,len(t)),800,6500)*.45; return np.tanh(x*sert)*np.minimum(1,t*22)*np.minimum(1,(s-t)*3)
    r=rg(100); kay('gidik_ciglik',yanki(ciglik(240,560,1.5,r,3,(850,1700,3200)),2,.35),.98); r=rg(101); t=t_(2.2); x=ciglik(52,64,2.2,r,2,(260,700,1500))*(.6+.4*np.sin(TAU*23*t)); kay('gidik_hirilti',yanki(x,1.4,.35),.8)
    r=rg(102); t=t_(4.5); f=62+22*np.sin(TAU*t/4.5*1.5)-10*t/4.5; p=TAU*np.cumsum(f)/F; x=sum(np.sin(p*k)/k**.8 for k in(1,2,3,4,5,7)); x=sz(x,520)*np.sin(np.pi*t/4.5)**.7+np.sin(TAU*np.cumsum(f*4.03)/F)*.12*np.sin(np.pi*t/4.5)**2; kay('balina_inle',yanki(x,4,.8,kes=1200),.9)
    r=rg(103); x=ciglik(70,120,2.8,r,4,(300,820,1700)); x+=.7*ciglik(41,58,2.8,r,3,(160,420,900)); kay('balina_kukre',yanki(x,3,.5),.98); r=rg(104); kay('teb_ciglik',yanki(ciglik(330,300,2.2,r,5,(1200,2400,3900))*np.sign(np.sin(TAU*47*t_(2.2)))+.3*np.sin(TAU*880*t_(2.2))*np.linspace(1,0,int(2.2*F)),2.5,.5),.95)
    r=rg(105); kay('cam_darbe',yanki(darbe(r,44,.5,60,600,.12,.6)+np.pad(metalik(r,260,.35,9,1.2)*.12,(0,int(2*F)))[:int(2*F)],3,.6),.98)
    x=np.zeros(int(1.3*F)); 
    for _ in range(26): a=abs(r.normal(0,.3)); ek(x,sz(gur(.03,r),2500,11000)*zarf(int(.03*F),.0005,.01),a,r.uniform(.2,1)); ek(x,metalik(r,r.uniform(1800,4200),.05,4,.12),a,.12)
    kay('cam_catlak',yanki(x,1.6,.4),.85); x=np.zeros(int(3*F)); ek(x,darbe(r,40,.7,60,2500,.4,1.2),0,1)
    for _ in range(170): a=abs(r.normal(0,.55)); ek(x,metalik(r,r.uniform(1500,5200),.09,4,.25),a,r.uniform(.05,.35))
    kay('cam_kir',yanki(x,3,.5),.98)
    for i in range(3): # irkilme vurusu
        r=rg(110+i); s=2.4; t=t_(s); x=sum(yay(nota(n)*(1+r.normal(0,.01)),s,r,9) for n in((74,75,80,81,86),(69,70,75,82,83),(77,78,84,85,90))[i])*np.exp(-t*2.1)*.35+np.pad(vur(r,120,34,.6),(0,int(s*F)))[:int(s*F)]*1.3; kay(f'irkil{i}',yanki(x,2.6,.5),.98)
    t=t_(1.6); r=rg(115); kay('fisilti',yanki(sz(gur(1.6,r),1800,6500)*np.abs(np.sin(TAU*2.9*t))**2*np.sin(np.pi*t/1.6),1.6,.7),.4); t=t_(.45); p=TAU*np.cumsum(np.where(t<.2,392,262))/F; kay('korna',yanki(sz(np.sign(np.sin(p)),500,2600)*np.where((t%.225)<.17,1,0),1,.3),.6)
    t=t_(2.2); r=rg(116); kay('kablo',yanki(sz(np.sign(np.sin(TAU*np.cumsum(60+30*np.sin(t*7)+20*np.sin(t*19))/F))*(r.random(len(t))>.4),200,2200)*np.sin(np.pi*t/2.2),1.8,.5),.6); r=rg(117); x=np.zeros(int(1.2*F)); [ek(x,sz(gur(.09,r),900,4500)*np.hanning(int(.09*F)),i*.13+r.uniform(0,.02),.8) for i in range(8)]; kay('boya',x,.3)
    t=t_(1.8); kay('gerilme',sz(gur(1.8,rg(118)),200,900)*np.linspace(0,1,len(t))**2+np.sin(TAU*np.cumsum(90+260*(t/1.8)**2)/F)*.4*(t/1.8),.6)
def wav_oku(y):
    w=wave.open(y); f=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768; return resample(x,int(len(x)*F/f))
def kaydir(x,o): return np.interp(np.arange(0,len(x),o),np.arange(len(x)),x)   # hiz+perde
def konus(a):
    ad,(k,m)=a; y=f'{T}/{ad}_h.wav'; v,hz,p=dict(T=('tr+f2',128,38),G=('tr+m3',150,62),D=('tr+f3',125,58),K=('tr+m4' if ad in('k1','k3','k4') else 'tr+f4',138,45))[k]
    subprocess.check_call(['espeak-ng','-v',v,'-s',str(hz),'-p',str(p),'-g','4','-w',y,m]); x=wav_oku(y); os.remove(y); i=np.where(np.abs(x)>.01)[0]; x=x[max(0,i[0]-400):i[-1]+900]; r=rg(len(m)); t=np.arange(len(x))/F
    if k=='T':
        a_=kaydir(x,.92); n=len(a_); t=np.arange(n)/F; b_=np.interp(np.arange(n)+90*np.sin(TAU*.7*t)+500,np.arange(n),a_); c=np.interp(np.arange(n)+140*np.sin(TAU*.43*t+2)+1100,np.arange(n),a_); s=a_*.8+b_*.5+c*.4+a_*np.sin(TAU*62*t)*.35; al=resample(kaydir(x,.92*.5),n)*0 ; f=np.interp(np.arange(n)*1.,np.arange(n),a_); s+=sz(a_*np.sign(np.sin(TAU*110*t)),1200)*.22; z=yanki(sz(s,170,7000),2.0,.38); g=np.clip((r.random(len(z)//2000+2)>.985).repeat(2000)[:len(z)],0,1); z=np.where(g>0,np.roll(z,700)*.8,z)
    elif k=='G': a_=kaydir(x,.80); t=np.arange(len(a_))/F; a_=np.interp(np.arange(len(a_))+60*np.sin(TAU*6.3*t),np.arange(len(a_)),a_); z=yanki(np.tanh((a_+.6*a_*np.sin(TAU*44*t)+.35*sz(np.abs(a_),500)*r.normal(0,1,len(a_)))*3.2),1.8,.4)
    elif k=='D': a_=kaydir(x,1.05); z=yanki(sz(a_+.12*sz(r.normal(0,1,len(a_)),2500,6000)*np.sqrt(np.abs(sz(np.abs(a_),30))),300,4200),2.4,.5)
    else: z=np.interp(np.arange(len(x))+70*np.sin(TAU*.9*t)+16*np.sin(TAU*7*t),np.arange(len(x)),x); z=np.concatenate([np.zeros(9000),z,np.zeros(9000)]); z=np.tanh(sz(z,320,3300)*3)+sz(r.normal(0,1,len(z)),900,5000)*.022+(r.random(len(z))>.9997)*.15; z[:1500]+=darbe(r,300,.02,500,3000,.01)[:1500]*.6 if len(darbe(r,300,.02))>=1500 else 0
    kay(ad,z,.92 if k!='K' else .8,br='64k'); return ad,round(len(z)/F-(1.2 if k in 'TGD' else 0),2)
IS=[m_menu,m_kutu,m_bozuk,m_atolye,m_avm,m_su,m_cek,m_gerilim,m_kovala,m_balina,m_boss,m_son,l_kalp,l_nefes,l_sel,l_alarm,l_flo,l_parazit,l_jen,adimlar,mekanik,yaratik]
def yap(i): IS[i](); return IS[i].__name__
if __name__=='__main__':
    os.makedirs(CIK,exist_ok=True);os.makedirs(T,exist_ok=True); sec=sys.argv[3:]; R=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'replik.json')))
    with ProcessPoolExecutor(4) as e:
        q=[e.submit(yap,i) for i,f in enumerate(IS) if not sec or f.__name__ in sec]; s=dict(e.map(konus,R.items())) if not sec or 'konus' in sec else None; [x.result() for x in q]
    if s: json.dump({k:dict(k=R[k][0],m=R[k][1],s=v) for k,v in s.items()},open(f'{CIK}/replik.json','w'),ensure_ascii=False)
    ad=sorted(f[:-4] for f in os.listdir(CIK) if f.endswith('.mp3')); json.dump(ad,open(f'{CIK}/liste.json','w')); print(len(ad),'ses')

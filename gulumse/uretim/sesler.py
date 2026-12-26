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
def yay(f,s,r,hiz=5.): t=t_(s); v=f*(1+.006*np.sin(TAU*hiz*t+r.uniform(0,6))); p=TAU*np.cumsum(v)/F; x=sum(np.sin(p*k)*(1/k)*(1 if k%2 else .8) for k in range(1,14)); return sz(x,250,4200)
def vur(r,a=70,b=42,d=.35): t=t_(d*2); return np.sin(TAU*(b*t+(a-b)/22*(1-np.exp(-22*t))))*np.exp(-t/d*3)+sz(r.normal(0,1,len(t)),1800)*np.exp(-t*60)*.35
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
    for i in range(3): r=rg(90+i); kay(f'cocuk_gul{i}',yanki(heceli(r,620+i*90,5+i,.095,.1,.985,.07,(1100,2300,3600)),.9,.3),.6)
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
# ---------- 2. surum: yeni yaratiklar, esyalar, yer sesleri
def ses(f,s,r,sert,fm,v=.03,boz=.05): # girtlak: testere + formant
    t=t_(s); f=np.broadcast_to(f,t.shape)*(1+v*np.sin(TAU*5.5*t)+boz*sz(r.normal(0,1,len(t)),40)*9); p=TAU*np.cumsum(f)/F; k=(p%TAU/np.pi-1)+.35*((p*.5)%TAU/np.pi-1); return np.tanh((sum(sz(k,q*.84,q*1.19)*g for q,g in zip(fm,(1,.9,.55)))+sz(r.normal(0,1,len(t)),1000,6500)*.12)*sert)
def ak(f,s,r): t=t_(s); return sum(sz((TAU*np.cumsum(f*q*(1+.004*np.sin(TAU*6*t)))/F%TAU/np.pi-1),260,4200) for q in(1,1.006,.5))/3   # akordeon dili
def yeni_yaratik():
    # HARROWQUIN: korukten gelen kikirti, iki agizli kahkaha, acilan dikis
    for i,(f0,n,h,ss) in enumerate(((150,8,.165,.970),(230,13,.115,1.012),(118,5,.26,.95))):
        r=rg(200+i); x=heceli(r,f0,n,h,.7,ss,.12,(620,1150,2600)); y=heceli(rg(205+i),f0*2.98,n,h,.2,ss,.08,(1100,2500,3700)); x[:len(y)]+=y[:len(x)]*.35; t=t_(len(x)/F); x+=ak(nota(50+i*3)*(1+.02*np.sin(TAU*t/h*1.)),len(x)/F,r)[:len(x)]*(.5+.5*np.sin(TAU*t/h))**2*.35; kay(f'harrow_gul{i}',yanki(x,2.4,.45),.92)
    r=rg(210); t=t_(1.7); f=210+430*np.minimum(1,t*4)-120*(t/1.7)**2; x=ses(f,1.7,r,3.5,(850,1650,3100),.05,.08)+.6*ses(f*1.498,1.7,rg(211),3,(1200,2500,3800),.05,.08)+.5*ses(f*.5,1.7,rg(212),3,(500,900,2300)); kay('harrow_ciglik',yanki(x*np.minimum(1,t*25)*np.minimum(1,(1.7-t)*4),2.4,.4),.98)
    r=rg(213); t=t_(1.5); x=sz(r.normal(0,1,len(t)),1400,8000)*(.4+.6*(np.sin(TAU*(26*t+16*t*t))>0))*np.minimum(1,t*9)*np.minimum(1,(1.5-t)*5)*.6; ek(x,sz(gur(.5,r),200,2400)*zarf(int(.5*F),.01,.2),.95,1.2); x+=ses(70+20*t,1.5,r,2,(260,700,1500))*.35*np.minimum(1,t); kay('harrow_yaril',yanki(x,1.5,.35),.9)
    r=rg(214); t=t_(2.4); x=ak(nota(38)*(1+.10*np.sin(TAU*.42*t)),2.4,r)*np.sin(np.pi*t/2.4)+ak(nota(39)*(1+.07*np.sin(TAU*.42*t+.4)),2.4,r)*np.sin(np.pi*t/2.4)+sz(r.normal(0,1,len(t)),300,1400)*.35*np.abs(np.sin(TAU*.42*t)); kay('harrow_koruk',yanki(x,1.8,.4),.8)
    for i in range(3):
        r=rg(216+i); x=np.zeros(int(.9*F)); 
        for k in range(5): t=t_(.5); ek(x,sum(np.sin(TAU*f*t)*np.exp(-t*(9+j*5))/(j+1) for j,f in enumerate((2100*r.uniform(.9,1.1),3340,5120,7300))),k*.055+r.uniform(0,.02),r.uniform(.2,.7))
        kay(f'cingirak{i}',yanki(x,.9,.25),.5)
    # MIRTHLING
    for i in range(4): r=rg(220+i); t=t_(.42); f=(620,740,560,880)[i]*(1+.35*np.sin(np.pi*t/.42))*(1+.05*np.sin(TAU*24*t)); x=ses(f,.42,r,1.2,(1300,2700,4200),.02,.02)*np.sin(np.pi*t/.42)**.6; kay(f'mirth{i}',yanki(x,.8,.25),.55)
    r=rg(226); x=np.zeros(int(1.5*F)); [ek(x,metalik(r,1500+i*20,.012,4,.05),i*.045*(1-i*.004),.7) for i in range(30)]; kay('kurma',x,.55)
    r=rg(227); x=np.zeros(int(2.4*F)); [ek(x,metalik(r,900,.010,4,.04),i*.09*(1+i*.02),.6) for i in range(20)]; kay('kurma_bosal',x,.45)
    # POISED: topuk, porselen, ayna
    for i in range(3): r=rg(230+i); x=np.zeros(int(.5*F)); ek(x,darbe(r,1900+i*160,.012,1800,8000,.007,.7),0,.9); ek(x,darbe(r,620,.03,500,3000,.012,.5),.052,.5); kay(f'topuk{i}',yanki(x,1.2,.35),.6)
    r=rg(234); x=np.zeros(int(1.6*F)); [ek(x,metalik(r,r.uniform(2300,5200),.12,5,.4),abs(r.normal(0,.2)),r.uniform(.1,.6)) for _ in range(34)]; ek(x,darbe(r,70,.15,300,3000,.05),0,.6); kay('ayna_kir',yanki(x,2,.4),.9)
    r=rg(235); t=t_(1.8); x=sum(np.sin(TAU*f*t+r.uniform(0,6))*np.sin(np.pi*t/1.8)**2*g for f,g in((1760,.4),(1865,.35),(2637,.25),(3520,.12)))+sz(r.normal(0,1,len(t)),5000,11000)*.05*np.sin(np.pi*t/1.8); kay('ayna_fisilti',yanki(x,2.4,.6),.5)
    # TALLOW: opera, damla, alev
    def opera(L,s,r,g=1.): t=t_(s); f=np.interp(t,[a for a,_ in L],[nota(n) for _,n in L]); f=sz(f-f[0],14)+f[0]; return ses(f*(1+.032*np.sin(TAU*6.1*t)*np.minimum(1,t*2)),s,r,1.3,(820,1250,2900),.0,.006)*np.minimum(1,t*6)*np.minimum(1,(s-t)*5)*g
    r=rg(240); kay('tallow_sarki',yanki(opera([(0,69),(.5,69),(.6,76),(1.5,76),(1.6,74),(2.1,72),(2.2,71),(3.2,71)],3.2,r),3.4,.6),.8); r=rg(241); t=t_(1.9); kay('tallow_ciglik',yanki(np.tanh((opera([(0,76),(.25,88),(1.2,89),(1.9,78)],1.9,r)+.5*opera([(0,75),(.25,87),(1.2,87),(1.9,70)],1.9,rg(242)))*3),2.8,.5),.96)
    r=rg(243); x=np.zeros(int(2.2*F)); [ek(x,sz(darbe(r,180+r.uniform(-60,90),.05,200,1400,.03,.8),1500),r.uniform(0,1.8),r.uniform(.2,.8)) for _ in range(12)]; kay('mum_damla',yanki(x,1.2,.3),.5)
    # BRINEMAW
    r=rg(250); t=t_(5.); f=58+26*np.sin(TAU*t/5*1.3)-8*t/5; p=TAU*np.cumsum(f)/F; x=sum(np.sin(p*k)/k**.75 for k in(1,2,3,4,5,7)); x=sz(x,560)*np.sin(np.pi*t/5)**.7+ak(f*2.99,5.,r)*.16*np.sin(np.pi*t/5)**2+np.sin(TAU*np.cumsum(f*6.02)/F)*.07*np.sin(np.pi*t/5)**2; kay('brine_inle',yanki(x,4.5,.8,kes=1300),.9)
    r=rg(251); t=t_(3.); x=ses(76+34*np.minimum(1,t*3)-20*t/3,3.,r,4,(280,760,1650),.02,.09)+.8*ses(39+16*np.minimum(1,t*3),3.,rg(252),3,(150,400,900),.02,.09); [ek(x,ses(f,2.4,rg(255+i),1.5,(600,1100,2500))*np.sin(np.pi*t_(2.4)/2.4),.3,.10) for i,f in enumerate((210,247,311,392))]; kay('brine_kukre',yanki(x*np.minimum(1,t*12)*np.minimum(1,(3-t)*2.5),3.4,.5),.98)
    r=rg(259); x=np.zeros(int(2.6*F)); [ek(x,darbe(r,46,.4,60,900,.16,1.1),a,1) for a in(0,1.5)]; ek(x,sz(gur(1.4,r),100,900)*np.hanning(int(1.4*F)),.2,.4); kay('brine_adim',yanki(x[:int(1.2*F)],2,.5),.95)
    r=rg(260); t=t_(2.); x=np.sin(TAU*74*t)*.5+np.sin(TAU*148.6*t)*.4+np.sin(TAU*222*t)*.3+sz(np.sign(np.sin(TAU*74*t)),900)*.4; kay('sis_duduk',yanki(x*np.minimum(1,t*8)*np.minimum(1,(2-t)*3),4,.7),.9)
    # SOLACE
    r=rg(265); t=t_(2.4); x=ses(420*(1+.18*np.sign(np.sin(TAU*13*t))),2.4,r,4,(1100,2300,3900))*np.sign(np.sin(TAU*41*t))+sum(np.sin(TAU*f*t) for f in(880,932,1318))*.18*np.linspace(1,0,len(t)); kay('solace_ciglik',yanki(x*np.minimum(1,(2.4-t)*3),2.6,.5),.96)
    r=rg(266); x=np.zeros(int(1.4*F)); [ek(x,darbe(r,300+i*26,.03,500,3500,.02,.6),i*.12,.7) for i in range(6)]; t=t_(1.4); x+=sz(np.sign(np.sin(TAU*np.cumsum(80+30*t)/F)),200,1300)*.25*np.sin(np.pi*t/1.4); kay('solace_yaprak',yanki(x,1.6,.4),.85)
    r=rg(267); x=darbe(r,38,.7,60,2200,.2,1.1); ek(x,metalik(r,190,.6,8,1.4),.01,.35); kay('el_vur',yanki(x,2.6,.5),.98); r=rg(268); x=np.zeros(int(.8*F)); [ek(x,sz(darbe(r,420+r.uniform(-90,90),.02,600,3000,.01,.6),3200),r.uniform(0,.5),r.uniform(.3,1)) for _ in range(9)]; kay('el_tikir',yanki(x,.9,.3),.7)
    r=rg(269); t=t_(1.2); kay('ip_kop',yanki(np.sin(TAU*(310*t+900*np.exp(-t*20)/20))*np.exp(-t*6)*.7+sz(gur(1.2,r),1500,7000)*np.exp(-t*30),1.8,.5),.85)
def yeni_esya():
    r=rg(300); x=np.zeros(int(1.3*F)); [ek(x,metalik(r,2500+i*300,.10,4,.4),a,g) for i,(a,g) in enumerate(((0,.8),(.09,.5),(.16,.35),(.5,.3)))]; kay('jeton',x,.5)
    x=np.zeros(int(2.*F)); t=t_(1.1); ek(x,sz(np.sign(np.sin(TAU*58*t)),500)*.35*np.minimum(1,t*9)*np.minimum(1,(1.1-t)*9),0); ek(x,darbe(r,120,.09,300,2600,.04),1.15,1); ek(x,metalik(r,520,.10,6,.4),1.16,.6); ek(x,darbe(r,150,.06,300,2600,.03),1.36,.5); kay('otomat',yanki(x,.9,.2),.75)
    x=np.zeros(int(1.7*F)); ek(x,darbe(r,1300,.012,1500,8000,.01),0,.9); ek(x,sz(gur(.7,r),3000,11000)*zarf(int(.7*F),.01,.4),.05,.45); [ek(x,np.sin(TAU*(190*t_(.12)+500*t_(.12)**2))*np.hanning(int(.12*F)),.75+i*.26,.5) for i in range(3)]; kay('ic',x,.6)
    x=np.zeros(int(1.2*F)); [ek(x,sz(gur(.3,r),900,6000)*np.hanning(int(.3*F)),a,g) for a,g in((0,.5),(.35,.7),(.75,.4))]; kay('sargi',x,.45)
    x=np.zeros(int(1.8*F)); ek(x,darbe(r,800,.012,1200,9000,.012),0,1); t=t_(1.5); ek(x,np.sin(TAU*(2400*t+2600*(t-(1-np.exp(-t*2))/2)))*np.minimum(1,t*4)*.16,.15); ek(x,sz(gur(.12,r),2000,9000)*zarf(int(.12*F),.001,.05),0,.8); kay('flas',x,.7)
    x=np.zeros(int(3.*F)); t=t_(1.05); z=(np.sin(TAU*1040*t)+np.sin(TAU*1310*t)*.8+np.sin(TAU*2630*t)*.3)*(.55+.45*np.sign(np.sin(TAU*21*t)))*np.minimum(1,t*30)*np.exp(-np.maximum(0,t-.95)*30); ek(x,z,0,.5); ek(x,z,1.35,.5); kay('telefon',yanki(x,1.6,.35),.7)
    t=t_(2.); kay('hat',(np.sin(TAU*350*t)+np.sin(TAU*440*t))*.4,.25)
    x=np.zeros(int(.5*F)); [ek(x,metalik(r,700+i*70,.05,5,.14),i*.045,.7) for i in range(3)]; ek(x,darbe(r,130,.06,300,2500,.03),.12,.8); kay('kol_indir',yanki(x,.9,.25),.75)
    x=np.zeros(int(.8*F)); [ek(x,darbe(r,240+30*i,.03,500,3500,.015,.7),i*.09,.7) for i in range(3)]; kay('dondur',x,.55)
    t=t_(.6); kay('takma',np.concatenate([darbe(r,170,.05,500,4000,.03,.8)[:int(.16*F)],metalik(r,1200,.09,5,.35)*.35]),.7)
    x=np.zeros(int(1.4*F)); [ek(x,kutu(nota(n),.8),i*.07,.5) for i,n in enumerate((74,77,81,86))]; kay('ani',yanki(x,3,.8),.6)
    x=np.zeros(int(1.6*F)); ek(x,vur(r,90,40,.4),0,1); [ek(x,yay(nota(n),1.4,r,6)*np.exp(-t_(1.4)*2.4),.02,.16) for n in(50,56,62,69)]; kay('kart',yanki(x,3,.6),.9)
    x=np.zeros(int(5.*F)); [ek(x,metalik(r,r.uniform(100,115),2.6,7,4.5),0,.5)]; ek(x,sum(np.sin(TAU*f*t_(4.8))*np.exp(-t_(4.8)*d) for f,d in((110,.7),(220.6,.9),(262,1.2),(331,1.5),(441,2.2))),0,.5); kay('can',yanki(x,4,.6),.9)
    x=np.zeros(int(4.*F)); 
    for _ in range(420): ek(x,sz(gur(.03,r),700,5200)*zarf(int(.03*F),.001,.008),r.beta(1.6,2.2)*3.8,r.uniform(.1,.6))
    kay('alkis',yanki(x,2.2,.5),.7)
    x=np.zeros(int(2.4*F)); t=t_(2.2); ek(x,sz(np.sign(np.sin(TAU*np.cumsum(44+30*np.sin(t*2)+8*np.sin(t*23))/F)),90,1100)*np.sin(np.pi*t/2.2)**.5,0,.6); kay('metal_inle',yanki(x,3,.6),.8)
    x=np.zeros(int(2.*F)); t=t_(1.8); f=300+90*np.sin(t*4)+60*np.sin(t*13); ek(x,sz((TAU*np.cumsum(f)/F%TAU/np.pi-1)*(r.random(len(t))>.45),500,3200)*np.sin(np.pi*t/1.8),0,.6); kay('kapi_gicir',yanki(x,1.8,.4),.6)
    x=np.zeros(int(2.4*F)); ek(x,darbe(r,34,1.1,40,900,.5,1.2)[:int(2.3*F)],0,1); kay('gok',yanki(sz(x,1100),4,.8,kes=900),.9)
    for i in range(3): x=np.zeros(int(.6*F)); t=t_(.05); f=r.uniform(900,1500); ek(x,np.sin(TAU*(f*t+f*4*t*t))*np.exp(-t*50),0,1); kay(f'damla{i}',yanki(x,1.6,.6),.4)
    q=lambda L,d,du=.5:np.concatenate([np.where((nota(n)*t_(d))%1<du,1.,-1.)*np.exp(-t_(d)*9) for n in L]); kay('at_al',q((76,83),.06),.35); kay('at_don',q((60,),.03),.2); kay('at_ol',q((64,62,59,55,50),.09,.25),.4); kay('at_kazan',q((72,76,79,84,79,84,88),.08),.4)
    x=np.zeros(int(.9*F)); [ek(x,darbe(r,90,.05,300,3000,.02,.6),i*.17,.6) for i in range(4)]; ek(x,metalik(r,330,.2,6,.6),.5,.4); kay('pres',yanki(x,1,.3),.85)
    x=np.zeros(int(2.2*F)); ek(x,darbe(r,70,.3,200,4000,.09,1.),0,1); [ek(x,metalik(r,r.uniform(300,1600),.12,5,.4),abs(r.normal(0,.35)),r.uniform(.1,.5)) for _ in range(26)]; kay('devril',yanki(x,1.8,.4),.95)
    # donguler
    s=6; r=rg(330); kay('l_yagmur',dgur(s,r,300,9000,.35)*dmod(s,9,r,.75)*.6+dgur(s,r,60,300,.6)*.3,.5,True)
    s=3; r=rg(331); x=dgur(s,r,60,700,.5)*.35*(.7+.3*dsin(s,8))+dsin(s,58)*.4; b=np.zeros(int(s*F)); [ek(b,metalik(r,420,.03,5,.09),i*.25,.35) for i in range(12)]; kay('l_bant',x+b,.6,True)
    s=4; r=rg(332); kay('l_isin',(dsin(s,220)*.3+dsin(s,331)*.2+dsin(s,440.5)*.12)*dmod(s,5,r,.6)+dgur(s,r,4000,11000)*.03,.4,True)
    s=5; r=rg(333); kay('l_kalabalik',sum(ses(r.uniform(95,230)*(1+.12*dmod(s,9,r)),s,rg(340+i),1.,(r.uniform(400,700),r.uniform(1000,1600),2500))*(dmod(s,14,r)>.45) for i in range(9))*.4,.5,True)
    s=2; r=rg(334); b=np.zeros(int(s*F)); [ek(b,darbe(r,1500 if i%2 else 1200,.008,1200,6000,.006,.8),i*.5,.7) for i in range(4)]; kay('l_saat',b,.6,True)
    s=4; r=rg(335); kay('l_alev',dgur(s,r,80,900,.6)*.4*dmod(s,30,r,.4)+dgur(s,r,1500,8000)*.12*(dmod(s,60,r)>.75),.5,True)
    s=5; r=rg(336); kay('l_solace',(dsin(s,55)*.4+dsin(s,82.4)*.3+dsin(s,110.2)*.2)*dmod(s,4,r,.5)+dgur(s,r,900,3200,.3)*.07*dmod(s,16,r),.6,True)
IS=[l_kalp,l_nefes,l_sel,l_alarm,l_flo,l_parazit,l_jen,adimlar,mekanik,yaratik,yeni_yaratik,yeni_esya]
def yap(i): IS[i](); return IS[i].__name__
if __name__=='__main__':
    os.makedirs(CIK,exist_ok=True);os.makedirs(T,exist_ok=True); sec=sys.argv[3:]
    with ProcessPoolExecutor(3) as e: list(e.map(yap,[i for i,f in enumerate(IS) if not sec or f.__name__ in sec]))
    ad=sorted(f[:-4] for f in os.listdir(CIK) if f.endswith('.mp3')); json.dump(ad,open(f'{CIK}/liste.json','w')); print(len(ad),'ses')

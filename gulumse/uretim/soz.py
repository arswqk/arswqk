"""Konusmalar: espeak-ng ile okunur, her kisi icin ayri islenir. Kullanim: python soz.py ses/soz gecici [dil ...]
Cikti: <dil>.mp3 (parcalar art arda) + <dil>.json {ad:[bas,son,saniye]}"""
import sys,os,re,json,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
from concurrent.futures import ProcessPoolExecutor
F=32000; TAU=2*np.pi; CIK,T=sys.argv[1:3]; B=os.path.dirname(os.path.abspath(__file__))
SES={'tr':'tr','en':'en-gb','es':'es','pt':'pt-br','fr':'fr-fr','de':'de','ru':'ru','ar':'ar'}
# adlarin okunusu
AD={'tr':{'HARROWQUIN':'Herokuin','SOLACE':'Solıs','INKY':'İnki','JOY':'Coy','GRACE':'Greys','SURPRISE':'Sörprayz','SORROW':'Sorov','Ines':'İnes','Ambrose Merrow':'Embroz Merov','Mirthling':'Mörtling','Felix':'Feliks','Sabine':'Sabin','Tobin':'Tobin'},
 'ru':{'HARROWQUIN':'Харроуквин','SOLACE':'Солас','INKY':'Инки','JOY':'Джой','GRACE':'Грэйс','SURPRISE':'Сюрпрайз','SORROW':'Сорроу'},
 'ar':{'HARROWQUIN':'هاروكوين','SOLACE':'سولاس','INKY':'إنكي','JOY':'جوي','GRACE':'غريس','SURPRISE':'سوربرايز','SORROW':'سورو'}}
KISI={'s':('f4',74,132),'h':('m3',66,150),'w':('f5',30,104),'o':('f2',88,128),'i':('f3',56,138),'b':('m7',48,150)}
BANT={'k1':('m1',34,132),'k2':('m1',34,136),'k3':('m1',34,132),'k4':('m1',36,128),'k5':('m1',32,122),'k6':('m1',32,124),'k7':('m1',28,114),'k8':('f2',84,138),'k8a':('f2',84,136),'k8b':('f2',84,138)}
sz=lambda x,a,b=None,tip=None,n=2:sosfilt(butter(n,[a,b] if b else a,tip or('band' if b else 'low'),fs=F,output='sos'),x)
nota=lambda n:440*2**((n-69)/12)
def oku(m,dil,ses,perde,hiz,ad):
    for a,b in AD.get(dil,{}).items(): m=m.replace(a,b)
    m=re.sub(r'\b[A-Z]{4,}\b',lambda g:g[0].capitalize(),m).replace('«','').replace('»','').replace('„','').replace('“','').replace('"','')
    y=f'{T}/{dil}_{ad}.wav'; subprocess.run(['espeak-ng','-v',f'{SES[dil]}+{ses}','-p',str(perde),'-s',str(hiz),'-g','2','-w',y,'--stdin'],input=m.encode(),check=True)
    f,x=wavfile.read(y); os.remove(y); x=resample_poly(x/32768.,F//50,f//50); i=np.flatnonzero(np.abs(x)>.008); return x[max(0,i[0]-600):i[-1]+1500]
def egri(x,v): # v(t): okuma hizi
    t=np.cumsum(v); t=t[t<len(x)-2]; return np.interp(t,np.arange(len(x)),x)
def yanki(x,s,ka,kes,r): n=int(s*F); h=sz(r.normal(0,1,n)*np.exp(-np.arange(n)/F/s*6),kes); h[:300]*=.2; h/=np.sqrt((h**2).sum()); y=fftconvolve(x,h)*ka; y[:len(x)]+=x; return y
def zarfla(x,h=35): return np.maximum(0,sosfiltfilt(butter(2,h,fs=F,output='sos'),np.abs(x)))
SINIR=np.geomspace(110,9000,27)
def vokoder(x,tas,r):
    y=np.zeros(len(x)); tas=tas+r.normal(0,.10,len(x))
    for a,b in zip(SINIR[:-1],SINIR[1:]):
        c=sz(tas,a,b,n=3); c/=np.sqrt((c**2).mean())+1e-9; y+=c*zarfla(sz(x,a,b,n=3))
    return y
def testere(f,n,faz=0.): p=faz+TAU*np.cumsum(np.broadcast_to(f,(n,)))/F; return sum(np.sin(p*k)/k**.75 for k in range(1,int(min(40,7000/np.max(f)))))
def solace(x,r,k): # Ines'in sesi + icinden gelen koro
    x=np.concatenate([x,np.zeros(int(.15*F))]); n=len(x); t=np.arange(n)/F; akor=[(50,57,62,65),(48,55,60,64),(55,58,62,67),(57,61,64,69)][k%4]; tas=sum(testere(nota(a)*(1+.004*np.sin(TAU*(4+r.random())*t+r.random()*6))*(1+r.uniform(-.004,.004)),n,r.random()*6) for a in akor)
    v=vokoder(x,tas,r); v/=np.abs(v).max(); g=x/np.abs(x).max(); d=np.concatenate([np.zeros(int(.021*F)),g])[:n]; y=.62*g+.22*d+.75*v; return yanki(y,2.2,.32,4200,r)
def harrow(x,r,k): # tiyatro sesi, koruklu iki boyun
    n=len(x); t=np.arange(n)/F; x=egri(x,1+.035*np.sin(TAU*1.7*np.arange(n*2)/F+r.random()*6)+.02*np.sin(TAU*6.1*np.arange(n*2)/F)); x=np.pad(x,(0,max(0,n-len(x))))[:n]; g=x/np.abs(x).max()
    f=vokoder(x,sum(testere(nota(a)*(1+.006*np.sin(TAU*5.6*t)),n,a) for a in(45,45.12,52,57)),r); f/=np.abs(f).max(); hal=g*np.sin(TAU*47*t); y=np.tanh((.75*g+.5*f+.28*hal)*1.7); return yanki(sz(y,120,6500),1.1,.26,3000,r)
def tallow(x,r,k): # mum: kisik, yavas, tiyatro salonu
    n=len(x); t=np.arange(n)/F; g=x/np.abs(x).max(); ne=vokoder(x,np.zeros(n),r); ne/=np.abs(ne).max(); s=vokoder(x,sum(testere(nota(a)*(1+.012*np.sin(TAU*5.1*t+a)),n) for a in(57,60,64)),r); s/=np.abs(s).max(); return yanki(sz(.55*g+.45*ne+.35*s,150,5200),2.8,.42,2600,r)
def odile(x,r,k,sarki=False): # suyun altindan
    n=len(x); t=np.arange(n)/F; g=x/np.abs(x).max(); y=g*(1 if not sarki else 0); 
    if not sarki: w=egri(np.pad(g,(0,F)),1+.01*np.sin(TAU*3.1*np.arange(n+F)/F))[:n]; y=y*.8+.25*sz(np.pad(w,(0,n-len(w))),300,3000)
    y=sz(y,220,4200); return yanki(y,2.6,.45,2400,r)
def ines(x,r,k): return yanki(sz(x/np.abs(x).max(),130,8000),.5,.14,4000,r)
def telefon(x,r,k): n=len(x); g=x/np.abs(x).max(); y=np.tanh(sz(g,380,2900,n=3)*2.6)*.7; y+=sz(r.normal(0,1,n),600,2600)*.02; return y*(1-.5*(sz(r.normal(0,1,n),3)*60>1.1))
def bant(x,r,k): # makara bandi: dalgalanma, hisirti, ince kutu
    x=np.concatenate([np.zeros(int(.25*F)),x/np.abs(x).max(),np.zeros(int(.35*F))]); m=int(len(x)*1.1); t=np.arange(m)/F; x=egri(x,1+.012*np.sin(TAU*.7*t+r.random()*6)+.004*np.sin(TAU*6.3*t)); n=len(x)
    y=np.tanh(sz(x,240,3600,n=3)*2.2)*.75+sz(r.normal(0,1,n),900,6000)*.022; c=r.random(n)<4/F; return y+sz(np.where(c,r.uniform(-1,1,n),0),1200,5000)*1.6
NIN=[(69,2),(65,1),(67,2),(64,1),(65,1),(67,1),(69,1),(62,3),(70,2),(67,1),(69,2),(73,1),(74,1),(72,1),(70,1),(69,3)]
def ninni(dil,m): # Odile soyler: ezgi tasiyici, sozler zarf
    x=oku(m,dil,'f2',80,88,'ninni'); n=len(x); top=sum(d for _,d in NIN); f=np.concatenate([np.full(int(n*d/top)+1,nota(a+0.)) for a,d in NIN])[:n]; f=np.pad(f,(0,n-len(f)),mode='edge'); k=int(.05*F); f=np.convolve(np.pad(f,(k,k),mode='edge'),np.ones(k)/k,'same')[k:-k]; t=np.arange(n)/F; f=f*(1+.006*np.sin(TAU*5.2*t)); r=np.random.default_rng(12)
    v=vokoder(x,testere(f,n)+.5*testere(f*1.003,n,2.),r); v/=np.abs(v).max(); g=x/np.abs(x).max(); h=sz(g,2500,8000)*.25; return yanki(sz(v,200,6500)+h,2.8,.4,3200,r)
def uret(a):
    dil,ad,m,no=a; r=np.random.default_rng(no+7)
    if ad=='o_ninni': y=ninni(dil,m)
    else:
        v=BANT.get(ad) or KISI[ad[0]]; v=list(v)
        if ad in('s_son','s_ninni','s_cek2'): v[2]-=18
        if ad in('h_dogum','h_kapi'): v[1]-=16
        x=oku(m,dil,*v,ad); f=bant if ad in BANT else dict(s=solace,h=harrow,w=tallow,o=odile,i=ines,b=telefon)[ad[0]]; y=f(x,r,no)
    e=np.abs(y); son=np.flatnonzero(e>e.max()*.006)[-1]; y=y[:son+400]; y[-1500:]*=np.linspace(1,0,1500); s=np.sqrt((y**2)[e[:len(y)]>e.max()*.05].mean()); y=np.tanh(y/s*.17*1.0)/np.tanh(1.) if s>0 else y; y/=max(1,np.abs(y).max()/.95)
    w=f'{T}/{dil}_{ad}_.wav'; wavfile.write(w,F,(y*32000).astype(np.int16)); p=w[:-3]+'mp3'; subprocess.check_call(['ffmpeg','-loglevel','error','-y','-i',w,'-ac','1','-b:a','48k','-write_xing','0','-id3v2_version','0','-map_metadata','-1','-fflags','+bitexact',p]); b=open(p,'rb').read(); os.remove(w); os.remove(p); return dil,ad,b,round(len(y)/F,2)
if __name__=='__main__':
    os.makedirs(CIK,exist_ok=True); os.makedirs(T,exist_ok=True); D=sys.argv[3:] or list(SES); is_=[]
    for d in D: s=json.load(open(f'{B}/../dil/{d}.json')); is_+=[(d,k[2:],s[k],i) for i,k in enumerate(sorted(k for k in s if k.startswith('r.')))]
    top={d:(bytearray(),{}) for d in D}
    with ProcessPoolExecutor(4) as h:
        for d,ad,b,s in h.map(uret,is_,chunksize=4): B_,Y=top[d]; Y[ad]=[len(B_),len(B_)+len(b),s]; B_+=b
    for d,(b,y) in top.items(): open(f'{CIK}/{d}.mp3','wb').write(b); json.dump(y,open(f'{CIK}/{d}.json','w'),separators=(',',':')); print(d,len(y),'parca',len(b)//1024,'KB',round(sum(v[2] for v in y.values())),'s')

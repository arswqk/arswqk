"""Konusmalar: Supertonic 3 ile okunur (sesmotor.py), her kisi icin ayri islenir. Kullanim: SESMODEL=klasor python soz.py ses/soz gecici [dil ...]
Cikti: <dil>.mp3 (parcalar art arda) + <dil>.json {ad:[bas,son,saniye]}. Ham okumalar gecici/ham'da saklanir; yeniden calistirinca yalniz eksikler okunur."""
import sys,os,re,json,hashlib,subprocess,numpy as np,pyworld
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
from concurrent.futures import ProcessPoolExecutor
import sesmotor
F=32000; TAU=2*np.pi; CIK,T=sys.argv[1:3]; B=os.path.dirname(os.path.abspath(__file__)); SES=['tr','en','es','pt','fr','de','ru','ar']
# adlarin okunusu
AD={'tr':{'HARROWQUIN':'Herokuin','SOLACE':'Solıs','INKY':'İnki','JOY':'Coy','GRACE':'Greys','SURPRISE':'Sörprayz','SORROW':'Sorov','Ines':'İnes','Ambrose Merrow':'Embroz Merov','Mirthling':'Mörtling','Felix':'Feliks','Sabine':'Sabin','Tobin':'Tobin'},
 'ru':{'HARROWQUIN':'Харроуквин','SOLACE':'Солас','INKY':'Инки','JOY':'Джой','GRACE':'Грэйс','SURPRISE':'Сюрпрайз','SORROW':'Сорроу'},
 'ar':{'HARROWQUIN':'هاروكوين','SOLACE':'سولاس','INKY':'إنكي','JOY':'جوي','GRACE':'غريس','SURPRISE':'سوربرايز','SORROW':'سورو'}}
# kisi: (ses, perde carpani, hiz, karisim). Perde carpani yeniden orneklemeyle: cocuk sesi hem ince hem kucuk govdeli olur
K_=dict(solace=(1,1.10,.92,None),harrow=(6,.97,.96,None),tallow=(4,.92,.86,None),odile=(3,1.20,1.0,None),ines=(1,1.13,.97,None),tobin=(8,1.,1.05,None),ambrose=(9,1.,.93,None),spiker=(5,1.03,1.10,(6,.45)),sabine=(2,1.,1.0,None),bekci=(7,1.,.95,None),felix=(8,.97,.92,(5,.5)))
KISI=dict(s='solace',h='harrow',w='tallow',o='odile',i='ines',b='tobin'); BANT={f'k{i}':'ambrose' for i in range(1,8)}|{'k8':'ines','k8a':'ines','k8b':'ines'}
FILM={'v0a':'spiker','v0b':'spiker','v0c':'spiker','v0d':'felix','v1a':'spiker','v1b':'ambrose','v1c':'spiker','v2a':'sabine','v2b':'sabine','v2c':'ines','v2d':'sabine','v3a':'bekci','v3b':'bekci','v3c':'bekci','v4a':'odile','v4b':'odile','v5a':'solace','v5b':'ambrose','v5c':'solace','v6a':'spiker','v6b':'spiker','v6c':'solace','v7a':'bekci','v7b':'bekci','v7c':'odile','v8a':'sabine','v8b':'ines','v8c':'sabine','v8d':'solace'}
kim=lambda ad:FILM.get(ad) or BANT.get(ad) or KISI[ad[0]]
sz=lambda x,a,b=None,tip=None,n=2:sosfilt(butter(n,[a,b] if b else a,tip or('band' if b else 'low'),fs=F,output='sos'),x)
nota=lambda n:440*2**((n-69)/12)
def oku(m,dil,ad):
    for a,b in AD.get(dil,{}).items(): m=m.replace(a,b)
    m=re.sub(r'\b[A-Z]{4,}\b',lambda g:g[0].capitalize(),m).replace('«','').replace('»','').replace('„','').replace('“','').replace('"','').replace('\n',' ')
    ses,pe,hiz,ka=K_[kim(ad)]; no=int(hashlib.md5(ad.encode()).hexdigest()[:6],16); y=f'{T}/ham/{dil}_{ad}_{hashlib.md5(repr((m,ses,pe,hiz,ka)).encode()).hexdigest()[:8]}.npy'
    if os.path.exists(y): x=np.load(y)
    else: x=sesmotor.oku(m,dil,ses,hiz/pe,no,12,ka).astype(np.float32); np.save(y,x)
    n=round(F/50/pe); x=resample_poly(x.astype(float),n,sesmotor.F//50); i=np.flatnonzero(np.abs(x)>np.abs(x).max()*.02); return x[max(0,i[0]-900):i[-1]+2500]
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
    v=vokoder(x,tas,r); v/=np.abs(v).max(); g=x/np.abs(x).max(); d=np.concatenate([np.zeros(int(.021*F)),g])[:n]; y=.95*g+.16*d+.26*v; return yanki(y,1.9,.24,4200,r)
def harrow(x,r,k): # tiyatro sesi, koruklu iki boyun
    n=len(x); t=np.arange(n)/F; x=egri(x,1+.035*np.sin(TAU*1.7*np.arange(n*2)/F+r.random()*6)+.02*np.sin(TAU*6.1*np.arange(n*2)/F)); x=np.pad(x,(0,max(0,n-len(x))))[:n]; g=x/np.abs(x).max()
    f=vokoder(x,sum(testere(nota(a)*(1+.006*np.sin(TAU*5.6*t)),n,a) for a in(45,45.12,52,57)),r); f/=np.abs(f).max(); hal=g*np.sin(TAU*47*t); y=np.tanh((.95*g+.18*f+.10*hal)*1.4); return yanki(sz(y,90,9000),1.1,.22,3000,r)
def tallow(x,r,k): # mum: kisik, yavas, tiyatro salonu
    n=len(x); t=np.arange(n)/F; g=x/np.abs(x).max(); ne=vokoder(x,np.zeros(n),r); ne/=np.abs(ne).max(); s=vokoder(x,sum(testere(nota(a)*(1+.012*np.sin(TAU*5.1*t+a)),n) for a in(57,60,64)),r); s/=np.abs(s).max(); return yanki(sz(.95*g+.22*ne+.12*s,120,8000),2.6,.32,2600,r)
def odile(x,r,k,sarki=False): # suyun altindan
    n=len(x); t=np.arange(n)/F; g=x/np.abs(x).max(); y=g*(1 if not sarki else 0); 
    if not sarki: w=egri(np.pad(g,(0,F)),1+.01*np.sin(TAU*3.1*np.arange(n+F)/F))[:n]; y=y*.8+.25*sz(np.pad(w,(0,n-len(w))),300,3000)
    y=sz(y,220,4200); return yanki(y,2.6,.45,2400,r)
def ines(x,r,k): return yanki(sz(x/np.abs(x).max(),130,8000),.5,.14,4000,r)
def telefon(x,r,k): n=len(x); g=x/np.abs(x).max(); y=np.tanh(sz(g,380,2900,n=3)*2.6)*.7; y+=sz(r.normal(0,1,n),600,2600)*.02; return y*(1-.5*(sz(r.normal(0,1,n),3)*60>1.1))
def bant(x,r,k): # makara bandi: dalgalanma, hisirti, ince kutu
    x=np.concatenate([np.zeros(int(.25*F)),x/np.abs(x).max(),np.zeros(int(.35*F))]); m=int(len(x)*1.1); t=np.arange(m)/F; x=egri(x,1+.006*np.sin(TAU*.7*t+r.random()*6)+.0015*np.sin(TAU*6.3*t)); n=len(x)
    y=np.tanh(sz(x,170,5200,n=2)*1.7)*.8; y=yanki(y,.35,.10,3000,r)[:n]+sz(r.normal(0,1,n),900,6000)*.006; c=r.random(n)<1.5/F; return y+sz(np.where(c,r.uniform(-1,1,n),0),1200,5000)*.7
NIN=[(69,2),(65,1),(67,2),(64,1),(65,1),(67,1),(69,1),(62,3),(70,2),(67,1),(69,2),(73,1),(74,1),(72,1),(70,1),(69,3)]
def ninni(dil,m): # Odile gercekten soyler: kendi sesinin perdesi ezgiye oturtulur
    x=oku(m,dil,'o_ninni').astype(np.float64); n=int(len(x)*1.28); r=np.random.default_rng(12); f0,tz=pyworld.harvest(x,F,f0_floor=90,f0_ceil=600); sp=pyworld.cheaptrick(x,f0,tz,F); ap=pyworld.d4c(x,f0,tz,F); N=int(n/F/.005); k=np.linspace(0,len(f0)-1.001,N).astype(int); f0,sp,ap=f0[k],sp[k].copy(),ap[k].copy()
    top=sum(d for _,d in NIN); e=np.concatenate([np.full(int(N*d/top)+1,nota(a-0.)) for a,d in NIN])[:N]; e=np.pad(e,(0,N-len(e)),mode='edge'); w=14; e=np.convolve(np.pad(e,(w,w),mode='edge'),np.hanning(w)/np.hanning(w).sum(),'same')[w:-w]; e=e*(1+.007*np.sin(TAU*5.0*np.arange(N)*.005)+.003*r.normal(size=N))
    y=pyworld.synthesize(np.where(f0>0,e,0.),sp,ap,F); return yanki(sz(y/np.abs(y).max(),160,8000),2.4,.32,3200,r)
def uret(a):
    dil,ad,m,no=a; r=np.random.default_rng(no+7)
    if ad=='o_ninni': y=ninni(dil,m)
    else:
        x=oku(m,dil,ad); g=x/np.abs(x).max(); k=kim(ad); f={'solace':solace,'harrow':harrow,'tallow':tallow,'odile':odile,'ines':ines,'tobin':telefon}.get(k)
        if ad in BANT or ad in FILM: y=bant(solace(x,r,no) if k=='solace' else odile(x,r,no) if ad=='v7c' else x,r,no)
        else: y=f(x,r,no)
    e=np.abs(y); son=np.flatnonzero(e>e.max()*.006)[-1]; y=y[:son+400]; y[-1500:]*=np.linspace(1,0,1500); s=np.sqrt((y**2)[e[:len(y)]>e.max()*.05].mean()); y=np.tanh(y/s*.17*1.0)/np.tanh(1.) if s>0 else y; y/=max(1,np.abs(y).max()/.95)
    w=f'{T}/{dil}_{ad}_.wav'; wavfile.write(w,F,(y*32000).astype(np.int16)); p=w[:-3]+'mp3'; subprocess.check_call(['ffmpeg','-loglevel','error','-y','-i',w,'-ac','1','-b:a','56k','-write_xing','0','-id3v2_version','0','-map_metadata','-1','-fflags','+bitexact',p]); b=open(p,'rb').read(); os.remove(w); os.remove(p); return dil,ad,b,round(len(y)/F,2)
if __name__=='__main__':
    os.makedirs(CIK,exist_ok=True); os.makedirs(T+'/ham',exist_ok=True); D=sys.argv[3:] or SES; is_=[]
    for d in D: s=json.load(open(f'{B}/../dil/{d}.json')); is_+=[(d,k[2:],s[k],i) for i,k in enumerate(sorted(k for k in s if k.startswith('r.')))]
    top={d:(bytearray(),{}) for d in D}
    with ProcessPoolExecutor(4) as h:
        for d,ad,b,s in h.map(uret,is_,chunksize=4): B_,Y=top[d]; Y[ad]=[len(B_),len(B_)+len(b),s]; B_+=b
    for d,(b,y) in top.items(): open(f'{CIK}/{d}.mp3','wb').write(b); json.dump(y,open(f'{CIK}/{d}.json','w'),separators=(',',':')); print(d,len(y),'parca',len(b)//1024,'KB',round(sum(v[2] for v in y.values())),'s')

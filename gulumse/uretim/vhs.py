# python vhs.py HAM OYUN GECICI [k0,k1..]  -> OYUN/film/k*.mp4,webm + film.json ve OYUN/ses/f_k*.mp3. HAM: film.js cek ciktisi
import sys,os,json,subprocess,numpy as np
from scipy.ndimage import gaussian_filter1d as gf
from scipy.signal import butter,sosfilt,sosfiltfilt
from scipy.io import wavfile
HAM,OYUN,TMP=sys.argv[1:4]; KL=sys.argv[4].split(',') if len(sys.argv)>4 else [f'k{i}' for i in range(9)]; W,H,FPS,F=480,360,15,44100
os.makedirs(OYUN+'/film',exist_ok=True); os.makedirs(TMP,exist_ok=True)
A=np.array([[.299,.587,.114],[.596,-.274,-.322],[.211,-.523,.312]],np.float32); B=np.linalg.inv(A).astype(np.float32)
def goruntu(k,P):
    r=np.random.default_rng(int(k[1])+7); pp={e:subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',*a,f'{OYUN}/film/{k}.{e}'],stdin=subprocess.PIPE) for e,a in (('mp4',['-c:v','libx264','-preset','slow','-crf','27','-pix_fmt','yuv420p','-profile:v','main','-movflags','+faststart','-threads','2']),('webm',['-c:v','libvpx-vp9','-crf','38','-b:v','0','-deadline','good','-cpu-used','3','-row-mt','1','-threads','2','-pix_fmt','yuv420p']))}
    X=np.arange(W,dtype=np.float32); n=0
    for ci,c in enumerate(P):
        a=subprocess.run(['ffmpeg','-loglevel','error','-f','mjpeg','-i',f'{HAM}/{k}/{ci}.mjpeg','-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,check=True).stdout
        a=np.frombuffer(a,np.uint8).reshape(-1,H,W,3); N=round(c['t']*FPS); yuv=None
        for j in range(N):
            f=a[min(len(a)-1,int(j*c['fps']/FPS+1e-6))].astype(np.float32)/255; q=f@A.T
            y=q[...,0]; b=gf(y,.9,axis=1); y=b+(b-gf(b,1.8,axis=1))*1.1              # yatay yumusama ve kenar halkasi
            u=gf(q[...,1],5,axis=1); v=gf(q[...,2],7,axis=1); u=np.roll(gf(u,1,axis=0),4,1); v=np.roll(gf(v,1,axis=0),5,1) # renk tasmasi
            if c['bw']: u=np.full_like(y,-.012); v=np.full_like(y,-.03); y=np.clip((y-.02)*1.18,0,1.1)
            else: u*=1.08; v*=.95; y=y*.95+.025
            y=y/(1+np.maximum(0,y-.82)*.7)
            e=max(0,1-j/6) if ci else 0; s=gf(r.normal(0,1,H),1.2)*.45+np.sin(np.arange(H)*.021+j*.7)*.35
            if r.random()<.012 or e>.3: p=r.integers(0,H-60); h=r.integers(14,56); s[p:p+h]+=np.sin(np.linspace(0,np.pi,h))*r.uniform(-16,16)*(1+e); y[p:p+h]+=r.normal(0,.10,(h,W))
            s[-9:]+=np.linspace(0,26,9)                                                 # kafa degisim cizgisi
            G=np.clip(X[None]-s[:,None],0,W-1); i0=G.astype(np.int32); w=G-i0; i1=np.minimum(i0+1,W-1); R=np.arange(H)[:,None]
            q=np.stack([z[R,i0]*(1-w)+z[R,i1]*w for z in(y,u,v)],-1)
            q=q if yuv is None or e>.8 else q*.8+yuv*.2; yuv=q; o=(np.clip(q@B.T,0,1)*255+.5).astype(np.uint8).tobytes()
            for z in pp.values(): z.stdin.write(o)
            n+=1
    for z in pp.values(): z.stdin.close(); assert z.wait()==0
    return n
def al(ad):
    d=subprocess.run(['ffmpeg','-loglevel','error','-i',f'{OYUN}/ses/{ad}.mp3','-ac','1','-ar',str(F),'-f','f32le','-'],stdout=subprocess.PIPE,check=True).stdout; return np.frombuffer(d,np.float32).astype(float)
sz=lambda x,a,t='low',n=2:sosfilt(butter(n,a,t,fs=F,output='sos'),x)
# muzik: (parca, baslangic cekimi, bitis cekimi, kazanc, hiz). olay: (ses, cekim, saniye(-: sondan), kazanc, hiz)
M=dict(k0=[('m_oyuncak',0,3,.42,1),('m_oyuncak',3,4,.20,.5)],k1=[('m_atlikarinca',0,3,.38,1),('m_su',3,4,.45,.9)],k2=[('m_ninni',0,3,.13,1),('m_ninni',3,4,.22,.55)],k3=[('m_avm',0,1,.30,.94)],k4=[('m_parti',0,1,.16,.97),('m_ninni',1,3,.24,.9)],k5=[('m_beklenti',1,2,.22,.9)],k6=[('m_tiyatro',0,3,.34,1.04),('m_tiyatro',3,4,.20,.45)],k7=[],k8=[('m_atolye',0,1,.16,.9)])
D=dict(k0=[('l_parazit',3,4,.10)],k1=[('l_kalabalik',0,1,.22),('l_kalabalik',2,3,.16)],k2=[('l_flo',0,4,.20)],k3=[('l_flo',1,3,.34),('l_flo',3,4,.42)],k4=[('l_kalabalik',0,1,.14),('l_alev',1,2,.20),('l_sel',2,3,.10)],k5=[('l_jen',0,3,.24),('l_solace',1,3,.22)],k6=[('l_sel',1,3,.12),('l_sel',3,4,.20)],k7=[('l_yagmur',0,4,.16),('l_sel',0,1,.10),('l_flo',2,4,.26)],k8=[('l_flo',0,3,.22),('l_solace',3,4,.30)])
O=dict(k0=[('gulucuk',0,.2,.6,1),('mirth0',1,1.2,.5,1),('mirth1',1,4.1,.5,1),('gerilme',1,6.4,.7,1),('alkis',1,-1.6,.4,1),('harrow_gul0',2,-1.4,.5,1),('dondur',3,0,.6,1),('el_vur',3,4.2,.7,1),('el_vur',3,5.3,.7,.95),('harrow_yaril',3,-2.6,.55,1),('harrow_gul2',3,-1.6,.6,.8)],
 k1=[('mirth0',0,2,.5,1),('alkis',0,-2,.35,1),('flas',1,.1,.6,1),('kagit',1,.6,.5,1),('mirth2',2,2,.4,1),('mirth3',2,5,.4,1),('brine_inle',3,3.4,.7,1),('brine_inle',3,-2.6,.5,.7)],
 k2=[('salter',0,.1,.5,1),('mirth0',0,-1.2,.5,1),('mirth0',1,.5,.6,1),('mirth1',1,1.4,.6,1),('mirth2',1,2.3,.6,1),('mirth3',1,3.1,.6,1),('mirth1',1,5.2,.5,.9),('mirth2',1,-2,.6,.8),('salter',2,.1,.5,1),('kurma',2,-1.6,.5,1),('salter',3,0,.8,.8),('cocuk_gul0',3,4,.75,1),('cocuk_gul0',3,-1.4,.8,.62)],
 k3=[('topuk0',0,3,.5,1),('topuk1',0,3.6,.5,1),('manken0',2,2.5,.6,1),('topuk0',3,3.3,.6,.9),('manken1',3,3.4,.7,1),('topuk1',3,6.4,.8,.9),('manken2',3,6.6,.8,1),('ayna_fisilti',3,-2.8,.8,1),('ayna_kir',3,-.7,.5,.9)],
 k4=[('cocuk_gul0',0,.4,.6,1.1),('cocuk_gul1',0,-1.8,.6,1.1),('mum',1,.4,.6,1),('alkis',1,-2.2,.4,1),('mum_damla',1,-.6,.5,1),('adim_su0',2,.8,.35,1),('adim_su1',2,1.7,.35,1),('adim_su2',2,2.6,.35,1),('brine_inle',2,3.4,.5,1.05),('brine_inle',2,-3,.9,.75)],
 k5=[('elektrik',0,.4,.4,1),('salter',0,-1,.8,.9),('guc_gel',1,.1,.8,1),('solace_yaprak',1,1.4,.7,1),('guc_git',2,0,.6,1),('solace_yaprak',2,1.4,.8,.8),('kilitli',2,-3.2,.8,.7),('kilitli',2,-2.5,.8,.66),('kilitli',2,-1.8,.9,.6)],
 k6=[('gok',0,0,.25,1),('korna',0,.3,.4,1),('mirth3',0,-1.6,.5,1),('brine_inle',1,1.6,.6,1),('brine_kukre',2,3,.45,.8),('alkis',2,-1.6,.35,1),('guc_git',3,0,.6,1),('cocuk_gul2',3,3.4,.4,.7),('brine_inle',3,-3,.8,.6)],
 k7=[('cam_catlak',0,-1.4,.6,1),('damla0',1,2,.6,1),('damla1',1,5.1,.6,1),('damla2',2,1.4,.7,1),('metal_inle',2,3.5,.5,1),('adim_su0',3,.5,.5,1),('adim_su1',3,1.3,.5,1),('brine_inle',3,3,.8,.8),('cam_darbe',3,-1.7,.9,.8),('brine_kukre',3,-1.3,.7,.8)],
 k8=[('salter',0,.1,.5,1),('salter',1,0,.4,1),('el_tikir',1,4,.5,1),('gerilme',1,-2.4,.6,.8),('gerilme',1,-1.3,.7,.7),('salter',2,0,.8,.8),('kapi_gicir',2,3,.6,.8),('dondur',3,0,.7,1),('solace_yaprak',3,1,.6,.7),('cocuk_gul0',3,-1.7,.6,.6)])
def ses(k,P):
    r=np.random.default_rng(int(k[1])+40); K=np.r_[0,np.cumsum([round(c['t']*FPS)/FPS for c in P])]; n=int((K[-1]+.6)*F); y=np.zeros(n); t=np.arange(n)/F
    def ekle(x,a,g):
        a=int(a*F); x=x[:max(0,n-a)]; y[a:a+len(x)]+=x*g
    def parca(ad,c0,c1,g,h=1.):
        x=al(ad); m=int((K[c1]-K[c0])*F); p=(np.arange(m)*h)%(len(x)-2); x=np.interp(p,np.arange(len(x)),x); z=int(.12*F); x[:z]*=np.linspace(0,1,z); x[-z:]*=np.linspace(1,0,z); rm=np.sqrt((x**2).mean())+1e-9; ekle(x*.16/rm,K[c0],g)
    for q in M[k]: parca(*q)
    for q in D[k]: parca(*q)
    for ad,c,s,g,h in O[k]:
        x=al(ad); x=np.interp(np.arange(int(len(x)/h))*h,np.arange(len(x)),x); ekle(x/(np.abs(x).max()+1e-9)*.55,K[c]+s if s>=0 else K[c+1]+s,g)
    # bant: hiz dalgalanmasi, dar bant, doyum, tislama, sebeke ugultusu, kesmelerde pat
    w=np.cumsum(1+.0028*np.sin(t*2*np.pi*.7+1)+.0011*np.sin(t*2*np.pi*6.3))-1; y=np.interp(np.clip(w,0,n-1),np.arange(n),y); y=sz(sz(y,90,'high'),7200 if k in('k0','k1','k6') else 5200,n=4); y=np.tanh(y*1.7)/1.45
    y+=sz(sz(r.normal(0,1,n),2500,'high'),9000)*.011+(np.sin(2*np.pi*50*t)+.5*np.sin(2*np.pi*150*t))*.0045
    for c in K[1:-1]: i=int(c*F); m=int(.05*F); y[i:i+m]+=sz(r.normal(0,1,m),3000)*np.exp(-np.arange(m)/F*90)*.25
    y[-int(.25*F):]*=np.linspace(1,0,int(.25*F)); y=y/max(1,np.abs(y).max()/.92); f=f'{TMP}/f_{k}.wav'; wavfile.write(f,F,(y*32000).astype(np.int16)); subprocess.check_call(['ffmpeg','-loglevel','error','-y','-i',f,'-b:a','72k','-id3v2_version','0',f'{OYUN}/ses/f_{k}.mp3'])
for k in KL:
    P=json.load(open(f'{HAM}/{k}/plan.json')); n=goruntu(k,P); ses(k,P); K=np.r_[0,np.cumsum([round(c['t']*FPS)/FPS for c in P])]
    json.dump(dict(s=round(float(K[-1]),2),c=[round(float(v),2) for v in K[:-1]],g=[1 if c['bw'] else 0 for c in P],r=[[l,round(float(K[i])+z,2)] for i,c in enumerate(P) for l,z in zip(c['l'],c['lz'])]),open(f'{TMP}/{k}.json','w')); print(k,n,[os.path.getsize(f'{OYUN}/{f}')//1024 for f in(f'film/{k}.mp4',f'film/{k}.webm',f'ses/f_{k}.mp3')],flush=True)
T={k:json.load(open(f'{TMP}/{k}.json')) for k in [f'k{i}' for i in range(9)] if os.path.exists(f'{TMP}/{k}.json')}; json.dump(T,open(OYUN+'/film/film.json','w'),separators=(',',':'))

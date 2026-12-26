"""Kit'i isik pisirip GLB, isik haritasi ve JSON olarak yazar."""
import os,json,struct,subprocess,time,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,distance_transform_edt
KATMA={'cizim','kan','gizli','afis','cam','cam_tunel','isikA','isikB','ekran','ekran_yuz','tabelaA','tabelaB','su_kan','su_yuz'}   # izlemede yok
def glb_yaz(yol,gruplar):   # gruplar: {mesh_adi: [(malzeme, dict(oznitelik))]}
    bl=bytearray();acc=[];bv=[];mal=[];ms=[];nd=[]
    def ek(a,ct,tp,hed=34962,mm=False,norm=False):
        b=a.tobytes();b+=b'\0'*(-len(b)%4);d=dict(buffer=0,byteOffset=len(bl),byteLength=len(b),target=hed)
        if hed==34962: d['byteStride']=a.dtype.itemsize*a.shape[1]
        bv.append(d);bl.extend(b);q=dict(bufferView=len(bv)-1,componentType=ct,count=len(a),type=tp)
        if mm: q['min']=a.min(0).tolist();q['max']=a.max(0).tolist()
        if norm: q['normalized']=True
        acc.append(q);return len(acc)-1
    def u8(a): return np.pad(np.clip(np.round(a*255),0,255).astype(np.uint8),((0,0),(0,4-a.shape[1])))
    for ad,L in gruplar.items():
        pr=[]
        for m,g in L:
            n8=np.zeros((len(g['p']),4),np.int8);n8[:,:3]=np.round(g['n']*127)
            at=dict(POSITION=ek(g['p'].astype(np.float32),5126,'VEC3',mm=True),NORMAL=ek(n8,5120,'VEC3',norm=True),TEXCOORD_0=ek(g['u'].astype(np.float32),5126,'VEC2'),COLOR_0=ek(np.concatenate([u8(g['c'])[:,:3],np.full((len(g['p']),1),255,np.uint8)],1),5121,'VEC4',norm=True))
            if 'u1' in g: at['TEXCOORD_1']=ek(np.round(np.clip(g['u1'],0,1)*65535).astype(np.uint16),5123,'VEC2',norm=True)
            if 'ia' in g: at['_ISIKA']=ek(u8(g['ia']),5121,'VEC4',norm=True);at['_ISIKB']=ek(u8(g['ib']),5121,'VEC4',norm=True)
            b=len(g['p'])>65535;ix=g['i'].astype(np.uint32 if b else np.uint16).ravel()
            if m not in mal: mal.append(m)
            pr.append(dict(attributes=at,indices=ek(ix[:,None],5125 if b else 5123,'SCALAR',34963),material=mal.index(m)))
        ms.append(dict(name=ad,primitives=pr));nd.append(dict(name=ad,mesh=len(ms)-1))
    g=dict(asset=dict(version='2.0'),extensionsUsed=['KHR_mesh_quantization'],extensionsRequired=['KHR_mesh_quantization'],materials=[dict(name=m) for m in mal],meshes=ms,nodes=nd,scenes=[dict(nodes=list(range(len(nd))))],scene=0,buffers=[dict(byteLength=len(bl))],bufferViews=bv,accessors=acc);js=json.dumps(g,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
    open(yol,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(bl))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bl),0x4E4942)+bytes(bl))
def yaz(K,D,T):
    t0=time.time();kok=os.path.dirname(os.path.abspath(D));os.makedirs(T,exist_ok=True);ornek=int(os.environ.get('ORNEK','32'));sek=int(os.environ.get('SEKME','4'));IS=f'{kok}/isik';HR=f'{kok}/harita';os.makedirs(HR,exist_ok=True);os.makedirs(IS+'/k',exist_ok=True)
    ort={}
    def oy(m):
        if m not in ort:
            y=f'{D}/k/{m}_c.webp';ort[m]=((np.asarray(Image.open(y).convert('RGB'),np.float32)/255)**2.2).mean((0,1)) if os.path.exists(y) else np.array([.5,.5,.5]) if m!='ayna' else np.array([.6,.6,.62])
        return ort[m]
    G={k:dict(p=np.concatenate(g['p']),n=np.concatenate(g['n']),u=np.concatenate(g['u']),c=np.concatenate(g['c']),i=np.concatenate(g['i']),kart=g['kart']) for k,g in K.G.items()}
    # izleme ucgenleri
    tri=[]
    for (o,m,t),g in G.items():
        if t=='n' or m in KATMA: continue
        P=g['p'][g['i']].reshape(-1,9);a=g['c'][g['i']].mean(1)*oy(m);tri.append(np.concatenate([P,np.minimum(a,.85)],1))
    tri=np.concatenate(tri).astype(np.float32)
    # isik haritasi kartlari
    orn=[];say=0;LM={}
    def ekle(p,n):
        nonlocal say
        orn.append(np.concatenate([p,n],1).astype(np.float32));b=say;say+=len(p);return b
    for o,od in K.odalar.items():
        kk=[(k,j,q) for k,g in G.items() if k[0]==o and k[2]=='d' for j,q in enumerate(g['kart'])]
        if not kk: continue
        y=od['yog'];bb=[(max(2,int(math_ceil(w*y))+1),max(2,int(math_ceil(h*y))+1)) for _,_,(nv,w,h,p,U,V,n) in kk];al=sum((a+2)*(b+2) for a,b in bb);S=int(max(al**.5*1.04,max(max(a,b) for a,b in bb)+2));S=(S+7)//8*8
        while True:
            yer={};x=yy=sh=0;ok=True
            for i in sorted(range(len(bb)),key=lambda i:-bb[i][1]):
                w,h=bb[i][0]+2,bb[i][1]+2
                if x+w>S: x=0;yy+=sh;sh=0
                if yy+h>S or w>S: ok=False;break
                yer[i]=(x+1,yy+1);x+=w;sh=max(sh,h)
            if ok: break
            S+=32
        R=[]
        for i,(k,j,(nv,w,h,p,U,V,n)) in enumerate(kk):
            nx,ny=bb[i];X,Y=yer[i];g=G[k];g.setdefault('u1',np.zeros((len(g['p']),2)));g['u1'][nv:nv+4]=np.array([(X+.5,Y+.5),(X+nx-.5,Y+.5),(X+.5,Y+ny-.5),(X+nx-.5,Y+ny-.5)])/S
            a=np.clip(np.linspace(0,1,nx),.03/w,1-.03/w);b=np.clip(np.linspace(0,1,ny),.03/h,1-.03/h);A,B=np.meshgrid(a,b);P=p+A.ravel()[:,None]*U+B.ravel()[:,None]*V+n*.012;R.append((X,Y,nx,ny,ekle(P,np.broadcast_to(n,P.shape))))
        LM[o]=(S,R)
    for k,g in G.items():
        if k[2]=='k': g['b']=ekle(g['p']+g['n']*(.02 if k[1] not in KATMA else .01),g['n'])
    SON={}
    E6=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float)
    for o,od in K.odalar.items():
        x0,x1,z0,z1,h=od['k'];su=o in('tank','derin');ad=5. if su else 2.;nx=max(1,round((x1-x0)/ad));nz=max(1,round((z1-z0)/ad));xs=x0+(np.arange(nx)+.5)*(x1-x0)/nx;zs=z0+(np.arange(nz)+.5)*(z1-z0)/nz;Z,X=np.meshgrid(zs,xs,indexing='ij');P=np.stack([X.ravel(),np.full(X.size,4. if su else 1.3),Z.ravel()],1);SON[o]=(x0,z0,x1,z1,nx,nz,ekle(np.repeat(P,6,0),np.tile(E6,(len(P),1))))
    orn=np.concatenate(orn);isk=np.array(K.isik,np.float32)
    KAZ=dict(avlu=1.75,fabrika=1.5,poised=1.75,parti=1.25,tiyatro=1.45,atari=1.4,akvaryum=1.5,izleme=1.8,bakim=2.,depo=2.3,arsiv=2.7,besik=1.4,guven=1.1,servis=1.2,pano=1.2,atolye=1.2)
    for q in isk:
        for o,od in K.odalar.items():
            a=od['k']
            if a[0]-.3<=q[0]<=a[1]+.3 and a[2]-.3<=q[2]<=a[3]+.3: q[4:7]*=KAZ.get(o,1.); break
    with open(f'{T}/g.bin','wb') as f: f.write(struct.pack('<iii',len(tri),len(isk),len(orn)));f.write(tri.tobytes());f.write(isk.tobytes());f.write(orn.tobytes())
    print(f'{len(tri)} ucgen, {len(isk)} isik, {len(orn)} ornek noktasi, kurulum {time.time()-t0:.1f}s',flush=True)
    if not os.path.exists(f'{T}/pisir') or os.path.getmtime(f'{T}/pisir')<os.path.getmtime('pisir.cpp'): subprocess.check_call(['g++','-O3','-march=native','-ffast-math','-o',f'{T}/pisir','pisir.cpp','-lembree4','-lpthread'])
    subprocess.check_call([f'{T}/pisir',f'{T}/g.bin',f'{T}/c.bin',str(ornek),str(sek)]);C=np.fromfile(f'{T}/c.bin',np.float32).reshape(-1,6);C=np.nan_to_num(C);print(f'pisti {time.time()-t0:.1f}s',flush=True)
    od_={}
    for o,od in K.odalar.items():
        d=od_[o]=dict(k=[round(float(v),3) for v in od['k']])
        im=None
        if o in LM:
            S,R=LM[o];im=np.zeros((S,S,6),np.float32);dolu=np.zeros((S,S),bool)
            for X,Y,nx,ny,b in R:
                a=C[b:b+nx*ny].reshape(ny,nx,6);kr=(a.sum(-1)<1e-5)&(ny>4)&(nx>4)   # esya altinda kalan siyah pikselleri komsudan doldur
                if kr.any() and not kr.all(): ix=distance_transform_edt(kr,return_distances=False,return_indices=True);a=np.where(kr[...,None],a[ix[0],ix[1]]*.5,a)
                a=gaussian_filter(a,(.7 if ny>4 else 0,.7 if nx>4 else 0,0),mode='nearest');im[Y-1:Y+ny+1,X-1:X+nx+1]=np.pad(a,((1,1),(1,1),(0,0)),mode='edge');dolu[Y-1:Y+ny+1,X-1:X+nx+1]=True
        vk=[C[g['b']:g['b']+len(g['p'])] for k,g in G.items() if k[0]==o and k[2]=='k'];tum=np.concatenate(([im[dolu]] if im is not None else [])+vk);mx=[float(max(.02,np.quantile(tum[:,s:s+3].max(1),.9985))) for s in(0,3)];d['m']=[round(v,5) for v in mx]
        kod=lambda a,m:np.clip(a/m,0,1)**(1/2.2)
        if im is not None:
            for s,e in((0,'a'),(3,'b')):
                q=Image.fromarray((kod(im[...,s:s+3],mx[s//3])*255+.5).astype(np.uint8));q.save(f'{IS}/{o}_{e}.webp',quality=94,method=4)
                b=max(128,(S//2+7)//8*8);q.resize((b,b),Image.BOX if S==b*2 else Image.LANCZOS).save(f'{IS}/k/{o}_{e}.webp',quality=90,method=4)
            d['s']=S
        for k,g in G.items():
            if k[0]==o and k[2]=='k': v=C[g['b']:g['b']+len(g['p'])];g['ia']=kod(v[:,:3],mx[0]);g['ib']=kod(v[:,3:],mx[1])
        x0,z0,x1,z1,nx,nz,b=SON[o];d['p']=dict(n=[nx,nz],v=[int(round(min(4.,float(v))**.5*1000)) for v in C[b:b+nx*nz*6].ravel()])
    top=0
    for o in K.odalar: L=[(m+'|'+t,g) for (oo,m,t),g in G.items() if oo==o];glb_yaz(f'{HR}/{o}.glb',{o:L});n=sum(len(g['i']) for _,g in L);top+=n;print(o,n,'ucgen',len(L),'parca',LM[o][0] if o in LM else '-',os.path.getsize(f'{HR}/{o}.glb')//1024,'KB')
    N={}
    for (oo,m,t),g in G.items():
        if t=='n': N.setdefault(oo[2:],[]).append((m+'|n',g))
    glb_yaz(f'{HR}/nesneler.glb',N)
    lam=[dict(p=[round(float(v),2) for v in l[:3]],c=[round(float(v),3) for v in l[4:7]],k=int(l[7]),r=round(float(l[3]),2)) for l in K.isik]
    json.dump(dict(odalar=od_,engel=[[round(float(v),3) for v in e] for e in K.engel],kart=K.kart,yer=K.yer if 'ayi' not in K.yer else {k:v for k,v in K.yer.items() if k!='ayi'},lamba=lam),open(f'{HR}/harita.json','w'),separators=(',',':'));print('toplam',top,f'ucgen {time.time()-t0:.1f}s')
from math import ceil as math_ceil

"""Harita kiti: duz yuzeyler (isik haritali), esyalar (kose isikli), isiklar, engeller."""
import math,json,numpy as np
from heykel import *
import heykel as H
OLC=dict(karo=2.4,siva=3,hali=3.2,metal=2,panel=2.4,ahsap=2,beton=3,fayans=1.6,kepenk=2,tavan=1.25,deri=1.5,pelus=.7,kadife=1.6,kum=2.4,vinil=1.2,kablo=1.4,kaya=2.2)
ORT={}  # ortalama yansitma, harita.py doldurur
def v3(*a): return np.array(a,float)
def L(r): return np.array(hx(r) if isinstance(r,str) else r,float)
BEY=(1,1,1)
class Kit:
    def __init__(s): s.G={};s.isik=[];s.engel=[];s.odalar={};s.nesne={};s.hedef=None;s.R=np.random.default_rng(7);s.kart=[];s.yer={};s.atlas={}
    def g(s,oda,mat,tur):
        k=(s.hedef or oda,mat,'n' if s.hedef else tur)
        if k not in s.G: s.G[k]=dict(p=[],n=[],u=[],c=[],i=[],nv=0,kart=[])
        return s.G[k]
    def ag(s,oda,mat,P,N,U,I,renk=BEY,tur='k'):
        g=s.g(oda,mat,tur); P=np.asarray(P,float).reshape(-1,3);n=len(P); C=np.asarray(L(renk) if not isinstance(renk,np.ndarray) or renk.ndim==1 else renk,float); C=np.broadcast_to(C,(n,3))
        g['p'].append(P);g['n'].append(np.asarray(N,float).reshape(-1,3));g['u'].append(np.asarray(U,float).reshape(-1,2));g['c'].append(C);g['i'].append(np.asarray(I,int).reshape(-1,3)+g['nv']);g['nv']+=n
    def yuzey(s,oda,mat,p,U,V,renk=BEY,uv=None,lm=True,bol=1.2):
        p,U,V=map(lambda a:np.array(a,float),(p,U,V)); w,h=np.linalg.norm(U),np.linalg.norm(V)
        if w<1e-4 or h<1e-4: return
        n=np.cross(V,U);n/=np.linalg.norm(n); o=OLC.get(mat,1)
        if uv is None:   # dunya izdusumu: komsu parcalar dikissiz
            du,dv=U/w,V/h; u0=float(p@du)/o;v0=float(p@dv)/o; uv=(u0,v0,u0+w/o,v0+h/o)
        lm=lm and not s.hedef and w*h>.25
        nx,ny=(1,1) if lm else (max(1,int(math.ceil(w/bol))),max(1,int(math.ceil(h/bol))))
        a,b=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(0,1,ny+1)); a=a.ravel();b=b.ravel(); P=p+a[:,None]*U+b[:,None]*V
        T=np.stack([uv[0]+a*(uv[2]-uv[0]),uv[1]+b*(uv[3]-uv[1])],1); I=[]
        for y in range(ny):
            for x in range(nx): k=y*(nx+1)+x; I+=[(k,k+nx+1,k+nx+2),(k,k+nx+2,k+1)]
        g=s.g(oda,mat,'d' if lm else 'k')
        if lm: g['kart'].append((g['nv'],w,h,p,U,V,n))
        s.ag(oda,mat,P,np.broadcast_to(n,P.shape),T,I,renk,'d' if lm else 'k')
    def zemin(s,o,m,x0,x1,z0,z1,y=0,r=BEY,**k): s.yuzey(o,m,(x0,y,z0),(x1-x0,0,0),(0,0,z1-z0),r,**k)
    def tavan(s,o,m,x0,x1,z0,z1,y,r=BEY,**k): s.yuzey(o,m,(x0,y,z1),(x1-x0,0,0),(0,0,z0-z1),r,**k)
    def duvar(s,o,m,a,b,y0,y1,delik=(),r=BEY,**k):   # icinden bakinca a solda; delik: (sol,sag,alt,ust) a'dan metre
        a=np.array(a,float);b=np.array(b,float);W=np.linalg.norm(b-a);d=(b-a)/W;d3=v3(d[0],0,d[1]); xs=sorted({0,W,*[min(W,max(0,q)) for e in delik for q in e[:2]]}); 
        for x,X in zip(xs[:-1],xs[1:]):
            H_=[e for e in delik if e[0]<=x+1e-6 and e[1]>=X-1e-6]; ys_=[y0]
            for e in sorted(H_,key=lambda e:e[2]): ys_+= [max(y0,min(y1,e[2])),max(y0,min(y1,e[3]))]
            ys_.append(y1)
            for q in range(0,len(ys_),2):
                if ys_[q+1]-ys_[q]>1e-4: s.yuzey(o,m,v3(a[0],ys_[q+1],a[1])+d3*x,d3*(X-x),(0,ys_[q]-ys_[q+1],0),r,**k)
    def oda(s,ad,x0,x1,z0,z1,h,zem,duv,tav,delik={},etek=None,rz=BEY,rd=BEY,rt=BEY,yog=12,carp=True):
        s.odalar[ad]=dict(k=(x0,x1,z0,z1,h),yog=yog)
        if zem: s.zemin(ad,zem,x0,x1,z0,z1,0,rz)
        if tav: s.tavan(ad,tav,x0,x1,z0,z1,h,rt)
        for y,a,b in(('k',(x0,z0),(x1,z0)),('d',(x1,z0),(x1,z1)),('g',(x1,z1),(x0,z1)),('b',(x0,z1),(x0,z0))):
            D=[]
            for e in delik.get(y,()): # dunya ekseninde (alt,ust,ya,yb)
                l,r_=(e[0]-x0,e[1]-x0) if y=='k' else (e[0]-z0,e[1]-z0) if y=='d' else (x1-e[1],x1-e[0]) if y=='g' else (z1-e[1],z1-e[0]); D.append((l,r_,e[2],e[3]))
            if duv:
                if etek: em,eh,er=etek; s.duvar(ad,em,a,b,0,eh,D,er); s.duvar(ad,duv,a,b,eh,h,D,rd)
                else: s.duvar(ad,duv,a,b,0,h,D,rd)
                W=math.dist(a,b); dx,dz=(b[0]-a[0])/W,(b[1]-a[1])/W; kes=sorted((l,r_) for l,r_,ya,yb in D if ya<.3)
                q=0
                for l,r_ in kes+[(W,W)]:
                    if l-q>.05:
                        c=(q+l)/2; n=(-dz,dx)
                        if h>2.2: s.kut(ad,'ahsap' if etek else 'metal',(a[0]+dx*c+n[0]*.012,.07,a[1]+dz*c+n[1]*.012),((l-q)/2 if dx else .014,.07,(l-q)/2 if dz else .014),'3a3230',yuv=.006,carp=False)
                        if carp: X0,Z0,X1,Z1=a[0]+dx*q,a[1]+dz*q,a[0]+dx*l,a[1]+dz*l; s.engel.append([min(X0,X1)-(.4 if y=='b' else 0),min(Z0,Z1)-(.4 if y=='k' else 0),max(X0,X1)+(.4 if y=='d' else 0),max(Z0,Z1)+(.4 if y=='g' else 0),0,h])
                    q=r_
    def esik(s,o,x0,x1,z0,z1,h,eks,zem='metal',duv='siva',r=BEY,rz=(.6,.6,.6)):   # iki oda arasi gecit, eks: gecis yonu
        s.zemin(o,zem,x0,x1,z0,z1,.003,rz); s.tavan(o,duv,x0,x1,z0,z1,h,r)
        if eks=='x': s.duvar(o,duv,(x0,z0),(x1,z0),0,h,(),r); s.duvar(o,duv,(x1,z1),(x0,z1),0,h,(),r)
        else: s.duvar(o,duv,(x1,z0),(x1,z1),0,h,(),r); s.duvar(o,duv,(x0,z1),(x0,z0),0,h,(),r)
    # --- esya parcalari
    def _don(s,P,N,c,R): return P@np.asarray(R).T+np.array(c,float),N@np.asarray(R).T
    def kut(s,o,m,c,h,r=BEY,yuv=.015,R=None,carp=False,y0=None):
        h=np.maximum(np.array(h,float),1e-4); b=min(yuv,h.min()*.9); P=[];N=[];U=[];I=[];q=OLC.get(m,1)
        def dort(a,n):
            k=len(P); a=np.array(a); f=np.cross(a[1]-a[0],a[2]-a[0]); nn=np.array(n)
            if f@nn.mean(0)<0: a=a[::-1];nn=nn[::-1]
            for v,w in zip(a,nn):
                P.append(v);N.append(w); e=np.argmax(np.abs(nn.mean(0))); U.append((v[2]/q,-v[1]/q) if e==0 else (v[0]/q,v[2]/q) if e==1 else (v[0]/q,-v[1]/q))
            I.extend([(k,k+1,k+2),(k,k+2,k+3)])
        E=np.eye(3)
        for ax in range(3):
            u,v=(ax+1)%3,(ax+2)%3
            for sg in(1,-1):
                n=E[ax]*sg; f=[n*h[ax]+E[u]*a*(h[u]-b)+E[v]*d*(h[v]-b) for a,d in((-1,-1),(1,-1),(1,1),(-1,1))]; dort(f,[n]*4)
            for a in(1,-1):   # kenar pahlari
                for d in(1,-1):
                    n1,n2=E[u]*a,E[v]*d; A=n1*h[u]+n2*(h[v]-b);B=n1*(h[u]-b)+n2*h[v]; e=E[ax]*(h[ax]-b); dort([A-e,A+e,B+e,B-e],[n1,n1,n2,n2])
        for a in(1,-1):
            for d in(1,-1):
                for e in(1,-1):
                    k=len(P); V=[v3(a*h[0],d*(h[1]-b),e*(h[2]-b)),v3(a*(h[0]-b),d*h[1],e*(h[2]-b)),v3(a*(h[0]-b),d*(h[1]-b),e*h[2])]; NN=[v3(a,0,0),v3(0,d,0),v3(0,0,e)]
                    if a*d*e<0: V=V[::-1];NN=NN[::-1]
                    P.extend(V);N.extend(NN);U.extend([(0,0)]*3);I.append((k,k+1,k+2))
        P=np.array(P);N=np.array(N,float)
        if R is not None: P,N=P@np.asarray(R).T,N@np.asarray(R).T
        P=P+np.array(c,float)
        if max(h)>1.1 and not s.hedef: P,N,U,I=bol(P,N,np.array(U,float),np.array(I),1.3)
        s.ag(o,m,P,N,U,I,r)
        if carp: a,b_=P.min(0),P.max(0); s.carp(a[0],a[2],b_[0],b_[2],a[1],b_[1])
    def carp(s,x0,z0,x1,z1,y0=0,y1=2): s.engel.append([x0,z0,x1,z1,y0,y1])
    def torna(s,o,m,c,pr,r=BEY,n=18,R=None,kapali=True,carp=0,a0=0,a1=2*math.pi):   # pr: (yaricap,y)
        pr=np.array(pr,float); t=np.linspace(a0,a1,n+1); P=[];N=[];U=[];I=[]; q=OLC.get(m,1)
        for (r0,y0),(r1,y1) in zip(pr[:-1],pr[1:]):
            k=len(P); d=np.array((y1-y0,-(r1-r0)));l=np.hypot(*d)
            if l<1e-6: continue
            d/=l
            for a in t:
                for rr,yy in((r0,y0),(r1,y1)): P.append((math.cos(a)*rr,yy,math.sin(a)*rr));N.append((math.cos(a)*d[0],d[1],math.sin(a)*d[0]));U.append((a*max(r0,r1)/q,-(yy+rr*(abs(y1-y0)<1e-3))/q))
            for i in range(n): a=k+i*2; I+=[(a,a+1,a+3),(a,a+3,a+2)]
        P=np.array(P);N=np.array(N)
        if R is not None: P,N=P@np.asarray(R).T,N@np.asarray(R).T
        P=P+np.array(c,float); s.ag(o,m,P,N,U,I,r)
        if carp: s.carp(c[0]-carp,c[2]-carp,c[0]+carp,c[2]+carp,P[:,1].min(),P[:,1].max())
    def sil(s,o,m,c,r_,h,r=BEY,n=16,r2=None,R=None,carp=0,b=.01): r2=r_ if r2 is None else r2; b=min(b,h*.4,r_*.4); s.torna(o,m,c,[(0,-h),(r_-b,-h),(r_,-h+b),(r2,h-b),(max(r2-b,0),h),(0,h)],r,n,R,carp=carp)
    def boru(s,o,m,yol,r_,r=BEY,n=8,kes=None):
        Y=np.array(yol,float)
        if len(Y)>2 and kes: Y=yumusat(Y,kes)
        T=np.gradient(Y,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True); u=np.cross(T[0],(0,1,0)) if abs(T[0][1])<.9 else np.cross(T[0],(1,0,0)); u/=np.linalg.norm(u); P=[];N=[];U=[];I=[];L_=0;q=OLC.get(m,1)
        rr=np.broadcast_to(np.asarray(r_,float),(len(Y),)) if np.ndim(r_)==0 or len(np.atleast_1d(r_))==len(Y) else np.interp(np.linspace(0,1,len(Y)),np.linspace(0,1,len(r_)),r_)
        for i,(p,t) in enumerate(zip(Y,T)):
            u=u-t*(u@t);u/=np.linalg.norm(u);w=np.cross(t,u); L_+=np.linalg.norm(p-Y[i-1]) if i else 0
            for j in range(n+1): a=j/n*2*math.pi; d=u*math.cos(a)+w*math.sin(a);P.append(p+d*rr[i]);N.append(d);U.append((j/n*max(1,round(2*math.pi*rr[i]/q*2)),L_/q))
            if i:
                for j in range(n): a=(i-1)*(n+1)+j;b=a+n+1; I+=[(a,a+1,b+1),(a,b+1,b)]
        s.ag(o,m,P,N,U,I,r)
    def yontu(s,o,m,parca,hd,c=(0,0,0),R=None,ol=1.,uvo=None,vurgu=1.,once=None):   # SDF heykelini esya olarak koy
        if once is None: once=s.yontul(parca,hd)
        V,N,F,C=once; q=(uvo or OLC.get(m,1)); V2=V*ol; a=np.abs(N).argmax(1); U=np.where((a==0)[:,None],V2[:,[2,1]]*[1,-1],np.where((a==1)[:,None],V2[:,[0,2]],V2[:,[0,1]]*[1,-1]))/q
        P=V2;Nn=N
        if R is not None: P,Nn=P@np.asarray(R).T,N@np.asarray(R).T
        s.ag(o,m,P+np.array(c,float),Nn,U,F,np.clip(C*vurgu,0,1)); return once
    def yontul(s,parca,hd):
        import fast_simplification as fs; from skimage.measure import marching_cubes
        P=np.array([q for q,_ in parca.L]); art=P[P[:,1]==0]; lo=(art[:,26:29]-art[:,25:26]).min(0)-parca.h*3;hi=(art[:,26:29]+art[:,25:26]).max(0)+parca.h*3
        if parca.sinir: lo=np.maximum(lo,parca.sinir[0]);hi=np.minimum(hi,parca.sinir[1])
        n=np.ceil((hi-lo)/parca.h).astype(int)+1; G=H.izgara(P,lo,parca.h,tuple(int(i) for i in n)); v,f,_,_=marching_cubes(G,0,spacing=(parca.h,)*3); v=v+lo;f=f[:,::-1]
        if len(f)>hd: v,f=fs.simplify(v.astype(np.float32),f.astype(np.int32),target_count=hd,agg=5)
        v=np.ascontiguousarray(v,float); nn=H.yapistir(P,v,1,parca.h*.3); fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); f=f if ((fn*nn[f].sum(1)).sum(1)>0).mean()>.5 else f[:,[0,2,1]]; C=toplu_renk(P,v,max(1.,float((hi-lo).max())/2)); return v,nn,f,C
    # --- cikartma, isik
    def resim(s,o,ad,p,n,boy,don=0,renk=BEY,mat=None,of=.012,ay=None):   # duvara/zemine atlas karesi
        t=s.atlas[ad]; n=np.array(n,float);n/=np.linalg.norm(n); up=v3(0,1,0) if abs(n[1])<.9 else v3(0,0,-1); R=np.cross(up,n);R/=np.linalg.norm(R);up=np.cross(n,R); a=math.radians(don); R,up=R*math.cos(a)+up*math.sin(a),up*math.cos(a)-R*math.sin(a)
        o_=ay or (1. if t[0]!='afis' or not ad.startswith('t_') else 1024/168); w,h=boy,boy/o_; p=np.array(p,float)+n*of; s.yuzey(o,mat or t[0],p-R*w/2+up*h/2,R*w,-up*h,renk,uv=(t[1]+.0005,t[2]+.0005,t[3]-.0005,t[4]-.0005),lm=False,bol=max(.35,boy/3))
    def lamba(s,p,c,g,kat='B',r=.08,yon=None,aci=None): c=L(c)*g; s.isik.append([*p,r,*c,0 if kat=='A' else 1,*(yon or (0,0,0)),math.cos(math.radians(aci)) if aci else -2])
def bol(P,N,U,I,mx):
    for _ in range(6):
        e=[np.linalg.norm(P[I[:,k]]-P[I[:,(k+1)%3]],axis=1) for k in range(3)]; E=np.stack(e,1); m=E.max(1)>mx
        if not m.any(): break
        k=E.argmax(1)[m]; T=I[m]; a=T[np.arange(len(T)),k];b=T[np.arange(len(T)),(k+1)%3];c=T[np.arange(len(T)),(k+2)%3]; nv=len(P)+np.arange(len(T)); P=np.concatenate([P,(P[a]+P[b])/2]);nn=N[a]+N[b];nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9;N=np.concatenate([N,nn]);U=np.concatenate([U,(U[a]+U[b])/2]); I=np.concatenate([I[~m],np.stack([a,nv,c],1),np.stack([nv,b,c],1)])
    return P,N,U,I
def yumusat(Y,k):
    o=[Y[0]]
    for i in range(len(Y)-1):
        p0,p1,p2,p3=Y[max(i-1,0)],Y[i],Y[i+1],Y[min(i+2,len(Y)-1)]
        for t in np.linspace(0,1,k+1)[1:]: o.append(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    return np.array(o)
@njit(parallel=True,fastmath=True,cache=True)
def toplu_renk(P,V,o):
    C=np.zeros((V.shape[0],3))
    for i in prange(V.shape[0]): r,g,b,m,ru,em,kn,_t=renk(P,V[i,0],V[i,1],V[i,2],o); C[i,0]=r+(.16-r)*kn;C[i,1]=g*(1-kn*.97);C[i,2]=b*(1-kn*.97)
    return C

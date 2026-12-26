"""SDF heykel araci: ilkeller -> yuvey -> sadelestirme -> UV -> doku pisirme -> iskeletli GLB."""
import math,json,struct,io,numpy as np
from numba import njit,prange
from PIL import Image
EL,KAP,TOR,KUT,SIL,FIR,GUL,DUZ,ROM=range(9)   # elipsoit, kapsul, halka, kutu, silindir, firfir halka, gulus yuzeyi, duzlem
ART,EKS,KES,BOYA=range(4)
PLA,PEL,DERI,DIS,MET,GOZ,KUM,AYN,MUM=range(9)     # malzeme
N=44
@njit(fastmath=True,cache=True)
def ilkel(q,x,y,z):
    X=x-q[8];Y=y-q[9];Z=z-q[10]; t=int(q[0])
    a=q[11]*X+q[12]*Y+q[13]*Z; b=q[14]*X+q[15]*Y+q[16]*Z; c=q[17]*X+q[18]*Y+q[19]*Z
    s0,s1,s2,s3,s4=q[20],q[21],q[22],q[23],q[24]
    if t==0:
        k0=math.sqrt((a/s0)**2+(b/s1)**2+(c/s2)**2); k1=math.sqrt((a/s0**2)**2+(b/s1**2)**2+(c/s2**2)**2)
        return k0*(k0-1)/k1 if k1>1e-9 else -min(s0,s1,s2)
    if t==1:   # yuvarlak koni: s0..2 = b-a, s3=ra, s4=rb
        l2=s0*s0+s1*s1+s2*s2; h=(X*s0+Y*s1+Z*s2)/l2; rr=s3-s4; ll=math.sqrt(max(l2-rr*rr,1e-9)); dik=math.sqrt(max(0.,(X-s0*h)**2+(Y-s1*h)**2+(Z-s2*h)**2)); h=h+dik*rr/ll/math.sqrt(l2); h=min(1.,max(0.,h))
        return math.sqrt((X-s0*h)**2+(Y-s1*h)**2+(Z-s2*h)**2)-(s3-rr*h)
    if t==2: r=math.sqrt((a/s2)**2+(c/s3)**2)-s0; return math.sqrt(r*r+b*b)-s1
    if t==3:
        u=abs(a)-s0+s3;v=abs(b)-s1+s3;w=abs(c)-s2+s3; return math.sqrt(max(u,0.)**2+max(v,0.)**2+max(w,0.)**2)+min(max(u,max(v,w)),0.)-s3
    if t==4: u=math.sqrt(a*a+c*c)-(s0+(s2-s0)*min(1.,max(0.,b/s1*.5+.5)))+s3; v=abs(b)-s1+s3; return math.sqrt(max(u,0.)**2+max(v,0.)**2)+min(max(u,v),0.)-s3
    if t==5:
        r=math.sqrt(a*a+c*c); th=math.atan2(c,a); e=(r-s0)/s1; dy=b-math.sin(th*s4)*s3*min(1.,max(0.,e+.9)); return max(abs(dy)-s2,abs(r-s0)-s1)*.55
    if t==6: g=2*s0*a+s3*(1 if a>0 else -1)*0; return (b-(s0*a*a+s1*c))/math.sqrt(1+(2*s0*a)**2+s1*s1)
    if t==8: u=(abs(a)/s0+abs(b)/s1-1)*s0*s1/math.sqrt(s0*s0+s1*s1); return max(u,abs(c)-s2)
    return b
@njit(fastmath=True,cache=True)
def alan(P,x,y,z):
    d=1e9
    for i in range(P.shape[0]):
        q=P[i]; op=int(q[1])
        if op==3: continue
        if op==0 and q[25]>0:
            u=math.sqrt((x-q[26])**2+(y-q[27])**2+(z-q[28])**2)-q[25]
            if u>d+q[2]: continue
        e=ilkel(q,x,y,z); k=q[2]
        if op==0: h=max(k-abs(d-e),0.)/k; d=min(d,e)-h*h*k*.25
        elif op==1: h=max(k-abs(-e-d),0.)/k; d=max(d,-e)+h*h*k*.25
        else: h=max(k-abs(d-e),0.)/k; d=max(d,e)+h*h*k*.25
    return d
@njit(fastmath=True,cache=True)
def hs(i,j,k,s): 
    n=(i*374761393+j*668265263+k*2147483647+s*1274126177)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; return ((n^(n>>16))&0xffff)/65535.
@njit(fastmath=True,cache=True)
def gur(x,y,z,s):
    i=math.floor(x);j=math.floor(y);k=math.floor(z);u=x-i;v=y-j;w=z-k;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);i=int(i);j=int(j);k=int(k);r=0.
    for a in range(2):
        for b in range(2):
            for c in range(2): r+=hs(i+a,j+b,k+c,s)*(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)
    return r
@njit(fastmath=True,cache=True)
def fbm(x,y,z,s,o):
    r=0.;a=.5;t=0.
    for q in range(o): r+=a*gur(x,y,z,s+q);t+=a;a*=.5;x=x*2.03+1.7;y=y*2.03+9.2;z=z*2.03+4.1
    return r/t
@njit(fastmath=True,cache=True)
def vor(x,y,z,s):
    i=int(math.floor(x));j=int(math.floor(y));k=int(math.floor(z));f1=9.;f2=9.
    for a in range(-1,2):
        for b in range(-1,2):
            for c in range(-1,2):
                u=i+a+hs(i+a,j+b,k+c,s)-x;v=j+b+hs(i+a,j+b,k+c,s+7)-y;w=k+c+hs(i+a,j+b,k+c,s+13)-z;d=math.sqrt(u*u+v*v+w*w)
                if d<f1: f2=f1;f1=d
                elif d<f2: f2=d
    return f1,f2
@njit(fastmath=True,cache=True)
def ys(a,b,x): t=min(1.,max(0.,(x-a)/(b-a))); return t*t*(3-2*t)
@njit(fastmath=True,cache=True)
def ince(m,x,y,z,o):  # malzemeye gore ince yukseklik; o: olcek (1 = insan boyu)
    x=x/o;y=y/o;z=z/o
    if m==0: f1,f2=vor(x*3.1+fbm(x*9,y*9,z*9,3,3)*.8,y*3.1+fbm(x*9,y*9,z*9,5,3)*.8,z*3.1,11); c=1-ys(0.,.028,f2-f1); return (-c*.0035*ys(.46,.6,fbm(x*2,y*2,z*2,21,2))+fbm(x*30,y*30,z*30,2,3)*.0006)*o
    if m==1: return (fbm(x*120,y*60,z*120,4,2)*.0007+fbm(x*22,y*16,z*22,6,3)*.0012)*o
    if m==2: f1,f2=vor(x*46,y*46,z*46,8); r=fbm(x*7+y*2,y*26,z*7,9,3); return (ys(0,.4,f2-f1)*.0002+r*.0020+fbm(x*90,y*90,z*90,10,2)*.0003)*o
    if m==3: return (fbm(x*70,y*9,z*70,12,3)*.0022)*o
    if m==4: return (fbm(x*24,y*24,z*24,14,4)*.0014)*o
    if m==6: return (fbm(x*170,y*170,z*170,15,2)*.0006+fbm(x*14,y*22,z*14,16,3)*.0022)*o
    if m==8: return (fbm(x*16,y*5,z*16,18,3)*.0050+fbm(x*60,y*40,z*60,19,2)*.0006)*o
    return 0.
@njit(fastmath=True,cache=True)
def renk(P,x,y,z,o):   # renk rgb, malzeme, puruz, isima, kan, tuy
    d=1e9; r=g=b=0.; m=0; ru=.5; em=0.; kn=0.; en=1e9; ty=0.
    for i in range(P.shape[0]):
        q=P[i]; op=int(q[1])
        if op==1 or op==2:
            if op==1 and q[5]>=0:
                e=ilkel(q,x,y,z); w=1-ys(0.,max(q[2],.004*o),abs(e)) if e<.02*o else 0.
                if w>0: r+=(q[5]-r)*w;g+=(q[6]-g)*w;b+=(q[7]-b)*w;ru+=(q[31]-ru)*w;ty*=1-w
            continue
        if op==0 and q[25]>0:
            u=math.sqrt((x-q[26])**2+(y-q[27])**2+(z-q[28])**2)-q[25]
            if u>d+q[2]+.02*o: continue
        e=ilkel(q,x,y,z); k=max(q[2],1e-5); R=q[5];G=q[6];B=q[7]
        if q[30]>0:   # desen
            a=q[11]*(x-q[8])+q[12]*(y-q[9])+q[13]*(z-q[10]); bb=q[14]*(x-q[8])+q[15]*(y-q[9])+q[16]*(z-q[10]); c=q[17]*(x-q[8])+q[18]*(y-q[9])+q[19]*(z-q[10]); t=int(q[30]); f=q[35]; w=0.
            if t==1: v=math.sin(math.atan2(c,a)*f); w=ys(-.08,.08,v)
            elif t==2: v=math.sin(bb*f*6.2832); w=ys(-.1,.1,v)
            elif t==3: u=math.atan2(c,a)*f/6.2832+.25*(math.floor(bb*f*.8)%2)*2;v=bb*f*.8; u-=math.floor(u);v-=math.floor(v); w=1-ys(.24,.28,math.hypot(u-.5,v-.5))
            elif t==4: u=math.atan2(c,a)*f/6.2832;v=bb*f*.9;w=ys(-.04,.04,math.sin(u*6.2832)*math.sin(v*3.1416))
            elif t==5: w=ys(-.25*q[36],.25*q[36],bb+(fbm(x/o*4,y/o*4,z/o*4,31,3)-.5)*q[36])
            R+=(q[32]-R)*w;G+=(q[33]-G)*w;B+=(q[34]-B)*w
        if op==3:
            w=1-ys(-k,k,e+(fbm(x*24/o,y*24/o,z*24/o,33,3)-.5)*q[37]*2)
            if q[38]>0: kn+=(1-kn)*w*q[38]
            else: r+=(R-r)*w;g+=(G-g)*w;b+=(B-b)*w; ru+=(q[31]-ru)*w; em+=(q[39]-em)*w
            if w>.5 and q[4]>=0: m=int(q[4])
            if q[38]<=0: ty+=((q[40] if q[40]>=0 else (1. if int(q[4])==1 else 0.))-ty)*w
            else: ty*=1-.5*w
            continue
        if i==0 or d>1e8: h=1.
        else: h=min(1.,max(0.,.5+.5*(d-e)/max(k*.6,.002*o)))
        r+=(R-r)*h;g+=(G-g)*h;b+=(B-b)*h;ru+=(q[31]-ru)*h;em+=(q[39]-em)*h;ty+=((q[40] if q[40]>=0 else (1. if int(q[4])==1 else 0.))-ty)*h
        if h>.5: m=int(q[4])
        hh=max(k-abs(d-e),0.)/k; d=min(d,e)-hh*hh*k*.25
    return r,g,b,m,ru,em,kn,ty
@njit(fastmath=True,cache=True)
def egim(P,x,y,z,e):
    a=alan(P,x+e,y-e,z-e);b=alan(P,x-e,y-e,z+e);c=alan(P,x-e,y+e,z-e);d=alan(P,x+e,y+e,z+e); u=a-b-c+d;v=-a-b+c+d;w=-a+b-c+d; l=math.sqrt(u*u+v*v+w*w)+1e-20; return u/l,v/l,w/l
@njit(parallel=True,fastmath=True,cache=True)
def izgara(P,o,h,n):
    K=4; nx,ny,nz=n; cx=nx//K+2;cy=ny//K+2;cz=nz//K+2; C=np.empty((cx,cy,cz),np.float32); G=np.empty((nx,ny,nz),np.float32)
    for i in prange(cx):
        for j in range(cy):
            for k in range(cz): C[i,j,k]=alan(P,o[0]+i*K*h,o[1]+j*K*h,o[2]+k*K*h)
    for i in prange(nx):
        for j in range(ny):
            for k in range(nz):
                c=C[(i+2)//K,(j+2)//K,(k+2)//K]; G[i,j,k]=c if abs(c)>h*K*2.2 else alan(P,o[0]+i*h,o[1]+j*h,o[2]+k*h)
    return G
@njit(parallel=True,fastmath=True,cache=True)
def yapistir(P,V,adim,e):
    U=np.empty_like(V)
    for i in prange(V.shape[0]):
        x,y,z=V[i]
        for _ in range(adim): d=alan(P,x,y,z);a,b,c=egim(P,x,y,z,e);d=max(-e*6,min(e*6,d));x-=a*d;y-=b*d;z-=c*d
        V[i,0]=x;V[i,1]=y;V[i,2]=z; a,b,c=egim(P,x,y,z,e); U[i,0]=a;U[i,1]=b;U[i,2]=c
    return U
@njit(parallel=True,fastmath=True,cache=True)
def agirlik(P,V,nk,s):
    W=np.zeros((V.shape[0],nk),np.float32)
    for i in prange(V.shape[0]):
        x,y,z=V[i]; dm=1e9; D=np.full(nk,1e9)
        for j in range(P.shape[0]):
            q=P[j]
            if int(q[1])!=0: continue
            e=ilkel(q,x,y,z); b=int(q[3]); 
            if e<D[b]: D[b]=e
            if e<dm: dm=e
        for b in range(nk):
            if D[b]<1e8: W[i,b]=math.exp(-(D[b]-dm)/s)
    return W
@njit(parallel=True,fastmath=True,cache=True)
def pisir(Ps,PO,sahip,X,NN,T,B,o,ao_r,KIR):   # her texel: renk3, n2, puruz, kan, isima, ao
    R=np.zeros((X.shape[0],10),np.float32)
    for i in prange(X.shape[0]):
        P=Ps[PO[sahip[i]]:PO[sahip[i]+1]]; x,y,z=X[i]; e=.0012*o
        for _ in range(3): d=alan(P,x,y,z);a,b,c=egim(P,x,y,z,e);d=max(-.03*o,min(.03*o,d));x-=a*d;y-=b*d;z-=c*d
        nx,ny,nz=egim(P,x,y,z,e); r,g,bb,m,ru,em,kn,ty=renk(P,x,y,z,o)
        h0=ince(m,x,y,z,o); q=.0011*o; hx=(ince(m,x+q,y,z,o)-h0)/q;hy=(ince(m,x,y+q,z,o)-h0)/q;hz=(ince(m,x,y,z+q,o)-h0)/q; dt=hx*nx+hy*ny+hz*nz
        mx=nx-(hx-dt*nx);my=ny-(hy-dt*ny);mz=nz-(hz-dt*nz); l=math.sqrt(mx*mx+my*my+mz*mz);mx/=l;my/=l;mz/=l
        ao=0.;w=1.;tw=0.
        for k in range(1,6):
            u=ao_r*k*k/25.; dd=1e9
            for pp in range(PO.shape[0]-1):
                v=alan(Ps[PO[pp]:PO[pp+1]],x+nx*u,y+ny*u,z+nz*u); dd=min(dd,v)
            ao+=w*max(0.,u-max(dd,0.))/u;tw+=w;w*=.75
        ao=1-ao/tw; X_=x/o;Y_=y/o;Z_=z/o
        kir=ys(.45,.8,fbm(X_*5,Y_*5,Z_*5,41,4)); kir=min(1.,kir*KIR+(1-ao)*.55); kk=1.
        if m==0: f1,f2=vor(X_*3.1+fbm(X_*9,Y_*9,Z_*9,3,3)*.8,Y_*3.1+fbm(X_*9,Y_*9,Z_*9,5,3)*.8,Z_*3.1,11); kk=1-.85*(1-ys(0.,.03,f2-f1))*ys(.46,.6,fbm(X_*2,Y_*2,Z_*2,21,2))
        elif m==1 or m==6: kk=.86+.28*fbm(X_*150,Y_*60,Z_*150,4,2)
        elif m==2: f1,f2=vor(X_*46,Y_*46,Z_*46,8); kk=(.90+.10*ys(0,.3,f2-f1))*(.80+.40*fbm(X_*7+Y_*2,Y_*26,Z_*7,9,3))
        elif m==3: kk=.8+.3*fbm(X_*70,Y_*9,Z_*70,12,3)
        elif m==4: pas=ys(.5,.62,fbm(X_*6,Y_*6,Z_*6,17,5)); r+=(.30-r)*pas;g+=(.13-g)*pas;bb+=(.055-bb)*pas;ru+=(.85-ru)*pas
        kv=0. if m==5 or m==7 else kir*(.72 if m!=0 else .5); r=r*kk*(1-kv*.72);g=g*kk*(1-kv*.82);bb=bb*kk*(1-kv*.9)
        N0,N1,N2=NN[i]; # T,B,N tabaninda coz
        t0,t1,t2=T[i];b0,b1,b2=B[i]; A=t0*t0+t1*t1+t2*t2;Bq=t0*b0+t1*b1+t2*b2;C=b0*b0+b1*b1+b2*b2;mt=mx*t0+my*t1+mz*t2;mb=mx*b0+my*b1+mz*b2;de=A*C-Bq*Bq
        if abs(de)<1e-12: nt=0.;nb=0.
        else: nt=(mt*C-mb*Bq)/de;nb=(A*mb-Bq*mt)/de
        nn=max(.15,mx*N0+my*N1+mz*N2); l=math.sqrt(nt*nt+nb*nb+nn*nn)
        R[i,0]=r;R[i,1]=g;R[i,2]=bb;R[i,3]=nt/l;R[i,4]=nb/l;R[i,5]=0. if m==7 else max(.09,min(1.,ru+.25*kir*(m!=5)));R[i,6]=kn*(1-ys(.35,.75,fbm(X_*14,Y_*14,Z_*14,51,4))*.8);R[i,7]=em;R[i,8]=max(0.,min(1.,ao));R[i,9]=ty
    return R
@njit(parallel=True,fastmath=True,cache=True)
def bak(Ps,PO,goz,sag,yuk,ile,w,h,fov,o,uz,kan):  # hizli onizleme
    I=np.zeros((h,w,3),np.float32)
    for j in prange(h):
        for i in range(w):
            u=(i-w/2)/h*fov;v=(h/2-j)/h*fov; dx=ile[0]+sag[0]*u+yuk[0]*v;dy=ile[1]+sag[1]*u+yuk[1]*v;dz=ile[2]+sag[2]*u+yuk[2]*v; l=math.sqrt(dx*dx+dy*dy+dz*dz);dx/=l;dy/=l;dz/=l; t=0.;vur=-1
            for s in range(110):
                x=goz[0]+dx*t;y=goz[1]+dy*t;z=goz[2]+dz*t; d=1e9;pp=0
                for p in range(PO.shape[0]-1):
                    e=alan(Ps[PO[p]:PO[p+1]],x,y,z)
                    if e<d:d=e;pp=p
                if d<.0008*o: vur=pp;break
                t+=d*.9
                if t>uz: break
            if vur<0: I[j,i]=(.05,.055,.07);continue
            P=Ps[PO[vur]:PO[vur+1]]; nx,ny,nz=egim(P,x,y,z,.001*o); r,g,b,m,ru,em,kn,ty=renk(P,x,y,z,o)
            q=.0012*o;h0=ince(m,x,y,z,o);hx=(ince(m,x+q,y,z,o)-h0)/q;hy=(ince(m,x,y+q,z,o)-h0)/q;hz=(ince(m,x,y,z+q,o)-h0)/q;nx-=hx;ny-=hy;nz-=hz;l=math.sqrt(nx*nx+ny*ny+nz*nz);nx/=l;ny/=l;nz/=l
            kn*=kan; r+=(.2-r)*kn;g+=(.005-g)*kn;b+=(.01-b)*kn; ru+=(.15-ru)*kn
            ao=0.
            for k in range(1,5):
                uu=.05*k*o;dd=1e9
                for p in range(PO.shape[0]-1): dd=min(dd,alan(Ps[PO[p]:PO[p+1]],x+nx*uu,y+ny*uu,z+nz*uu))
                ao+=max(0.,uu-dd)/uu*.25
            ao=max(0.,1-ao)
            for L in range(3):
                lx,ly,lz,kr,kg,kb=(.55,.6,.58,2.2,2.0,1.75) if L==0 else ((-.75,.25,-.6,.9,1.2,1.7) if L==1 else (-.6,.1,.75,.35,.4,.5))
                lx2=lx*ile[2]*-1+lz*ile[0]*-1;lz2=lx*ile[0]*1+lz*ile[2]*-1; 
                nl=max(0.,nx*lx2+ny*ly+nz*lz2); ha=lx2-dx;hb=ly-dy;hc=lz2-dz;l=math.sqrt(ha*ha+hb*hb+hc*hc);nh=max(0.,(nx*ha+ny*hb+nz*hc)/l);sp=nh**(2/(ru*ru+.02))*(.04+.25*(1-ru))
                I[j,i,0]+=(r*nl+sp*nl)*kr;I[j,i,1]+=(g*nl+sp*nl)*kg;I[j,i,2]+=(b*nl+sp*nl)*kb
            I[j,i,0]=(I[j,i,0]+r*.16)*(.25+.75*ao)+em*r*3;I[j,i,1]=(I[j,i,1]+g*.17)*(.25+.75*ao)+em*g*3;I[j,i,2]=(I[j,i,2]+b*.2)*(.25+.75*ao)+em*b*3
    return I
# ---------- DSL
def rot(x=0,y=0,z=0):
    cx,sx,cy,sy,cz,sz=[f(math.radians(v)) for v in(x,y,z) for f in(math.cos,math.sin)]
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
def yone(d):  # y eksenini d yonune ceviren matris
    d=np.array(d,float);d/=np.linalg.norm(d); a=np.array([1,0,0.]) if abs(d[0])<.9 else np.array([0,0,1.]); x=np.cross(a,d);x/=np.linalg.norm(x); return np.stack([x,d,np.cross(x,d)],1)
def hx(s): 
    if not isinstance(s,str): return s
    c=[int(s[i:i+2],16)/255 for i in(0,2,4)]; return [v**2.2 for v in c]
class Parca:
    def __init__(s,ad,ucgen,ucgen2,adim,sinir=None): s.ad,s.u,s.u2,s.h,s.L,s.sinir=ad,ucgen,ucgen2,adim,[],sinir
    def ekle(s,tip,c,boy,r='ffffff',kemik=0,k=.02,op=ART,R=None,mat=PLA,pu=.5,desen=0,r2=None,f=1,f2=1,em=0,kan=0,dag=0,olc=None,tuy=-1):
        q=np.zeros(N); q[0]=tip;q[1]=op;q[2]=k;q[3]=-1;q[4]=mat; q[5:8]=hx(r) if r is not None else -1; q[8:11]=c; R=np.eye(3) if R is None else np.array(R); q[11:20]=R.T.ravel(); q[20:20+len(boy)]=boy
        if op==ART:
            if tip==EL: q[25]=max(boy);q[26:29]=c
            elif tip==KAP: q[25]=np.linalg.norm(boy[:3])/2+max(boy[3:5]);q[26:29]=np.array(c)+np.array(boy[:3])/2
            elif tip==TOR: q[25]=boy[0]*max(boy[2:4])+boy[1];q[26:29]=c
            elif tip==KUT: q[25]=np.linalg.norm(boy[:3]);q[26:29]=c
            elif tip==SIL: q[25]=math.hypot(max(boy[0],boy[2]),boy[1]);q[26:29]=c
            elif tip==ROM: q[25]=max(boy[:3])*1.2;q[26:29]=c
            elif tip==FIR: q[25]=boy[0]+boy[1]+boy[3];q[26:29]=c
        q[30]=desen;q[31]=pu;q[32:35]=hx(r2) if r2 else 0;q[35]=f;q[36]=f2;q[37]=dag;q[38]=kan;q[39]=em;q[40]=tuy; s.L.append((q,kemik)); return s
    def el(s,c,r,renk='ffffff',kemik=0,**k): return s.ekle(EL,c,[r]*3 if np.isscalar(r) else r,renk,kemik,**k)
    def kap(s,a,b,ra,rb,renk='ffffff',kemik=0,**k): return s.ekle(KAP,a,list(np.array(b,float)-np.array(a,float))+[ra,rb],renk,kemik,R=yone(np.array(b,float)-np.array(a,float)),**k)
    def zin(s,P,r,renk='ffffff',kemik=0,**k):
        for i in range(len(P)-1): s.kap(P[i],P[i+1],r[i],r[i+1],renk,kemik[i] if isinstance(kemik,(list,tuple)) else kemik,**k)
        return s
    def tor(s,c,R_,r,renk='ffffff',kemik=0,sx=1,sz=1,**k): return s.ekle(TOR,c,[R_,r,sx,sz],renk,kemik,**k)
    def kut(s,c,h,renk='ffffff',kemik=0,yuv=.01,**k): return s.ekle(KUT,c,list(h)+[yuv],renk,kemik,**k)
    def sil(s,c,r,h,renk='ffffff',kemik=0,r2_=None,yuv=.005,**k): return s.ekle(SIL,c,[r,h,r if r2_ is None else r2_,yuv],renk,kemik,**k)
    def fir(s,c,R_,g,kal,dal,n,renk='ffffff',kemik=0,**k): return s.ekle(FIR,c,[R_,g,kal,dal,n],renk,kemik,**k)
    def gul(s,c,eg,z,**k): return s.ekle(GUL,c,[eg,z],None,0,**k)
    def rom(s,c,h,renk='ffffff',kemik=0,**k): return s.ekle(ROM,c,h,renk,kemik,**k)
    def duz(s,c,yon,**k): return s.ekle(DUZ,c,[0],None,0,R=yone(yon),**k)
class Model:
    def __init__(s,ad,olcek=1.,kir=.25): s.ad,s.o,s.P,s.K,s.kir=ad,olcek,[],[],kir
    def kemik(s,ad,ana,p): s.K.append((ad,ana,p))
    def parca(s,*a,**k): p=Parca(*a,**k); s.P.append(p); return p
    def derle(s,secim=None):
        kad=[k[0] for k in s.K]; L=[];O=[0]
        for p in s.P:
            if secim and p.ad not in secim: continue
            A=np.array([q for q,_ in p.L]); A[:,3]=[kad.index(k) if isinstance(k,str) else k for _,k in p.L]; L.append(A);O.append(O[-1]+len(A))
        return np.ascontiguousarray(np.concatenate(L)),np.array(O)
    def pozla(s,P,O,poz,secim=None):   # onizleme icin iskelet pozu: {kemik:(rx,ry,rz[,olcek])}
        kad=[k[0] for k in s.K]; G=[]
        for i,(a,ana,p) in enumerate(s.K):
            v=poz.get(a,(0,0,0)); ob=np.array(p,float); yr=ob-(np.array(s.K[kad.index(ana)][2],float) if ana else 0); R0,t0=G[kad.index(ana)] if ana else (np.eye(3),np.zeros(3)); kay=np.array(v[3],float) if len(v)>3 else 0; G.append((R0@rot(*v[:3]),t0+R0@(yr+kay)))
        sir=[p for p in s.P if not secim or p.ad in secim]
        for j,p in enumerate(sir):
            ilk=next(kad.index(k) if isinstance(k,str) else k for (q,k) in p.L if q[1]==0)
            for i in range(O[j],O[j+1]):
                q=P[i]; b=int(q[3]) if q[1]==0 else (int(q[3]) if q[3]>0 else ilk); R,t=G[b]; o=np.array(s.K[b][2],float); q[8:11]=R@(q[8:11]-o)+t; q[26:29]=R@(q[26:29]-o)+t; q[11:20]=(R@q[11:20].reshape(3,3).T).T.ravel()
                if q[0]==1: q[20:23]=R@q[20:23]
    def onizle(s,yol,acilar=((0,0),),hedef=(0,1.2,0),uzak=4,fov=.75,w=420,h=640,kan=1.,secim=None,poz=None):
        P,O=s.derle(secim); im=[]
        if poz: s.pozla(P,O,poz,secim)
        for ya,eg in acilar:
            a,b=math.radians(ya),math.radians(eg); ile=-np.array([math.sin(a)*math.cos(b),math.sin(b),math.cos(a)*math.cos(b)]); sag=np.array([math.cos(a),0,-math.sin(a)]); yuk=np.cross(sag,ile); goz=np.array(hedef,float)-ile*uzak
            I=bak(P,O,goz,sag,yuk,ile,w,h,fov,s.o,uzak*2.5,kan); im.append(I)
        I=np.concatenate(im,1); I=I*(2.51*I+.03)/(I*(2.43*I+.59)+.14); Image.fromarray((np.clip(I,0,1)**(1/2.2)*255).astype(np.uint8)).save(yol,quality=90)
    def uret(s,cik,seviye=0,doku=2048,sw=.03,q=88):
        import fast_simplification as fs,xatlas; from skimage.measure import marching_cubes; from scipy.ndimage import distance_transform_edt
        Pt,O=s.derle(); V=[];F=[];S=[];NR=[];nv=0
        for i,p in enumerate(s.P):
            P=Pt[O[i]:O[i+1]]; art=P[P[:,1]==0]; lo=(art[:,26:29]-art[:,25:26]).min(0)-p.h*3;hi=(art[:,26:29]+art[:,25:26]).max(0)+p.h*3
            if p.sinir: lo=np.maximum(lo,p.sinir[0]);hi=np.minimum(hi,p.sinir[1])
            n=np.ceil((hi-lo)/p.h).astype(int)+1; G=izgara(P,lo,p.h,(int(n[0]),int(n[1]),int(n[2])))
            v,f,_,_=marching_cubes(G,0,spacing=(p.h,)*3); v=v+lo; f=f[:,::-1]
            hd=p.u2 if seviye else p.u
            if len(f)>hd: v,f=fs.simplify(v.astype(np.float32),f.astype(np.int32),target_count=hd,agg=4)
            v=np.ascontiguousarray(v,np.float64); nn=yapistir(P,v,2,p.h*.25); V.append(v);F.append(f+nv);S.append(np.full(len(v),i));NR.append(nn);nv+=len(v)
        V,F,S,NR=map(np.concatenate,(V,F,S,NR)); at=xatlas.Atlas(); at.add_mesh(V.astype(np.float32),F.astype(np.uint32),NR.astype(np.float32)); po=xatlas.PackOptions(); po.resolution=doku;po.padding=4;po.bilinear=True; co=xatlas.ChartOptions(); co.max_iterations=2; at.generate(co,po); vm,F2,uv=at[0]
        gw,gh=at.width,at.height; uv=uv*np.array([gw,gh])/max(gw,gh); V=V[vm];NR=NR[vm];S=S[vm]; F2=F2.astype(np.int64)
        fn=np.cross(V[F2[:,1]]-V[F2[:,0]],V[F2[:,2]]-V[F2[:,0]]); ters=(fn*NR[F2].sum(1)).sum(1)<0
        if ters.mean()>.5: F2=F2[:,[0,2,1]]
        D=doku; ti,bc=raster(uv*D,F2,D); m=ti>=0; t=ti[m]; w=bc[m]; tr=F2[t]; X=(V[tr]*w[...,None]).sum(1); NN=(NR[tr]*w[...,None]).sum(1);NN/=np.linalg.norm(NN,axis=1,keepdims=True)+1e-12
        e1=V[tr[:,1]]-V[tr[:,0]];e2=V[tr[:,2]]-V[tr[:,0]];s1=uv[tr[:,1]]-uv[tr[:,0]];s2=uv[tr[:,2]]-uv[tr[:,0]]; ps=(np.cross(e1,e2)*NN).sum(1)<0; e1[ps],e2[ps]=e2[ps],e1[ps].copy(); s1[ps],s2[ps]=s2[ps],s1[ps].copy()
        q1=np.cross(e2,NN);q0=np.cross(NN,e1);T=q1*s1[:,:1]+q0*s2[:,:1];B=q1*s1[:,1:]+q0*s2[:,1:]; dt=np.sqrt(np.maximum((T*T).sum(1),(B*B).sum(1)))[:,None]+1e-20
        R=pisir(Pt,O,S[tr[:,0]].astype(np.int64),X,NN,T/dt,B/dt,s.o,.16*s.o,s.kir); A=np.zeros((D,D,10),np.float32);A[...,5]=.6;A[...,8]=1;A[m]=R; ix=distance_transform_edt(~m,return_distances=False,return_indices=True); A=A[ix[0],ix[1]]
        c=np.clip(A[...,:3],0,1)**(1/2.2); nm=np.stack([A[...,3]*.5+.5,A[...,4]*.5+.5,np.clip(A[...,5],0,1)],-1); mk=np.clip(A[...,6:9],0,1)
        ek='_m' if seviye else ''
        for a,b in(('_c',c),('_n',nm),('_x',mk)): Image.fromarray((b*255+.5).astype(np.uint8)).save(f'{cik}/{s.ad}{ek}{a}.webp',quality=q,method=4)
        if A[...,9].max()>.05: Image.fromarray((np.clip(A[...,9],0,1)*255+.5).astype(np.uint8)).resize((512,512),Image.BOX).save(f'{cik}/{s.ad}{ek}_k.webp',quality=90,method=4)
        kad=[k[0] for k in s.K]; J=W=None
        if s.K:
            W=np.zeros((len(V),len(s.K)),np.float32)
            for i in range(len(s.P)): mm=S==i; W[mm]=agirlik(Pt[O[i]:O[i+1]],np.ascontiguousarray(V[mm]),len(s.K),sw*s.o)
            J=np.argsort(-W,1)[:,:4]; W=np.take_along_axis(W,J,1); W[W<W[:,:1]*.02]=0; W/=W.sum(1,keepdims=True)+1e-9
        glb(f'{cik}/{s.ad}{ek}.glb',V,NR,uv,F2,J,W,s.K); print(s.ad+ek,len(V),'kose',len(F2),'ucgen',f'doluluk {m.mean():.2f}',flush=True)
@njit(cache=True)
def raster(uv,F,D):
    T=np.full((D,D),-1,np.int64);B=np.zeros((D,D,3),np.float32)
    for i in range(F.shape[0]):
        a=uv[F[i,0]];b=uv[F[i,1]];c=uv[F[i,2]]; ar=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(ar)<1e-9: continue
        for y in range(max(0,int(min(a[1],b[1],c[1])-1)),min(D,int(max(a[1],b[1],c[1])+2))):
            for x in range(max(0,int(min(a[0],b[0],c[0])-1)),min(D,int(max(a[0],b[0],c[0])+2))):
                px=x+.5;py=y+.5; w1=((px-a[0])*(c[1]-a[1])-(py-a[1])*(c[0]-a[0]))/ar; w2=((b[0]-a[0])*(py-a[1])-(b[1]-a[1])*(px-a[0]))/ar; w0=1-w1-w2; e=-.0001
                if w0>=e and w1>=e and w2>=e: T[y,x]=i;B[y,x,0]=w0;B[y,x,1]=w1;B[y,x,2]=w2
    return T,B
def glb(yol,V,NR,uv,F,J=None,W=None,K=()):
    bl=b'';acc=[];bv=[]
    def ek(a,ct,tp,hed=34962,mm=False,norm=False):
        nonlocal bl
        b=a.tobytes(); b+=b'\0'*(-len(b)%4); bv.append(dict(buffer=0,byteOffset=len(bl),byteLength=len(b),**({'target':hed} if hed else {}))); 
        if hed==34962 and a.strides[0] and a.ndim>1: bv[-1]['byteStride']=a.strides[0]
        bl+=b; d=dict(bufferView=len(bv)-1,componentType=ct,count=len(a),type=tp)
        if mm: d['min']=a.min(0).tolist();d['max']=a.max(0).tolist()
        if norm: d['normalized']=True
        acc.append(d); return len(acc)-1
    n8=np.zeros((len(V),4),np.int8);n8[:,:3]=np.round(NR*127); at=dict(POSITION=ek(V.astype(np.float32),5126,'VEC3',mm=True),NORMAL=ek(n8,5120,'VEC3',norm=True),TEXCOORD_0=ek(np.round(np.clip(uv,0,1)*65535).astype(np.uint16),5123,'VEC2',norm=True))
    if J is not None:
        if J.shape[1]<4: e=np.zeros((len(J),4-J.shape[1])); J=np.hstack([J,e]); W=np.hstack([W,e])   # glTF dort kemik ister
        w=np.round(W*255).astype(np.int32); w[:,0]+=255-w.sum(1); at['JOINTS_0']=ek(J.astype(np.uint8),5121,'VEC4');at['WEIGHTS_0']=ek(w.astype(np.uint8),5121,'VEC4',norm=True)
    ix=ek(F.astype(np.uint32 if len(V)>65535 else np.uint16).ravel(),5125 if len(V)>65535 else 5123,'SCALAR',34963)
    g=dict(asset=dict(version='2.0'),extensionsUsed=['KHR_mesh_quantization'],extensionsRequired=['KHR_mesh_quantization'],meshes=[dict(primitives=[dict(attributes=at,indices=ix)])],nodes=[dict(mesh=0,name='govde')],scenes=[dict(nodes=[0])],scene=0)
    if J is not None:
        ad=[k[0] for k in K]; ibm=np.zeros((len(K),16),np.float32)
        for i,(a,ana,p) in enumerate(K):
            pp=np.array(p,float); q=pp-(np.array(K[ad.index(ana)][2],float) if ana else 0); g['nodes'].append(dict(name=a,translation=q.tolist())); M=np.eye(4);M[3,:3]=-pp; ibm[i]=M.ravel()
        for i,(a,ana,p) in enumerate(K):
            if ana: g['nodes'][1+ad.index(ana)].setdefault('children',[]).append(i+1)
        g['skins']=[dict(joints=list(range(1,len(K)+1)),inverseBindMatrices=ek(ibm,5126,'MAT4',None))]; g['nodes'][0]['skin']=0; g['scenes'][0]['nodes']+=[i+1 for i,k in enumerate(K) if not k[1]]
    g.update(buffers=[dict(byteLength=len(bl))],bufferViews=bv,accessors=acc); js=json.dumps(g,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
    open(yol,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(bl))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bl),0x4E4942)+bl)

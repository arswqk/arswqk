// Isik pisirici: ./pisir girdi cikti ornek sekme.  Girdi: int nT,nL,nS; ucgen(9f+3f); isik(12f); ornek(p3,n3). Cikti: A3,B3
#include <embree4/rtcore.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <thread>
#include <atomic>
#include <unordered_map>
#include <limits>
using namespace std; typedef float F;
struct V{F x,y,z;V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}V operator*(F s)const{return{x*s,y*s,z*s};}V operator*(V b)const{return{x*b.x,y*b.y,z*b.z};}};
F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} V crs(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};} F len(V a){return sqrtf(dot(a,a));} V nrm(V a){return a*(1/len(a));} F lum(V a){return a.x*.3f+a.y*.6f+a.z*.1f;}
struct R{uint64_t s;uint32_t n(){s=s*6364136223846793005ULL+1442695040888963407ULL;uint32_t x=((s>>18)^s)>>27,r=s>>59;return(x>>r)|(x<<((-r)&31));}F f(){return(n()>>8)*(1.f/16777216);}};
struct Isik{V p;F r;V c;F kat;V d;F cs;};
int nT,nL,nS; vector<V> tv,ta,tn; vector<Isik> L; unordered_map<long,vector<int>> izg; RTCScene sc; const F H=4;
long hu(V p){long a=(long)floorf(p.x/H)+512,b=(long)floorf(p.y/H)+64,c=(long)floorf(p.z/H)+512;return a*2097152+b*4096+c;}
bool golge(V o,V d,F t){RTCRay r;r.org_x=o.x;r.org_y=o.y;r.org_z=o.z;r.dir_x=d.x;r.dir_y=d.y;r.dir_z=d.z;r.tnear=1e-3f;r.tfar=t;r.mask=-1;r.flags=0;r.time=0;rtcOccluded1(sc,&r);return r.tfar<0;}
V katki(const Isik&l,V p,V n,V q,F&t,V&d){d=q-p;F d2=max(dot(d,d),.0025f);t=sqrtf(d2);d=d*(1/t);F c=dot(n,d);if(c<=0)return{0,0,0};F s=1;if(l.cs>-1.5f){F k=-dot(l.d,d);s=(k-l.cs)/(1-l.cs)*2.2f;if(s<=0)return{0,0,0};s=min(s,1.f);s*=s;}return l.c*(c*s/d2);}
const V AYD=nrm({.30f,1.f,.22f});const V AYC={2.6f,3.5f,5.6f};
V gok(V o,V d){if(d.y<.05f)return{0,0,0};if(o.z<-57)return V{.010f,.075f,.10f}*(d.y*1.6f);return V{.035f,.05f,.09f};}
void dogrudan(V p,V n,R&g,V&A,V&B,const vector<int>&I){
  F wt=0;int sec=-1;F ws=0;V cs{0,0,0};F u=g.f();V d;F t;
  for(int i:I){V c=katki(L[i],p,n,L[i].p,t,d);F w=lum(c);if(w<=0)continue;wt+=w;if(u*wt<w){sec=i;ws=w;u=u*wt/w;}else u=(u*wt-w)/(wt-w);}
  if(sec>=0){const Isik&l=L[sec];F z=1-2*g.f(),f=6.2831853f*g.f(),s=sqrtf(max(0.f,1-z*z))*l.r;V q=l.p+V{cosf(f)*s,z*l.r,sinf(f)*s};V c=katki(l,p,n,q,t,d);if(lum(c)>0&&!golge(p,d,t-.01f)){c=c*(wt/ws);if(l.kat<.5f)A=A+c;else B=B+c;}}
  F c=dot(n,AYD);if(c>0&&p.z>-32.2f&&p.z<32.2f&&fabsf(p.x)<28.2f){V j={AYD.x+(g.f()-.5f)*.03f,AYD.y,AYD.z+(g.f()-.5f)*.03f};if(!golge(p,j,60))A=A+AYC*c;}
}
int main(int ac,char**av){FILE*f=fopen(av[1],"rb");int h[3];if(!fread(h,4,3,f))return 1;nT=h[0];nL=h[1];nS=h[2];int spp=atoi(av[3]),sek=atoi(av[4]);vector<F>b(nT*12);if(!fread(b.data(),4,b.size(),f))return 1;tv.resize(nT*3);ta.resize(nT);tn.resize(nT);
 for(int i=0;i<nT;i++){for(int k=0;k<3;k++)tv[i*3+k]={b[i*12+k*3],b[i*12+k*3+1],b[i*12+k*3+2]};ta[i]={b[i*12+9],b[i*12+10],b[i*12+11]};V c=crs(tv[i*3+1]-tv[i*3],tv[i*3+2]-tv[i*3]);F l=len(c);tn[i]=l>0?c*(1/l):V{0,1,0};}
 L.resize(nL);if(nL&&!fread(L.data(),sizeof(Isik),nL,f))return 1;vector<V>S(nS*2);if(!fread(S.data(),sizeof(V),S.size(),f))return 1;fclose(f);
 RTCDevice dv=rtcNewDevice(nullptr);sc=rtcNewScene(dv);RTCGeometry g=rtcNewGeometry(dv,RTC_GEOMETRY_TYPE_TRIANGLE);V*vb=(V*)rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,12,nT*3);unsigned*ib=(unsigned*)rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,12,nT);for(int i=0;i<nT*3;i++){vb[i]=tv[i];ib[i]=i;}rtcCommitGeometry(g);rtcAttachGeometry(sc,g);rtcCommitScene(sc);
 for(int i=0;i<nL;i++){F R_=min(45.f,sqrtf(lum(L[i].c)/.004f));int k=ceilf(R_/H);V p=L[i].p;for(int a=-k;a<=k;a++)for(int c=-k;c<=k;c++)for(int e=-k;e<=k;e++){V q={p.x+a*H,p.y+c*H,p.z+e*H};F dd=len(V{(floorf(q.x/H)+.5f)*H,(floorf(q.y/H)+.5f)*H,(floorf(q.z/H)+.5f)*H}-p)-H*.87f;if(dd<R_)izg[hu(q)].push_back(i);}}
 vector<F>O(nS*6);atomic<int>sira(0);static const vector<int>bos;
 auto is=[&](){for(;;){int s=sira.fetch_add(256);if(s>=nS)break;for(int i=s;i<min(nS,s+256);i++){R r{(uint64_t)i*2654435761ULL+12345};r.n();r.n();V TA{0,0,0},TB{0,0,0};V p0=S[i*2],n0=S[i*2+1];
  for(int q=0;q<spp;q++){V p=p0,n=n0,w{1,1,1};for(int k=0;k<=sek;k++){auto it=izg.find(hu(p));V A{0,0,0},B{0,0,0};dogrudan(p,n,r,A,B,it==izg.end()?bos:it->second);TA=TA+A*w;TB=TB+B*w;if(k==sek)break;
    F u1=k?r.f():(q+r.f())/spp,u2=r.f(),z=sqrtf(1-u1),s_=sqrtf(u1),fi=6.2831853f*u2;V t=fabsf(n.y)<.9f?nrm(crs(n,V{0,1,0})):nrm(crs(n,V{1,0,0}));V bb=crs(n,t);V d=t*(cosf(fi)*s_)+bb*(sinf(fi)*s_)+n*z;
    RTCRayHit rh;rh.ray.org_x=p.x;rh.ray.org_y=p.y;rh.ray.org_z=p.z;rh.ray.dir_x=d.x;rh.ray.dir_y=d.y;rh.ray.dir_z=d.z;rh.ray.tnear=1e-3f;rh.ray.tfar=numeric_limits<F>::infinity();rh.ray.mask=-1;rh.ray.flags=0;rh.ray.time=0;rh.hit.geomID=RTC_INVALID_GEOMETRY_ID;rh.hit.instID[0]=RTC_INVALID_GEOMETRY_ID;rtcIntersect1(sc,&rh);
    if(rh.hit.geomID==RTC_INVALID_GEOMETRY_ID){TA=TA+gok(p,d)*w*3.14159f;break;}int t_=rh.hit.primID;if(dot(tn[t_],d)>0)break;w=w*ta[t_];if(k>1){F m=max(w.x,max(w.y,w.z));if(m<.3f){if(r.f()>m/.3f)break;w=w*(.3f/m);}}p=p+d*rh.ray.tfar+tn[t_]*.002f;n=tn[t_];}}
  F k=1.f/spp/3.14159f;O[i*6]=TA.x*k;O[i*6+1]=TA.y*k;O[i*6+2]=TA.z*k;O[i*6+3]=TB.x*k;O[i*6+4]=TB.y*k;O[i*6+5]=TB.z*k;}}};
 vector<thread>T;for(unsigned i=0;i<thread::hardware_concurrency();i++)T.emplace_back(is);for(auto&t:T)t.join();f=fopen(av[2],"wb");fwrite(O.data(),4,O.size(),f);fclose(f);}

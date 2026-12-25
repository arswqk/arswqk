from heykel import *
def balina():
    M=Model('balina',6.); UST,ALT,KAR,ET,DS='20323d','8d9484','0d1418','4a1018','d8c691'
    for a in(('kok',None,(0,0,0)),('bas','kok',(0,.2,1.2)),('cene','bas',(0,-.35,1.0)),('k1','kok',(0,.1,-1.6)),('k2','k1',(0,.1,-3.4)),('k3','k2',(0,.15,-5.2)),('kuyruk','k3',(0,.2,-6.8))): M.kemik(*a)
    for y,k in(('L',1),('R',-1)):
        for a in(('omuz','kok',(k*1.7,-.7,.2)),('dirsek','omuz'+y,(k*3.5,-1.5,.0)),('el','dirsek'+y,(k*5.1,-2.5,.6)),('parmak','el'+y,(k*5.55,-2.85,1.0))): M.kemik(a[0]+y,a[1],a[2])
    de=dict(mat=DERI,pu=.3); boy=dict(desen=5,r2=UST,f2=.9)
    def kan(p,c,r,q=1): p.el(c,r,KAR,op=BOYA,k=.1,kan=q,dag=.8)
    G=(0,-.15,0); U=(-.18,.17); A=(-.62,.33)
    p=M.parca('govde',15000,3600,.085)
    zk=[(0,.05,1.5),(0,.1,0),(0,.1,-1.7),(0,.12,-3.4),(0,.16,-5.2),(0,.2,-6.7)]; rr=[1.95,2.1,1.85,1.3,.72,.34]; bb=['kok','kok','k1','k2','k3']
    for i in range(5): p.kap(zk[i],zk[i+1],rr[i],rr[i+1],UST,bb[i],k=.3,**de)
    p.el((0,-1.35,-.6),(2.4,1.05,4.6),ALT,op=BOYA,k=.35,mat=DERI,pu=.3,dag=.6)
    p.kap((0,1.75,-3.0),(0,2.15,-3.9),.35,.08,UST,'k2',k=.5,**de)
    for i in range(6): p.el((0,1.95-.09*i*i*.35,.6-i*.75),(.16,.2,.26),UST,'kok' if i<3 else 'k1',k=.25,**de)
    p.el((0,.05,2.6),(1.55,1.15,1.6),ET,op=EKS,k=.12,pu=.2); r=np.random.default_rng(3)
    for i in range(11): a=r.uniform(-1.2,1.2); z=r.uniform(-4,.5); R_=np.interp(-z,[0,1.7,3.4,5.2],[2.1,1.85,1.3,.72]); c=np.array([math.sin(a)*R_,math.cos(a)*R_+.1,z]); p.kap(c,c+np.array([r.normal(0,.5),0,r.normal(0,.8)]),.045,.02,'c9b8a8',op=BOYA,k=.03,mat=DERI,pu=.4,dag=.1)
    for k in(1,-1): p.el((k*1.95,.1,-.6),(.5,.75,.75),'e6c84a',op=BOYA,k=.04,mat=PLA,pu=.5,dag=.5); p.el((k*1.95,.1,-.6),(.5,.45,.45),UST,op=BOYA,k=.04,mat=DERI,pu=.4,dag=.4)
    kan(p,(1.4,-.2,1.5),(.6,1.0,.6),.8); kan(p,(-1.6,.6,-1.5),(.7,.9,1.1),.9); kan(p,(0,-1.8,.6),(1.6,.6,1.4),.9)
    # kafa ust
    p=M.parca('bas',14000,3300,.06)
    p.el((0,.35,2.5),(1.95,1.65,2.35),UST,'bas',**de).el((0,.9,1.5),(1.75,1.3,1.6),UST,'bas',k=.5,**de).el((0,.55,3.7),(1.45,1.0,1.15),UST,'bas',k=.45,**de)
    for k in(1,-1): p.kap((k*.55,1.62,3.4),(k*1.45,1.25,2.35),.2,.26,UST,'bas',k=.25,**de); p.el((k*1.62,.62,2.75),(.5,.42,.7),UST,'bas',k=.3,**de)
    p.ekle(GUL,(0,U[0],0),[-U[1],0],None,0,op=KES,k=.1,R=rot(z=180))
    for k in(1,-1):
        p.el((k*1.5,1.02,3.05),(.42,.36,.42),KAR,op=EKS,k=.12,pu=.4); p.el((k*1.02,1.42,3.72),(.2,.19,.25),KAR,op=EKS,k=.07,pu=.4); p.el((k*1.82,.92,2.2),(.24,.18,.2),KAR,op=EKS,k=.07,pu=.4)
        p.el((k*1.5,1.0,3.1),(.62,.55,.6),KAR,op=BOYA,k=.15,pu=.4,dag=.5)
    p.el((0,-.2,2.35),(1.62,1.0,2.1),ET,op=EKS,k=.1,pu=.2); p.el((0,-.2,2.35),(1.66,1.05,2.15),ET,op=BOYA,k=.04,mat=DERI,pu=.16)
    for i in range(15): x=(i-7)/7*1.8; p.kut((x,U[0]+U[1]*x*x+.09,2.8),(.16,.12,2.6),'7a2630',op=BOYA,k=.03,pu=.18,mat=DERI,dag=.1,R=rot(z=math.degrees(math.atan(2*U[1]*x))))
    for i in range(9): a=r.uniform(-1,1); c=np.array([math.sin(a)*1.7,.5+math.cos(a)*1.3,r.uniform(1.8,3.6)]); p.kap(c,c+np.array([r.normal(0,.3),-.1,r.normal(0,.7)]),.035,.012,'c9b8a8',op=BOYA,k=.02,mat=DERI,pu=.4,dag=.1)
    kan(p,(.5,.1,4.2),(1.0,.42,1)); kan(p,(-1.3,.5,3.6),(.6,.9,.7),.95)
    p=M.parca('cene',9000,2000,.06)
    p.el((0,-.35,2.35),(1.85,1.45,2.25),ALT,'cene',**de).el((0,-.55,3.45),(1.35,1.0,1.15),ALT,'cene',k=.4,**de).el((0,-1.35,1.8),(1.3,.6,1.6),ALT,'cene',k=.4,**de)
    for i in range(9): x=(i-4)*.30; p.kap((x*1.05,-1.72+x*x*.32,.3),(x*.85,-1.42+x*x*.34,4.3),.055,.05,KAR,'cene',op=EKS,k=.09)
    p.ekle(GUL,(0,A[0],0),[A[1],0],None,0,op=KES,k=.1); p.duz((0,0,.55),(0,0,-1),op=KES,k=.1); p.el((0,-.3,2.35),(1.6,1.0,2.1),ET,op=EKS,k=.1,pu=.2); p.el((0,-.3,2.35),(1.64,1.06,2.15),ET,op=BOYA,k=.04,mat=DERI,pu=.16)
    for i in range(15): x=(i-7)/7*1.8; p.kut((x,A[0]+A[1]*x*x-.09,2.8),(.16,.12,2.6),'7a2630',op=BOYA,k=.03,pu=.18,mat=DERI,dag=.1,R=rot(z=math.degrees(math.atan(2*A[1]*x))))
    kan(p,(-.3,-.75,4.2),(.9,.55,1))
    p=M.parca('dis',12000,2600,.04)
    for i in range(20):
        t=(i-9.5)/9.5;a=t*1.42;x=math.sin(a)*1.60;z=math.cos(a)*1.95+2.35;u,al=U[0]+U[1]*x*x,A[0]+A[1]*x*x;or_=(u+al)/2-.02;R=rot(y=math.degrees(math.atan2(math.sin(a)*1.95,math.cos(a)*1.6)));g=.118;e=r.normal(0,.03)
        p.kut((x,(u+.22+or_+e)/2,z),(g,(u+.22-or_-e)/2-.005,.075),DS,'bas',yuv=.07,k=.02,mat=DIS,pu=.25,R=R@rot(z=r.normal(0,3))); p.kut((x*.97,(al-.22+or_+e)/2,z*.985),(g*.97,(or_+e-al+.22)/2-.005,.075),'c9b47a','cene',yuv=.07,k=.02,mat=DIS,pu=.25,R=R@rot(z=r.normal(0,3)))
    for j in range(2):
        for i in range(11): t=(i-5)/5;a=t*1.3;s=1.25-.4*j;x=math.sin(a)*s;z=math.cos(a)*s*1.2+2.2; p.kap((x,.45,z),(x*.95,-.12+.1*x*x,z+.05),.11,.015,'bfa870','bas',k=.02,mat=DIS,pu=.25); p.kap((x,-1.05,z),(x*.95,-.55+.1*x*x,z+.05),.1,.015,'bfa870','cene',k=.02,mat=DIS,pu=.25)
    p.el((0,-.4,4.2),(1.7,.5,1.4),KAR,op=BOYA,k=.1,kan=.45,dag=1.)
    p=M.parca('dil',1800,400,.07); p.zin([(0,-.95,.9),(0,-.85,2.2),(0,-.8,3.5)],[.45,.55,.3],'6a1422','cene',k=.3,mat=DERI,pu=.18)
    p=M.parca('goz',2600,700,.035)
    for k in(1,-1):
        for c,s in(((k*1.42,1.02,2.98),.30),((k*1.0,1.40,3.64),.15),((k*1.74,.92,2.2),.14)):
            n=np.array((k*.55,.12,.8));n/=np.linalg.norm(n); p.el(c,s,'b9b49c','bas',k=.01,mat=GOZ,pu=.06); p.el(np.array(c)+n*s,(s*.62,s*.62,s*.4),'c4dcd6',op=BOYA,k=.05,em=.4,pu=.06,mat=GOZ,R=yone(n)@rot(x=90)); p.el(np.array(c)+n*s,(s*.13,s*.13,s*.4),'5a6a66',op=BOYA,k=.012,em=0,pu=.05,mat=GOZ,R=yone(n)@rot(x=90))
    # kollar: insan elli
    p=M.parca('kol',13000,3000,.05)
    for k,y in((1,'L'),(-1,'R')):
        o,d,e,h=[np.array(v,float) for v in((k*1.5,-.7,.2),(k*3.5,-1.5,0),(k*5.1,-2.5,.6),(k*5.55,-2.85,1.0))]
        p.kap(o,d,.62,.34,UST,'omuz'+y,k=.25,**de).el(d,.40,UST,'dirsek'+y,k=.2,**de).kap(d,e,.36,.22,UST,'dirsek'+y,k=.2,**de).kap(d*.7+e*.3,d*.35+e*.65,.38,.3,UST,'dirsek'+y,k=.2,**de).el((e+h)/2,(.42,.24,.42),ALT,'el'+y,k=.2,**de)
        il=(h-e)/np.linalg.norm(h-e); yan=np.cross(il,(0,1,0));yan/=np.linalg.norm(yan); as_=np.cross(yan,il)
        for i in range(4): t=(i-1.5); a=h+yan*t*.24-il*.05;b=a+il*(.62-.06*abs(t))+yan*t*.12+as_*.12;c=b+il*.5+yan*t*.05-as_*.14;u=c+il*.3-as_*.24; p.kap(a,b,.135,.11,ALT,'parmak'+y,k=.09,**de).kap(b,c,.115,.085,ALT,'parmak'+y,k=.05,**de).kap(c,u,.08,.012,KAR,'parmak'+y,k=.02,mat=DIS,pu=.25)
        a=e+il*.12-yan*.30*k*0+yan*.32; b=a+yan*.38+il*.22;c=b+il*.42+yan*.08; p.kap(a,b,.15,.12,ALT,'el'+y,k=.09,**de).kap(b,c,.115,.085,ALT,'el'+y,k=.05,**de).kap(c,c+il*.25-as_*.15,.075,.012,KAR,'el'+y,k=.02,mat=DIS,pu=.25)
        kan(p,h+il*.8,(1.2,1.2,1.2)); kan(p,(d+e)/2,(.6,.9,.6),.8)
    p=M.parca('kuyruk',4200,1000,.06)
    for k in(1,-1): p.zin([(0,.2,-6.6),(k*.9,.22,-7.3),(k*1.9,.25,-7.95),(k*2.6,.3,-8.1)],[.34,.3,.2,.06],UST,'kuyruk',k=.3,**de); p.el((k*1.05,.22,-7.5),(1.0,.09,.5),UST,'kuyruk',k=.25,R=rot(y=k*32),**de)
    # zipkin, zincir, midye
    p=M.parca('metal',5200,1100,.035); me=dict(mat=MET,pu=.45)
    for a,b,kk in(((.8,1.7,-.3),(1.7,3.4,-1.2),'kok'),((-1.2,1.3,-1.4),(-2.4,2.6,-2.6),'k1'),((.3,1.2,-3.6),(.9,2.5,-4.4),'k2'),((-1.2,1.5,2.4),(-2.1,2.9,1.5),'bas')): p.kap(a,b,.055,.055,'8a8a88',kk,k=.01,**me); p.tor(b,.16,.04,'8a8a88',kk,k=.02,R=yone((1,.3,0)),**me)
    for i in range(9): t=-1.25+i*.31; p.tor((math.sin(t)*2.13,.1+math.cos(t)*2.13,-.9),.17,.05,'8a8a88','kok',sx=1.4,R=rot(z=-math.degrees(t),x=0)@rot(x=90 if i%2 else 0,y=90),k=.01,**me)
    p=M.parca('midye',4200,900,.035)
    for q in range(4):
        a0=r.uniform(-1.4,1.4);z0=(-2.4,-.4,-3.3,.7)[q]
        for i in range(9): a=a0+r.normal(0,.16);z=z0+r.normal(0,.28);R_=np.interp(-z,[0,1.7,3.4,5.2],[2.08,1.84,1.29,.72]);n=np.array([math.sin(a),math.cos(a),0]);c=n*R_+np.array([0,.1,z]);s=r.uniform(.07,.14); p.sil(c+n*s*.3,s,s*.6,'b8b09a','kok' if z>-1 else 'k1' if z>-2.6 else 'k2',r2_=s*.5,k=.01,R=yone(n),mat=DIS,pu=.7)
    return M
if __name__=='__main__':
    import sys; M=balina(); M.onizle(sys.argv[1],((25,6),(80,5)),(0,0,0),17,.75,w=640,h=420); M.onizle(sys.argv[1].replace('.jpg','_y.jpg'),((0,0),(38,8)),(0,.1,3),9,.62,w=560,h=460)

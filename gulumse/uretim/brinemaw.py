from heykel import *
def brinemaw():
    """Icine girilip gezilen balina: kaptan sapkasi, isikli lombozlar, alninda gemi feneri, insan kollari."""
    M=Model('brinemaw',6.,kir=.2); UST,ALT,KAR,ET,DS,PR,SR='0d3048','d8ccae','060a10','74101e','e6d6a4','b07a28','ffb648'
    for a in(('kok',None,(0,0,0)),('bas','kok',(0,.3,.9)),('cene','bas',(0,-.55,.7)),('dil','cene',(0,-1.1,1.4)),('k1','kok',(0,.1,-1.8)),('k2','k1',(0,.1,-3.7)),('k3','k2',(0,.15,-5.5)),('kuyruk','k3',(0,.2,-7.1)),('fen1','bas',(0,2.35,2.6)),('fen2','fen1',(0,3.5,4.2)),('fen3','fen2',(0,3.05,5.5))): M.kemik(*a)
    for y,k in(('L',1),('R',-1)):
        for a in(('omuz','kok',(k*1.75,-.9,.1)),('dirsek','omuz'+y,(k*3.7,-1.9,-.3)),('el','dirsek'+y,(k*5.3,-2.7,.7)),('parmak','el'+y,(k*5.75,-3.0,1.25))): M.kemik(a[0]+y,a[1],a[2])
    de=dict(mat=DERI,pu=.24); r=np.random.default_rng(3)
    def kan(p,c,b,q=1,dag=.35): p.el(c,b,KAR,op=BOYA,k=.12,kan=q,dag=dag)
    G=(0,-.15,0); U=(-.30,.235); A=(-.98,.40)      # ust ve alt dudak egrisi: y=a+b*x^2
    # ---- govde
    p=M.parca('govde',17000,4000,.085); zk=[(0,.1,1.2),(0,.15,0),(0,.15,-1.9),(0,.16,-3.8),(0,.2,-5.6),(0,.24,-7.1)]; rr=[2.15,2.25,2.0,1.35,.70,.30]; bb=['kok','kok','k1','k2','k3']
    for i in range(5): p.kap(zk[i],zk[i+1],rr[i],rr[i+1],UST,bb[i],k=.4,**de)
    p.el((0,-1.75,-.7),(2.15,1.25,4.4),ALT,op=BOYA,k=.09,mat=DERI,pu=.28,dag=.10); p.el((0,-.95,-4.4),(.95,.62,2.0),ALT,op=BOYA,k=.09,mat=DERI,pu=.28,dag=.10)
    for i in range(9): a=(i-4)*.2; p.zin([(math.sin(a)*2.35,-math.cos(a)*2.2+.1,1.8),(math.sin(a)*2.32,-math.cos(a)*2.12+.15,-.4),(math.sin(a)*2.0,-math.cos(a)*1.85+.15,-2.2)],[.085,.085,.02],'8c7c60',op=EKS,k=.10,pu=.4)
    p.zin([(0,2.1,-1.6),(0,2.75,-2.5),(0,2.95,-3.1)],[.42,.22,.07],UST,'k1',k=.4,**de)
    for i in range(20): z=1.0-i*.36; R_=np.interp(-z,[-1.2,0,1.9,3.8,5.6],[2.15,2.25,2.0,1.35,.70]); p.kut((0,R_+.14,z),(.22,.09,.028),'caa46a',op=BOYA,k=.012,mat=KUM,pu=.7,R=rot(y=r.normal(0,9)))
    p.kut((0,2.2,-1.5),(.022,.7,3.6),'08131c',op=BOYA,k=.012,mat=KUM,pu=.7)
    p.el((0,-.25,2.75),(1.75,1.62,2.35),ET,op=EKS,k=.12,pu=.12); p.el((0,-.25,2.75),(1.80,1.68,2.42),ET,op=BOYA,k=.03,mat=DERI,pu=.12); p.el((0,-.2,.55),(.95,.85,.5),'160408',op=BOYA,k=.25,mat=DERI,pu=.2)
    # lomboz: pirinc cerceve + sicak isikli cam + iceride golgeler
    LZ=[(-.55,.42,2.25,'kok',.40),(-1.75,.40,2.02,'k1',.37),(-2.85,.38,1.70,'k1',.32),(-3.85,.36,1.36,'k2',.26),(-4.70,.34,1.05,'k2',.20)]
    for k in(1,-1):
        for z,yy,R_,b,b_ in LZ: c=np.array((k*(R_-.02),yy,z)); n=np.array((k*1.,.12,-.12 if z<-2 else 0)); p.ekle(SIL,c,[b_*1.02,.25,b_*1.02,.02],KAR,op=EKS,k=.05,R=yone(n),pu=.4)
        for j in range(3): c=(k*1.75,1.35-j*.2,-.2-j*1.3); p.el(c,(.5,.10,.42),'93b4b4',op=BOYA,k=.03,mat=DERI,pu=.3,dag=.05) if 0 else None
    kan(p,(1.6,-1.2,1.3),(.8,.8,.7),.8); kan(p,(-1.6,-1.2,1.3),(.8,.8,.7),.8)
    p=M.parca('lomboz',9000,2200,.036)
    for k in(1,-1):
        for i,(z,yy,R_,b,b_) in enumerate(LZ):
            c=np.array((k*(R_-.02),yy,z)); n=np.array((k*1.,.12,-.12 if z<-2 else 0)); n/=np.linalg.norm(n); Ry=yone(n)
            p.ekle(TOR,c+n*.03,[b_,.075,1,1],PR,b,R=Ry,k=.02,mat=MET,pu=.35); p.ekle(SIL,c-n*.06,[b_*.98,.06,b_*.98,.02],SR,b,R=Ry,k=.004,mat=GOZ,pu=.12,em=1.)
            for a in range(6): q=Ry@np.array((math.cos(a*1.047)*b_,0,math.sin(a*1.047)*b_)); p.el(c+n*.09+q,.042,PR,b,k=.01,mat=MET,pu=.35)
            sag=np.cross(n,(0,1.,0)); sag/=np.linalg.norm(sag); f=b_/.4; q=c-n*.0      # cama dayali eller ve baslar
            if i%2==0: p.el(q+np.array((0,-.12*f,0)),(.10*f,.13*f,.13*f),'1a0a04',op=BOYA,k=.02,em=.04,mat=GOZ,R=np.eye(3)); p.el(q+np.array((0,-.42*f,0)),(.12*f,.22*f,.22*f),'1a0a04',op=BOYA,k=.02,em=.04,mat=GOZ)
            for h in((1,) if i%2 else (1,-1)):
                m_=q+sag*h*.21*f+np.array((0,.10*f,0)); p.el(m_,(.10*f,.055*f,.055*f),'1a0a04',op=BOYA,k=.012,em=.04,mat=GOZ)
                for j in range(4): t=(j-1.5)*.042*f; p.kap(m_+sag*t+np.array((0,.03*f,0)),m_+sag*t*1.6+np.array((0,.15*f,0)),.016*f,.014*f,'1a0a04',op=BOYA,k=.010,em=.04,mat=GOZ)
    # ---- ust kafa
    p=M.parca('bas',17000,4000,.062)
    p.el((0,.55,2.35),(2.15,1.85,2.55),UST,'bas',**de).el((0,1.15,1.2),(1.95,1.45,1.6),UST,'bas',k=.5,**de).el((0,.85,3.75),(1.65,1.15,1.25),UST,'bas',k=.5,**de)
    for k in(1,-1): p.kap((k*.75,1.95,3.45),(k*1.72,1.62,2.35),.24,.30,UST,'bas',k=.3,**de); p.el((k*1.85,.55,2.45),(.45,.40,.9),UST,'bas',k=.35,**de)
    p.ekle(GUL,(0,U[0],0),[-U[1],0],None,0,op=KES,k=.12,R=rot(z=180))
    for k in(1,-1):
        n=np.array((k*.72,.10,.69));n/=np.linalg.norm(n); c=np.array((k*1.62,1.18,3.10))
        p.el(c+n*.05,(.60,.62,.60),ALT,op=BOYA,k=.03,mat=DERI,pu=.28); p.el(c+n*.10,.40,KAR,op=EKS,k=.10,pu=.4)
        for j in range(6): t=j*1.047; q=yone(n)@np.array((math.cos(t)*.66,0,math.sin(t)*.66)); p.ekle(KUT,c+q,[.12,.4,.018,.004],'caa46a',0,op=BOYA,k=.008,mat=KUM,pu=.7,R=yone(n)@rot(y=-math.degrees(t)))
    p.el((0,-.42,2.35),(1.82,1.15,2.32),ET,op=EKS,k=.1,pu=.14); p.el((0,-.42,2.35),(1.86,1.20,2.36),ET,op=BOYA,k=.03,mat=DERI,pu=.12)
    for i in range(23): x=(i-11)/11*2.05; p.kut((x,U[0]+U[1]*x*x+.10,2.8),(.13,.15,2.8),'a81e34',op=BOYA,k=.03,pu=.14,mat=DERI,dag=.03,R=rot(z=math.degrees(math.atan(2*U[1]*x))))
    for i in range(22): a=r.uniform(-1,1); z=r.uniform(.9,3.4); c=np.array((math.sin(a)*2.05,.75+math.cos(a)*1.62,z)); s_=r.uniform(.05,.13); 
    kan(p,(.7,-.05,4.6),(1.0,.36,1)); kan(p,(-1.2,.15,4.2),(.8,.42,.9)); kan(p,(-1.9,.55,2.7),(.35,.5,1.0),.9)
    # ---- alt cene ve girtlak
    p=M.parca('cene',13000,3000,.062)
    p.el((0,-.85,2.15),(2.12,1.75,2.45),ALT,'cene',**de).el((0,-1.10,3.45),(1.62,1.22,1.25),ALT,'cene',k=.45,**de).el((0,-1.75,1.2),(1.75,1.0,1.7),ALT,'cene',k=.5,**de)
    p.el((0,.55,2.1),(2.6,1.35,2.9),UST,op=BOYA,k=.05,mat=DERI,pu=.24)
    for i in range(11): x=(i-5)*.33; p.zin([(x*1.02,-2.60+x*x*.30,.4),(x*1.0,-2.62+x*x*.34,2.0),(x*.88,-2.20+x*x*.36,3.6),(x*.70,-1.55+x*x*.36,4.65)],[.085,.09,.08,.05],'8c7c60',op=EKS,k=.10,pu=.4)
    p.ekle(GUL,(0,A[0],0),[A[1],0],None,0,op=KES,k=.12); p.duz((0,0,.25),(0,0,-1),op=KES,k=.1); p.el((0,-.55,2.35),(1.82,1.38,2.32),ET,op=EKS,k=.1,pu=.14); p.el((0,-.55,2.35),(1.86,1.43,2.36),ET,op=BOYA,k=.03,mat=DERI,pu=.12)
    for i in range(23): x=(i-11)/11*2.05; p.kut((x,A[0]+A[1]*x*x-.08,2.8),(.13,.15,2.8),'a81e34',op=BOYA,k=.03,pu=.14,mat=DERI,dag=.03,R=rot(z=math.degrees(math.atan(2*A[1]*x))))
    kan(p,(-.4,-1.15,4.5),(1.0,.42,1)); kan(p,(1.0,-.9,4.2),(.7,.55,.9)); 
    for x in(-.7,-.1,.45): kan(p,(x,-1.6,4.4),(.10,.6,.8),1,.05)
    # ---- insan disleri
    p=M.parca('dis',18000,4200,.036)
    for i in range(22):
        t=(i-10.5)/10.5; a=t*1.36; x=math.sin(a)*1.80; z=math.cos(a)*2.12+2.32; u,al=U[0]+U[1]*x*x,A[0]+A[1]*x*x; or_=(u+al)/2; R=rot(y=math.degrees(math.atan2(math.sin(a)*2.12,math.cos(a)*1.80))); g=.128+.016*(abs(t)<.35); e=r.normal(0,.02)
        rk='e6d6a4' if r.random()>.12 else 'b9903c'
        p.kut((x,(u+.16+or_+e)/2,z),(g,max(.06,(u+.16-or_-e)/2),.085),rk,'bas',yuv=.085,k=.02,mat=DIS,pu=.16,R=R@rot(z=r.normal(0,2.5))); p.kut((x*.98,(al-.16+or_+e)/2,z*.99),(g*.97,max(.06,(or_+e-al+.16)/2),.085),rk,'cene',yuv=.085,k=.02,mat=DIS,pu=.16,R=R@rot(z=r.normal(0,2.5)))
    for j in range(2):
        for i in range(13): t=(i-6)/6; a=t*1.25; s_=1.42-.42*j; x=math.sin(a)*s_; z=math.cos(a)*s_*1.15+2.1-.2*j; p.kap((x,.35,z),(x*.95,-.35,z+.10),.13,.018,'d8c48c','bas',k=.02,mat=DIS,pu=.18); p.kap((x,-1.55,z),(x*.95,-.80,z+.10),.13,.018,'d8c48c','cene',k=.02,mat=DIS,pu=.18)
    p.el((0,-.62,4.2),(1.9,.16,1.6),KAR,op=BOYA,k=.08,kan=.7,dag=.35)
    # ---- dil: kirmizi hali serili binis rampasi
    p=M.parca('dil',3200,700,.07); p.zin([(0,-1.45,.7),(0,-1.22,1.8),(0,-1.12,2.9),(0,-1.05,3.7)],[.50,.66,.60,.34],'8c1426','dil',k=.35,mat=DERI,pu=.12); p.kut((0,-.8,2.2),(.36,.5,2.4),'c01c30',op=BOYA,k=.02,mat=KUM,pu=.8)
    for k in(1,-1): p.kut((k*.33,-.8,2.2),(.03,.5,2.4),'d8a02c',op=BOYA,k=.01,mat=KUM,pu=.6)
    # ---- gozler
    p=M.parca('goz',4200,1000,.03)
    for k in(1,-1):
        n=np.array((k*.72,.10,.69));n/=np.linalg.norm(n); c=np.array((k*1.62,1.18,3.10)); p.el(c+n*.02,.375,'b9b8a4','bas',k=.01,mat=GOZ,pu=.05); m_=np.array((k*.55,-.05,.83));m_/=np.linalg.norm(m_)
        # bebeksiz, katarakt gibi donuk beyaz goz
        p.el(c+n*.02+m_*.375,(.25,.25,.26),'d6ebe6',op=BOYA,k=.09,em=.42,pu=.05,mat=GOZ)
        for i in range(11): a=i*.571+k; t1=yone(m_)@np.array((math.cos(a)*.27,.245,math.sin(a)*.27)); t2=yone(m_)@np.array((math.cos(a+.25)*.36,.08,math.sin(a+.25)*.36)); p.kap(c+n*.02+t1,c+n*.02+t2,.004,.012,'8c3038',op=BOYA,k=.014,mat=GOZ,pu=.06)
    p=M.parca('kapak',2600,600,.036)
    for k in(1,-1): n=np.array((k*.72,.10,.69));n/=np.linalg.norm(n); c=np.array((k*1.62,1.18,3.10))+n*.02; p.el(c,.43,UST,'bas',k=.01,**de).el(c,.385,ET,op=EKS,k=.01,pu=.3); q=np.array((k*.25,-1.,.20)); q/=np.linalg.norm(q); p.ekle(DUZ,c+np.array((0,.13,0)),[0],None,0,R=yone(q),op=KES,k=.03) if k>0 else p.ekle(DUZ,c+np.array((0,.13,0)),[0],None,0,R=yone(q),op=KES,k=.03); break
    # iki goz icin ayri parca (kesme duzlemi ayri)
    p=M.parca('kapak2',2600,600,.036); k=-1; n=np.array((k*.72,.10,.69));n/=np.linalg.norm(n); c=np.array((k*1.62,1.18,3.10))+n*.02; p.el(c,.43,UST,'bas',k=.01,**de).el(c,.385,ET,op=EKS,k=.01,pu=.3); q=np.array((k*.05,-1.,.30)); q/=np.linalg.norm(q); p.ekle(DUZ,c+np.array((0,.02,0)),[0],None,0,R=yone(q),op=KES,k=.03)
    # ---- kaptan sapkasi (yan yatik)
    p=M.parca('sapka',5200,1200,.034); Rs=rot(z=-14,x=-6); o=np.array((-.45,2.45,1.9)); T=lambda *v:o+Rs@np.array(v,float); f=dict(R=Rs,mat=KUM,pu=.7)
    p.ekle(SIL,T(0,.02,0),[.62,.13,.62,.04],'10141c','bas',k=.02,**f).ekle(EL,T(0,.34,-.02),[.88,.20,.84],'efe8d6','bas',k=.10,**f).ekle(EL,T(0,.03,.52),[.52,.05,.36],'0a0c12','bas',k=.03,R=Rs@rot(x=16),mat=PLA,pu=.15).ekle(TOR,T(0,.14,0),[.63,.030,1,1],'d8a02c','bas',k=.01,R=Rs,mat=MET,pu=.3)
    p.ekle(TOR,T(0,.20,.64),[.085,.028,1,1],'d8a02c','bas',k=.02,R=Rs@rot(x=90),mat=MET,pu=.3).kap(T(0,.10,.67),T(0,.42,.70),.026,.026,'d8a02c','bas',k=.02,mat=MET,pu=.3).kap(T(-.12,.33,.69),T(.12,.33,.69),.022,.022,'d8a02c','bas',k=.02,mat=MET,pu=.3)
    # ---- alin feneri
    p=M.parca('fener',5200,1200,.034); p.zin([(0,2.2,2.5),(0,2.95,3.0),(0,3.5,3.8),(0,3.62,4.6),(0,3.35,5.3),(0,3.12,5.5)],[.22,.13,.10,.085,.07,.06],UST,['fen1','fen1','fen2','fen2','fen3'],k=.12,**de); c=np.array((0,2.62,5.52))
    p.sil(c,.20,.24,'ffcf70','fen3',k=.004,mat=GOZ,pu=.1,em=1.); p.sil(c+np.array((0,.30,0)),.27,.05,PR,'fen3',r2_=.10,k=.01,mat=MET,pu=.35).sil(c+np.array((0,-.28,0)),.26,.05,PR,'fen3',k=.01,mat=MET,pu=.35).tor(c+np.array((0,.42,0)),.075,.022,PR,'fen3',k=.01,mat=MET,pu=.35,R=rot(x=90))
    for i in range(6): a=i*1.047; q=np.array((math.cos(a)*.235,0,math.sin(a)*.235)); p.kap(c+q+np.array((0,-.26,0)),c+q+np.array((0,.28,0)),.017,.017,PR,'fen3',k=.008,mat=MET,pu=.35)
    p.zin([(.02,3.16,5.48),(.20,2.95,5.40),(.30,2.62,5.35),(.24,2.30,5.40)],[.035,.045,.040,.020],'c8186a','fen3',k=.02,mat=KUM,pu=.6)  # Odile'in kurdelesi
    # ---- kollar: uzun, insan elli, parmak arasi perdeli
    for k,y in((1,'L'),(-1,'R')):
        p=M.parca('kol'+y,9500,2300,.05); o,d,e,h=[np.array(v,float) for v in((k*1.7,-.9,.1),(k*3.7,-1.9,-.3),(k*5.3,-2.7,.7),(k*5.75,-3.0,1.25))]
        p.kap(o,d,.60,.30,UST,'omuz'+y,k=.25,**de).el(d,.36,UST,'dirsek'+y,k=.2,**de).kap(d,e,.32,.19,UST,'dirsek'+y,k=.2,**de).kap(d*.72+e*.28,d*.35+e*.65,.36,.26,UST,'dirsek'+y,k=.2,**de).el((e+h)/2,(.40,.22,.42),ALT,'el'+y,k=.2,**de)
        p.ekle(TOR,d*.12+e*.88,[.21,.05,1,1],'d8a02c',0,op=BOYA,k=.02,R=yone(e-d),mat=KUM,pu=.6); il=(h-e)/np.linalg.norm(h-e); yan=np.cross(il,(0,1,0));yan/=np.linalg.norm(yan); as_=np.cross(yan,il); uc=[]
        for i in range(4):
            t=(i-1.5); a=h+yan*t*.23-il*.05;b=a+il*(.70-.07*abs(t))+yan*t*.17+as_*.12;c=b+il*.58+yan*t*.09-as_*.14;u=c+il*.34-as_*.26; p.kap(a,b,.125,.10,ALT,'parmak'+y,k=.09,**de).kap(b,c,.105,.075,ALT,'parmak'+y,k=.05,**de).kap(c,u,.075,.010,KAR,'parmak'+y,k=.02,mat=DIS,pu=.2); p.el(b,.118,ALT,'parmak'+y,k=.05,**de); uc.append((a,b))
        for i in range(3): m_=(uc[i][0]+uc[i+1][0]+uc[i][1]+uc[i+1][1])/4; p.ekle(EL,m_,[.17,.030,.36],'5a8088','parmak'+y,k=.05,R=np.stack([yan,as_,il],1),mat=DERI,pu=.14)
        a=e+il*.12+yan*(.32 if k>0 else -.32)*-1; b=a+yan*(-.38 if k>0 else .38)+il*.24;c=b+il*.44; p.kap(a,b,.14,.115,ALT,'el'+y,k=.09,**de).kap(b,c,.11,.08,ALT,'el'+y,k=.05,**de).kap(c,c+il*.28-as_*.16,.07,.010,KAR,'el'+y,k=.02,mat=DIS,pu=.2)
        kan(p,h+il*1.0,(1.0,1.0,.8),.95,.4)
    # ---- kuyruk
    p=M.parca('kuyruk',5000,1200,.06)
    for k in(1,-1): p.zin([(0,.24,-6.9),(k*.9,.28,-7.6),(k*2.0,.34,-8.4),(k*3.0,.42,-8.5)],[.36,.33,.22,.05],UST,'kuyruk',k=.3,**de); p.el((k*1.15,.26,-7.9),(1.25,.10,.62),UST,'kuyruk',k=.25,R=rot(y=k*32),**de)
    # ---- midyeler, zipkinlar, zincir
    p=M.parca('ek',9000,2000,.036)
    for i in range(34): a=r.uniform(-1.15,1.15); z=r.choice([r.normal(.2,.5),r.normal(-2.6,.5)]); R_=np.interp(-z,[-1.2,0,1.9,3.8],[2.15,2.25,2.0,1.35]); n=np.array((math.sin(a),math.cos(a),0)); c=n*R_+np.array((0,.15,z)); s_=r.uniform(.06,.15); p.kap(c-n*.04,c+n*s_*.7,s_,s_*.55,'b8ae9a','kok' if z>-1 else 'k1',k=.01,mat=DERI,pu=.8); p.el(c+n*s_*1.15,s_*.36,'1a1614',op=EKS,k=.01,pu=.9)
    for c,n,b in(((-1.0,1.95,-.7),(-.45,.85,-.35),'kok'),((1.1,1.6,-2.2),(.6,.75,-.4),'k1')): c=np.array(c);n=np.array(n)/np.linalg.norm(n); p.kap(c,c+n*1.7,.045,.045,'5a4a3a',b,k=.01,mat=MET,pu=.6); p.ekle(TOR,c+n*1.8,[.11,.035,1,1],'5a4a3a',b,R=rot(x=90),k=.02,mat=MET,pu=.6)
    return M
if __name__=='__main__':
    import sys
    m=brinemaw(); s=sys.argv[1]
    if sys.argv[2]=='a': m.onizle(s+'_a.jpg',((35,8),(100,4)),hedef=(0,-.1,-.5),uzak=22,fov=.62,w=760,h=460,kan=1.)
    else: m.onizle(s+'_b.jpg',((0,-2),(28,6)),hedef=(0,.2,2.8),uzak=15,fov=.55,w=660,h=600,kan=1.,poz={'cene':(26,0,0),'omuzL':(0,-40,10),'omuzR':(0,40,-10)})

from heykel import *
def solace():
    """Dev porselen yuz, hoparlorlu hale; kizinca yuz tac yapraklar gibi acilir."""
    M=Model('solace',1.6,kir=.12); PO,AC,AL,KIR,SI='efe9dd','0a080d','b98a34','8c1020','2a2630'
    M.kemik('kok',None,(0,0,0)); M.kemik('hale','kok',(0,.10,-.55)); M.kemik('goz','kok',(0,.05,-.05)); M.kemik('kapakL','kok',(.30,.24,.45)); M.kemik('kapakR','kok',(-.30,.24,.45))
    ds=(('alinL',(.42,.85,-.25)),('alinR',(-.42,.85,-.25)),('yanakL',(.60,-.05,-.25)),('yanakR',(-.60,-.05,-.25)),('cene',(0,-.75,-.25)))
    for a,p in ds: M.kemik(a,'kok',p)
    por=dict(mat=PLA,pu=.13); r=np.random.default_rng(5); ga=dict(mat=PLA,pu=.2)
    def yuz(p,b):
        p.el((0,.12,-.10),(.76,1.02,.62),PO,b,**por).el((0,-.48,.06),(.50,.46,.46),PO,b,k=.30,**por).el((0,.62,.02),(.60,.50,.50),PO,b,k=.25,**por)
        for k in(1,-1): p.el((k*.40,-.16,.26),(.24,.18,.20),PO,b,k=.22,**por); p.kap((k*.10,.46,.52),(k*.50,.50,.30),.055,.025,PO,b,k=.14,**por); p.el((k*.30,.23,.36),(.185,.120,.12),PO,b,k=.05,**por)
        p.kap((0,.36,.50),(0,-.04,.66),.045,.080,PO,b,k=.12,**por); [p.el((k*.068,-.08,.60),(.050,.040,.06),PO,b,k=.05,**por) for k in(1,-1)]
        p.el((0,-.37,.50),(.20,.055,.10),KIR,b,k=.035,mat=PLA,pu=.10).el((0,-.455,.49),(.155,.062,.10),KIR,b,k=.035,mat=PLA,pu=.10); [p.el((k*.075,-.355,.545),(.075,.038,.06),KIR,b,k=.03,mat=PLA,pu=.10) for k in(1,-1)]
        p.kap((-.215,-.385,.49),(0,-.412,.62),.006,.010,AC,op=EKS,k=.012,pu=.3).kap((0,-.412,.62),(.215,-.385,.49),.010,.006,AC,op=EKS,k=.012,pu=.3)
        p.el((0,.12,-.18),(.70,.96,.60),AC,op=EKS,k=.02,pu=.5).el((0,-.48,-.03),(.44,.40,.42),AC,op=EKS,k=.15,pu=.5)
        # kapali goz yarigi, kirpikler, murekkep yaslar
        for k in(1,-1):
            for i in range(9):
                t=(i-4)/4; x=k*.30+t*.155; y=.200-.045*(1-t*t); p.el((x,y,.5),(.026,.011,.3),AC,op=BOYA,k=.004,pu=.3)
                p.kap((x,y,.44),(x+t*.020*1.0+k*.004,y-.050-.018*abs(t),.46),.0065,.0022,AC,op=BOYA,k=.004,pu=.3)
            p.kap((k*.10,.440,.5),(k*.50,.505,.3),.017,.007,'3a2a22',op=BOYA,k=.012,pu=.3)
            for x,L,w in((.26,.95,.016),(.33,.62,.011),(.39,1.15,.012)):
                P=[(k*x+.012*math.sin(j*1.7+x*9),.165-j*L/6,.5) for j in range(7)]
                for j in range(6): a_,b_=P[j],P[j+1]; p.kut(((a_[0]+b_[0])/2,(a_[1]+b_[1])/2,.5),(w*(1-j*.09),abs(b_[1]-a_[1])/2+.012,.42),AC,op=BOYA,k=.005,yuv=.003,pu=.08,R=rot(z=math.degrees(math.atan2(b_[0]-a_[0],a_[1]-b_[1]))))
                p.el((P[-1][0],P[-1][1],.4),(w*1.35,w*2.2,.45),AC,op=BOYA,k=.006,pu=.08)
            p.el((k*.44,-.17,.42),(.13,.11,.25),'d98a8a',op=BOYA,k=.09,pu=.16,mat=PLA)
        # altin kintsugi catlaklari
        for P in([(-.10,1.2),(-.02,.92),(-.12,.74),(-.03,.58),(-.10,.44)],[(-.12,.74),(-.34,.70),(-.52,.82)],[(.78,.02),(.60,-.06),(.55,-.26),(.36,-.40),(.30,-.62)],[(.55,-.26),(.72,-.36)],[(-.70,-.18),(-.54,-.30),(-.42,-.56)]):
            for (a,b_),(c,d_) in zip(P[:-1],P[1:]): p.kap((a,b_,.4),(c,d_,.4),.0095,.0095,AL,op=BOYA,k=.004,mat=PLA,pu=.18) if 0 else [p.el((a+(c-a)*t,b_+(d_-b_)*t+.012*math.sin(t*9+a*20),.35),(.012,.012,.6),AL,op=BOYA,k=.005,mat=PLA,pu=.16) for t in np.linspace(0,1,int(max(3,math.hypot(c-a,d_-b_)/.016)))]
        p.el((0,-.52,.5),(.22,.30,.3),AC,op=BOYA,k=.05,kan=.9,dag=.05)
    # yuz bes yapraga ayrilir; ayrim cizgileri burun kokunden cikar
    m0=np.array((0,.10)); ac={'alinL':(90,18),'alinR':(162,90),'yanakL':(18,-52),'yanakR':(232,162),'cene':(-52,-128)}
    for a,_ in ds:
        p=M.parca(a,5200,1200,.014,sinir=((-.9,-1.1,-.6),(.9,1.3,.85))); yuz(p,a); b1,b2=ac[a]
        for b,s in((b1,1),(b2,-1)): t=math.radians(b); p.duz((m0[0],m0[1],0),(-math.sin(t)*s,math.cos(t)*s,0),op=KES,k=.008)
    # saclar: siyah kablo-orgu tac
    p=M.parca('sac',9000,2000,.020)
    for i in range(17):
        a=math.radians(-28+i*14.75); c=np.array((math.cos(a),math.sin(a),0)); q=np.array((c[0]*.74,.14+c[1]*.98,-.12)); p.zin([q,q+c*.16+np.array((0,0,-.05)),q+c*.10+np.array((0,-.02,-.30)),q*.75+np.array((0,0,-.55))],[.055,.062,.055,.04],SI if i%3 else '5a0f1c','kok',k=.02,mat=PLA,pu=.32)
    # govde/kabin arkasi
    p.el((0,.10,-.50),(.56,.72,.30),SI,'kok',k=.05,mat=MET,pu=.5)
    # ic: dis halkalari ve mercek goz
    p=M.parca('dis',9000,2000,.014)
    for n_,R_,z0,z1,g,r1 in((22,.56,.02,.26,.052,.34),(16,.44,-.14,.12,.046,.25),(12,.33,-.26,-.02,.038,.18)):
        for i in range(n_): a=(i+.5*(n_%3))/n_*6.2832; c=np.array((math.cos(a),math.sin(a)*1.18,0)); p.kap(c*R_+np.array((0,.08,z0)),c*r1+np.array((0,.08,z1)),g,.005,'e0cf9c','kok',k=.008,mat=DIS,pu=.2)
    p=M.parca('et',5200,1100,.020); p.el((0,.08,-.30),(.68,.84,.42),'5a0c18','kok',mat=DERI,pu=.14).el((0,.08,.12),(.46,.54,.44),'2a040a',op=EKS,k=.10,pu=.15)
    p=M.parca('goz',4200,1000,.012); p.sil((0,.08,-.16),.24,.12,SI,'goz',R=rot(x=90),k=.01,mat=MET,pu=.35,yuv=.03).tor((0,.08,-.04),.215,.035,AL,'goz',R=rot(x=90),k=.01,mat=MET,pu=.25).el((0,.08,-.09),.185,'160408','goz',k=.004,mat=GOZ,pu=.03); p.el((0,.08,.09),(.125,.125,.10),'ff2010',op=BOYA,k=.02,em=1.,mat=GOZ,pu=.03); p.el((0,.08,.10),(.045,.045,.10),'0a0204',op=BOYA,k=.008,em=0,mat=GOZ,pu=.03)
    # hale: pirinc halka, borazan hoparlorler, mahya ampulleri
    p=M.parca('hale',15000,3000,.022); hp=(0,.10,-.55)
    p.tor(hp,1.24,.040,AL,'hale',R=rot(x=90),k=.02,mat=MET,pu=.3).tor(hp,1.02,.026,AL,'hale',R=rot(x=90),k=.02,mat=MET,pu=.3)
    for i in range(9):
        a=math.radians(-20+i*27.5); c=np.array((math.cos(a),math.sin(a),0)); o=np.array(hp)+c*1.24; u=c*.86+np.array((0,0,.5));u/=np.linalg.norm(u)
        p.kap(o-c*.24,o+u*.14,.035,.045,SI,'hale',k=.03,mat=MET,pu=.4); 
        for j in range(5): t=j/4; p.ekle(TOR,o+u*(.14+.30*t),[.05+.17*t*t,.026,1,1],AL if j==4 else 'a8232e','hale',R=yone(u),k=.05,mat=MET if j==4 else PLA,pu=.3)
    for i in range(27): a=math.radians(-24+i*8.8); c=np.array((math.cos(a),math.sin(a),0)); p.el(np.array(hp)+c*1.13+np.array((0,0,.05)),.030,'ffc868','hale',k=.004,mat=GOZ,pu=.1,em=1.)
    return M
def ellik():
    """Kukla ustasi eli: agac eklem, parmak uclarinda ip halkalari (sag el; sol ayna)."""
    M=Model('ustael',1.2,kir=.2); AH,KO,AL,KU='c79a62','6a4526','b98a34','7a1020'
    M.kemik('kok',None,(0,0,0)); f=dict(mat=PLA,pu=.38); PR=[]
    for i in range(5):
        if i<4: x=(i-1.5)*.155; o=np.array((x,-.02,.30)); u=np.array((x*.45,-.10,1.)); L=(.30,.24,.20) if i in(1,2) else (.26,.21,.18)
        else: o=np.array((-.30,-.02,-.06)); u=np.array((-.75,-.12,.60)); L=(.24,.20,.0)
        u/=np.linalg.norm(u); PR.append((o,u,L)); a=o
        for j,l in enumerate(L):
            if l: M.kemik(f'p{i}{j}','kok' if j==0 else f'p{i}{j-1}',tuple(a)); a=a+u*l
    p=M.parca('avuc',5200,1200,.012); p.el((0,0,.05),(.31,.095,.32),AH,'kok',**f).el((0,.02,.24),(.30,.085,.12),AH,'kok',k=.08,**f).el((-.20,-.02,-.05),(.16,.085,.18),AH,'kok',k=.08,**f)
    p.fir((0,0,-.30),.155,.13,.014,.045,11,'eee6d4','kok',R=rot(x=90),k=.01,mat=KUM,pu=.8).kap((0,0,-.26),(0,.02,-.95),.150,.20,KU,'kok',k=.02,mat=KUM,pu=.75); [p.ekle(TOR,(0,.004*i,-.40-.09*i),[.158+.006*i,.013,1,1],AL,'kok',R=rot(x=90),k=.006,mat=MET,pu=.3) for i in range(6)]
    p.el((0,.09,.05),(.09,.03,.09),KU,op=BOYA,k=.01,mat=PLA,pu=.3); p.el((0,.09,.05),(.045,.03,.045),AL,op=BOYA,k=.01,mat=PLA,pu=.25)
    p=M.parca('parmak',11000,2500,.0095)
    for i,(o,u,L) in enumerate(PR):
        a=o
        for j,l in enumerate(L):
            if not l: continue
            b=f'p{i}{j}'; g=.060-.008*j; p.el(a,g*1.02,KO,b,k=.003,mat=PLA,pu=.4).kap(a+u*g*.9,a+u*(l-g*.85),g*.92,g*.80,AH,b,k=.004,**f); son=j==len(L)-1 or not L[j+1]
            if son: e=a+u*l; p.kap(e-u*.02,e+u*.02,g*.78,g*.55,AH,b,k=.01,**f).tor(e+np.array((0,g*.95,0)),.026,.007,AL,b,k=.003,mat=MET,pu=.25,R=rot(x=90)); p.el(e+np.array((0,.055,.01)),(g*.55,.03,g*.6),KU,op=BOYA,k=.006,mat=PLA,pu=.15)
            a=a+u*l
    return M
if __name__=='__main__':
    import sys
    s=sys.argv[1]
    if sys.argv[2]=='a': solace().onizle(s+'_a.jpg',((0,0),(35,5)),hedef=(0,.1,0),uzak=6,fov=.6,w=560,h=560,kan=.0)
    if sys.argv[2]=='b': solace().onizle(s+'_b.jpg',((0,0),(35,5)),hedef=(0,.1,0),uzak=6,fov=.6,w=560,h=560,kan=1.,poz={'alinL':(-40,30,0,(.12,.2,.1)),'alinR':(-40,-30,0,(-.12,.2,.1)),'yanakL':(10,60,0,(.22,-.02,.1)),'yanakR':(10,-60,0,(-.22,-.02,.1)),'cene':(50,0,0,(0,-.24,.1))})
    if sys.argv[2]=='e': ellik().onizle(s+'_e.jpg',((0,60),(30,20)),hedef=(0,0,.1),uzak=4,fov=.6,w=420,h=420,kan=0)

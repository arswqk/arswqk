from heykel import *
def tebessum():
    M=Model('tebessum'); PO,AC,AL,KIR='ece7dc','0c0a10','b08a3a','9c1424'
    M.kemik('kok',None,(0,0,0)); M.kemik('cekirdek','kok',(0,0,-.05)); M.kemik('goz','cekirdek',(0,.02,.02))
    ds=(('ust',(0,.62,-.1),90),('solust',(.5,.2,-.1),22),('solalt',(.36,-.42,-.1),-48),('sagalt',(-.36,-.42,-.1),-132),('sagust',(-.5,.2,-.1),158))
    for a,p,_ in ds: M.kemik(a,'kok',p)
    por=dict(mat=PLA,pu=.16); r=np.random.default_rng(5)
    def maske(p,b):
        p.el((0,.05,-.18),(.68,.93,.62),PO,b,**por).el((0,-.42,-.06),(.46,.46,.46),PO,b,k=.25,**por)
        for k in(1,-1): p.el((k*.36,-.10,.16),(.22,.17,.17),PO,b,k=.16,**por); p.kap((k*.10,.36,.38),(k*.46,.44,.22),.05,.03,PO,b,k=.12,**por)
        p.kap((0,.28,.42),(0,-.04,.50),.035,.075,PO,b,k=.1,**por)
        p.el((0,.05,-.24),(.63,.88,.60),AC,op=EKS,k=.02,pu=.5).el((0,-.42,-.12),(.41,.41,.42),AC,op=EKS,k=.1,pu=.5)
        for k in(1,-1): p.el((k*.245,.17,.4),(.135,.17,.3),AC,op=EKS,k=.025,pu=.4,R=rot(z=k*14)); p.el((k*.245,.17,.4),(.165,.2,.3),AC,op=BOYA,k=.012,pu=.3,R=rot(z=k*14)); p.kut((k*.245,-.2,.4),(.012,.26,.3),AC,op=BOYA,k=.004,pu=.2); p.kut((k*.245,.5,.35),(.012,.14,.3),AC,op=BOYA,k=.004,pu=.2)
        for i in range(21): x=(i-10)/10*.46; y=-.50+1.25*x*x; w=.034*(1-abs(i-10)/11); p.kut((x,y,.3),(.03,w+.004,.4),AC,op=EKS,k=.008,pu=.3,R=rot(z=math.degrees(math.atan(2.5*x)))); p.kut((x,y,.3),(.03,w+.022,.4),KIR,op=BOYA,k=.004,pu=.15,R=rot(z=math.degrees(math.atan(2.5*x))))
        p.tor((0,.72,.28),.09,.012,AL,op=BOYA,k=.004,pu=.2,R=rot(x=70),mat=MET) if 0 else None
        for k in(1,-1): p.el((k*.42,-.14,.3),(.09,.08,.2),'d88a8a',op=BOYA,k=.04,pu=.2)
        p.el((.1,-.55,.3),(.42,.26,.4),AC,op=BOYA,k=.03,kan=1,dag=.2); p.el((-.3,.0,.3),(.09,.45,.4),AC,op=BOYA,k=.03,kan=1,dag=.15); p.el((.5,.55,.1),(.2,.3,.3),AC,op=BOYA,k=.03,kan=.7,dag=.3)
    sin=[(0,-.0)]; mr=np.array((0,-.02)); sinir=[(o[2]) for o in ds]
    for i,(a,_,ac) in enumerate(ds):   # yildiz bicimli bes parca: iki yarim duzlemle kesilir
        p=M.parca(a,3600,800,.012); maske(p,a); b1=(ds[(i-1)%5][2]+ac+(360 if i==0 else 0))/2 if i else (158+90)/2; b2=(ds[(i+1)%5][2]+ac)/2 if i<4 else (158+90)/2
        if i==0: b1,b2=124,56
        elif i==1: b1,b2=56,-13
        elif i==2: b1,b2=-13,-90
        elif i==3: b1,b2=-90,-167
        else: b1,b2=-167,-236
        for b,s in((b1,1),(b2,-1)): t=math.radians(b); p.duz((mr[0],mr[1],0),(-math.sin(t)*s,math.cos(t)*s,0),op=KES,k=.008)
    p=M.parca('goz',3000,700,.012); p.el((0,.02,.02),.30,'e6dcc8','goz',mat=GOZ,pu=.05); p.el((0,.02,.32),(.15,.15,.14),'ff1808',op=BOYA,k=.02,em=1.,pu=.05,mat=GOZ); p.el((0,.02,.34),(.055,.055,.14),'060203',op=BOYA,k=.01,em=0,pu=.04,mat=GOZ)
    for i in range(14): a=i*.449; p.zin([(math.cos(a)*.17,.02+math.sin(a)*.17,.26),(math.cos(a+.15)*.24,.02+math.sin(a+.15)*.24,.18),(math.cos(a-.05)*.29,.02+math.sin(a-.05)*.29,.05)],[.004,.007,.010],'a01818',op=BOYA,k=.006,mat=GOZ,pu=.1)
    p=M.parca('mercek',900,260,.009)
    for k,b in((1,'solust'),(-1,'sagust')): p.el((k*.245,.17,.25),.062,'1a0808',b,k=.003,mat=GOZ,pu=.08); p.el((k*.245,.17,.312),(.026,.026,.03),'ff1c0a',op=BOYA,k=.006,em=1.,pu=.05,mat=GOZ)
    p=M.parca('dis',5200,1000,.012)
    for i in range(18): a=i/18*6.2832; c=np.array((math.cos(a),math.sin(a),0)); p.kap(c*.47+np.array((0,.02,-.02)),c*.30+np.array((0,.02,.20)),.05,.006,'d8c691','cekirdek',k=.01,mat=DIS,pu=.22)
    for i in range(12): a=(i+.5)/12*6.2832; c=np.array((math.cos(a),math.sin(a),0)); p.kap(c*.56+np.array((0,.02,-.15)),c*.46+np.array((0,.02,.16)),.055,.006,'cdb97f','cekirdek',k=.01,mat=DIS,pu=.22)
    p=M.parca('et',5000,1100,.016); p.el((0,.02,-.22),(.60,.66,.34),'4a0f18','cekirdek',mat=DERI,pu=.2).el((0,.02,.2),(.36,.36,.32),'2a060a',op=EKS,k=.08,pu=.2)
    for i in range(26): a=r.uniform(0,6.28);q=r.uniform(.2,.5); p.zin([(math.cos(a)*q,math.sin(a)*q*1.2,-.35),(math.cos(a+.3)*(q+.12),math.sin(a+.3)*(q+.15)*1.2,-.62),(math.cos(a)*q*.8,math.sin(a)*q+.35,-1.0)],[.045,.04,.03],('15151a','15151a','5a0c14','14283a')[i%4],'cekirdek',k=.02,mat=PLA,pu=.4)
    return M
def vitrin():
    M=Model('vitrin'); PO,AC,DE,EK='e4ddd2','0c0a10','c9c2b8','6f6a66'
    for a in(('kok',None,(0,.98,0)),('gogus','kok',(0,1.18,0)),('boyun','gogus',(0,1.5,-.01)),('kafa','boyun',(0,1.60,0))): M.kemik(*a)
    for y,k in(('L',1),('R',-1)):
        for a in(('omuz','gogus',(k*.185,1.42,0)),('dirsek','omuz'+y,(k*.40,1.23,0)),('el','dirsek'+y,(k*.58,1.05,.02)),('kalca','kok',(k*.095,.92,0)),('diz','kalca'+y,(k*.10,.50,.01)),('ayak','diz'+y,(k*.10,.09,-.01))): M.kemik(a[0]+y,a[1],a[2])
    pl=dict(mat=PLA,pu=.2); kum=dict(mat=KUM,pu=.85)
    p=M.parca('govde',6500,1300,.0085)
    p.el((0,1.36,0),(.17,.17,.105),'8c2438','gogus',k=.08,**kum).el((0,1.16,0),(.125,.16,.09),'8c2438','gogus',k=.1,**kum).el((0,.98,0),(.165,.12,.115),'8c2438','kok',k=.08,**kum)
    for k,y in((1,'L'),(-1,'R')): p.el((k*.165,1.44,0),(.062,.05,.055),'8c2438','gogus',k=.05,**kum)
    p.sil((0,.80,0),.24,.17,'8c2438','kok',r2_=.16,yuv=.02,k=.05,desen=1,r2='6a1628',f=16,**kum).zin([(0,1.45,-.01),(0,1.56,-.01)],[.05,.045],PO,'boyun',k=.03,**pl)
    p.el((0,.55,0),(.2,.15,.2),AC,op=EKS,k=.03); p.sil((0,1.045,0),.14,.018,AC,op=BOYA,k=.004,mat=PLA,pu=.4); p.el((.05,1.3,.1),(.14,.2,.1),AC,op=BOYA,k=.02,kan=1,dag=.25); p.el((0,.72,.2),(.25,.12,.3),AC,op=BOYA,k=.02,kan=.8,dag=.3)
    p=M.parca('kafa',5500,1100,.0065)
    p.el((0,1.735,0),(.088,.125,.105),PO,'kafa',**pl).el((0,1.665,.03),(.06,.06,.06),PO,'kafa',k=.05,**pl).zin([(0,1.55,0),(0,1.66,0)],[.043,.045],PO,'kafa',k=.03,**pl).kap((0,1.745,.10),(0,1.705,.115),.012,.018,PO,'kafa',k=.02,**pl)
    for k in(1,-1): p.el((k*.036,1.745,.098),(.020,.012,.03),AC,op=EKS,k=.006,pu=.3); p.el((k*.036,1.745,.098),(.027,.02,.03),AC,op=BOYA,k=.005,pu=.3); p.kut((k*.036,1.69,.1),(.0025,.055,.03),AC,op=BOYA,k=.0015,pu=.3)
    for i in range(13): x=(i-6)/6*.062; p.kut((x,1.655+7.5*x*x,.1),(.0065,.0125*(1-abs(i-6)/8),.05),KIRM,op=BOYA,k=.002,pu=.15,R=rot(z=math.degrees(math.atan(15*x))),mat=PLA); p.kut((x,1.655+7.5*x*x,.1),(.0065,.0075*(1-abs(i-6)/7),.05),'e8dcb4',op=BOYA,k=.001,pu=.2,R=rot(z=math.degrees(math.atan(15*x))),mat=PLA)
    for i in range(12): x=(i-5.5)/6*.062; p.kut((x,1.655+7.5*x*x,.1),(.0009,.009,.05),AC,op=BOYA,k=.0006,pu=.3)
    p.el((.02,1.65,.1),(.05,.04,.06),AC,op=BOYA,k=.01,kan=.9,dag=.07)
    p=M.parca('uzuv',9500,1900,.0075)
    for k,y in((1,'L'),(-1,'R')):
        o,d,e=np.array((k*.185,1.42,0)),np.array((k*.40,1.23,0)),np.array((k*.58,1.05,.02));u=(e-d)/np.linalg.norm(e-d)
        p.el(o,.05,EK,'omuz'+y,k=.004,mat=MET,pu=.4).kap(o+(d-o)*.14,d-(d-o)*.12,.044,.034,PO,'omuz'+y,k=.01,**pl).el(d,.034,EK,'dirsek'+y,k=.004,mat=MET,pu=.4).kap(d+(e-d)*.13,e-(e-d)*.08,.035,.024,PO,'dirsek'+y,k=.01,**pl).el(e,.024,EK,'el'+y,k=.004,mat=MET,pu=.4)
        p.el(e+u*.055,(.034,.045,.018),PO,'el'+y,k=.015,R=yone(u),**pl)
        for i in range(4): z=(i-1.5)*.017; a=e+u*.085+np.array((0,0,z)); p.kap(a,a+u*.05+np.array((0,0,z*.3)),.0085,.0075,PO,'el'+y,k=.008,**pl).kap(a+u*.05+np.array((0,0,z*.3)),a+u*.088+np.array((-k*.008,-.008,z*.35)),.0075,.004,PO,'el'+y,k=.004,**pl)
        p.kap(e+u*.03+np.array((0,0,.022)),e+u*.075+np.array((0,0,.05)),.010,.006,PO,'el'+y,k=.01,**pl); p.el(e+u*.1,(.07,.09,.07),AC,op=BOYA,k=.02,kan=.9,dag=.12)
        a,b,c=np.array((k*.095,.92,0)),np.array((k*.10,.50,.01)),np.array((k*.10,.09,-.01)); p.kap(a,b+(a-b)*.1,.078,.048,PO,'kalca'+y,k=.02,**pl).el(b,.046,EK,'diz'+y,k=.004,mat=MET,pu=.4).kap(b-(b-c)*.1,c+(b-c)*.06,.047,.03,PO,'diz'+y,k=.01,**pl).el(b*.68+c*.32+np.array((0,0,-.018)),(.043,.09,.043),PO,'diz'+y,k=.04,**pl).el(c,.029,EK,'ayak'+y,k=.004,mat=MET,pu=.4)
        p.kap(c+np.array((0,-.04,-.03)),c+np.array((0,-.055,.13)),.036,.028,'20161a','ayak'+y,k=.03,**pl)
    p.duz((0,.012,0),(0,-1,0),op=KES,k=.005)
    return M
KIRM='a81226'
def kikir():
    M=Model('kikir',.35); M.kemik('kok',None,(0,.16,0)); M.kemik('cene','kok',(0,.15,-.04)); pe=dict(mat=PEL,pu=.95); AC='0c0a10'; REN='c8c8c8'
    U=(.165,2.6);A=(.118,5.2)
    def g(p,b): p.el((0,.165,0),(.145,.14,.14),REN,b,**pe)
    p=M.parca('ust',2400,700,.0055); g(p,'kok'); r=np.random.default_rng(1)
    for i in range(12): a=r.uniform(0,6.28);q=r.uniform(0,.8);c=np.array((math.cos(a)*math.sin(q)*.13,.165+math.cos(q)*.135,math.sin(a)*math.sin(q)*.13)); p.kap(c,c*np.array((1.15,1,1.15))+np.array((0,.035,0)),.026,.004,REN,'kok',k=.02,**pe)
    for k in(1,-1): p.zin([(k*.09,.25,0),(k*.15,.31,-.01),(k*.20,.27,.0)],[.026,.024,.03],REN,'kok',k=.02,**pe); p.el((k*.055,.215,.13),(.038,.04,.05),AC,op=EKS,k=.008,pu=.4)
    p.ekle(GUL,(0,U[0],0),[-U[1],0],None,0,op=KES,k=.008,R=rot(z=180)); p.el((0,.15,.03),(.112,.08,.10),'300810',op=EKS,k=.008,pu=.2); p.el((0,.15,.03),(.115,.084,.104),'3a0a12',op=BOYA,k=.004,pu=.2,mat=DERI)
    p=M.parca('alt',1600,450,.0055); g(p,'cene')
    for k in(1,-1): p.el((k*.06,.022,.035),(.042,.026,.06),REN,'kok',k=.015,**pe)
    p.ekle(GUL,(0,A[0],0),[A[1],0],None,0,op=KES,k=.008); p.el((0,.15,.03),(.112,.085,.10),'300810',op=EKS,k=.008,pu=.2); p.el((0,.15,.03),(.115,.09,.104),'3a0a12',op=BOYA,k=.004,pu=.2,mat=DERI)
    p=M.parca('dis',1500,420,.004)
    for i in range(10): t=(i-4.5)/4.5;a=t*1.1;x=math.sin(a)*.112;z=math.cos(a)*.098+.03;u,al=U[0]+U[1]*x*x,A[0]+A[1]*x*x;o=(u+al)/2;R=rot(y=math.degrees(a)); p.kut((x,(u+.012+o)/2,z),(.0105,(u+.012-o)/2,.006),'efe4c0','kok',yuv=.005,k=.002,mat=DIS,pu=.25,R=R); p.kut((x*.98,(al-.012+o)/2,z*.98),(.0102,(o-al+.012)/2,.006),'e2d3a4','cene',yuv=.005,k=.002,mat=DIS,pu=.25,R=R)
    p=M.parca('goz',500,160,.005)
    for k in(1,-1): p.el((k*.055,.215,.105),.03,'f4ecc8','kok',k=.002,mat=GOZ,pu=.06); p.el((k*.055,.215,.137),(.010,.010,.012),AC,op=BOYA,k=.002,em=0,mat=GOZ,pu=.05)
    return M
def ahtapot():   # elde tutulan vantuzlu kol ve ucu; -z ileri
    M=Model('kol',.5); PL,TU,AC,EL='e0622a','1f8f8a','18161a','3a3f46'; M.kemik('kok',None,(0,0,0)); M.kemik('uc','kok',(0,.03,-.40)); 
    for i in range(4): M.kemik(f'v{i}','uc',(0,.03,-.44))
    pl=dict(mat=PLA,pu=.32)
    p=M.parca('govde',8000,2400,.004)
    p.kap((0,.03,.10),(0,.03,-.22),.058,.05,PL,'kok',k=.02,**pl).el((0,.045,.12),(.072,.07,.075),PL,'kok',k=.03,**pl).sil((0,.03,-.27),.052,.05,'e8e0cc','kok',r2_=.046,R=rot(x=90),k=.006,**pl).sil((0,.03,-.33),.056,.014,TU,'kok',R=rot(x=90),k=.004,**pl).sil((0,.03,-.33),.036,.08,AC,op=EKS,k=.004,R=rot(x=90),pu=.6)
    for z in(-.02,-.08,-.14): p.tor((0,.03,z),.054,.0075,'e8e0cc','kok',R=rot(x=90),k=.004,**pl)
    for k in(1,-1): p.el((k*.052,.075,.13),.026,'f4f0e0','kok',k=.003,mat=GOZ,pu=.08); p.el((k*.066,.082,.145),(.013,.013,.013),AC,op=BOYA,k=.002,mat=GOZ,pu=.06)
    p.kut((0,-.055,.02),(.019,.06,.024),AC,'kok',yuv=.012,k=.012,R=rot(x=-14),mat=PLA,pu=.6).kap((0,-.01,-.035),(0,-.035,-.045),.006,.005,EL,'kok',k=.004,mat=MET,pu=.4)
    for i in range(7): a=.35+i*.40; p.kap((math.cos(a)*.052,.03+math.sin(a)*.05,.05),(math.cos(a)*.052,.03+math.sin(a)*.05,-.18),.004,.004,'1a1a1c','kok',k=.003,mat=PLA,pu=.5) if i in(0,6) else None
    p.sil((.058,.03,-.05),.018,.012,EL,'kok',R=rot(z=90),k=.003,mat=MET,pu=.35); p.kut((0,.092,-.06),(.016,.008,.05),EL,'kok',yuv=.004,k=.004,mat=MET,pu=.4); p.kut((0,.101,-.06),(.010,.004,.042),'40ffd0','kok',yuv=.003,k=.001,mat=GOZ,pu=.2,em=.8)
    p.el((0,.03,-.1),(.08,.08,.2),'7a5a3a',op=BOYA,k=.01,dag=.5,mat=PLA,pu=.7) if 0 else None
    # eldivenli el
    el=dict(mat=KUM,pu=.85); G='4a4238'
    p.zin([(.01,-.075,.30),(.004,-.065,.12),(0,-.06,.055)],[.055,.042,.038],'2a3440','kok',k=.02,**el).el((.004,-.055,.045),(.034,.042,.04),G,'kok',k=.015,**el)
    for i in range(3): y=-.032-i*.025; p.zin([(.030,y,.03),(.026,y,-.012),(-.008,y,-.024),(-.026,y,-.004)],[.0125,.0125,.012,.011],G,'kok',k=.007,**el)
    p.zin([(-.02,-.025,.045),(-.034,-.012,.012),(-.028,-.008,-.02)],[.014,.013,.011],G,'kok',k=.01,**el); p.zin([(.030,-.012,.03),(.022,-.014,-.02),(.004,-.018,-.036)],[.0125,.012,.0105],G,'kok',k=.007,**el); p.tor((.004,-.066,.135),.041,.010,'6a4a2a','kok',R=rot(x=86),k=.006,mat=DERI,pu=.6)
    p=M.parca('uc',5200,1500,.0036)
    p.el((0,.03,-.385),(.032,.032,.045),TU,'uc',mat=DERI,pu=.25)
    for i in range(4):
        a=math.pi/4+i*math.pi/2;c,s=math.cos(a),math.sin(a);Q=lambda q,z:(c*q,.03+s*q,z); p.zin([Q(.012,-.40),Q(.040,-.435),Q(.050,-.475),Q(.030,-.51),Q(.012,-.522)],[.020,.0165,.0135,.010,.006],TU,f'v{i}',k=.012,mat=DERI,pu=.22)
        for q,z,rr in((.026,-.441,.0075),(.036,-.468,.0065),(.030,-.492,.0052)): p.el(Q(q,z),rr,'f0b8a0',f'v{i}',k=.003,mat=DERI,pu=.3)
    return M
if __name__=='__main__':
    import sys; ad,yol=sys.argv[1:3]; M=globals()[ad](); v=dict(tebessum=(((0,0),(38,5),(180,0)),(0,-.05,-.1),3.4,.8,460,520),vitrin=(((0,0),(35,5)),(0,.95,0),4,.55,400,640),kikir=(((0,8),(40,15)),(0,.16,0),1,.42,460,420),ahtapot=(((200,18),(250,10)),(0,.0,-.1),1.2,.5,640,460))[ad]
    M.onizle(yol,*v[:4],w=v[4],h=v[5])
    if ad=='vitrin': M.onizle(yol.replace('.jpg','_y.jpg'),((0,0),(30,5)),(0,1.72,0),1,.42,w=420,h=460,kan=.6)

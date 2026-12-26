from heykel import *
def harrowquin():
    """Yuzu ortadan yarilan, iki renge bolunmus uzun pelus soytari."""
    M=Model('harrowquin',kir=.15); KR,MU,AK,AL,ET='b80f28','1b1622','ece2cf','cf9a26','6a0d18'
    B=M.kemik
    for a in(('kok',None,(0,1.05,0)),('bel','kok',(0,1.18,0)),('gogus','bel',(0,1.42,0)),('boyun','gogus',(0,1.66,-.01)),('boyun2','boyun',(0,1.76,0)),('kafa','boyun2',(0,1.86,0)),('dil','kafa',(0,2.0,-.06)),('dil2','dil',(0,1.99,.03)),('kafaL','kafa',(.02,2.12,-.24)),('kafaR','kafa',(-.02,2.12,-.24))): B(*a)
    for y,k in(('L',1),('R',-1)):
        for a in(('goz','kafa'+y,(k*.135,2.15,.215)),('bz1','kafa'+y,(k*.13,2.36,-.03)),('bz2','bz1'+y,(k*.30,2.56,-.04)),('bz3','bz2'+y,(k*.47,2.50,-.03)),('bzel','bz3'+y,(k*.57,2.30,-.01)),
                 ('omuz','gogus',(k*.17,1.565,0)),('dirsek','omuz'+y,(k*.50,1.27,0)),('el','dirsek'+y,(k*.82,.97,.02)),('parmak','el'+y,(k*.905,.885,.035)),('pence','parmak'+y,(k*.99,.80,.05)),
                 ('kalca','kok',(k*.10,1.03,0)),('diz','kalca'+y,(k*.125,.56,.015)),('ayak','diz'+y,(k*.13,.10,-.01))): B(a[0]+y,a[1],a[2])
    pe=dict(mat=PEL,pu=.95); ka=dict(mat=PEL,pu=.9,tuy=.28); por=dict(mat=KUM,pu=.7); r=np.random.default_rng(2)
    def yari(p,sinir=(0,1.3,0),dis=(.6,1.0,.6)): # sol kirmizi, sag murekkep
        p.kut((dis[0]+.001,sinir[1],0),(dis[0],dis[1],dis[2]),KR,op=BOYA,k=.004,yuv=.001,**pe)
    # ---- govde
    p=M.parca('govde',9000,2200,.011)
    p.el((0,1.07,0),(.140,.125,.125),MU,'kok',k=.1,**pe).el((0,1.23,.01),(.112,.17,.108),MU,'bel',k=.12,**pe).el((0,1.45,0),(.162,.165,.128),MU,'gogus',k=.12,**pe).el((0,1.60,-.005),(.12,.07,.095),MU,'gogus',k=.08,**pe)
    for k,y in((1,'L'),(-1,'R')): p.el((k*.155,1.555,0),(.075,.07,.07),MU,'gogus',k=.05,**pe)
    p.kut((.301,1.3,0),(.30,1.,.6),KR,op=BOYA,k=.004,yuv=.001,**pe)
    for i,y in enumerate((1.10,1.255,1.41)): # dikis boyunca karsit renkli baklavalar
        p.rom((0,y,.0),(.062,.085,.5),AK,op=BOYA,k=.004,tuy=.5,mat=PEL,pu=.9)
    for i in range(15): y=1.0+i*.04; p.kut((0,y,.0),(.013,.0035,.5),'0c090d',op=BOYA,k=.002,mat=KUM,pu=.8,tuy=.2,R=rot(z=22))
    p.el((0,1.36,.2),(.10,.17,.12),MU,op=BOYA,k=.03,kan=.9,dag=.05)
    # ---- ponponlar
    p=M.parca('ponpon',2600,600,.009)
    for y,b,z in((1.18,'bel',.148),(1.335,'gogus',.150),(1.49,'gogus',.138)): p.el((0,y,z),.032,AL,b,k=.004,**pe)
    for k,y in((1,'L'),(-1,'R')): p.el((k*.155,.145,.335),.043,AL,'ayak'+y,k=.004,**pe)
    # ---- yaka: iki kat buyuk firfir
    p=M.parca('yaka',9000,1900,.009); f=dict(mat=KUM,pu=.8)
    p.fir((0,1.655,0),.17,.135,.010,.034,13,AK,'gogus',R=rot(x=6),k=.006,**f).fir((0,1.615,0),.17,.170,.010,.040,11,KR,'gogus',R=rot(x=9,y=15),k=.006,**f).tor((0,1.665,0),.085,.028,'141016','gogus',k=.012,**f)
    p.tor((0,1.655,0),.305,.012,AL,op=BOYA,k=.006,mat=KUM,pu=.6); p.el((.1,1.62,.25),(.2,.1,.14),MU,op=BOYA,k=.03,kan=.9,dag=.06)
    # ---- akordeon boyun
    p=M.parca('boyun',6500,1400,.0075)
    for i in range(9):
        y=1.665+i*.0265; b='boyun' if i<4 else 'boyun2' if i<7 else 'kafa'; p.ekle(TOR,(0,y,0),[.062,.0165,1,1],'26202a' if i%2 else 'a89a86',b,k=.004,mat=DERI if i%2 else KUM,pu=.6)
    p.sil((0,1.77,0),.050,.13,'3a0a12','boyun2',mat=DERI,pu=.3,k=.004)
    # ---- kafa yarilari
    for k,y,on,ar in((1,'L',AK,MU),(-1,'R',MU,AK)):
        b='kafa'+y; p=M.parca('kafa'+y,9000,2100,.0085)
        p.el((0,2.115,0),(.292,.275,.262),on,b,**ka).el((k*.105,2.055,.06),(.17,.15,.18),on,b,k=.08,**ka).el((0,2.30,-.02),(.17,.13,.16),on,b,k=.10,**ka).el((0,1.93,.03),(.12,.08,.13),on,b,k=.08,**ka)
        p.zin([(k*.09,2.33,-.03),(k*.20,2.50,-.04),(k*.31,2.565,-.045),(k*.42,2.545,-.04),(k*.51,2.45,-.03),(k*.57,2.33,-.015)],[.115,.082,.066,.054,.043,.030],on,[b,'bz1'+y,'bz2'+y,'bz2'+y,'bz3'+y],k=.05,mat=PEL,pu=.95,tuy=.8)
        # karsit renkli seritler (boynuz)
        for c,rr,yn in(((k*.255,2.54,-.043),.082,(k*.8,.5,0)),((k*.445,2.53,-.038),.062,(k*.8,-.6,0))): p.ekle(SIL,c,[rr*1.3,.021,rr*1.3,.004],ar,0,op=BOYA,k=.004,R=yone(yn),mat=PEL,pu=.95,tuy=.8)
        # ici bos kabuk: dudak eti ve dis yuvasi
        p.el((0,2.115,.0),(.232,.225,.212),ET,op=EKS,k=.02,pu=.2).el((0,2.115,.0),(.247,.240,.227),ET,op=BOYA,k=.006,mat=DERI,pu=.18,tuy=0)
        p.duz((0,0,0),(-k,0,0),op=KES,k=.008); p.kut((0,2.1,0),(.0075,.6,.6),'4a0a14',op=BOYA,k=.004,yuv=.001,mat=DERI,pu=.2,tuy=0)
        # goz cukuru, baklava boya, elmacik
        p.rom((k*.135,2.150,.3),(.082,.155,.4),ar,op=BOYA,k=.004,mat=PEL,pu=.9,tuy=.2)
        p.el((k*.135,2.150,.245),(.062,.066,.07),'0b080d',op=EKS,k=.012,pu=.5)
        # cizilmis genis gulus: ince kirmizi, ucu kivrik
        P=[(k*x,1.985+2.6*x*x,.3) for x in np.linspace(0,.185,8)]
        for i in range(7): p.kap((P[i][0],P[i][1],.05),(P[i+1][0],P[i+1][1],.05),.010,.010,'c01028',op=BOYA,k=.003,mat=PEL,pu=.8,tuy=.15) if 0 else None
        for i,x in enumerate(np.linspace(.006,.205,22)): yy=1.985+2.35*x*x; w=.0125*(1-.55*x/.205); p.kut((k*x,yy,.2),(.0075,w,.2),'b40a20',op=BOYA,k=.002,yuv=.001,mat=PEL,pu=.6,tuy=.1,R=rot(z=k*math.degrees(math.atan(4.7*x))))
        for i in range(9): x=.012+i*.0225; yy=1.985+2.35*x*x; p.kut((k*x,yy,.2),(.0020,.026,.2),'0c080c',op=BOYA,k=.001,yuv=.0005,mat=KUM,pu=.7,tuy=.1,R=rot(z=k*math.degrees(math.atan(4.7*x))+k*12))
        p.el((k*.175,2.035,.26),(.036,.034,.1),'c8485a' if k>0 else '6a1020',op=BOYA,k=.012,mat=PEL,pu=.9,tuy=.25)
        # yarik boyunca dikis
        for i in range(17): a=-1.15+i*.185; c=(k*.016,2.115+math.sin(a)*.275,math.cos(a)*.262); p.ekle(KUT,c,[.020,.0042,.03,.001],'0c080c',0,op=BOYA,k=.0015,R=rot(z=k*9)@rot(x=-math.degrees(a)),mat=KUM,pu=.8,tuy=0)
        p.el((k*.03,1.99,.25),(.085,.065,.1),MU,op=BOYA,k=.02,kan=.95,dag=.03)
    # ---- disler: yarik kenarinda, ice bakan ignelar
    p=M.parca('dis',9000,2000,.0055); DS='e2d2a6'
    for k,y in((1,'L'),(-1,'R')):
        for i in range(17):
            a=-1.25+i*.158; e=r.normal(0,.006); c=np.array((k*.030,2.115+math.sin(a)*.232,math.cos(a)*.219)); u=c*np.array((0,1,1))-np.array((0,2.115,0)); u/=np.linalg.norm(u)
            t=c+np.array((-k*(.062+e),0,0))-u*.030; p.kap(c+np.array((k*.016,0,0)),t+np.array((-k*.012,0,0)),.0195,.0018,DS,'kafa'+y,k=.002,mat=DIS,pu=.22)
        for i in range(12):
            a=-1.0+i*.19; c=np.array((k*.062,2.115+math.sin(a)*.200,math.cos(a)*.188)); u=c*np.array((0,1,1))-np.array((0,2.115,0)); u/=np.linalg.norm(u); p.kap(c+u*.02,c+np.array((-k*.052,0,0))-u*.035,.0160,.0015,'cdb884','kafa'+y,k=.002,mat=DIS,pu=.22)
    p.el((0,2.0,.2),(.5,.09,.3),MU,op=BOYA,k=.04,kan=.7,dag=.1)
    # ---- gozler
    p=M.parca('goz',2600,700,.0055)
    for k,y in((1,'L'),(-1,'R')): p.el((k*.135,2.150,.205),(.056,.060,.052),'f3ead0','goz'+y,k=.002,mat=GOZ,pu=.07); p.el((k*.131,2.150,.262),(.0245,.0245,.03),'d81222' if k<0 else 'e0a018',op=BOYA,k=.004,em=1.,mat=GOZ,pu=.06); p.el((k*.131,2.150,.266),(.0105,.0105,.03),'080406',op=BOYA,k=.002,em=0,mat=GOZ,pu=.05)
    # ---- icteki yuz (Felix) ve dil
    p=M.parca('ic',7000,1500,.0065); TEN='b59a86'
    p.el((0,2.10,-.06),(.092,.125,.095),TEN,'kafa',mat=DERI,pu=.35).el((0,2.02,-.03),(.062,.06,.07),TEN,'kafa',k=.04,mat=DERI,pu=.35).kap((0,2.105,.03),(0,2.07,.052),.010,.017,TEN,'kafa',k=.02,mat=DERI,pu=.35)
    for k in(1,-1): p.el((k*.036,2.125,.028),(.024,.021,.03),'0a0406',op=EKS,k=.010,pu=.3); p.el((k*.036,2.125,.030),(.040,.032,.05),'3a0a10',op=BOYA,k=.014,mat=DERI,pu=.3)
    p.ekle(EL,(0,2.03,.045),[.046,.020,.04],'1a0408',0,op=EKS,k=.008,pu=.2); p.zin([(0,1.80,-.05),(0,1.98,-.07)],[.075,.085],ET,'kafa',k=.05,mat=DERI,pu=.2)
    for i in range(9): x=(i-4)*.0095; p.kap((x,2.052-1.2*x*x*4,.030-abs(x)*.2),(x,2.034,.036-abs(x)*.2),.0052,.0046,DS,'kafa',k=.001,mat=DIS,pu=.25); p.kap((x,2.008+1.2*x*x*4,.028-abs(x)*.2),(x,2.026,.034-abs(x)*.2),.0052,.0046,DS,'kafa',k=.001,mat=DIS,pu=.25)
    for k in(1,-1): p.el((k*.036,2.125,.010),.0165,'f0e6cc','kafa',k=.001,mat=GOZ,pu=.06); p.el((k*.035,2.125,.026),(.0055,.0055,.01),'e01010',op=BOYA,k=.001,em=1.,mat=GOZ,pu=.05)
    p=M.parca('dil',2400,500,.008); p.zin([(0,1.985,-.06),(0,1.99,.03),(0,1.985,.09),(0,1.965,.14),(0,1.94,.17)],[.034,.036,.030,.022,.010],'8c1426',['dil','dil','dil2','dil2'],k=.03,mat=DERI,pu=.14)
    # ---- kollar: sol kol murekkep, sag kol kirmizi (karsit)
    for k,y,rn,ar in((1,'L',MU,AK),(-1,'R',KR,AK)):
        o,d,e=np.array((k*.17,1.565,0)),np.array((k*.50,1.27,0)),np.array((k*.82,.97,.02)); u=(e-d)/np.linalg.norm(e-d)
        p=M.parca('kol'+y,6500,1500,.0095)
        p.kap(o,d,.062,.047,rn,'omuz'+y,k=.03,**pe).el(d,.052,rn,'dirsek'+y,k=.03,**pe).kap(d,e-u*.03,.047,.056,rn,'dirsek'+y,k=.03,**pe)
        for t in(.28,.56,.84): c=o+(d-o)*t; p.ekle(SIL,c,[.09,.020,.09,.003],ar,0,op=BOYA,k=.004,R=yone(d-o),mat=PEL,pu=.95)
        for t in(.25,.52,.79): c=d+(e-d)*t; p.ekle(SIL,c,[.09,.020,.09,.003],ar,0,op=BOYA,k=.004,R=yone(e-d),mat=PEL,pu=.95)
        # manset ve eldiven
        p=M.parca('el'+y,8500,2000,.0075); f=dict(mat=KUM,pu=.75); yan=np.cross(u,(0,0,1.));yan/=np.linalg.norm(yan); on=np.cross(yan,u) ; on/=np.linalg.norm(on)
        p.ekle(FIR,e-u*.035,[.050,.060,.008,.020,9],AK,'dirsek'+y,R=yone(u),k=.005,**f); p.el(e+u*.055,(.050,.072,.034),AK,'el'+y,k=.02,R=np.stack([on,u,yan],1),**f)
        for i in range(4):
            t=i-1.5; a=e+u*.105+on*t*.025; b_=a+u*(.095-.008*abs(t))+on*t*.018+yan*-.004*k; c=b_+u*.085+on*t*.004-yan*k*.022; q=c+u*.05-yan*k*.028
            p.kap(a,b_,.0205,.0170,AK,'parmak'+y if i!=9 else 0,k=.018,**f).kap(b_,c,.0172,.0140,AK,'parmak'+y,k=.008,**f)
            p.kap(c,q,.0128,.0016,'16101a','pence'+y,k=.002,mat=DIS,pu=.2)
        a=e+u*.045+on*.045; b_=a+on*.055+u*.045; c=b_+u*.07+on*.012-yan*k*.012; p.kap(a,b_,.0215,.018,AK,'el'+y,k=.018,**f).kap(b_,c,.018,.0145,AK,'el'+y,k=.008,**f); p.kap(c,c+u*.045-yan*k*.02,.0128,.0016,'16101a','pence'+y,k=.002,mat=DIS,pu=.2)
        for i in(-1,0,1): p.kap(e+u*.05+on*i*.022-yan*k*-.034,e+u*.10+on*i*.025-yan*k*-.034,.0032,.0032,'0c080c',op=BOYA,k=.003,mat=KUM,pu=.8)
        p.el(e+u*.22,(.16,.16,.16),MU,op=BOYA,k=.06,kan=.9,dag=.08)
    # ---- boynuz ucundaki kucuk eller
    p=M.parca('elcik',7000,1500,.0055)
    for k,y in((1,'L'),(-1,'R')):
        c=np.array((k*.575,2.315,-.012)); u=np.array((k*.22,-.97,.10));u/=np.linalg.norm(u); on=np.array((0.,.1,1.));on-=u*(on@u);on/=np.linalg.norm(on); yan=np.cross(on,u); f=dict(mat=KUM,pu=.75)
        p.ekle(TOR,c,[.026,.011,1,1],AL,'bzel'+y,R=yone(u),k=.004,mat=KUM,pu=.6); p.el(c+u*.045,(.021,.036,.030),AK,'bzel'+y,k=.012,R=np.stack([yan,u,on],1),**f)
        for i in range(4): t=i-1.5; a=c+u*.070+on*t*.014; b_=a+u*.040+on*t*.007; p.kap(a,b_,.0098,.0084,AK,'bzel'+y,k=.007,**f).kap(b_,b_+u*.034-yan*k*.010,.0084,.0062,AK,'bzel'+y,k=.004,**f)
        a=c+u*.036+on*.026; p.kap(a,a+on*.024+u*.022,.0100,.0076,AK,'bzel'+y,k=.007,**f)
    # ---- bacaklar ve kivrik patikler
    for k,y,rn,ar in((1,'L',KR,AK),(-1,'R',MU,AK)):
        p=M.parca('bacak'+y,7000,1600,.0100); a,b_,c=np.array((k*.10,1.03,0)),np.array((k*.125,.56,.015)),np.array((k*.13,.10,-.01))
        p.kap(a,b_,.076,.046,rn,'kalca'+y,k=.04,**pe).el(b_,.051,rn,'diz'+y,k=.03,**pe).kap(b_,c+np.array((0,.05,0)),.046,.040,rn,'diz'+y,k=.03,**pe)
        for j,yy in enumerate((.90,.75,.60)): p.rom((k*.115,yy,0),(.042,.062,.5),ar,op=BOYA,k=.003,mat=PEL,pu=.95)
        for yy in(.47,.37,.27): p.sil((k*.128,yy,0),.1,.021,ar,op=BOYA,k=.004,mat=PEL,pu=.95)
        p=M.parca('patik'+y,4200,1000,.0095); f=dict(mat=KUM,pu=.6)
        p.ekle(FIR,c+np.array((0,.055,0)),[.045,.055,.009,.018,9],AK,'diz'+y,k=.005,mat=KUM,pu=.8)
        p.el(c+np.array((0,-.03,.0)),(.066,.07,.085),'16111b' if k>0 else KR,'ayak'+y,k=.03,**f).el(c+np.array((k*.004,-.045,.11)),(.070,.052,.125),'16111b' if k>0 else KR,'ayak'+y,k=.05,**f).zin([c+np.array((k*.008,-.04,.20)),c+np.array((k*.014,-.02,.285)),c+np.array((k*.022,.03,.335))],[.046,.030,.018],'16111b' if k>0 else KR,'ayak'+y,k=.04,**f).duz((0,.006,0),(0,-1,0),op=KES,k=.008)
        p.kut((k*.13,.012,.06),(.2,.012,.4),AK,op=BOYA,k=.003,mat=KUM,pu=.7)
    return M
if __name__=='__main__':
    import sys
    m=harrowquin(); s=sys.argv[1]
    if len(sys.argv)<3: m.onizle(s+'_a.jpg',((0,0),(28,4),(180,0)),hedef=(0,1.32,0),uzak=4.6,fov=.62,w=460,h=700,kan=0.)
    P={'kafaL':(0,38,-8),'kafaR':(0,-38,8),'dil2':(24,0,0,(0,0,.1)),'boyun':(-6,0,0,(0,.06,0)),'boyun2':(0,0,0,(0,.12,0)),'kafa':(10,0,0,(0,.10,0)),'bz1L':(0,0,20),'bz1R':(0,0,-20),'bz2L':(-30,0,34),'bz2R':(-30,0,-34),'bz3L':(-50,0,30),'bz3R':(-50,0,-30),'omuzL':(-60,0,-10),'omuzR':(-50,0,16),'dirsekL':(-30,-30,0),'dirsekR':(-20,20,0),'gogus':(14,0,0)}
    m.onizle(s+'_b.jpg',((0,0),(38,5)),hedef=(0,1.75,.1),uzak=4.4,fov=.42,w=620,h=640,kan=1.,poz=P)

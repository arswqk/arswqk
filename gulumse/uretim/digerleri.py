from heykel import *
def poised():
    """Yuzu altin cerceveli ayna olan, kafes etekli porselen mankenler."""
    M=Model('poised',kir=.12); PO,AC,BO,AL,EK='eee6da','0c0a10','5c0c22','b98a34','3a3640'
    for a in(('kok',None,(0,1.02,0)),('gogus','kok',(0,1.24,0)),('boyun','gogus',(0,1.58,-.01)),('kafa','boyun',(0,1.74,0))): M.kemik(*a)
    for y,k in(('L',1),('R',-1)):
        for a in(('omuz','gogus',(k*.175,1.49,0)),('dirsek','omuz'+y,(k*.40,1.27,0)),('el','dirsek'+y,(k*.60,1.06,.02)),('kalca','kok',(k*.085,.95,0)),('diz','kalca'+y,(k*.09,.52,.01)),('ayak','diz'+y,(k*.09,.12,-.01))): M.kemik(a[0]+y,a[1],a[2])
    pl=dict(mat=PLA,pu=.14); sa=dict(mat=KUM,pu=.45); me=dict(mat=MET,pu=.3)
    p=M.parca('govde',7500,1500,.0085)
    p.el((0,1.42,.0),(.155,.13,.095),BO,'gogus',k=.06,**sa).el((0,1.22,0),(.088,.14,.070),BO,'gogus',k=.09,**sa).el((0,1.03,0),(.150,.095,.105),BO,'kok',k=.08,**sa); [p.el((k*.065,1.42,.075),(.058,.052,.045),BO,'gogus',k=.04,**sa) for k in(1,-1)]
    p.el((0,1.545,0),(.16,.052,.07),PO,'gogus',k=.03,**pl); [p.el((k*.165,1.51,0),(.052,.045,.048),PO,'gogus',k=.04,**pl) for k in(1,-1)]
    p.kut((0,1.62,.0),(.3,.115,.3),PO,op=BOYA,k=.006,mat=PLA,pu=.14)
    for i in range(9): y=1.12+i*.036; p.kap((-.026,y,-.12),(.026,y+.024,-.12),.0042,.0042,AL,'gogus' if y>1.16 else 'kok',k=.004,**me)
    for x in(-.075,0,.075): p.kut((x,1.27,.05),(.0032,.2,.09),AL,op=BOYA,k=.002,yuv=.001,mat=KUM,pu=.4)
    p.el((0,1.36,.1),(.045,.05,.03),'0c0a10','gogus',k=.004,mat=KUM,pu=.6).el((0,1.36,.128),(.016,.020,.012),AL,'gogus',k=.003,**me)
    # kafes etek
    p=M.parca('kafes',9000,1700,.0075); HL=[(1.00,.155),(.90,.225),(.78,.285),(.65,.330),(.52,.362)]
    for y,R_ in HL: p.tor((0,y,0),R_,.0075,AL,'kok',k=.004,**me)
    for i in range(10): a=i*.6283+.3; p.zin([(math.cos(a)*R_,y,math.sin(a)*R_) for y,R_ in HL],[.0062]*5,'181218','kok',k=.004,mat=KUM,pu=.6)
    p.fir((0,.985,0),.135,.085,.007,.026,17,AC,'kok',k=.004,mat=KUM,pu=.7)
    # kafa: topuz ve ayna yuz
    p=M.parca('kafa',9500,2000,.0062); p.el((0,1.885,-.035),(.100,.130,.095),PO,'kafa',**pl).zin([(0,1.58,-.005),(0,1.69,-.005),(0,1.80,-.02)],[.040,.034,.040],PO,['boyun','kafa'],k=.02,**pl)
    p.el((0,1.925,-.055),(.110,.112,.092),'14101a','kafa',k=.01,mat=DERI,pu=.35).el((0,2.045,-.085),(.062,.055,.060),'14101a','kafa',k=.02,mat=DERI,pu=.35); p.tor((0,2.005,-.075),.052,.010,BO,'kafa',k=.004,mat=KUM,pu=.5)
    p.ekle(SIL,(0,1.885,.062),[.0905,.014,.0905,.003],AL,'kafa',R=np.array([[1,0,0],[0,0,1.],[0,-1.,0]]).T@np.eye(3),k=.004,**me) if 0 else p.el((0,1.885,.050),(.112,.142,.024),AL,'kafa',k=.006,**me)
    for i in range(20): a=i*.31416; p.el((math.cos(a)*.108,1.885+math.sin(a)*.138,.056),.0118,AL,'kafa',k=.006,**me)
    p.el((0,1.885,.075),(.086,.115,.016),AC,op=EKS,k=.003,pu=.4); p.el((0,1.885,.060),(.092,.121,.014),'c8d2da','kafa',k=.001,mat=AYN,pu=.0)
    p.ekle(EL,(0,2.03,.056),[.030,.020,.016],BO,'kafa',k=.004,mat=GOZ,pu=.1)
    # aynaya rujla cizilmis gulus ve carpi gozler
    for i in range(15): x=(i-7)/7*.056; y=1.842+9.5*x*x; p.kut((x,y,.07),(.0052,.0068*(1.15-abs(i-7)/9),.03),'c00a24',op=BOYA,k=.002,yuv=.001,mat=KUM,pu=.35,R=rot(z=math.degrees(math.atan(19*x))))
    for k in(1,-1): [p.kut((k*.036,1.925,.07),(.0165,.0030,.03),'c00a24',op=BOYA,k=.0016,yuv=.001,mat=KUM,pu=.35,R=rot(z=s)) for s in(48,-42)]
    for (a,b,c,d) in((.05,1.98,.012,1.93),(.012,1.93,-.03,1.945),(.012,1.93,.02,1.88),(.02,1.88,-.006,1.80)): p.kut(((a+c)/2,(b+d)/2,.07),(math.hypot(c-a,d-b)/2,.0008,.03),AC,op=BOYA,k=.0006,yuv=.0003,mat=KUM,pu=.4,R=rot(z=math.degrees(math.atan2(d-b,c-a))))
    # uzuvlar
    p=M.parca('uzuv',11000,2300,.0075)
    for k,y in((1,'L'),(-1,'R')):
        o,d,e=np.array((k*.175,1.49,0)),np.array((k*.40,1.27,0)),np.array((k*.60,1.06,.02));u=(e-d)/np.linalg.norm(e-d); on=np.array((0,0,1.)); yan=np.cross(on,u)
        p.el(o,.046,EK,'omuz'+y,k=.004,mat=MET,pu=.4).kap(o+(d-o)*.12,d-(d-o)*.11,.040,.028,PO,'omuz'+y,k=.01,**pl).el(d,.030,EK,'dirsek'+y,k=.004,mat=MET,pu=.4).kap(d+(e-d)*.11,e-(e-d)*.06,.031,.021,'120e16','dirsek'+y,k=.01,**sa).el(e,.021,'120e16','el'+y,k=.006,**sa); p.ekle(TOR,o+(d-o)*.70,[.032,.007,1,1],AL,'omuz'+y,R=yone(d-o),k=.004,**me)
        p.ekle(EL,e+u*.055,[.016,.046,.032],'120e16','el'+y,k=.015,R=np.stack([yan,u,on],1),**sa)
        for i in range(4): z=(i-1.5)*.0165; a=e+u*.085+on*z; b=a+u*.062+on*z*.45; c=b+u*.055-yan*k*.006; p.kap(a,b,.0082,.0070,'120e16','el'+y,k=.008,**sa).kap(b,c,.0070,.0052,'120e16','el'+y,k=.004,**sa).kap(c,c+u*.026-yan*k*.006,.0050,.0010,BO,'el'+y,k=.001,mat=PLA,pu=.1)
        p.kap(e+u*.03+on*.022,e+u*.082+on*.060,.0098,.0062,'120e16','el'+y,k=.01,**sa)
        a,b,c=np.array((k*.085,.95,0)),np.array((k*.09,.52,.01)),np.array((k*.09,.12,-.01)); p.kap(a,b+(a-b)*.09,.070,.040,PO,'kalca'+y,k=.02,**pl).el(b,.040,EK,'diz'+y,k=.004,mat=MET,pu=.4).kap(b-(b-c)*.09,c+(b-c)*.06,.040,.024,PO,'diz'+y,k=.01,**pl).el(b*.70+c*.30+np.array((0,0,-.016)),(.037,.09,.038),PO,'diz'+y,k=.04,**pl).el(c,.026,EK,'ayak'+y,k=.004,mat=MET,pu=.4)
        p.kap(c+np.array((0,-.03,-.004)),c+np.array((0,-.092,.105)),.030,.020,BO,'ayak'+y,k=.02,mat=PLA,pu=.1).kap(c+np.array((0,-.03,-.03)),c+np.array((0,-.108,-.042)),.016,.006,BO,'ayak'+y,k=.01,mat=PLA,pu=.1)
        for t in(.22,.44): q=c+(b-c)*t; p.ekle(TOR,q,[.030,.0055,1,1],BO,'diz'+y,R=yone(b-c),k=.004,**sa)
        p.el(e+u*.15,(.05,.05,.05),AC,op=BOYA,k=.02,kan=.95,dag=.03)
    p.duz((0,.006,0),(0,-1,0),op=KES,k=.004)
    return M
def mirthling():
    """Tek iri goz, fermuar agiz, kurma kolu, minik ayaklar. Govde ak: renk oyunda verilir."""
    M=Model('mirthling',.36,kir=.12); pe=dict(mat=PEL,pu=.95); AC,PR,REN='0c0a10','b98a34','dedede'
    for a in(('kok',None,(0,.17,0)),('cene','kok',(0,.13,-.05)),('goz','kok',(0,.215,.075)),('anahtar','kok',(0,.18,-.15)),('antenL','kok',(.045,.29,0)),('antenR','kok',(-.045,.29,0)),('bacakL','kok',(.058,.065,0)),('bacakR','kok',(-.058,.065,0))): M.kemik(*a)
    U=(.140,3.0); A=(.128,4.2)
    def g(p,b): p.el((0,.17,0),(.150,.138,.138),REN,b,**pe).el((0,.13,.01),(.158,.10,.142),REN,b,k=.04,**pe)
    p=M.parca('ust',3600,900,.0052); g(p,'kok'); p.ekle(GUL,(0,U[0],0),[-U[1],0],None,0,op=KES,k=.008,R=rot(z=180)); p.el((0,.13,.03),(.128,.092,.112),'4a0a14',op=EKS,k=.006,pu=.2); p.el((0,.13,.03),(.132,.096,.116),'5a0c18',op=BOYA,k=.003,pu=.2,mat=DERI)
    p.el((0,.222,.125),(.070,.070,.06),AC,op=EKS,k=.010,pu=.5); p.tor((0,.222,.105),.074,.010,REN,'kok',R=rot(x=80),k=.010,**pe) if 0 else None
    for k in(1,-1): p.zin([(k*.045,.29,0),(k*.075,.36,-.01),(k*.115,.395,.005)],[.007,.0055,.005],AC,'anten'+('L' if k>0 else 'R'),k=.006,mat=KUM,pu=.7); p.el((k*.120,.398,.007),.017,'f0c030','anten'+('L' if k>0 else 'R'),k=.004,mat=PLA,pu=.12)
    p=M.parca('alt',2400,600,.0052); g(p,'cene'); p.ekle(GUL,(0,A[0],0),[A[1],0],None,0,op=KES,k=.008); p.el((0,.13,.03),(.128,.092,.112),'4a0a14',op=EKS,k=.006,pu=.2); p.el((0,.13,.03),(.132,.096,.116),'5a0c18',op=BOYA,k=.003,pu=.2,mat=DERI)
    p=M.parca('ayak',1400,400,.0052)
    for k in(1,-1): p.kap((k*.058,.075,.0),(k*.060,.030,.01),.018,.016,REN,'bacak'+('L' if k>0 else 'R'),k=.01,mat=PEL,pu=.9,tuy=.3).el((k*.062,.020,.030),(.036,.022,.052),'f0c030','bacak'+('L' if k>0 else 'R'),k=.01,mat=PLA,pu=.2)
    p.duz((0,.002,0),(0,-1,0),op=KES,k=.003)
    # fermuar disleri: madeni, sivri
    p=M.parca('dis',4200,1000,.0036)
    for i in range(17):
        t=(i-8)/8;a=t*1.32;x=math.sin(a)*.140;z=math.cos(a)*.126+.012;u,al=U[0]+U[1]*x*x,A[0]+A[1]*x*x;Ry=rot(y=math.degrees(a)); c=np.array((x,0,z)); n=np.array((math.sin(a),0,math.cos(a)))
        for yy,yo,b in((u,-1,'kok'),(al,1,'cene')): q=c+np.array((0,yy-yo*.003,0)); p.kut(q,(.0070,.0055,.0060),PR,b,yuv=.001,k=.001,mat=MET,pu=.25,R=Ry); p.kap(q+n*.001,q+np.array((0,yo*.027,0))-n*.006,.0058,.0010,'efe2b8',b,k=.001,mat=DIS,pu=.18)
    p.kut((.150,U[0]+U[1]*.0225+.0,.03),(.004,.010,.013),PR,'kok',yuv=.002,k=.002,mat=MET,pu=.25).kap((.157,.198,.03),(.170,.160,.036),.005,.007,PR,'kok',k=.003,mat=MET,pu=.25)
    p=M.parca('goz',1500,420,.0042); p.el((0,.222,.092),.062,'f2ead2','goz',mat=GOZ,pu=.06); p.el((0,.222,.152),(.030,.030,.026),'60d8c0',op=BOYA,k=.003,em=1.,mat=GOZ,pu=.05); p.el((0,.222,.155),(.013,.013,.026),'06040a',op=BOYA,k=.002,em=0,mat=GOZ,pu=.05)
    for i in range(7): a=i*.9; p.kap((math.cos(a)*.036,.222+math.sin(a)*.036,.140),(math.cos(a+.2)*.058,.222+math.sin(a+.2)*.058,.108),.0008,.0022,'b01828',op=BOYA,k=.0015,mat=GOZ,pu=.08)
    p=M.parca('anahtar',1100,320,.0045); p.kap((0,.18,-.12),(0,.18,-.205),.008,.008,PR,'anahtar',k=.002,mat=MET,pu=.3); [p.tor((k*.030,.18,-.222),.026,.008,PR,'anahtar',R=rot(x=90),k=.006,mat=MET,pu=.3) for k in(1,-1)]
    return M
def tallow():
    """Eriyen mumdan opera divasi; basinda yanan mumlardan tac."""
    M=Model('tallow',kir=.08); MU,KO,KI,AL,AC='ecd8a8','4a1810','7a0c1c','c8942c','120a08'
    for a in(('kok',None,(0,.9,0)),('bel','kok',(0,1.15,0)),('gogus','bel',(0,1.42,0)),('boyun','gogus',(0,1.72,-.01)),('kafa','boyun',(0,1.90,0)),('cene','kafa',(0,1.965,.0))): M.kemik(*a)
    for y,k in(('L',1),('R',-1)):
        for a in(('omuz','gogus',(k*.18,1.62,0)),('dirsek','omuz'+y,(k*.42,1.36,0)),('el','dirsek'+y,(k*.64,1.12,.04))): M.kemik(a[0]+y,a[1],a[2])
    wx=dict(mat=MUM,pu=.24,em=.05); r=np.random.default_rng(8); W=lambda t:rot(y=math.degrees(t))
    p=M.parca('elbise',17000,3600,.0115); el=dict(mat=MUM,pu=.22)
    p.ekle(SIL,(0,.50,0),[.60,.50,.17,.05],KI,'kok',k=.10,**el).el((0,1.10,0),(.165,.20,.135),KI,'bel',k=.12,**el).el((0,1.38,0),(.150,.17,.115),KI,'gogus',k=.12,**el); [p.el((k*.070,1.50,.075),(.070,.062,.055),KI,'gogus',k=.05,**el) for k in(1,-1)]
    for i in range(22):   # akan mum kivrimlari
        a=i*.2856+r.normal(0,.05); y0=r.uniform(.85,1.05); L=r.uniform(.55,.95); y1=max(.02,y0-L); f=lambda y:np.interp(y,[0,1.0],[.60,.17])+.015; p.zin([(math.cos(a)*f(y0),y0,math.sin(a)*f(y0)),(math.cos(a)*f((y0+y1)/2),(y0+y1)/2,math.sin(a)*f((y0+y1)/2)),(math.cos(a)*f(y1),y1,math.sin(a)*f(y1))],[.022,.034,.050],KI if i%3 else 'a01428','kok',k=.045,**el)
    for i in range(16): a=i*.3927; R_=.60+r.uniform(.0,.16); p.el((math.cos(a)*R_,.012,math.sin(a)*R_),(r.uniform(.10,.19),.030,r.uniform(.10,.19)),KI if i%2 else 'a01428','kok',k=.05,**el)
    for i in range(13): a=i*.4833; y=1.06; p.zin([(math.cos(a)*.17,y,math.sin(a)*.14),(math.cos(a)*(.24+.02*(i%2)),y-.12-.05*(i%3),math.sin(a)*(.21+.02*(i%2)))],[.018,.022],AL,'kok',k=.02,mat=MUM,pu=.18)
    p.duz((0,.002,0),(0,-1,0),op=KES,k=.005)
    p=M.parca('ust',9500,2100,.0085); p.el((0,1.60,-.005),(.155,.080,.082),MU,'gogus',k=.05,**wx).zin([(0,1.62,0),(0,1.80,-.01),(0,1.92,-.01)],[.062,.048,.050],MU,['boyun','boyun'],k=.04,**wx)
    for k,y in((1,'L'),(-1,'R')): p.el((k*.165,1.625,0),(.065,.058,.058),MU,'gogus',k=.05,**wx)
    for i in range(9): a=-1.2+i*.3; p.zin([(math.sin(a)*.13,1.64,math.cos(a)*.085),(math.sin(a)*.155,1.55-.03*(i%3),math.cos(a)*.115)],[.013,.017],MU,'gogus',k=.03,**wx)
    for i in range(15): a=-1.45+i*.207; p.el((math.sin(a)*.115,1.655-.05*math.cos(a),math.cos(a)*.105+.004),.0125,'f4ecd8','gogus',k=.003,mat=GOZ,pu=.12)
    # kafa: sag yani erimis, agzi ariada donup kalmis
    p=M.parca('kafa',12000,2600,.0068); p.el((0,2.075,-.005),(.118,.150,.125),MU,'kafa',**wx).el((0,2.00,.03),(.088,.075,.082),MU,'kafa',k=.05,**wx).kap((0,2.10,.115),(0,2.045,.140),.012,.020,MU,'kafa',k=.025,**wx); [p.el((k*.062,2.045,.078),(.040,.030,.034),MU,'kafa',k=.03,**wx) for k in(1,-1)]
    p.zin([(-.060,2.13,.10),(-.090,2.03,.085),(-.092,1.955,.065),(-.086,1.895,.050)],[.024,.030,.024,.010],MU,'kafa',k=.035,**wx).zin([(-.070,2.135,.095),(-.052,2.075,.128),(-.056,2.02,.112)],[.010,.010,.006],MU,'kafa',k=.02,**wx)
    p.el((.046,2.095,.108),(.030,.024,.030),AC,op=EKS,k=.010,pu=.4); p.el((-.046,2.088,.112),(.027,.024,.030),AC,op=EKS,k=.012,pu=.4); p.el((-.046,2.088,.100),(.048,.044,.06),'8a2a3a',op=BOYA,k=.020,mat=MUM,pu=.2,em=.02); p.el((.046,2.095,.100),(.052,.044,.06),'8a2a3a',op=BOYA,k=.020,mat=MUM,pu=.2,em=.02)
    p.zin([(.012,2.140,.125),(.050,2.155,.112),(.088,2.138,.085)],[.0035,.005,.0025],AC,op=BOYA,k=.004,mat=MUM,pu=.4)
    p.el((0,1.985,.095),(.038,.052,.06),'1a0408',op=EKS,k=.010,pu=.2); p.el((0,1.985,.095),(.052,.066,.06),'a00c22',op=BOYA,k=.006,mat=MUM,pu=.1)
    for i in range(7): x=(i-3)*.0098; p.kap((x,2.030-abs(x)*.25,.092),(x,2.012-abs(x)*.25,.095),.0052,.0044,'e8d8a8','kafa',k=.001,mat=DIS,pu=.2)
    # sac: mum lulelerden topuz
    for i in range(13): a=i*.483; c=np.array((math.cos(a)*.095,2.165,math.sin(a)*.095-.02)); p.zin([c,c*np.array((1.25,1,1.25))+np.array((0,.045,0)),c*np.array((1.05,1,1.05))+np.array((0,.085,0))],[.034,.032,.028],KO,'kafa',k=.02,mat=MUM,pu=.3)
    for i in range(7): a=.5+i*.75; p.zin([(math.cos(a)*.112,2.15,math.sin(a)*.112-.01),(math.cos(a)*.124,2.09-.03*(i%3),math.sin(a)*.128-.01)],[.014,.017],KO,'kafa',k=.02,mat=MUM,pu=.3)
    # mum taci
    p=M.parca('mum',9000,2000,.0068); p.tor((0,2.235,-.02),.108,.015,AL,'kafa',k=.005,mat=MET,pu=.25)
    for i in range(9):
        a=i*.698+.35; b=.095+.055*((i*5)%3)/2; c=np.array((math.cos(a)*.108,2.24,math.sin(a)*.108-.02)); p.kap(c,c+np.array((0,b,0)),.0185,.0165,'f6ecd0','kafa',k=.004,mat=MUM,pu=.25,em=.22); [p.zin([c+np.array((math.cos(q)*.017,b,math.sin(q)*.017)),c+np.array((math.cos(q)*.021,b*r.uniform(.1,.6),math.sin(q)*.021))],[.0055,.0085],'f6ecd0','kafa',k=.006,mat=MUM,pu=.25,em=.12) for q in(a,a+2.1,a+4.0)]
        t=c+np.array((0,b,0)); p.kap(t,t+np.array((0,.016,0)),.0028,.0022,AC,'kafa',k=.001,mat=KUM,pu=.9); p.kap(t+np.array((0,.022,0)),t+np.array((0,.052,0)),.0100,.0022,'ff9a28','kafa',k=.003,mat=GOZ,pu=.5,em=1.)
    # kollar: uzun eldiven, damlayan parmaklar, sagda sef degnegi
    p=M.parca('kol',11000,2300,.0080)
    for k,y in((1,'L'),(-1,'R')):
        o,d,e=np.array((k*.18,1.62,0)),np.array((k*.42,1.36,0)),np.array((k*.64,1.12,.04)); u=(e-d)/np.linalg.norm(e-d); on=np.array((0,0,1.)); yan=np.cross(on,u)
        p.kap(o,d,.050,.038,MU,'omuz'+y,k=.03,**wx).kap(o*.35+d*.65,d,.047,.042,KI,'omuz'+y,k=.01,**el).el(d,.043,KI,'dirsek'+y,k=.02,**el).kap(d,e,.042,.030,KI,'dirsek'+y,k=.02,**el); p.ekle(TOR,o*.35+d*.65,[.044,.009,1,1],AL,'omuz'+y,R=yone(d-o),k=.004,mat=MUM,pu=.2)
        p.ekle(EL,e+u*.05,[.020,.05,.038],KI,'el'+y,k=.02,R=np.stack([yan,u,on],1),**el)
        for i in range(4): z=(i-1.5)*.020; a=e+u*.085+on*z; b=a+u*.075+on*z*.5; c=b+u*.065-yan*k*.010; p.kap(a,b,.0112,.0095,KI,'el'+y,k=.01,**el).kap(b,c,.0095,.0070,KI,'el'+y,k=.005,**el).kap(c,c+np.array((0,-.05-.02*i,0)),.0068,.0030,KI,'el'+y,k=.006,**el)
        p.kap(e+u*.035+on*.03,e+u*.09+on*.072,.0120,.0085,KI,'el'+y,k=.01,**el)
        for i in range(5): t=.2+i*.17; c=d+(e-d)*t; p.kap(c+np.array((0,-.03,0)),c+np.array((0,-.085-.03*(i%2),0)),.0085,.0050,KI,'dirsek'+y,k=.015,**el)
    e=np.array((-.64,1.12,.04)); u=np.array((-.22,-.24,.04));u/=np.linalg.norm(u); p.kap(e+u*.10+np.array((0,0,-.10)),e+u*.13+np.array((-.03,.05,.42)),.0085,.0028,'f4ecd8','elR',k=.002,mat=MUM,pu=.2)
    return M
def inky():
    """Cok oyunculu avatar: Inky kostumu giymis cocuk. Tuy ak: renk oyunda verilir. +z ileri."""
    M=Model('inky',.55,kir=.12); REN,AC,VA,KR,LA='dedede','0c0a10','a8a0a0','f6eedc','f0c030'; pe=dict(mat=PEL,pu=.95)
    for a in(('kok',None,(0,.56,0)),('govde','kok',(0,.70,0)),('kafa','govde',(0,.93,0)),('agizb','kafa',(0,1.0,.12))): M.kemik(*a)
    Y=(('L',1),('R',-1))
    for y,k in Y:
        for a in(('omuz','govde',(k*.15,.86,0)),('dirsek','omuz'+y,(k*.28,.72,.01)),('el','dirsek'+y,(k*.40,.58,.04)),('kalca','kok',(k*.085,.50,0)),('diz','kalca'+y,(k*.095,.28,.01))): M.kemik(a[0]+y,a[1],a[2])
    for i in range(6): a=(i+.5)*math.pi/3; M.kemik(f't{i}','kok',(math.sin(a)*.15,.54,math.cos(a)*.15)); M.kemik(f'u{i}',f't{i}',(math.sin(a)*.25,.38,math.cos(a)*.25))
    p=M.parca('govde',9000,2400,.009); p.el((0,.72,0),(.185,.22,.165),REN,'govde',**pe).el((0,.56,0),(.200,.13,.185),REN,'kok',k=.07,**pe)
    p.kut((0,.72,.16),(.010,.19,.03),'8a8a90',op=BOYA,k=.004,mat=MET,pu=.3); [p.kut((0,.56+i*.022,.165),(.016,.004,.03),'c8c8d0',op=BOYA,k=.002,mat=MET,pu=.3) for i in range(15)]
    for i in range(6): a=(i+.5)*math.pi/3; e=np.array((math.sin(a),0,math.cos(a))); p.zin([e*.13+(0,.57,0),e*.215+(0,.46,0),e*.235+(0,.35,0),e*.30+(0,.275,0),e*.345+(0,.31,0)],[.075,.062,.046,.032,.016],REN,[f't{i}',f't{i}',f'u{i}',f'u{i}'],k=.035,**pe)
    p=M.parca('uzuv',7000,2000,.0085)
    for y,k in Y:
        p.zin([(k*.13,.85,0),(k*.28,.72,.01),(k*.40,.58,.04)],[.070,.056,.045],REN,['omuz'+y,'dirsek'+y],k=.03,**pe); p.zin([(k*.40,.58,.04),(k*.455,.52,.065),(k*.475,.46,.10),(k*.45,.43,.135)],[.047,.040,.030,.014],REN,'el'+y,k=.02,**pe)
        for j in range(5): t=j/4; c=np.array((k*(.30+.155*t),.655-.17*t,.055+.03*t)); p.ekle(TOR,c,[.016-.005*t,.006,1,1],VA,('dirsek' if j<2 else 'el')+y,R=yone((-k*.25,-.35,.9)),k=.003,mat=PLA,pu=.25)
        p.kap((k*.085,.52,0),(k*.095,.28,.01),.085,.068,REN,'kalca'+y,k=.03,**pe).kap((k*.095,.29,.01),(k*.095,.16,.005),.066,.060,REN,'diz'+y,k=.02,**pe)
        p.kap((k*.095,.19,.005),(k*.095,.075,.005),.074,.066,LA,'diz'+y,k=.006,mat=PLA,pu=.14).el((k*.100,.052,.055),(.066,.052,.115),LA,'diz'+y,k=.03,mat=PLA,pu=.14).tor((k*.095,.195,.005),.072,.011,LA,'diz'+y,k=.006,mat=PLA,pu=.14).kut((k*.10,.012,.045),(.070,.012,.125),AC,'diz'+y,yuv=.02,k=.004,mat=PLA,pu=.6)
    p.duz((0,.002,0),(0,-1,0),op=KES,k=.003)
    p=M.parca('kafa',12000,3200,.0085); p.el((0,1.17,-.02),(.245,.275,.235),REN,'kafa',**pe).el((0,1.33,-.05),(.205,.17,.20),REN,'kafa',k=.08,**pe).el((0,.97,.0),(.185,.075,.165),REN,'kafa',k=.06,**pe)
    p.el((0,1.075,.155),(.128,.112,.14),AC,op=EKS,k=.018,pu=.7,mat=KUM); p.el((0,1.075,.155),(.140,.124,.15),'9a9a9a',op=BOYA,k=.006,mat=PEL,pu=.95)
    for i in range(12): a=i*.5236; p.kap((math.cos(a)*.140,1.075+math.sin(a)*.124,.235-abs(math.cos(a))*.055),(math.cos(a+.14)*.158,1.075+math.sin(a+.14)*.142,.228-abs(math.cos(a))*.06),.005,.005,AC,'kafa',k=.003,mat=KUM,pu=.8)
    for k in(1,-1): p.el((k*.205,1.17,.10),(.03,.035,.03),VA,op=BOYA,k=.01,mat=PEL,pu=.9)
    # icerideki cocuk: karanlikta porselen yari maske ve iki parlayan goz
    p=M.parca('yuz',2600,700,.0065); p.el((0,1.075,.055),(.105,.115,.075),'cfc4b4','kafa',mat=PLA,pu=.22); [p.el((k*.040,1.095,.122),(.024,.028,.03),AC,op=EKS,k=.006,pu=.8) or p.el((k*.040,1.094,.098),.012,'fff0c8','kafa',k=.002,mat=GOZ,em=1.,pu=.1) for k in(1,-1)]
    for i in range(9): t=(i-4)/4; p.el((t*.048,1.030+.018*t*t,.128-.012*abs(t)),(.008,.0045,.01),'9a1626',op=BOYA,k=.002,mat=PLA,pu=.2)
    p=M.parca('goz',3400,900,.0065)
    for k in(1,-1): p.el((k*.100,1.335,.130),(.074,.082,.060),KR,'kafa',k=.004,mat=PLA,pu=.12); p.el((k*.088,1.325,.188),(.034,.042,.03),AC,op=BOYA,k=.003,mat=PLA,pu=.08); p.el((k*.088+.012,1.343,.205),(.010,.011,.02),'ffffff',op=BOYA,k=.002,mat=PLA,pu=.08)
    return M
def kol():
    """Oyuncunun kolu: Inky kostumunun tuylu dokunaci. Kayisi yok. -z ileri."""
    M=Model('kol',.5,kir=.08); MOR,ACI,VA,PR='4a2a86','c8a8e8','ff7a5c','b98a34'; M.kemik('kok',None,(0,0,0)); M.kemik('uc','kok',(0,.03,-.40))
    for i in range(4): M.kemik(f'v{i}','uc',(0,.03,-.44))
    pe=dict(mat=PEL,pu=.95,tuy=.55); p=M.parca('govde',9000,2600,.004)
    P=[(.10,-.16,.42),(.055,-.07,.24),(.012,.01,.08),(0,.03,-.08),(0,.03,-.24)]; R_=[.098,.084,.070,.060,.050]; p.zin(P,R_,MOR,'kok',k=.03,**pe)
    for i in range(4): a,b=np.array(P[i]),np.array(P[i+1]); [p.ekle(SIL,a+(b-a)*t,[.13,.009,.13,.002],'3a1c6e',0,op=BOYA,k=.004,R=yone(b-a),mat=PEL,pu=.95,tuy=.5) for t in(.25,.75)]
    for i in range(9):   # alt yuzde iki sira vantuz
        t=i/8*3.7; j=min(3,int(t)); a,b=np.array(P[j]),np.array(P[j+1]); c=a+(b-a)*(t-j); rr=np.interp(t,range(5),R_); u=(b-a)/np.linalg.norm(b-a)
        for k in(1,-1): n=np.array((k*.62,-.62,0))+np.array((0,0,.0)); n/=np.linalg.norm(n); s=.018*rr/.07; p.ekle(TOR,c+n*rr*.98,[s,.0068,1,1],ACI,'kok',R=yone(n),k=.004,mat=PLA,pu=.22,tuy=0); p.ekle(SIL,c+n*rr*.97,[s,.004,s,.001],'8a62c0','kok',R=yone(n),k=.003,mat=PLA,pu=.3,tuy=0)
    p.sil((0,.03,-.275),.060,.030,PR,'kok',r2_=.056,R=rot(x=90),k=.004,mat=MET,pu=.25,tuy=0).tor((0,.03,-.305),.056,.0095,PR,'kok',R=rot(x=90),k=.004,mat=MET,pu=.25).tor((0,.03,-.245),.060,.0080,PR,'kok',R=rot(x=90),k=.004,mat=MET,pu=.25).sil((0,.03,-.33),.040,.07,'140c18',op=EKS,k=.004,R=rot(x=90),pu=.6)
    for i in range(8): a=i*.785; p.el((math.cos(a)*.062,.03+math.sin(a)*.062,-.275),.0070,PR,'kok',k=.002,mat=MET,pu=.25)
    p.kut((0,.094,-.275),(.022,.006,.017),'140c18','kok',yuv=.003,k=.003,mat=PLA,pu=.3); p.kut((0,.1005,-.275),(.015,.002,.010),'ff9a50','kok',yuv=.001,k=.001,mat=GOZ,pu=.2,em=.8)
    p=M.parca('uc',6200,1700,.0036); de=dict(mat=PLA,pu=.16); p.el((0,.03,-.385),(.034,.034,.045),VA,'uc',**de)
    for i in range(4):
        a=math.pi/4+i*math.pi/2;c,s=math.cos(a),math.sin(a);Q=lambda q,z:(c*q,.03+s*q,z); p.zin([Q(.012,-.40),Q(.044,-.437),Q(.056,-.480),Q(.036,-.522),Q(.012,-.536)],[.021,.0185,.0155,.0120,.0065],VA,f'v{i}',k=.012,**de)
        for q,z,rr in((.028,-.441,.0085),(.040,-.472,.0075),(.034,-.500,.0060)): p.ekle(TOR,Q(q,z),[rr,.0030,1,1],'ffd8c0',f'v{i}',R=yone((-c,-s,.0)),k=.002,**de)
    return M
if __name__=='__main__':
    import sys; ad,yol=sys.argv[1:3]
    v=dict(poised=(((0,0),(35,5)),(0,1.05,0),4.4,.55,400,640),mirthling=(((0,8),(40,15)),(0,.2,0),1.3,.42,460,420),tallow=(((0,0),(35,5)),(0,1.2,0),5,.6,440,640),inky=(((0,4),(40,12)),(0,.76,0),4.0,.42,460,620),kol=(((200,18),(160,-30)),(0,.0,-.08),1.4,.55,560,460))[ad]; M=globals()[ad]()
    M.onizle(yol,*v[:4],w=v[4],h=v[5],kan=0)
    if ad in('poised','tallow'): M.onizle(yol.replace('.jpg','_y.jpg'),((0,0),(32,5)),(0,1.93 if ad=='poised' else 2.08,0),1.4,.45,w=420,h=460,kan=0)

from heykel import *
def gidik():
    M=Model('gidik'); TK,MO,KR,SA,KIR,BE,AC='1d8f98','6b2a86','efe3c8','f0b21e','c4183a','f4ecdc','2a1a24'
    for a in(('kok',None,(0,1.02,0)),('bel','kok',(0,1.16,0)),('gogus','bel',(0,1.42,0)),('boyun','gogus',(0,1.68,0)),('boyun2','boyun',(0,1.76,.0)),('kafa','boyun2',(0,1.84,0)),('cene','kafa',(0,2.03,-.05)),('dil','cene',(0,1.9,.02)),('sapka','kafa',(0,2.44,-.02))): M.kemik(*a)
    for y,k in(('L',1),('R',-1)):
        for a in(('goz','kafa',(k*.128,2.215,.215)),('omuz','gogus',(k*.27,1.56,0)),('dirsek','omuz'+y,(k*.60,1.36,0)),('el','dirsek'+y,(k*.90,1.15,.02)),('parmak','el'+y,(k*.985,1.09,.03)),('pence','parmak'+y,(k*1.06,1.03,.03)),('kalca','kok',(k*.15,.96,0)),('diz','kalca'+y,(k*.17,.54,.01)),('ayak','diz'+y,(k*.175,.12,-.02))): M.kemik(a[0]+y,a[1],a[2])
    kum=dict(mat=KUM,pu=.85)
    # govde
    p=M.parca('govde',9000,2000,.012)
    p.el((0,1.06,0),(.30,.22,.25),TK,'kok',k=.08,desen=1,r2=MO,f=7,**kum).el((0,1.22,.03),(.33,.30,.30),TK,'bel',k=.12,desen=1,r2=MO,f=7,**kum).el((0,1.48,0),(.26,.24,.19),TK,'gogus',k=.12,desen=1,r2=MO,f=7,**kum)
    for k,y in((1,'L'),(-1,'R')): p.el((k*.22,1.57,0),(.13,.12,.12),TK,'gogus',k=.07,**kum)
    p.kut((0,1.28,.3),(.006,.36,.2),AC,op=BOYA,k=.003,mat=KUM,pu=.9)
    p.kut((.17,1.10,.27),(.075,.07,.12),SA,op=BOYA,k=.004,mat=KUM,pu=.9,R=rot(z=12),desen=3,r2=KIR,f=5)
    p.el((0,1.5,.2),(.17,.25,.2),AC,op=BOYA,k=.02,kan=1,dag=.22); p.el((.1,1.15,.3),(.1,.2,.1),AC,op=BOYA,k=.02,kan=.9,dag=.3)
    p=M.parca('dugme',1500,300,.008)
    for y,z,b in((1.5,.185,'gogus'),(1.33,.29,'bel'),(1.13,.32,'bel')): p.el((0,y,z),.052,SA,b,k=.004,mat=PEL,pu=.95)
    p=M.parca('yaka',5200,1200,.009)
    p.fir((0,1.70,0),.2,.145,.011,.045,9,BE,'gogus',R=rot(x=6),**kum).fir((0,1.735,0),.17,.12,.010,.04,8,'d83a62','boyun',R=rot(x=8,y=20),k=.004,**kum)
    p=M.parca('boyun',1300,300,.01)
    p.zin([(0,1.6,0),(0,1.76,0),(0,1.98,-.02)],[.075,.06,.07],'3a2028',['gogus','boyun','boyun2'],k=.03,mat=DERI,pu=.45)
    for i in range(7): p.tor((0,1.66+i*.04,0),.063,.012,'7a5a50','boyun' if i<3 else 'boyun2',k=.012,mat=DERI,pu=.4)
    # kafa: ust kabuk, ense ve cene; gulus egrisiyle ayrilir, arada disler hep gorunur
    mer=(0,2.10,0); por=dict(mat=PLA,pu=.24); goz=((.128,2.215,.27),(-.128,2.215,.27)); U=(2.015,1.75); A=(1.925,3.05); ku=lambda q,x:q[0]+q[1]*x*x
    def yuz(p):
        for k in(1,-1):
            p.kut((k*.128,2.27,.3),(.03,.19,.2),TK,op=BOYA,k=.004,pu=.24); p.el((k*.128,2.21,.32),(.112,.118,.2),AC,op=BOYA,k=.014,pu=.45); p.kap((k*.13,2.1,.3),(k*.15,1.9,.3),.016,.004,AC,op=BOYA,k=.008,pu=.3,dag=.02)
            p.el((k*.238,2.12,.22),(.05,.048,.1),'e8607a',op=BOYA,k=.02,pu=.3)
        for q,yo in((U,1),(A,-1)):
            for i in range(17): x=(i-8)/8*.262; p.kut((x,ku(q,x)+yo*.014,.25),(.0275,.030-.012*abs(i-8)/8,.3),KIR,op=BOYA,k=.003,pu=.18,R=rot(z=math.degrees(math.atan(2*q[1]*x))),mat=PLA)
        p.el((.05,1.98,.32),(.25,.13,.2),AC,op=BOYA,k=.02,kan=1,dag=.12); p.el((-.13,2.10,.3),(.045,.17,.1),AC,op=BOYA,k=.02,kan=.95,dag=.12); p.el((.2,2.36,.2),(.09,.14,.12),AC,op=BOYA,k=.02,kan=.8,dag=.2)
    def kafa_kat(p,s=1.,al=1.):
        p.el(mer,(.315*s,.345*s,.30*s),BE,'kafa',**por).el((0,2.0,.06*al),(.27*s,.24*s,.235*s),BE,'kafa',k=.1,**por)
        for k in(1,-1): p.el((k*.205,2.11,.165*al),(.092*s,.075*s,.08*s),BE,'kafa',k=.06,**por)
    p=M.parca('kafa',9500,2200,.0075); kafa_kat(p)
    for k in(1,-1): p.kap((k*.055,2.315,.262),(k*.185,2.365,.165),.022,.014,BE,'kafa',k=.05,**por)
    p.ekle(GUL,(0,U[0],0),[-U[1],0],None,0,op=KES,k=.016,R=rot(z=180))
    for c in goz: p.el(c,(.098,.104,.15),AC,op=EKS,k=.022,pu=.6)
    p.el((0,2.0,.02),(.245,.15,.235),'2a060a',op=EKS,k=.02,pu=.3); yuz(p); p.el((0,2.0,.02),(.25,.158,.243),'3a080e',op=BOYA,k=.008,pu=.25,mat=DERI)
    p=M.parca('ense',2600,600,.009); kafa_kat(p,.985); p.duz((0,0,-.045),(0,0,1),op=KES,k=.01); p.duz((0,2.12,0),(0,1,0),op=KES,k=.01); p.el((0,2.0,.02),(.23,.14,.22),'2a060a',op=EKS,k=.02,pu=.3)
    p=M.parca('cene',5200,1200,.0075)
    p.el(mer,(.312,.342,.297),BE,'cene',**por).el((0,1.99,.06),(.275,.24,.24),BE,'cene',k=.1,**por).el((0,1.79,.17),(.12,.07,.11),BE,'cene',k=.06,**por)
    p.ekle(GUL,(0,A[0],0),[A[1],0],None,0,op=KES,k=.016); p.duz((0,0,-.05),(0,0,-1),op=KES,k=.01); p.el((0,1.99,.03),(.245,.16,.23),'2a060a',op=EKS,k=.02,pu=.3); yuz(p); p.el((0,2.0,.02),(.25,.175,.24),'3a080e',op=BOYA,k=.008,pu=.25,mat=DERI)
    p=M.parca('dis',9000,1900,.0055)
    for i in range(14):
        t=(i-6.5)/6.5; a=t*1.16; x=math.sin(a)*.245; z=math.cos(a)*.222+.05; u,al=ku(U,x),ku(A,x); or_=(u+al)/2; b=(u-al)/2; R=rot(y=math.degrees(a)); g=.0195
        p.kut((x,(u+.03+or_)/2,z),(g,(u+.03-or_)/2-.001,.012),'e4d39e','kafa',yuv=.011,k=.003,mat=DIS,pu=.25,R=R); p.kut((x*.985,(al-.03+or_)/2,z*.985),(g*.97,(or_-al+.03)/2-.001,.012),'d6c087','cene',yuv=.011,k=.003,mat=DIS,pu=.25,R=R)
    for j in range(2):
        for i in range(9):
            t=(i-4)/4;a=t*1.05;s=.18-.05*j;x=math.sin(a)*s;z=math.cos(a)*s*.92+.02;y=2.0+1.5*x*x; p.kap((x,y+.075,z),(x*.97,y-.01,z+.012),.013,.002,'cdb98a','kafa',k=.004,mat=DIS,pu=.25); p.kap((x,y-.14,z),(x*.97,y-.06,z+.012),.012,.002,'cdb98a','cene',k=.004,mat=DIS,pu=.25)
    p.el((0,1.97,.3),(.3,.09,.3),AC,op=BOYA,k=.03,kan=.75,dag=.25)
    p=M.parca('dil',900,250,.009); p.zin([(0,1.885,-.05),(0,1.905,.07),(0,1.90,.17)],[.05,.06,.035],'7e1626',['dil','dil'],k=.04,mat=DERI,pu=.2)
    p=M.parca('goz',1700,420,.006)
    for k,y in((1,'L'),(-1,'R')): p.el((k*.128,2.215,.215),.066,'cbb98a','goz'+y,k=.003,mat=GOZ,pu=.08); p.el((k*.128,2.215,.28),(.026,.026,.03),'ffa818',op=BOYA,k=.003,em=.75,pu=.1,mat=GOZ); p.el((k*.128,2.215,.285),(.009,.009,.03),'080204',op=BOYA,k=.002,em=0,pu=.05,mat=GOZ)
    p=M.parca('burun',700,200,.008); p.el((0,2.135,.325),.052,'d21c30','kafa',mat=PLA,pu=.1)
    # sac ve sapka
    p=M.parca('sac',7000,1300,.011); r=np.random.default_rng(4)
    for k in(1,-1):
        for i in range(30): q=r.normal(0,1,3);q/=np.linalg.norm(q);c=np.array([k*.345,2.2,-.04])+q*np.array([.085,.12,.10]); p.el(c,r.uniform(.035,.058),'b3163c' if i%3 else 'd8355a','kafa',k=.022,mat=PEL,pu=.95)
    p.el((0,2.40,-.05),(.16,.075,.16),'b3163c','kafa',k=.03,mat=PEL,pu=.95)
    p=M.parca('sapka',1500,400,.008); Rs=rot(z=-13,x=-8); p.sil((.03,2.56,-.03),.115,.155,SA,'sapka',r2_=.012,k=.004,R=Rs,desen=2,r2=MO,f=11,mat=KUM,pu=.6).el(np.array((.03,2.56,-.03))+Rs@np.array([0,.17,0]),.042,'e8e0d0','sapka',k=.004,mat=PEL,pu=.95).tor(np.array((.03,2.56,-.03))+Rs@np.array([0,-.15,0]),.115,.014,'e8e0d0','sapka',k=.006,R=Rs,mat=PEL,pu=.95)
    # kollar
    p=M.parca('kol',7600,1800,.0095)
    for k,y in((1,'L'),(-1,'R')):
        o,d,e=np.array((k*.27,1.56,0)),np.array((k*.60,1.36,0)),np.array((k*.90,1.15,.02)); 
        p.kap(o,o*.35+d*.65,.105,.085,SA if k>0 else 'd83a62','omuz'+y,k=.05,desen=2,r2=MO,f=8,**kum).kap(o*.35+d*.65,d,.085,.066,SA if k>0 else 'd83a62','omuz'+y,k=.05,desen=2,r2=MO,f=8,**kum).kap(d,e*.9+d*.1,.066,.088,TK,'dirsek'+y,k=.04,desen=2,r2=KR,f=8,**kum)
        p.fir(e*.93+d*.07,.075,.06,.009,.02,7,BE,'dirsek'+y,R=yone(e-d),k=.01,**kum)
        p.el(e*.6+d*.4,(.1,.16,.12),AC,op=BOYA,k=.02,kan=.9,dag=.2)
    p=M.parca('eldiven',9000,1900,.0075)
    for k,y in((1,'L'),(-1,'R')):
        e=np.array((k*.90,1.15,.02)); u=np.array((k*.82,-.57,.0));u/=np.linalg.norm(u); el=dict(mat=KUM,pu=.8)
        p.kap(e-u*.02,e+u*.045,.047,.058,BE,'el'+y,k=.02,**el).el(e+u*.075,(.075,.07,.062),BE,'el'+y,k=.03,R=yone(u),**el).tor(e+u*.0,.047,.013,BE,'el'+y,R=yone(u),k=.012,**el)
        for i,zz in enumerate((-.052,0,.052)):
            a=e+u*.105+np.array((0,0,zz)); b=a+u*(.082+(.012 if i==1 else 0))+np.array((0,0,zz*.28)); c=b+u*.07+np.array((-k*.012,-.018,zz*.1)); p.kap(a,b,.028,.026,BE,'parmak'+y,k=.018,**el).kap(b,c,.026,.022,BE,'parmak'+y,k=.012,**el)
        a=e+u*.045+np.array((0,.02,.055)); p.zin([a,a+u*.03+np.array((0,.015,.055)),a+u*.085+np.array((0,.01,.085))],[.027,.026,.022],BE,'el'+y,k=.018,**el)
        for zz in(-.026,.026): p.kap(e+u*.05+np.array((k*.03,.062,zz)),e+u*.11+np.array((k*.03,.055,zz*1.1)),.005,.005,AC,'el'+y,op=BOYA,k=.003,mat=KUM,pu=.9)
        p.el(e+u*.21,(.1,.12,.13),AC,op=BOYA,k=.03,kan=1,dag=.12)
    p=M.parca('pence',1200,300,.006)
    for k,y in((1,'L'),(-1,'R')):
        e=np.array((k*.90,1.15,.02)); u=np.array((k*.82,-.57,.0));u/=np.linalg.norm(u)
        for i,zz in enumerate((-.052,0,.052)): a=e+u*(.25+(.012 if i==1 else 0))+np.array((-k*.01,-.015,zz*1.38)); p.kap(a,a+u*.07+np.array((-k*.02,-.035,0)),.013,.002,'2c2422','pence'+y,k=.003,mat=DIS,pu=.2)
    # bacaklar
    p=M.parca('bacak',5200,1200,.011)
    for k,y,r1,r2 in((1,'L',MO,SA),(-1,'R',SA,TK)):
        a,b,c=np.array((k*.15,.96,0)),np.array((k*.17,.54,.01)),np.array((k*.175,.17,-.015)); p.kap(a,b,.145,.105,r1,'kalca'+y,k=.05,desen=4,r2=r2,f=6,**kum).kap(b,c,.105,.115,r1,'diz'+y,k=.05,desen=4,r2=r2,f=6,**kum).fir(c+np.array((0,-.005,0)),.105,.05,.01,.02,8,BE,'diz'+y,k=.01,**kum)
    p=M.parca('ayakkabi',4200,900,.0095)
    for k,y in((1,'L'),(-1,'R')):
        x=k*.18; R=rot(y=k*9); f=lambda a:np.array((x,0,-.02))+R@np.array(a); ay=dict(mat=PLA,pu=.32)
        p.kap(f((0,.085,-.04)),f((0,.08,.16)),.088,.085,KIR,'ayak'+y,k=.05,**ay).el(f((0,.10,.30)),(.125,.105,.13),KIR,'ayak'+y,k=.06,R=R,**ay).kap(f((0,.10,-.02)),f((0,.19,-.02)),.075,.07,KIR,'ayak'+y,k=.03,**ay)
        p.duz((0,0.012,0),(0,-1,0),op=KES,k=.01); p.el(f((0,.11,.40)),(.13,.13,.1),BE,op=BOYA,k=.004,pu=.32); p.ekle(KUT,f((0,.012,.15)),[.3,.028,.5,.005],'e8e0d0',0,op=BOYA,k=.003,pu=.5,mat=PLA)
        for zz in(.08,.13,.18): p.kap(f((-.05,.165-.12*(zz-.08),zz)),f((.05,.165-.12*(zz-.08),zz)),.009,.009,BE,'ayak'+y,k=.006,mat=KUM,pu=.8)
        p.el(f((0,.1,.3)),(.2,.15,.12),AC,op=BOYA,k=.03,kan=.8,dag=.25)
    return M
if __name__=='__main__':
    import sys; M=gidik(); M.onizle(sys.argv[1],((0,3),(35,5),(180,3)),(0,1.3,0),5,.56); M.onizle(sys.argv[1].replace('.jpg','_y.jpg'),((0,0),(40,5)),(0,2.12,.1),2,.45,w=560,h=560,kan=.0)

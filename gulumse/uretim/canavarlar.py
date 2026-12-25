"""Butun canavarlari uretir. Kullanim: python canavarlar.py model_klasoru [ad ...]"""
import sys,gidik,balina,digerleri as d
K=sys.argv[1]; S=dict(gidik=(gidik.gidik,2048,1024,.028),balina=(balina.balina,2048,1024,.03),tebessum=(d.tebessum,2048,1024,.01),vitrin=(d.vitrin,1024,512,.012),kikir=(d.kikir,512,256,.01),kol=(d.ahtapot,1024,512,.012))
for a in sys.argv[2:] or S:
    f,b,k,sw=S[a]; f().uret(K,0,b,sw); f().uret(K,1,k,sw)

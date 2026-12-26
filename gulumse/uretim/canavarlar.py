"""Butun canavarlari uretir. Kullanim: python canavarlar.py model_klasoru [ad ...]"""
import sys
import harrowquin as h,brinemaw as b,solace as s,digerleri as d
K=sys.argv[1]; S=dict(harrowquin=(h.harrowquin,2048,1024,.024),brinemaw=(b.brinemaw,2048,1024,.03),solace=(s.solace,2048,1024,.01),ustael=(s.ellik,1024,512,.008),tallow=(d.tallow,2048,1024,.02),poised=(d.poised,2048,1024,.010),mirthling=(d.mirthling,1024,512,.010),inky=(d.inky,1024,512,.010),kol=(d.kol,1024,512,.012))
for a in sys.argv[2:] or S:
    f,p,k,sw=S[a]; f().uret(K,0,p,sw); f().uret(K,1,k,sw)

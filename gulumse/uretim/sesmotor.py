"""Dogal konusma motoru: Supertonic 3 (OpenRAIL-M), onnxruntime ile. Model depoda yok; klasoru SESMODEL ortam degiskeniyle verilir."""
import os,re,struct,unicodedata,numpy as np,onnxruntime as ort
KL=os.environ.get('SESMODEL','sesm'); F=44100; PAR=512*6; _=None
def ac(n=1):
    global _
    if _: return _
    o=ort.SessionOptions(); o.intra_op_num_threads=n; o.inter_op_num_threads=1; s={k:ort.InferenceSession(f'{KL}/{k}.onnx',o,providers=['CPUExecutionProvider']) for k in('duration_predictor','text_encoder','vector_estimator','vocoder')}
    b=open(f'{KL}/voice.bin','rb').read(); a=struct.unpack('<6q',b[:48]); v=np.frombuffer(b,np.float32,offset=48); n1=a[0]*a[1]*a[2]; _=(s,v[:n1].reshape(a[:3]),v[n1:].reshape(a[3:]),np.fromfile(f'{KL}/unicode_indexer.bin',np.int32)); return _
def oku(m,dil,ses,hiz=1.,tohum=1,adim=16,karisim=None):
    """ses: 0-9; karisim=(ikinci ses,oran) iki sesi karistirir"""
    s,ttl,dp,ix=ac(); m=unicodedata.normalize('NFKD',re.sub(r'\s+',' ',m).strip())
    if not re.search(r'[.!?;:,…>"\')]$',m): m+='.'
    y=np.array([[ix[ord(c)] if ord(c)<len(ix) else -1 for c in f'<{dil}>{m}</{dil}>']],np.int64); y=np.where(y<0,ix[32],y); mk=np.ones((1,1,y.shape[1]),np.float32); st,sd=ttl[ses:ses+1],dp[ses:ses+1]
    if karisim: k,q=karisim; st=st*(1-q)+ttl[k:k+1]*q; sd=sd*(1-q)+dp[k:k+1]*q
    d=float(s['duration_predictor'].run(None,dict(text_ids=y,style_dp=sd,text_mask=mk))[0].ravel()[0])/hiz; e=s['text_encoder'].run(None,dict(text_ids=y,style_ttl=st,text_mask=mk))[0]
    n=int(np.ceil(d*F/PAR)); x=np.random.default_rng(tohum).normal(size=(1,144,n)).astype(np.float32); lm=np.ones((1,1,n),np.float32)
    for i in range(adim): x=s['vector_estimator'].run(None,dict(noisy_latent=x,text_emb=e,style_ttl=st,latent_mask=lm,text_mask=mk,current_step=np.array([i],np.float32),total_step=np.array([adim],np.float32)))[0]
    return s['vocoder'].run(None,dict(latent=x))[0].ravel()[:int(d*F)]

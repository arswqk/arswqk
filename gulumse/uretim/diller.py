"""metin.txt (anahtar ¦ tr ¦ en) -> dil/tr.json, dil/en.json; ceviri/*.txt (anahtar ¦ metin) -> dil/<kod>.json. Eksikleri ve bozuk isaretleri yazar."""
import json,re,glob,os
K=os.path.dirname(os.path.abspath(__file__)); D=K+'/../dil/'; im=lambda m:sorted(re.findall(r'\{\w+\}',m))
def oku(y,n):
    r=[]
    for i,s in enumerate(open(y,encoding='utf8')):
        if s.strip():
            p=[q.strip().replace('\\n','\n') for q in s.rstrip('\n').split('¦')]; assert len(p)==n,(y,i+1,s[:80]); r.append(p)
    return r
L=oku(K+'/metin.txt',3); assert len({p[0] for p in L})==len(L),[p[0] for i,p in enumerate(L) if p[0] in {q[0] for q in L[:i]}]
T={'tr':{a:b for a,b,_ in L},'en':{a:c for a,_,c in L}}
for y in sorted(glob.glob(K+'/ceviri/*.txt')): T[os.path.basename(y)[:-4]]=dict(oku(y,2))
for k,s in T.items():
    eks=[a for a in T['en'] if a not in s]; faz=[a for a in s if a not in T['en']]; boz=[a for a in s if a in T['en'] and (im(s[a])!=im(T['en'][a]) or s[a].count('[')!=T['en'][a].count('['))]
    print(k,len(s),'eksik',eks[:12],len(eks),'fazla',faz[:9],'bozuk',boz); json.dump({a:s[a] for a in T['en'] if a in s},open(D+k+'.json','w',encoding='utf8'),ensure_ascii=False,separators=(',\n',':'))

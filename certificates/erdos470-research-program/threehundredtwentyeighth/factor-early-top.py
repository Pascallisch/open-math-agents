"""Certified divisors of the largest ordered early CRT states."""
import json
from concurrent.futures import ThreadPoolExecutor
from math import gcd, prod
from pathlib import Path
from subprocess import check_output, TimeoutExpired
from collections import Counter
H0=3*10**32
def factor(n):
    words=list(map(int,check_output(['factor',str(n)],text=True,timeout=12).split(':',1)[1].split()))
    assert prod(words)==n
    return Counter(words)
def go(t):
    slots,line,a=t
    p,q,r=[a[k] for k in ('p','q','r')]
    M,S,d,lo,hi=[int(a[k]) for k in ('M','S','d','lo','hi')]
    assert M==105*169*p*q*r and S==(208*169-16)*(p+1)*(q+1)*(r+1) and d==2*M-S
    assert gcd(2*M,S)==6
    D=d//6;s=S//6
    c=(M//3)*s+D
    cert={}
    def prove(p):
        if p==2 or str(p) in cert:return
        fs=factor(p-1)
        for q in fs:prove(q)
        base=next(a for a in range(2,min(p,2000)) if pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//q,p)-1,p)==1 for q in fs))
        cert[str(p)]=dict(factors=sorted(fs.items()),base=base)
    try:
        fs=factor(c)
        ds=[1]
        for v,e in fs.items():
            prove(v)
            ds=[d*v**k for d in ds for k in range(e+1)]
        ans=[]
        for F in ds:
            if F*F>=c or (F+s)%D or (c//F+s)%D:continue
            u,v=(F+s)//D,(c//F+s)//D
            if lo<=u<=hi and u+2<=v and (u%2 and v%2) and M*u*v>H0:
                assert 2*M*u*v-S*(u+1)*(v+1)==6
                ans.append([u,v])
        return dict(line=line,p=p,q=q,r=r,slots=slots,resultant=c,factors=sorted(fs.items()),
                    small_divisors=sum(x*x<c for x in ds),certificates=cert,candidates=ans,status='exact')
    except (TimeoutExpired,StopIteration):
        return dict(line=line,p=p,q=q,r=r,slots=slots,resultant=c,status='open')
if __name__=='__main__':
    ts=json.loads(Path('early-crt-top-3e32.json').read_text())
    with ThreadPoolExecutor(3) as pool:
        rows=list(pool.map(go,ts))
    Path('early-crt-top-factor-3e32.json').write_text(json.dumps(rows,indent=2)+'\n')
    for t in rows:
        print(t['status'],t['p'],t['q'],t['r'],t.get('small_divisors'),t.get('candidates'))
    print('states',len(rows),'closed',sum(r['status']=='exact' and not r['candidates'] for r in rows))

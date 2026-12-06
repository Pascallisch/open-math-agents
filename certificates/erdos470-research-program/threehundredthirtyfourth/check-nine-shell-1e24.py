"""Complete exact two-large-prime tail check at the B=10^24 shell."""
from pathlib import Path
from math import prod,gcd,isqrt
from subprocess import check_output
from collections import Counter
import json
B=10**24;P=10**6
cores=[tuple(map(int,l.split())) for l in Path('nine-shell-1e24.tsv').read_text().splitlines()]
assert len(cores)==2 and 'shell 2' in Path('nine-shell-1e24.out').read_text()
def factor(n):
    a=Counter(map(int,check_output(['factor',str(n)],text=True,timeout=30).split(':',1)[1].split()))
    assert prod(p**e for p,e in a.items())==n
    return a
out=[]
for A,S,D in cores:
    assert 0<D==2*A-S and gcd(A,S) in [1,3] and A%9==0
    assert A*P**2<=B<A*P**3
    aa=factor(A)
    assert max(aa)<P
    assert prod((p**(a+1)-1)//(p-1) for p,a in aa.items())==S
    R=2*A*S-6*D
    vals=factor(R)
    cache={}
    def prove(n):
        if n==2 or n in cache:return
        f=factor(n-1)
        for q in f:
            assert 2<=q<n
            prove(q)
        g=next(a for a in range(2,min(n,4000)) if pow(a,n-1,n)==1 and all(gcd(pow(a,(n-1)//q,n)-1,n)==1 for q in f))
        cache[n]=(sorted(f.items()),g)
    for p in aa:prove(p)
    ds=[1]
    for p,e in vals.items():
        prove(p)
        ds=[a*p**b for a in ds for b in range(e+1)]
    test=0;integral=0;pairs=[]
    for a in ds:
        if a*a>=R:continue
        test+=1
        b=R//a
        if (a+S)%D or (b+S)%D:continue
        integral+=1
        y=(a+S)//D;z=(b+S)//D
        if P<=y<z and y%2==z%2==1 and A*y*z<=B:
            assert S*(y+1)*(z+1)==2*A*y*z+6
            pairs.append((y,z))
    row=dict(A=A,S=S,d=D,core=sorted(aa.items()),resultant=R,factors=sorted(vals.items()),certificate=cache,small_divisors=test,integral_congruences=integral,pairs=pairs)
    out.append(row)
    print('core',A,'resultant',R,'factor count',len(vals),'small divisor tests',test,'integral pairs',integral,'remaining',pairs,flush=True)
    if pairs:
        Path('ALERT-nine-two-large').write_text(json.dumps(row,indent=2)+'\n')
        raise SystemExit('Check exact primality of remaining ordered pair')
Path('nine-shell-1e24-factor-certs.json').write_text(json.dumps(out,indent=2)+'\n')
print('complete 2-large tail, no remaining pairs')

"""Multiplicative divisor-sum sieve and semiperfect-multiple propagation, independent census."""
from math import isqrt,prod
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json,sys
def main(cap):
    spf=list(range(cap+1))
    for p in range(2,isqrt(cap)+1):
        if spf[p]==p:
            for i in range(p*p,cap+1,p):
                if spf[i]==i:spf[i]=p
    sig=[1]*(cap+1);rest=[1]*(cap+1);known=bytearray(cap+1);rows=[];st=Counter()
    for n in range(2,cap+1):
        p=spf[n];u=n//p
        if u%p:
            rest[n]=u;sig[n]=sig[u]*(p+1)
        else:
            rest[n]=rest[u];sig[n]=p*sig[u]+sig[rest[n]]
        if known[n]:st['multiple_of_known_semiperfect']+=1;continue
        E=sig[n]-2*n
        if E<0:continue
        ds=[1];m=1;t=n
        while t>1:
            p=spf[t];old=ds[:];powp=1
            while t%p==0:t//=p;powp*=p;ds.extend(x*powp for x in old)
            if p<=E:m*=powp
        if E<=0:yes=True
        else:
            target=min(E,n);lo=1;clip=(1<<(target+1))-1
            for d in sorted(ds):
                if d>target or d==n:break
                lo=(lo|lo<<d)&clip
                if lo>>target:break
            yes=bool(lo>>target)
        if yes:
            st['new_minimal_semiperfect']+=1
            known[n:cap+1:n]=bytes([1])*(cap//n)
        else:
            s=sig[m]-m
            assert not E in (s,m,sig[m])
            k='lower' if E<s else 'central' if E<m else 'middle' if E<sig[m] else 'kernel'
            rows.append((n,E,m,k));st[k]+=1;st['entire_input' if m==n else 'proper_core']+=1
    assert [r[0] for r in rows[:8]]==[70,836,4030,5830,7192,7912,9272,10430]
    digest=sha256(''.join(f'{n} {E} {m} {k}\n' for n,E,m,k in rows).encode()).hexdigest()
    primitive=[]
    for n,E,m,k in rows:
        f=n;pstar=set()
        while f>1:pstar.add(spf[f]);f//=spf[f]
        if all(sig[n//p]<2*(n//p) for p in pstar):
            primitive.append((n,E,m,k))
    pcounts=Counter(k for n,E,m,k in primitive)
    out=dict(primitive_count=len(primitive),primitive_by_class=pcounts,primitive_entire=sum(n==m for n,E,m,k in primitive),primitive_all=primitive,limit=cap,stats=st,count=len(rows),odd=sum(n%2 for n,_,_,_ in rows),sha256=digest,kernel=[r for r in rows if r[3]=='kernel'],first_lower=[r for r in rows if r[3]=='lower'][:5],lower_entire=sum(r[0]==r[2] and r[3]=='lower' for r in rows))
    Path(__file__).with_name(f'audit-posca-weird-{cap}.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(out)
if __name__=='__main__':main(int(sys.argv[1]))

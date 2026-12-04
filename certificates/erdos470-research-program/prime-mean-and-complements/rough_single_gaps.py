"""Exact proper-subset intervals, including long integer terminal-prime bands, for the canonical one-exterior search."""
from collections import Counter
from math import prod,isqrt
from pathlib import Path
from bisect import bisect_right
from hashlib import sha256
from sympy import factorint,divisors,nextprime,isprime
import json,sys
R=Path(__file__).resolve().parent
def merged(U,d,B):
    A=[(a+d,min(b+d,B)) for a,b in U if a+d<=B];x=y=0;V=[]
    while x<len(U) or y<len(A):
        if y==len(A) or x<len(U) and U[x]<=A[y]:t=U[x];x+=1
        else:t=A[y];y+=1
        if V and t[0]<=V[-1][1]+1:V[-1]=(V[-1][0],max(V[-1][1],t[1]))
        else:V.append(t)
    return V
def gaps(U,B):
    last=-1
    for a,b in U:
        if a>last+1:yield last+1,a-1
        last=b
    if last<B:yield last+1,B
def inside(U,v):
    j=bisect_right(U,(v,10**20))-1
    return j>=0 and U[j][0]<=v<=U[j][1]
def omission(ds,E):
    U=[[(0,0)]];used=[]
    for d in ds:
        if d>E:break
        U.append(merged(U[-1],d,E));used.append(d)
        if inside(U[-1],E):break
    assert inside(U[-1],E)
    x=E;out=[]
    for j in range(len(used)-1,-1,-1):
        if not inside(U[j],x):out.append(used[j]);x-=used[j]
    assert x==0 and len(set(out))==len(out)
    return sorted(out)
def main(f,canonical=True):
    path=R/f;st=Counter();pos=[];miss=[];stream=sha256();maximal=[];qbound=0
    for line in path.read_text().splitlines():
        h,s,P,L,V,Q,A,E=map(int,line.split());F=dict(factorint(h));ds=list(map(int,divisors(h)))
        assert max(F)==P and sum(ds)==s
        D=2*h-s;k=2*D;upper=max(V,E);U=[(0,0)]
        for d in ds:
            if d>upper:break
            U=merged(U,d,upper)
        holes=list(gaps(U,upper));st['rows']+=1;st['intervals']+=len(U);st['missing_intervals']+=len(holes)
        if L:
            qbound=max(qbound,(s-L)//D)
            st['linear_integer_parameters']+=(V-L)//k+1
        def probe(q,a,e,is_hole):
            if h%q==0 or not isprime(q):return
            assert (not canonical or P<=e) and 0<e<q and (q**(a+1)-1)//(q-1)*s-2*h*q**a==e
            if is_hole:
                assert not inside(U,e)
                rec=dict(N=str(h*q**a),sigma=str(2*h*q**a+e),E=e,F=list(F.items())+[(q,a)],exact_positive_subset_intervals=U)
                (R/'ALERT-rough-single.json').write_text(json.dumps(rec)+'\n');raise RuntimeError(str(rec))
            if len(pos)<20 or a>1 and not any(r['a']>1 for r in pos):
                w=omission(ds,e);assert sum(w)==e and all(h%v==0 for v in w)
                pos.append(dict(h=h,q=q,a=a,E=e,subset=w))
        if Q:
            qbound=max(qbound,Q)
            st['nonlinear_integer_parameters']+=1
            if isprime(Q):st['nonlinear_prime_parameters']+=1
            probe(Q,A,E,not inside(U,E))
        if L:
            for a,b in holes:
                low=max(L,a);high=min(V,b);j=L+max(0,(low-L+k-1)//k)*k
                for e in range(j,high+1,k):
                    st['linear_unattained_integer_parameters']+=1
                    q=(s-e)//D;miss.append([h,e,q,dict(factorint(q)),h%q==0])
                    probe((s-e)//D,1,e,True)
            if len(pos)<20:
                qhi=(s-L)//D;qlo=(s-(L+((V-L)//k)*k))//D
                q=int(nextprime(qlo-1))
                if q<=qhi:probe(q,1,s-D*q,False)
        stream.update(f'{h} {L} {V} {Q} {A} {E} {U}\n'.encode())
        maximal.append((upper,h,P,len(U)))
    doc=dict(input=f,input_sha=sha256(path.read_bytes()).hexdigest(),stats=st,nonprime_or_nonfresh_unattained=miss,max_q=qbound,interval_digest=stream.hexdigest(),largest=sorted(maximal,reverse=True)[:10],positives=pos)
    (R/(path.stem+'-gaps.json')).write_text(json.dumps(doc,separators=(',',':'))+'\n')
    print(doc['stats'],qbound,doc['interval_digest'],len(pos))
if __name__=='__main__':main(sys.argv[1],len(sys.argv)<3 or int(sys.argv[2])!=0)

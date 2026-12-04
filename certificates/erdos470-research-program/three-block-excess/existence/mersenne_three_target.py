"""Three arbitrary nonbinary prime blocks, arbitrary binary rank, fixed target excess."""
from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd,prod,isqrt
from pathlib import Path
import json,sys
from mersenne_completion import ceildiv,prime,mersenne
root=Path(__file__).resolve().parent
def prime_list(cap):
    marks=bytearray([1])*(cap+1);marks[:2]=b'\0\0'
    for p in range(2,isqrt(cap)+1):
        if marks[p]:marks[p*p::p]=bytes((cap-p*p)//p+1)
    return [i for i in range(3,cap+1,2) if marks[i]]
def geom(p,a):return (p**(a+1)-1)//(p-1)
def solve(E,cap):
    primes=prime_list(cap);st=Counter();pending=[];rows=[];hits=[];maxcut=0
    m=Fraction(67108864,42303065)
    def hit(n,s):
        from sympy import factorint,divisors,divisor_sigma
        assert int(divisor_sigma(n))==s and s==2*n+E
        small=[int(d) for d in divisors(n) if d<n and d<=E];bits=1
        for d in small:bits|=bits<<d
        rec=dict(n=str(n),s=str(s),e=E,factors={str(p):a for p,a in factorint(n).items()},divs=small,mask=hex(bits% (1<<(E+1))))
        hits.append(rec)
        if not ((bits>>E)&1):
            (root/'ALERT-mersenne-three-target.json').write_text(json.dumps(rec)+'\n');raise RuntimeError(str(rec))
    def nodes(H,S,axes,first,unknown,depth):
        nonlocal maxcut
        st['nodes_unknown' if unknown else 'nodes_fixed']+=1
        if depth>60:
            pending.append(('depth',H,axes,first,unknown));return
        if E%gcd(H,S):return
        for p,a in axes:
            if S%p==0 and E%p:return
        den=prod(p-1 for p,a in axes);num=prod(p for p,a in axes);C=2*H*den-S*num
        if not unknown and not axes:
            if S-2*H==E:hit(H,S)
            if C<=0:
                assert E<2*H;return
        if C<0 or C==0:
            if not axes:
                assert unknown and E<2*H;return
            top=[a for p,a in axes]
            for _ in range(5000):
                n=H*prod(p**a for (p,_),a in zip(axes,top))
                s=S*prod(geom(p,a) for (p,_),a in zip(axes,top))
                if s-2*n>E:break
                top=[a+1 for a in top]
            else:
                pending.append(('exponents',H,axes,first,unknown));return
            for i,(p,a0) in enumerate(axes):
                others=tuple((q,top[k] if k<i else l) for k,(q,l) in enumerate(axes) if k!=i)
                for a in range(a0,top[i]):
                    if E%gcd(H*p**a,S*geom(p,a)):continue
                    nodes(H*p**a,S*geom(p,a),others,first,unknown,depth)
            return
        assert C>0
        if unknown:
            # Keep the finite band of t whose contribution can add another binary exponent.
            j=max(first,(8*H*den//(3*C)).bit_length());j+=1-j%2
            z0=1<<j
            P=max(unknown,1+ceildiv(3*z0*S*num,3*z0*C-8*H*den))
            maxcut=max(maxcut,P)
            if P>cap+1 and P>unknown:
                pending.append(('t',str(H),str(S),axes,first,max(cap+1,unknown),P-1))
            for t in primes[bisect_left(primes,unknown):bisect_left(primes,P)]:
                if H%t==0 or any(t==q for q,a in axes) or (S%t==0 and E%t):continue
                st['finite_third_choices']+=1
                nodes(H,S,axes+((t,1),),first,0,depth)
            upper=(8*H*den)//(3*C)
        else:
            P=0;upper=(8*H*den-1)//(3*C)
        for j in range(first,upper.bit_length(),2):
            if j>4096:
                pending.append(('j',str(H),axes,j,unknown));return
            if not mersenne(j):continue
            q=(1<<j)-1
            if H%q or H==1:
                if any(q==p for p,a in axes):continue
                nodes(H*q,S*(q+1),axes,j+2,P,depth+1)
    assert m*Fraction(17,16)**3<2
    for p in (3,5,7,11,13):
        start=m*Fraction(p,p-1)*(Fraction(3,4) if p==3 else Fraction(7,8) if p==7 else 1)
        assert start*Fraction(1000,999)**2<2
        for r in [v for v in primes if p<v<1000]:
            if start*Fraction(r,r-1)**2<=2:break
            omit=Fraction(r,r+1) if r+1==(1<<(r+1).bit_length()-1) else 1
            for inc3 in ([False] if p==3 or r==3 else [False,True]):
                root_index=start*omit*Fraction(r,r-1)*Fraction(r,r-1)
                if not inc3 and p!=3 and r!=3:root_index*=Fraction(3,4)
                if root_index<=2:continue
                c0=st.copy();np=len(pending);nh=len(hits)
                nodes(3 if inc3 else 1,4 if inc3 else 1,((p,1),(r,1)),3,r+1,0)
                rows.append(dict(p=p,r=r,three=inc3,stats=dict(st-c0),pending=len(pending)-np,hits=len(hits)-nh))
    out=dict(target=E,finite_prime_cap=cap,maxcut=maxcut,rows=rows,stats=dict(st),pending=pending,hits=hits)
    path=root/f'mersenne-three-target-{E}-{cap}.json';path.write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(E,len(rows),dict(st),'maxcut',maxcut,'pending',len(pending),'hits',len(hits),flush=True)
if __name__=='__main__':solve(*map(int,sys.argv[1:]))

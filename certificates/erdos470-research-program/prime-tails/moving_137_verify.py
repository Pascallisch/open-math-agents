"""Verify the complete conditional-exponent certificate using independent prime generation,
orders of 137 (not 137^20), and a different exact reciprocal tail bound."""
from array import array
from fractions import Fraction as F
from math import gcd,isqrt
from pathlib import Path
import gzip,hashlib,json,sys
root=Path(__file__).resolve().parent
def verify(E,Y,src,name):
    path=root/src;data=path.read_bytes()
    table={}
    for line in gzip.decompress(data).splitlines():
        q,d,t=map(int,line.split());assert q not in table;table[q]=(d,t)
    spf=array('H',[0])*(Y+1)
    for p in range(2,isqrt(Y)+1):
        if spf[p]==0:spf[p*p::p]=array('H',[p])*((Y-p*p)//p+1)
    J=(E-11)//20;scale=10**15
    costs=[0]*(J+1);ok=bytearray([1])*(J+1);np=0;members=0;hits=0
    for q in range(2,Y+1):
        if spf[q]:continue
        np+=1
        if q in (2,137):continue
        if 935%q==0:
            for j in range(J+1):
                if pow(137,12+20*j,q*q)==58226%(q*q):ok[j]=0
            continue
        order=q-1;r=q-1
        while r>1:
            a=spf[r] or r
            while r%a==0:r//=a
            while order%a==0 and pow(137,order//a,q)==1:order//=a
        d=order//gcd(order,20)
        if q not in table:
            assert pow(58226,d,q)!=pow(137,12*d,q)
            continue
        members+=1
        d0,t=table.pop(q);assert d0==d and 0<=t<d and pow(137,12+20*t,q)==58226%q
        if t>J:continue
        indices=range(t,J+1,d);hits+=len(indices)
        if q<=150 and q not in (67,73,107):
            ok[t::d]=bytes(len(indices))
        else:
            upper=-(-scale//q)
            for j in indices:costs[j]+=upper
    assert not table
    # Derive a rational logarithm bound by integer exponentiation and apply it through the largest possible exponent.
    m,n=(8,25) if Y==5000000 else (2,7)
    assert Y**m>137**n
    ub,at=max((F(costs[j],scale)+F(m*(12+20*j),n*Y),11+20*j) for j in range(J+1) if ok[j])
    assert ub<F(113,935)
    out=dict(E=E,Y=Y,primes=np,certified_members=members,congruence_hits=hits,rough=sum(ok),max_upper=str(ub),at=at,target='113/935',archive_sha256=hashlib.sha256(data).hexdigest())
    (root/name).write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)
if __name__=='__main__':verify(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4])

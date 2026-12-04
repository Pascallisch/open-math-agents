"""Audit the required E150 cofactor reciprocal mass and exact compatibility of exponent classes."""
from fractions import Fraction
from math import gcd,lcm,prod
from itertools import combinations
from pathlib import Path
from sympy import primerange,n_order
import json
def phases(p):
    x=s=1;i=0;g={}
    while True:
        x=x*p%13200;s=(s*p+1)%13200;i+=1
        g.setdefault((x%48,s%55,s%25,x%5),[]).append(i)
        if (x,s)==(1,1):return g,i
def stage(p,q):
    A,aa=phases(p);B,bb=phases(q);P=(p-1)*(q-1)
    rows=[]
    for t,I in A.items():
        x,f,f25,x5=t
        for v,K in B.items():
            y,g,g25,y5=v
            M=(p*x5+q*y5-1)%5;V=(f25%5==0)+(not f25)+(g25%5==0)+(not g25)
            if not M or V>1:continue
            h0=17*pow(x*y,-1,48)%48
            forced=(8 if h0%8==7 else 4 if h0%4==3 else 2 if h0%8!=1 or h0%3!=1 else 1)*(3 if h0%3==2 else 1)
            for D in range(4,56,4):
                if (D*x*y-25*P)%48 or (D*f*g-25*p*q)%55 or (D%5==0)+V!=1:continue
                if (D+55*P*h0)%(48*gcd(P,forced)):continue
                if (D+55*P*h0)//48%2:
                    if h0%8!=1 or h0%3!=1 or D*f25*g25%25//5 not in (M,5-M):continue
                rows.append((D,I,aa,K,bb))
    return rows
def geo(p,e,r):
    return ((e+1)%r if p%r==1 else (pow(p,e+1,r)-1)*pow(p-1,-1,r)%r)
def main():
    allowed=[67,73,107,137]+list(primerange(151,2000));th=[]
    for p,q in [(107,137),(151,157),(991,997)]:
        req=1-Fraction(48*p*q,55*(p-1)*(q-1));z=Fraction()
        for r in allowed:
            if r in (p,q):continue
            v=z;z+=Fraction(1,r)
            if z>req:break
        th.append([p,q,str(req),float(req),r,float(v),float(z)])
    rows=stage(107,137);evidence=[];p,q=107,137
    for D,I,aa,K,bb in rows:
        # Use the full first and second exponent periods from the two independent phase cycles.
        a0=I[0];a=a0+aa
        local=[]
        for r in allowed:
            if r in (p,q) or r<151:continue
            o=int(n_order(q,r)) if q%r!=1 else r
            B=[b for b in range(o) if D*geo(p,a,r)*geo(q,b,r)%r==25*p*q%r]
            if len(B)!=1:continue
            b=B[0]
            # enforce the Posca B phase(s) and ensure M is invertible for this local class
            if (pow(p,a+1,r)+pow(q,b+1,r)-1)%r==0:continue
            Kgood=[k for k in K if (b-k)%gcd(bb,o)==0]
            if Kgood:local.append((r,o,b,Kgood))
        pair=next((s,t) for s,t in combinations(local,2) if set(s[3])&set(t[3]) and (s[2]-t[2])%gcd(s[1],t[1]))
        evidence.append(dict(D=D,pa=aa,qa=bb,I=I,K=K,a_fixed=a,incompatible=pair))
    assert len(evidence)==2
    # q=269 is 1 mod 67, an admissible separate base. Unit numerator cells depend on b mod 67, despite order 1.
    p,q,r=107,269,67
    for a in range(1,20):
        for D in range(4,56,4):
            L=[b for b in range(r) if D*geo(p,a,r)*geo(q,b,r)%r==25*p*q%r and (pow(p,a+1,r)+pow(q,b+1,r)-1)%r]
            if len(L)==1:break
        if len(L)==1:break
    assert len(L)==1
    ex=dict(p=p,q=q,r=r,D=D,a=a,b_mod_67=L[0],order=1)
    output=dict(thresholds=th,stages=evidence,order_one=ex)
    Path(__file__).with_name('audit-posca-reciprocal.json').write_text(json.dumps(output,separators=(',',':'))+'\n')
    print(output)
if __name__=='__main__':main()

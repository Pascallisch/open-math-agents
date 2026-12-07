#!/usr/bin/env python3
"""One-step exact residual tree; factors certified by deterministic MR64."""
import json, math
from fractions import Fraction
from pathlib import Path

ROWS = [
(3581,38456351,10739,5371,220643237782648895,41,{
2:{131:1,1723:1},4:{5:1,131:1,579281:1},6:{43:1,131:1,113229229:1},8:{131:1,487:1,1723:1,9753949:1},10:{23:1,131:1,132947:1,4499415031:1}}),
(14897,665702231,44687,22345,275066876613101135596,5,{
2:{31:1,41:1,109:1},4:{11:1,41:1,71:1,109:1},6:{41:1,109:1,19531:1},8:{19:1,31:1,41:1,109:1,829:1},10:{41:1,109:1,12207031:1},12:{41:1,109:1,305175781:1},14:{11:1,31:1,41:1,71:1,109:1,181:1,1741:1},16:{41:1,109:1,409:1,466344409:1},18:{41:1,109:1,191:1,6271:1,3981071:1},20:{31:1,41:1,109:1,379:1,19531:1,519499:1},22:{41:1,109:1,8971:1,332207361361:1},24:{11:1,41:1,71:1,101:1,109:1,251:1,401:1,9384251:1},26:{19:1,31:1,41:1,109:2,271:1,829:1,4159:1,31051:1},28:{41:1,59:1,109:1,35671:1,22125996444329:1}}),
(25229,1909406399,75683,37843,3832481315766728804142,13,{
2:{3:1,41:1,61:1,71:1},4:{41:1,71:1,30941:1},6:{41:1,71:1,5229043:1},8:{3:2,41:1,61:1,71:1,1609669:1},10:{23:1,41:1,71:1,419:1,859:1,18041:1},12:{41:1,53:1,71:1,264031:1,1803647:1},14:{3:1,41:1,61:1,71:1,30941:1,4651:1,161971:1},16:{41:1,71:1,103:1,443:1,15798461357509:1},18:{41:1,71:1,12865927:1,9468940004449:1}})]

def prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    assert n < 2**64
    d=n-1; t=0
    while d%2==0: t+=1; d//=2
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        x=pow(a%n,d,n)
        if x in (1,n-1): continue
        for _ in range(t-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True

def sig(s,a): return (s**(a+1)-1)//(s-1)
def ratio(x): return [str(x.numerator),str(x.denominator)]
def run():
    result=[]
    for p,q,A,h,L,s,factors in ROWS:
        assert all(prime(x) for x in (p,q,s)) and q==3*p*p-4*p-8 and A==3*p-4 and 2*h==3*p-1
        C=A*sig(p,3)*sig(q,2)-2*h*p**3*q**2
        assert C>0 and L==(2*h*p**3*q**2+C-1)//C
        assert Fraction(A*sig(p,2)*sig(q,2),h*p**2*q**2)<2
        assert Fraction(A*sig(p,3)*sig(q,1),h*p**3*q)<2
        assert h%s==0 and all(h%r for r in range(2,s))
        exps=[]; a=2
        while sig(s,a)<=L: exps.append(a); a+=2
        assert exps==sorted(factors)
        row={'p':p,'q':q,'A':A,'h':h,'C':str(C),'L':str(L),'first_base':s,'branches':[]}
        for a in exps:
            r=Fraction(A*s**a,h*sig(s,a)); fs=factors[a]
            assert math.prod(t**e for t,e in fs.items())==r.denominator
            assert all(prime(t) for t in fs)
            assert r>1
            forced=max(fs)
            branch={'first_exponent':a,'residual':ratio(r),'denominator_factors':{str(k):v for k,v in sorted(fs.items())},'forced_base':forced}
            if forced in (p,q,s): branch['status']='CLOSED: forbidden or repeated base'
            elif sig(forced,2)>L: branch['status']='CLOSED: forced square block exceeds L'
            else:
                exponents=[]; b=2
                while sig(forced,b)<=L:
                    rr=r*Fraction(forced**b,sig(forced,b))
                    exponents.append({'exponent':b,'residual':ratio(rr),'status':'CLOSED: residual below 1' if rr<1 else ('CANDIDATE: residual equals 1' if rr==1 else 'OPEN')})
                    b+=2
                branch['status']='EXPANDED'; branch['children']=exponents
            row['branches'].append(branch)
        result.append(row)
    return result
if __name__=='__main__':
    data=run(); target=Path(__file__).with_suffix('.json'); target.write_text(json.dumps(data,indent=2)+'\n')
    for row in data:
        print('p',row['p'],'first branches',len(row['branches']),'closed',sum(x['status'].startswith('CLOSED') for x in row['branches']),'children',sum(len(x.get('children',[])) for x in row['branches']))

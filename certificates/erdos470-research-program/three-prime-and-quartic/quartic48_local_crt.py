"""Count all admissible root classes and construct the arbitrary finite-trial refinement."""
from math import gcd,prod
import argparse,json
from sympy import factorint, sqrt_mod, kronecker_symbol,primerange
from sympy.ntheory.modular import solve_congruence

def build(H,B,five=False):
    if H<1 or H%2==0:raise ValueError(H)
    f={int(p):int(e) for p,e in factorint(H).items()}
    if any(e%2 for e in f.values()):raise ValueError('H must be square')
    A=prod((p**(e+1)-1)//(p-1) for p,e in f.items())
    F={int(p):int(e) for p,e in factorint(A).items()}
    if gcd(H,A)>1 or 5 in f or any(kronecker_symbol(5,p)!=1 for p in f) or F.get(11,0)>1 or any(q!=11 and kronecker_symbol(22,q)!=1 for q in F):
        return dict(H=H,A=A,roots=0)
    count=2**(len(f)+len(F)-(3 in F)-(11 in F))
    if five and B>=7 and 7 in F and H%7==4:
        return dict(H=H,A=A,roots=count,B=B,five=True,obstruction=7)
    con=[(36,60)]
    for p,e in f.items():
        m=p**(e+1);u=int(sqrt_mod(5+H,m));con.append((u,m))
    exponent=F.get(3,0)+1;u=0;m=3
    for i in range(1,exponent):
        u=next(w for w in range(u,3*m,m) if (6*w*w-8*w-12)%(3*m)==0);m*=3
    con.append((u,m))
    for q,a in F.items():
        if q==3:continue
        m=q**a
        u=next(int((2+r)*pow(3,-1,m)%m) for r in sqrt_mod(22,m,all_roots=True)
               if (int((2+r)*pow(3,-1,m)%m)+2)%q!=0 and
               (not five or q>B or ((int((2+r)*pow(3,-1,m)%m))**2-5+H)%q!=0))
        con.append((u,m))
    for q in primerange(7,B+1):
        if q in f or q in F:continue
        u=next(w for w in range(q) if all(v%q for v in (w+2,w+1,3*w+5,w*w-5)) and (not five or (w*w-5+H)%q!=0))
        con.append((u,q))
    U,M=map(int,solve_congruence(*con))
    if U<=3:U+=M
    t=(U*U-5)//H
    assert H*t==U*U-5 and gcd(H,t)==1 and (6*U*U-8*U-12)%(3*A)==0 and U%60==36
    vals=[t,U//2+1,U+1,3*U+5]+([(t+1)//4] if five else [])
    assert all(all(v%l for v in vals) for l in primerange(2,B+1))
    return dict(H=H,A=A,roots=count,B=B,offset=U,step=M,five=five)

def controls():
    tests=[]
    for h in range(1,40,2):
        H=h*h;j=build(H,101);A=j['A']
        rootsH=[u for u in range(H) if (u*u-5)%H==0]
        # Exact direct count, including noncoprime rejected cases.
        actual=sum((6*u*u-8*u-12)%(3*A)==0 for r in rootsH for u in range(r,3*H*A,H))
        assert actual==j['roots'];tests.append([H,A,actual])
    named=[1,29**2,229**4,229**4*389**4,13**2,5**2,3**2,29**2*13**2]
    results=[build(H,1000) for H in named]
    assert results[2]['roots'] and results[3]['roots']==0
    five_controls=[build(H,1000,True) for H in (1,29**2,229**4,401**2,499**2,541**2)]
    assert all(r.get('obstruction')==7 for r in five_controls[-3:]) and all('offset' in r for r in five_controls[:3])
    return dict(small_direct=tests,named=results,five_form=five_controls)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--five',action='store_true')
    p.add_argument('H',nargs='?',type=int);p.add_argument('B',nargs='?',type=int);a=p.parse_args()
    print(json.dumps(controls() if a.controls else build(a.H,a.B,a.five),separators=(',',':')))

"""AE-P19 exact endpoints for G = G_b * u (u a variable fresh singleton) and exceptional prime r:
   (r-1)/r < A/B <= r^2/(r^2+r+1),  A = A_b (u+1), B = B_b u     [narrow coefficient interval].
Integer form (Terra's eq. (2) with A0,B0 -> A_b,B_b):
   u_lo(r) = ceil[A_b (r^2+r+1) / (r^2 B_b - (r^2+r+1) A_b)],  u_hi(r) = floor[(r A_b - 1)/((r-1) B_b - r A_b)],
valid when both denominators are positive, i.e. r > B_b/(B_b-A_b) (the second; the first is then automatic).
r_max: from u >= 943, r < B_b*943/((B_b-A_b)*943 - A_b)  (decreasing in u)."""
from math import gcd, prod
from gmpy2 import is_prime, next_prime
BAD=3*5*7*157*317
def seed(P):
    G=317**4*prod(P); S=sum(317**j for j in range(5))*prod(p+1 for p in P)
    return G,S
def endpoints(P,umin=943):
    G,S=seed(P); A=104*S; B=105*G; d=B-A
    assert d>0 and gcd(G,S)==1 and gcd(S,105*157)==1 and all(is_prime(p) for p in P)
    umin=max(umin,A//d+1)   # deficiency of G=G_b*u: B_b u > A_b (u+1)
    den=d*umin-A; assert den>0
    rmax=(B*umin-1)//den             # strict r*den < B*umin
    rfloor=B//d                      # need (r-1)B - rA > 0  <=>  r*d > B
    rows=[]
    r=int(next_prime(max(942,rfloor)))
    while r<=rmax:
        ud=(r-1)*B-r*A; ld=r*r*B-(r*r+r+1)*A
        assert ud>0 and ld>0
        lo=-(-(A*(r*r+r+1))//ld); hi=(r*A-1)//ud
        lo=max(lo,umin)
        if lo<=hi and r not in P: rows.append((r,lo,hi))
        r=int(next_prime(r))
    return dict(G=G,S=S,A=A,B=B,umin=int(umin),rfloor=int(rfloor),rmax=int(rmax),rows=rows)
def u_ok(u,P,r):
    return u not in P and u!=r and u!=317 and is_prime(u) and gcd(u+1,BAD)==1 and all((u+1)%p for p in P)
if __name__=='__main__':
    import sys
    P=[int(x) for x in sys.argv[1:]]
    E=endpoints(P)
    tot=sum(h-l+1 for _,l,h in E['rows'])
    print('seed primes',P,'umin',E['umin'],'1/eps≈',float(E['B'])/float(E['B']-E['A']),'r range (rfloor, rmax]=',E['rfloor'],E['rmax'],'nonempty prime-r rows',len(E['rows']),'total integer u',tot)
    for r,l,h in E['rows'][:8]: print('  r',r,'u in',[l,h],'len',h-l+1)

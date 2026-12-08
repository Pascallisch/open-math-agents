"""Independent direct-linear solve for the bounded two-fresh-prime-power prefix."""
from math import isqrt,prod

def prime_list(top):
    # Odd-only Eratosthenes, separate from the original dense sieve.
    a=bytearray(b'\x01')*((top//2)+1);a[0]=0
    for n in range(3,isqrt(top)+1,2):
        if a[n//2]:
            for k in range(n*n,top+1,2*n): a[k//2]=0
    return [2]+[n for n in range(3,top+1,2) if a[n//2]]

def solve(A,B,c,H):
    d=B-A; assert B>A>c>0
    stop=A//d+1
    assert H%stop==0 or any(stop%v==0 for v in range(2,isqrt(stop)+1))
    first=stop+1
    assert d*first>B
    maxq=(B*(first-1)-1)//(d*first-B)
    ps=prime_list(maxq)
    pairs=powers=0;hits=[]
    for ip,p in enumerate(ps):
        if p<first or H%p==0:continue
        if A*p*p<=B*(p-1)**2:break
        bound=(B*(p-1)-1)//(d*p-B)
        for q in ps[ip+1:]:
            if q>bound:break
            if H%q==0:continue
            alpha=A*p*q-B*(p-1)*(q-1)
            assert alpha>0
            D=(p-1)*(q-1)
            W=D*(A*B+c*alpha)
            pairs+=1
            u=p;a=1
            while alpha*u-A*q<=W:
                den=alpha*u-A*q
                powers+=1
                if den>0:
                    # Original polynomial, solved linearly for q^b, not via the
                    # producer's factor-divisor quotient.
                    v,rem=divmod(A*(p*u-1)+c*D,den)
                    if rem==0 and v>=q:
                        tmp=v;b=0
                        while tmp%q==0:tmp//=q;b+=1
                        if tmp==1:
                            # Independent scalar congruences forced by exact powers.
                            sp=(p*u-1)//(p-1);sq=(q*v-1)//(q-1)
                            assert (A*sq+c*(p-1))%u==0
                            assert (A*sp+c*(q-1))%v==0
                            assert A*sp*sq==B*u*v+c
                            hits.append((p,a,q,b))
                u*=p;a+=1
    return pairs,powers,hits

assert (5,2,17,3) in solve(715,942,150,1)[2]
core=[631,967,997,1051,1237,100003]
assert all(all(q%d for d in range(2,isqrt(q)+1)) for q in [317]+core)
H=317**4*prod(core)
A=104*sum(317**j for j in range(5))*prod(q+1 for q in core)
B=105*H
assert A//(B-A)==978 and (A//(B-A)+1)==979==11*89
pairs,powers,hits=solve(A,B,157,H)
assert (pairs,powers,hits)==(85776,991155,[])
print('PASS: planted (5²,17³); independent direct quotient: 85776 pairs, 991155 p-powers, no hits')

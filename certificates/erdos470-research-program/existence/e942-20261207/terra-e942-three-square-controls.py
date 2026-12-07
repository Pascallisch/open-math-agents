from math import gcd,isqrt,prod

def prime_trial(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def pocklington(n,qs):
    assert all(prime_trial(q) and (n-1)%q==0 for q in qs)
    assert prod(qs)>isqrt(n) and (n-1)%prod(qs)==0
    assert pow(2,n-1,n)==1
    assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in qs)

marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
assert all(prime_trial(p) for p,e in marks)
H=prod(p**e for p,e in marks)
S=prod(sum(p**j for j in range(e+1)) for p,e in marks)
assert H==334327308492315994556868331522501109405319923070673
fresh=[(10000000000000079,(955193,15814333)),(100000000000000019,(22237301,2248474309)),(1000000000000000079,(20658596041813,))]
for p,qs in fresh:
    pocklington(p,qs)
    assert H%p and 105*H*p*p>104*S*(p*p+p+1)
    H*=p*p;S*=p*p+p+1
    assert gcd(H,S)==gcd(S,105*157)==1
A=104*S;d=105*H-A;cap=(A-158)//d;w=A%d;q0=A//d+1
assert cap==359683477262841 and d>0 and w>157 and d-w>0
f2=lambda q:d*q*q-A*(q+1)
assert 4*f2(q0)<-157*q0*q0 and f2(q0+1)>0
print(f'prefix_rank={len(marks)+len(fresh)} prefix_H={H} prefix_sigma={S} defect={d} positive_F_cap={cap}')
print(f'one_block_any_height_exclusion=True equality_remainder={(A-157)%d}')
for name,s,qs,sign in [('positive',359683477262617,(2081,2440439),1),('negative',359683477262947,(4027,6589787),-1)]:
    pocklington(s,qs);Q=H*s;sigQ=S*(s+1)
    assert H%s and gcd(Q,sigQ)==gcd(sigQ,105*157)==1
    F=104*sigQ-105*Q-157;E=624*sigQ-630*Q
    assert E==942+6*F and ((F>0) if sign==1 else (F<0))
    print(f'{name} s={s} rank={len(marks)+len(fresh)+1} Q={Q} sigma={sigQ} F={F} actual_excess={E}')
print('Pocklington witness 2; all certified q factors and original bases proved by trial division.')

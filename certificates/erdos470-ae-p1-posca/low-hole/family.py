# Structured one-parameter family: A = M*q, M = 3^3*5*11 = 1485, q prime > 11. r = 5 (a=1).
# Exact banks via big-int bitset; primality by trial division.
import sys, math
sys.path.insert(0,'.')
from bank import divisors, bank
from holes import hole_list
def is_prime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def sigma(n): return sum(divisors(n)[0])
M=1485; r=5
sM=sigma(M)
res=[]
for q in [q for q in range(13,int(sys.argv[1])) if is_prime(q)]:
    if M%q==0: continue
    A=M*q
    sA=sM*(q+1)
    if sA>=2*A: continue   # deficient
    C=A//r; u=sigma(C)
    D=2*A-sA
    E=u-r*D
    if E<=2: continue
    g=math.gcd(A,sA)
    if g==1: continue
    ds,_=divisors(A); pd=ds[:-1]; T=sum(pd)
    assert T==sA-A
    holes=hole_list(bank(pd),T)
    hs=set(holes)
    low=[x for x in holes if 2*x<T]
    H=max(low) if low else 0
    hd=[h for h in divisors(g)[0] if h>1 and all((h*t) not in hs for t in range(0,T//h+1))]
    for h in hd:
        if u%h==0: continue
        res.append(dict(q=q,A=A,h=h,u=u,D=D,T=T,E=E,H=H,E_minus_H=E-H,Einbank=E not in hs))
print('family instances (full h-lattice, h∤u, E>2):',len(res))
bad=[x for x in res if x['E']<=x['H']]
print('with E<=H:',len(bad))
for x in sorted(res,key=lambda x:x["E"]/max(x["H"],1))[:15]: print(x)

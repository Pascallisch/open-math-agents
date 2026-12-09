"""INDEPENDENT soundness check of crt/qsieve rejections (pure Python; imports neither qsieve nor scan; core data re-typed).
For N random q in each of the (2,3),(3,2) boxes K=22..40: compute, by brute force over R mod m, whether q is admissible mod m for
each prime power m in the same modulus list; compare with qsieve.adm tables built by run code (imported only for comparison).
Claim checked: q rejected by the sieve  <=>  some witness m with no unit R mod m, F(q,R)≡0 (mod m)."""
import random, json, sys
from math import gcd
V=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
X=88494327859513
def S(p,e): return sum(p**i for i in range(e+1))
A=X; s=S(X,1)
for p,e in V: A*=p**e; s*=S(p,e)
def pr(n): return n>1 and all(n%i for i in range(2,int(n**.5)+1))
mods=[]
for p in range(2,2000):
    if pr(p):
        k=1
        while p**(k+1)<=2200: k+=1
        mods.append(p**k)
def admissible(q,a,c,m):
    if gcd(q,m)!=1: return False
    t1=2*A*pow(q,a,m)%m; t2=s*S(q%m,a)%m
    return any((t1*pow(R,c,m)-t2*sum(pow(R,i,m) for i in range(c+1))-6)%m==0 for R in range(m) if gcd(R,m)==1)
sys.path.insert(0,'.'); from qsieve import adm   # comparison target only
U=json.load(open('../replay/UNCOVERED_b1.json'))['uncovered']
random.seed(2026); agree=dis=rej=0
for a,c in [(2,3),(3,2)]:
    tabs={m:adm(A,s,6,a,c,m) for m in mods}
    for bx in U[str([a,c])]:
        if not 22<=bx['K']<=40: continue
        for _ in range(15):
            q=random.randint(*bx['q'])
            wit=next((m for m in mods if not admissible(q,a,c,m)),None)
            sieve_rej=any(not tabs[m][q%m] for m in mods)
            agree+= (wit is not None)==sieve_rej; dis+= (wit is not None)!=sieve_rej; rej+= wit is not None
print('random q checked',agree+dis,'agree',agree,'disagree',dis,'rejected',rej)

# The return says: "No other geometric-limit denominator is divisible by P, and all fixed-power denominators are powers of other primes."
# The second clause is literally false: the denominator q^a (q-1) of I(q^a) can be divisible by P (e.g. P=3, q=7).
# Repair: lifting-the-exponent gives v_P(q^(a+1)-1) = v_P(q-1) + v_P(a+1) >= v_P(q-1), so P still does not enter the reduced denominator.
from fractions import Fraction as Fr
def vp(n,p):
    v=0
    while n%p==0: n//=p; v+=1
    return v
def primes(n):
    s=[True]*(n+1); s[0]=s[1]=False
    for i in range(2,int(n**.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i): s[j]=False
    return [i for i in range(n+1) if s[i]]
P_=primes(1000)
cnt=0; lit=0; bad=0; ex=[]
for P in [p for p in P_ if p>2]:
    for q in P_:
        if q in (P,2) or (q-1)%P: continue
        for a in range(1,60):
            sig=(q**(a+1)-1)//(q-1)
            cnt+=1
            if vp(q**a*(q-1),P)>0:
                lit+=1
                if len(ex)<3: ex.append((P,q,a,Fr(sig,q**a)))
            I=Fr(sig,q**a)
            if I.denominator%P==0: bad+=1
            if vp(q**(a+1)-1,P)!=vp(q-1,P)+vp(a+1,P): bad+=1
print('triples (P,q,a) checked:',cnt)
print('cases where P divides the unreduced fixed-power denominator (literal clause fails):',lit,'examples (P,q,a,I)=',ex)
print('cases where P divides the reduced denominator of I(q^a), or LTE fails:',bad)

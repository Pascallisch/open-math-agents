# Control: odd deficient m <= LIM, T=sigma(m)-m >= 1, Q = q prime or q^k: does any N=mQ meet T<E<m and all exterior primes > E?
# Also records whether m is two-hole (not required here).
import sys,time
from spf import SPF
LIM=int(sys.argv[1]); P=SPF(4*LIM+100)
t0=time.time()
hits=[]; stats={'deficient':0,'prime_q_in_interval':0,'prime_q_in_interval_coprime':0,'pk_checked':0}
examples=[]
SQ=[0]*(LIM+1)
i=1
while i*i<=LIM: SQ[i*i]=1; i+=1
for m in range(1,LIM+1,2):
    if SQ[m]: continue
    S=P.sigma(m)
    if S>=2*m: continue
    T=S-m; D=2*m-S
    stats['deficient']+=1
    # prime q: S/(D+1) < q < m/D
    lo_num, lo_den = S, D+1
    hi_num, hi_den = m, D
    # primes q with lo < q < hi
    import math
    lo = lo_num//lo_den  # q > S/(D+1) -> q >= floor+1
    hi = -(-hi_num//hi_den)  # q < m/D -> q <= ceil-1
    for q in range(lo+1, hi):
        if not P.isprime(q) or q==2: continue
        stats['prime_q_in_interval']+=1
        if m%q==0: continue
        stats['prime_q_in_interval_coprime']+=1
        E=S-q*D
        assert T<E<m and q>E
        hits.append(('prime',m,q,S,T,D,E))
    # prime powers q^k, k>=2: q > E, T < E < m, q odd prime not dividing m
    # q > E > T so q >= T+2. Also abundance: S*sigma(q^k) > 2*m*q^k
    q=3
    while True:
        # minimal q: q > E > T => q >= T+2
        if q < T+2: q = T+2
        if q%2==0: q+=1
        k=2
        stop=False
        while True:
            Q=q**k
            sq=(q**(k+1)-1)//(q-1)
            E=S*sq-2*m*Q
            stats['pk_checked']+=1
            if E>=q:  # need q>E; as k grows E grows roughly, but check
                pass
            if T<E<m and q>E and m%q:
                hits.append(('primepower',m,q,k,S,T,D,E))
            # if even the maximal abundancy q/(q-1) cannot beat: S*q/(q-1) <= 2m*... then larger k won't help? sigma(q^k)/q^k increases in k
            if E>=m and E>=q:
                break
            k+=1
            if k>60: break
        # next prime
        q+=2
        while not P.isprime(q): q+=2
        if q > m: break   # E<m and q>E => q<m
print('stats',stats,'time',round(time.time()-t0,1))
print('hits',len(hits))
for h in hits[:50]: print(h)

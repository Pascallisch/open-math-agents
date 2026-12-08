"""AE-P28-R K-reduction: E_a(p) | K_{b,a}. Bounded partial factorization; closes (b,a) when K fully factored.
usage: p28r_K.py b amax digit_cap trial_lim out.jsonl"""
import sys, json, time
sys.path.insert(0,'../p27')
from gmpy2 import mpz, is_prime, iroot, gcd
import cypari2; pari=cypari2.Pari(); pari.allocatemem(2*10**9)
from core1 import A_of
def sig(p,a): return (p**(a+1)-1)//(p-1)
def Kba(A,s,D,a):
    N0=s*(s+D+6)+6*D
    K=D*N0**a - s*sum(N0**j*(6*D)**(a-j) for j in range(a))
    K2=D*(2*A*N0**a+6*(6*D)**a); assert K2%(2*A+6)==0 and K2//(2*A+6)==K and K>0
    return K,N0
def E(A,s,D,a,p): return D*p**a - s*sig(p,a-1)
def solve_d(A,s,D,a,d):
    """integer p > 2A/D with E_a(p)=d (E increasing there) -> p or None"""
    lo=2*A//D; hi=lo+2
    while E(A,s,D,a,hi)<d: hi=2*hi
    while hi-lo>1:
        m=(lo+hi)//2
        if E(A,s,D,a,m)<d: lo=m
        else: hi=m
    return hi if E(A,s,D,a,hi)==d else None
def divisors(fac):
    ds=[mpz(1)]
    for q,e in fac:
        ds=[d*q**k for d in ds for k in range(e+1)]
    return ds
if __name__=='__main__':
    if sys.argv[1]=='toy':
        A,s,D=mpz(5),mpz(6),mpz(4); K,N0=Kba(A,s,D,2); assert K%E(A,s,D,2,3)==0; print('toy K',K,'E(3)=',E(A,s,D,2,3)); sys.exit()
    b,amax,cap,lim,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
    A,s,D=A_of(b)
    for a in range(2,amax+1):
        t0=time.time(); K,N0=Kba(A,s,D,a); rec=dict(b=b,a=a,K_digits=len(str(K)))
        if rec['K_digits']>cap: rec['status']='skipped: K too large'; 
        else:
            f=pari.factor(int(K),lim)
            fac=[(mpz(int(q)),int(e)) for q,e in zip(f[0],f[1])]
            big=[(q,e) for q,e in fac if q>lim]
            rec['small_part']=[(int(q),e) for q,e in fac if q<=lim]
            ok=all(is_prime(q) for q,e in big)
            rec['cofactors']=[dict(digits=len(str(q)),e=e,prime=bool(is_prime(q))) for q,e in big]
            if ok:
                ds=divisors(fac); sols=[]
                for d in ds:
                    p=solve_d(A,s,D,a,d)
                    if p is not None:
                        num=2*A*p**a+6
                        if num%d==0: sols.append(dict(p=int(p),r=int(num//d-1),p_prime=bool(is_prime(p)),r_prime=bool(is_prime(num//d-1))))
                rec['status']='CLOSED (K fully factored)' if not sols else 'SOLUTIONS'; rec['n_divisors']=len(ds); rec['solutions']=sols
            else: rec['status']='OPEN: composite cofactor'
        rec['sec']=round(time.time()-t0,1)
        open(out,'a').write(json.dumps(rec)+'\n'); print(json.dumps(rec)[:300],flush=True)

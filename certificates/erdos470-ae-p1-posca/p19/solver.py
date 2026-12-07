"""Exact solver for C sigma(r^e) = D r^e + 157, C = A sigma(t^a), D = B t^a, fixed (A,B,r), all a>=1, e>=1.
Multiply by r-1=n:  W r^e = C + 157 n, W=(n+1)C-nD.  With h=(n+1)A-nB, L_e=A-r^e h, M_e=A(r^{e+1}-1):
   t^a L_e - M_e (t^a-1)/(t-1) = -157 n   <=>   t^a (M_e - L_e (t-1)) = M_e + 157 n (t-1).
Need L_e>0 (else LHS of first form >= M_e(t^a-1)/(t-1)... impossible), and M_e - L_e(t-1) >= 1, t^a >= t:
   ceil((M_e-157n)/L_e) <= t <= floor((M_e-1)/L_e)+1     (exact integer endpoints; t>=2).
Each t in that range determines t^a; test exact division and that it is a power of t."""
from gmpy2 import mpz, iroot, is_prime
KAPPA=157
def solve(A,B,r,kappa=KAPPA,emax=200):
    A=mpz(A);B=mpz(B);n=r-1;h=(n+1)*A-n*B
    out=[];stats=dict(e_tested=0,t_tested=0)
    if h<=0: return None,stats        # outside the coefficient window: not this lane
    re=mpz(r)
    for e in range(1,emax+1):
        re*=1 if e==1 else r
        L=A-re*h
        if L<=0: break                 # r^e h >= A: no solution for this or larger e
        M=A*(re*r-1)
        stats['e_tested']+=1
        tlo=max(2,-(-(M-kappa*n)//L)); thi=(M-1)//L+1
        t=tlo
        while t<=thi:
            stats['t_tested']+=1
            den=M-L*(t-1)
            if den>0:
                num=M+kappa*n*(t-1)
                if num%den==0:
                    R=num//den; a=0; x=R
                    while x%t==0 and x>1: x//=t; a+=1
                    if x==1 and a>=1: out.append(dict(t=int(t),a=a,e=e))
            t+=1
    return out,stats
if __name__=='__main__':
    # Terra's algebra control: A=9778,B=14265,t=101,a=2,r=3,e=2
    o,s=solve(9778,14265,3); print('control',o,s); assert dict(t=101,a=2,e=2) in o
    # brute-force cross-check on random small (A,B,r)
    import random; random.seed(19); bad=0; found=0
    for it in range(3000):
        r=random.choice([3,5,7,11,13]); B=random.randrange(200,5000); A=random.randrange(B*(r-1)//r+1, B)
        if (r*A-(r-1)*B)<=0: continue
        o,_=solve(A,B,r); got=set((x['t'],x['a'],x['e']) for x in o)
        brute=set()
        for t in range(2,3000):
            for a in range(1,8):
                ta=t**a
                if ta>10**12: break
                V=(t**(a+1)-1)//(t-1)
                for e in range(1,12):
                    if A*V*(r**(e+1)-1)//(r-1)==B*ta*r**e+157 and A*V*(r**(e+1)-1)%(r-1)==0: brute.add((t,a,e))
        brute={x for x in brute}
        found+=len(brute)
        if not brute<=got: bad+=1; print('MISS',A,B,r,brute-got)
    print('crosscheck instances 3000, brute solutions',found,'missed',bad)

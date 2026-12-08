# AE-C16.5 exact generator for odd strictly primitive N = R p^a q^b with b >= 2 (Lemma T, C16.4).
# For each R (file: "R d" per line), every prime p < 4R/d with p not dividing R, every a >= 1 while PR is deficient and
# P < 2^16 R^9 / d^3 (C16 theorem N d^3 < 2^16 R^10 with N > PR), the only q that can carry b >= 2 is
# q = floor((2PR-1)/delta_P); b is the unique exponent with sigma(PR) < kappa' q^b < q sigma(PR).
# Exact tests: q prime, q not dividing R, q != p, N abundant, N/r deficient for every prime r | N.
# Usage: c16_gen.py RFILE NPROC
import sys, math, gmpy2
from sympy import factorint
from multiprocessing import Pool
def sg(f):
    s=1
    for r,e in f.items(): s*=(r**(e+1)-1)//(r-1)
    return s
def work(Rd):
    R,d=Rd; fR=factorint(R); sR=sg(fR); assert 2*R-sR==d
    Pcap=(2**16*R**9)//d**3
    hits=[]; npr=0; npa=0; nqprime=0; nwin=0
    p=gmpy2.mpz(2)
    while True:
        p=gmpy2.next_prime(p)
        if p*d>=4*R: break
        pi=int(p)
        if R%pi==0: continue
        npr+=1; a=0; P=1
        while True:
            a+=1; P*=pi
            if P>=Pcap: break
            sP=(pi*P-1)//(pi-1); M=P*R; sM=sR*sP; delta=2*M-sM
            if delta<=0: break
            npa+=1
            q=(2*M-1)//delta; kap=2*M-q*delta
            if q<=2 or q==pi or R%q==0 or not gmpy2.is_prime(q): continue
            nqprime+=1
            Q=q; b=1
            while kap*Q<=sM: Q*=q; b+=1
            if not (sM<kap*Q<q*sM) or b<2: continue
            nwin+=1
            N=M*Q; sQ=(q*Q-1)//(q-1); sN=sM*sQ
            if sN<=2*N: continue
            f=dict(fR); f[pi]=a; f[q]=b; ok=True
            for r in f:
                g=dict(f); g[r]-=1
                if g[r]==0: del g[r]
                if sg(g)>=2*(N//r): ok=False; break
            if ok: hits.append((math.log(R)/math.log(N),R,d,pi,a,int(q),b,int(kap),sN-2*N,N))
    return (R,d,npr,npa,nqprime,nwin,hits)
if __name__=='__main__':
    Rs=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
    Rs.sort(key=lambda x:-x[0]/x[1])
    allh=[]; tot=[0,0,0,0]
    with Pool(int(sys.argv[2])) as pool:
        for R,d,npr,npa,nqp,nw,h in pool.imap_unordered(work,Rs):
            tot[0]+=npr; tot[1]+=npa; tot[2]+=nqp; tot[3]+=nw; allh+=h
            print(f'R={R} d={d} p={npr} (p,a)={npa} q_top prime={nqp} b>=2 window={nw} strictly primitive={len(h)}',flush=True)
    allh.sort()
    with open('c16_gen_hits_le_2e7.txt','w') as fh:
        for x in allh:
            if x[9]<=2*10**7: fh.write(f'{x[9]} {x[1]} {x[3]} {x[4]} {x[5]} {x[6]}\n')
    print(f'TOTAL R={len(Rs)} p={tot[0]} (p,a)={tot[1]} q_top prime={tot[2]} b>=2 window={tot[3]} strictly primitive={len(allh)}')
    def show(t,L):
        print(f'== {t}: {len(L)}')
        for x in L[:25]: print(f'  ratio={x[0]:.5f} R={x[1]} d={x[2]} p^a={x[3]}^{x[4]} q^b={x[5]}^{x[6]} kappa\'={x[7]} E={x[8]}')
    show('all b>=2, best ratios',allh)
    show('a>=2 and b>=2 (both rigid)',[x for x in allh if x[4]>=2])
    show('b>=3',[x for x in allh if x[6]>=3])
    show('shape (3,3) or a>=3,b>=3',[x for x in allh if x[4]>=3 and x[6]>=3])
    from collections import Counter
    print('shape counts (a,b):',sorted(Counter((x[4],x[6]) for x in allh).items()))

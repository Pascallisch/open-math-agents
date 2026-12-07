# An infinite E942 formal-output counterfamily with an added real singleton

Internal existence-lead construction, 7 December 2026; independent review and Dot approval remain outstanding. This is a deficient counterfamily, not an E942 solution. It does not exhaust its support shape or duplicate the active external scans.

Use the x=1319 row in `terra-e942-residue-pair.md` and add the genuine singleton r=200023. Thus

    V=317^4·631·1423·1447·1453·1471·1531·1543·1319²,
    W=V·200023,  B=104 sigma(W),  C=105W.

The true output sigma(200023)=200024 is included in full in B. The exact replay and separate ECPP verifier in `terra-e942-extended-residue.py` and `terra-e942-extended-verify.gp` certify the fresh terminal prime

    s=79812499744854174470217209551250626224599563141.

It satisfies B|(Cs+157). The formal cofactor f_s=(Cs+157)/B has gcd(f_s,s+1)=2. The same Q=W s has gcd(Q,sigma(Q))=gcd(sigma(Q),105·157)=1 but actual E(315Q)<0. Full integer values are in `terra-e942-extended-residue.out`.

This single certified row gives an unbounded family. Let D=C-157>0 and

    L=4 B D·105·157·W.

The replay checks gcd(s,L)=1, so Dirichlet supplies infinitely many primes t=s+kL with k>=0. For each, B|(Ct+157), the complete true fixed prefix output including 200024 divides the forced numerator, and the two displayed gcd conditions persist. Define f_t=(Ct+157)/B. Any common divisor of f_t and t+1 divides D, since B f_t=Ct+157. Moreover t=s mod BD makes both f_t=f_s and t+1=s+1 modulo D. Hence

    gcd(f_t,t+1)=gcd(f_s,s+1)=2.

The true terminal output sigma(t)=t+1 therefore cannot equal the formal cofactor. Since B<C, the actual residual F(t)=B(t+1)-Ct-157 decreases with t and remains below -157; E(315Wt)=942+6F(t)<0. Thus every prime t in this class gives a real deficient control meeting all the fixed-prefix forced outputs and gcd checks while missing the moving output. The replay checks eleven integer representatives of the congruences; Dirichlet, not those finite checks, supplies the infinite prime family.

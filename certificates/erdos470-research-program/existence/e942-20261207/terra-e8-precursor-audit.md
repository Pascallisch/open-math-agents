# E8 precursor: rank-free output support and palette restrictions

Internal existence-lead audit, 7 December 2026. The director supplied the precursor and the fixed-output-support finiteness strategy; the nonexistence leads supplied p=2 mod 3, and the director supplied the pure-3 output obstruction. The palette count and exact rational bootstrap below are the existence lead's deductions. Independent review and Dot approval remain outstanding. This is not an E942 result, a completed prime scan, or a witness.

Let p>7 be prime, t=p-2, M=p²-3p+1=t²+t-1, and suppose

    sigma(M)=2t².

Then gcd(p,M)=gcd(t,M)=1 and

    E(p^a M)=2[p^a-t²]/(p-1).

At a=2, N=p²M has actual excess 8. Since M=2 mod 3 and 5 is a quadratic nonresidue mod 7, neither 3 nor 7 divides N. All divisors <=8 are among 1 and 5, so 8 is not their subset sum. Thus this precursor would indeed give an odd weird number.

Because v2 sigma(M)=1, M has exactly one odd-exponent prime block q^b, with q=b=1 mod 4; all other blocks have positive even exponents. In particular M=1 mod 4, so p=3 mod 4. The nonexistence leads additionally obtained p=2 mod 3; hence p=11 mod 12. M cannot be prime: sigma(M)=M+1=2t² would give (p-2)(p-3)=0.

## A non-Fermat prime-factor quota

Take an even block r^a||M, a>=2. For any odd prime v dividing a+1, Phi_v(r)>v and its v-adic valuation is at most one. Thus it has a prime factor ell!=v with ord_ell(r)=v. This ell divides the odd output 2t², so ell|t and v|ell-1. In particular ell is not a Fermat prime. Every even block contributes at least one occurrence of such a non-Fermat prime to sigma(M); each occurrence is paid for by t². Hence

    Omega_nonFermat(t) >= ceil((omega(M)-1)/2).

This strengthens the director's special exclusion of t=3^k. It does not require the non-Fermat factors to be distinct. For example, t=3^a 5^b 17^c·q^e is impossible for any single non-Fermat q and e<5 by the base row of the table below.

The target ratio 2(p-2)²/(p²-3p+1) strictly increases for p>4. Excluding 3 and 7 from M, the seven smallest possible distinct base indices are insufficient even at p=11. Iterating the resulting product-of-bases lower bound on M with the stronger ratio lower bound yields:

| Additional divisibility of t | min omega(M) | min Omega_nonFermat(t) |
| --- | ---: | ---: |
| none | 11 | 5 |
| 5 | 27 | 13 |
| 5·11 | 41 | 20 |
| 5·11·13 | 62 | 31 |

Whenever ell|t, gcd(M,t)=1 removes ell from the possible bases of M. The initial p lower bounds are 11, 47, 167, 2147 respectively; the first uses p=11 mod12 and the others also use the stated divisibility of t. `terra-e8-palette.py` compares exact rational saturation products, multiplies the smallest eligible distinct primes, applies M=p²-3p+1 and iterates to a fixed bound. It proves the general p lower bound 17649215; it does not test all primes up to that bound.

## Fixed output support: director's rank-free reduction

Fix a finite prime set S containing supp(t), and put L=lcm(ell-1: ell in S). For each odd prime power v^j|a+1 from any block r^a||M, the same cyclotomic argument gives an ell in S with v^j|ell-1. Thus the odd part of a+1 divides L. Even blocks have a+1 odd; the Euler block b=1 mod4 has v2(b+1)=1. All heights are therefore bounded effectively in terms of S.

For each even block, and for the Euler block when b>1, choose an odd prime v|a+1. The odd cyclotomic output Phi_v(r) is S-smooth. Write it as kappa y³ with kappa cube-free and supported on S. There are finitely many possible v and kappa. Phi_v is separable of degree v-1>=2, so Bérczes–Evertse–Győry [Theorem 2.1](https://arxiv.org/pdf/1301.7168#page=4) gives an effective bound on r and y. The original theorem was checked: m>=3, degree>=2, and no multiple roots are exactly the needed hypotheses. Hence the list of all even blocks is effectively finite; the same is true for Euler blocks with b>1.

If the Euler exponent is b=1, write M=Fq, where F is a product of the finite even-block list. Eliminating q from sigma(F)(q+1)=2t² and Fq=t²+t-1 gives

    (2F-sigma(F))t² - sigma(F)t + sigma(F)(1-F) = 0.

This polynomial is nonzero because its linear coefficient is -sigma(F). Each F gives at most two integral t, after which the primality, support and true divisor sums must be checked. Therefore only effectively finitely many E8 precursors have supp(p-2) contained in any prescribed finite S, with no rank bound on M. The bound is not practical for a large palette; allowing S to move remains open. The fixed-output cyclotomic cutoff itself appears in the existing `existence/even-cyclotomic-count.md` and `nonexistence/fixed-output-blocks.md`; the director's quadratic removal of the Euler singleton is the E8 application.

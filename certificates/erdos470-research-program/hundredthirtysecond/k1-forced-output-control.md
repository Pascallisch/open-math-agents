# One odd block: forced outputs and a local countercontrol

For 13 sigma(V) - 15V = 7, gcd(V,sigma(V))=1, 3,5,7 do not divide sigma(V), and V=3 (mod 13). Suppose V=q^a H^2, a odd and q fresh. Thus (q/13)=1. Every odd prime l|sigma(V), l != 13, satisfies (-105q/l)=1: the equality gives V=-7/15 (mod l), and l divides neither 15 nor V. In particular each odd l|q+1 satisfies (105/l)=1; the exceptional l=13 also satisfies this because 105=1 (mod 13).

A narrower but unbounded-rank subfamily has every prime of H congruent to 2 modulo 3. Then sigma(H^2)=1 (mod 3). Since sigma(V)=1 (mod 3), q=1 (mod 3) and a=3 (mod 6). Consequently q^2+1 divides sigma(q^a), and sigma(V) coprime to 5 forces q=1 (mod 5). For every odd prime l|q^2+1, (210/l)=1: l=1 (mod 4), q has order 4 mod l, and (q/l)=(2/l). l=13 cannot occur here because q is a square mod 13, while both roots of -1 mod 13 are nonsquares. These are factorwise restrictions, not a test only on the product.

Example of a nontrivial exclusion: q=8191 satisfies the indicated q mod 3,5,13 conditions, but q^2+1=2*41*101*8101 and both 101 and 8101 are inert for 210. Thus no exponent a=3 mod 6 and no H of the specified shape can solve the equation with q=8191. This is not a claim for arbitrary H.

There are local survivors. q=10711 has q+1=2^3*13*103 and q^2+1=2*57362761; their indicated factorwise characters are all +1. For the more specialized case a=3 and H squarefree, put n_1 equal to the number of square bases p=1 or 3 (mod 7), and n_3 equal to the number p=5 (mod 7). Since q=1 (mod 7), sigma(q^3)/q^3=4 (mod 7), while sigma(p^2)/p^2 equals 3, 6 or 1 for p=1 or 3, 5, or 6 (mod 7), respectively; residues 2,4 are forbidden because 7|sigma(p^2). Equality therefore implies

    n_1 + 3 n_3 = 5 (mod 6).

In particular n_1=2 (mod 3) and at least three square blocks are necessary. This is a local restriction only; higher even exponents are not covered by this count.

The accompanying script gives an actual arithmetic countercontrol to any claim that those local conditions already contradict the equality: V=10711^3 * 71^2 * 509^2 * 2957^2 has gcd(V,sigma(V))=1, satisfies the exact equation modulo 32*3*5*7*13, and every odd prime output except 13 has the forced character +1. It has n_1=2 and n_3=1. Its exact residual 13 sigma(V)-15V-7 is -25015792250425954132708207200, so it is deficient and is not a solution or a weird number. The next obligation remains enforcing the full integer equation, not merely these local constraints.

Replay: python3 k1-forced-output-control.py (SymPy). Factorizations and all character checks are computed exactly.

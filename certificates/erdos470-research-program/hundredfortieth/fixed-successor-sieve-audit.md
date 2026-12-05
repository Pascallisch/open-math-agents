# Fixed successor-prime upper-bound sieve for odd square solutions

Fix a nonzero odd integer E and an odd prime ell. Suppose odd N is a square and sigma(N)=2N+E. If an odd prime r divides sigma(N) but not 2E, then r cannot divide N, and reducing modulo r gives (-2E/r)=(4N/r)=1.

For any base p^a exactly dividing N with ell | a+1, Phi_ell(p) divides sigma(p^a). Thus for every prime r congruent to 1 mod ell with (-2E/r)=-1, p cannot lie in any of the ell-1 nonzero roots of Phi_ell modulo r. The primality condition additionally removes residue 0 modulo every sieving prime r; the exceptional possibility p=r contributes O(z) when sieving at r<=z.

The fields Q(sqrt(-2E)) and Q(zeta_ell) are linearly disjoint. Indeed E odd makes the fundamental discriminant of the nontrivial quadratic field divisible by 8, whereas the unique quadratic subfield of the odd-prime cyclotomic field has odd conductor ell. Therefore bad primes have density 1/[2(ell-1)]. At a bad r there are ell forbidden classes including 0, and at every other unexceptional r only class 0 is needed. Fixed-modulus Dirichlet/Mertens estimates give sum nu(r)/r=(3/2) log log z+O_{E,ell}(1). A standard fixed-dimension upper-bound sieve, with z=x^theta for a sufficiently small fixed theta and the O(z) exceptional primes treated separately, gives
# {p<=x: ell | a_p+1 in some such solution} = O_{E,ell}(x/(log x)^(3/2)).
Consequently the reciprocal sum over the union of all eligible bases converges. The constants and the sieve are for fixed E and fixed ell; this does not supply uniformity over infinitely many changing successor factors.

For a fixed finite menu of odd ell, the union of these base sets still has convergent reciprocal sum. Therefore an odd square solution whose least prime tends to infinity cannot have every exponent successor divisible by some member of that fixed menu: the tail Euler product would tend to 1, while sigma(N)/N=2+E/N tends to 2. More quantitatively the bases outside the menu must carry at least log 2-o(1) of sum 1/(p-1) as the least prime tends to infinity. For positive E, strict abundance yields the corresponding immediate log 2 lower target; for signed E use the displayed limiting argument. No uniform cutoff for infinitely many ell, no actual solution, and no blanket unrestricted-rank exclusion are claimed.

Local arithmetic control: E=1, ell=3, r=7. Since (−2/7)=-1 and 7=1 mod3, the two forbidden Phi_3 roots are 2,4 mod7; indeed 7 divides sigma(11²)=133 and sigma(23²)=553. This illustrates the local sieve only.

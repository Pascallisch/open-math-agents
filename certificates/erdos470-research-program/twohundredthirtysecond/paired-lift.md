# Sparse-certificate audit and a target-specific H=3 lift

## Independent sparse-certificate check

Let M=2^m>(T+2)H, and let N=H∏_{i=1}^n p_i be the strictly primitive abundant first crossing constructed in the cited note, with fresh p_i≡1 (mod M) and n≥m. Then M|σ(N) and N≡H (mod M), so E=σ(N)−2N≡M−2H (mod M). In any proper-divisor representation of E, replace each chosen divisor d by its old part h_d|H. The resulting ordinary nonnegative integer Σh_d has the same residue, so it is at least M−2H. Each h_d≤H, and consequently the number of selected divisors is at least ceil((M−2H)/H)>T. This check is unconditional for any such representation; it does not assert that a representation exists.

The comparison is sharp as a residue statement: the old-part sum for the set of all proper divisors except H is σ(N)−N−H modulo M, the same residue as E. Its actual sum need not equal E.

## Target-specific paired-row lifting for H=3

Let P=∏p_i be a squarefree product of fresh odd primes with p_i≡1 (mod M), M divisible by 4, and n≥2. Put N=3P and E=σ(N)−2N. Let d,e be distinct proper divisors of P, and let D be the set of proper divisors of P other than d,e. If

    E ≥ d+e,     (E−d−e)/4 ∈ S(D),                         (1)

then N is semiperfect. Indeed, write (E−d−e)/4 as the sum of a subset Q⊂D. The proper divisors

    d, e, and both q and 3q for each q∈Q

are all distinct, since 3∤P and q<P, and their sum is E. Complementing them gives a semiperfect representation. For M≥4 the quotient is automatically an integer: E=4σ(P)−6P≡2 (mod 4), and all P-divisors are 1 modulo 4. This is a target-specific sufficient condition; no clustered-prime or full-center assumption is used.

When M=2^m≥8 and n≥m, every q∈D is 1 modulo M and E≡−6 modulo M. If Q has t members, (1) forces

    4t+2 ≡ −6 (mod M),  hence  t ≡ M/4−2 (mod M/4).

In particular this paired lift itself requires at least M/2−2 actual proper divisors. Large M does not prevent the lift, but it prevents any uniformly bounded choice of Q. The congruence is necessary only, not a proof that a matching subset exists.

A related necessary-and-sufficient row equation is available in this same first-crossing family. For sufficiently late primes, p_last>6, and the previous-prefix inequality gives

    I(P) < (3/2)(1+1/p_last) < 7/4.

Thus, omitting the proper divisor P, the sum of all remaining proper divisors of 3P is 4(σ(P)−P)<3P; every semiperfect representation of 3P must use P. It follows that semiperfection is equivalent to finding X,Y∈S*(P) with

    3X+Y=2P.

The two copies of S*(P) occupy the disjoint 3-scaled and unscaled rows. By complementing both copies within the proper-divisor list of P, this is equivalently E=3X'+Y' for X',Y'∈S*(P). The paired lift (1) is a concrete restricted way to satisfy the latter equation.

## A small progression-family control

For M=4, the first crossing from H=3 through the primes 5,13,17,29,37,41,53 is

    N=7729350135,  P=2576450045,  E=178524690.

It is strictly primitive abundant: all eight prime-direction predecessors are deficient. The paired lift works with d=1,e=5 and the 11-element subset

    Q={966773,1045213,1185665,1313845,2166905,2331629,
       3696485,4096105,4833865,5226065,17768621}.

Every element is a distinct proper divisor of P other than 1 and 5, and E=1+5+4ΣQ. The resulting excess representation uses 24 distinct proper divisors of N; for p=53 its explicit split has t=3179748. Run `python3 first-abundance/sparse-lift-three-control.py` to check the progression condition, certificate and all predecessor deficiencies. This shows the paired lift can succeed in an all-1-mod-M first crossing. M=4 does not satisfy the large-modulus hypothesis used for the arbitrary sparse lower bound, and this example does not establish semiperfection for the large-M construction.

## Open barrier

Neither (1) nor the row equation has been shown to have a solution for the arithmetic-progression first crossings. In particular E may be too small for a proposed d+e, and the modular congruence on t does not supply the needed exact subset sum. The small M=4 control does not settle the large-M sparse-obstruction family. No weird candidate or general impossibility is claimed here.

A specific multiplicity-profile barrier reinforces this point. The modular starting selection consisting of all proper divisors except H has a complement of exactly one proper divisor, with old part H. Any exchange that preserves each old-part multiplicity also preserves this one-element complement. If the new selection summed to E, its complement would have to sum to N, but no single proper divisor equals N. Thus that congruence witness cannot be lifted by exchanges that preserve the entire old-part multiplicity profile; a lift must change that profile, even if its total old-part mass remains unchanged, or change the mass by a multiple of M.

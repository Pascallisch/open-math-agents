# Actual endpoints for d=2 and ordinary radius 3

Assume M=3m is odd, m≥9, D(M)=6, and its proper-divisor sums contain [3,s−3], where s=s(M)=M−6. Since 0,1,s−1,s are represented, while 2 and its reflection s−2 are not, the proper-sum set is exactly

    A=[0,s]∖{2,s−2}.

The base 5 must divide M: representing 5 with distinct odd divisors cannot use only 1 and 3. Consequently the suspected endpoint p=s−4=M−10 is divisible by 5 and cannot be a fresh prime: in the requested p>2m range it is greater than 5. This resolves that endpoint for actual precursors; abstract interval models without actual divisor structure can behave differently.

The other endpoint p=s−2=M−8 can be fresh and prime. It has p≥19, M=p+8, s=p+2, and gcd(M,p)=1. Independently of the director's argument, the following proves radius 3 for **every** exponent a≥1.

## First power

For H=Mp, proper sums are Y(M)+pA, where Y(M)=A∪(M+A). The t=0 and t=1 translates Y(M) and p+Y(M) cover [0,3p] except 2. To see the only endpoint holes, write the four component intervals as

    A       =[0,p+2]∖{2,p},
    M+A     =[p+8,2p+10]∖{p+10,2p+8},
    p+A     =[p,2p+2]∖{p+2,2p},
    p+M+A   =[2p+8,3p+10]∖{2p+10,3p+8}.

Each missing point other than 2 is covered by another component below 3p.

For consecutive coefficients t=3,...,p−1 in A, the disjoint rows pt+A cover [3p,p²+2] except possibly 3p+2 and p². The first is p+M+(p−6), using p−6∈A. The proper-divisor sum of H is s(H)=p²+4p+10, and its reflection s(H)−p²=4p+10 lies in the covered interval away from the one low exception; so p² is represented as well. Since p²+2 is beyond the midpoint, reflection fills all of [3,s(H)−3].

## Raising the endpoint exponent

Suppose a≥1 and H=Mp^a already has radius 3. For the next power, disjoint divisor rows give

    P(Hp) ⊇ [3,s(H)−3] + p^{a+1}A + {0,H}.

The integer length s(H)−5 is at least p^{a+1}, because the scaled proper-M row alone gives s(H)≥p^a(p+2). Consecutive A coefficients differ by 1 or 2. A one-gap joins directly. For a two-gap t,t+2, t−1∈A: the only holes are 2 and p and they are not distance 2 apart. Use the four offsets

    t p^{a+1}, (t−1)p^{a+1}+H, t p^{a+1}+H, (t+2)p^{a+1}.

Their successive gaps are 8p^a, p^{a+1}, (p−8)p^a, each at most the centered interval length. Hence every translated interval joins. Their total span is [3,s(H)+H+p^{a+1}s(M)−3]=[3,s(Hp)−3]. Induction proves radius 3, and therefore 3-lattice completeness, for all a≥1.

The remaining upper-end values of p≤s are not fresh odd primes: p=s−3 and s−1 are even; p=s is a multiple of 3; p=s−4 is excluded above. Together with the director's separate radius-3 fold for p≤s−5, this proves the proposed recovery for every fresh prime p≤3m−6 and every positive exponent. The proof is conditional on the actual radius-3 precursor and does not assert one exists at arbitrary parameters.

## Checks and scope

`d2_radius3_endpoint_control.py` verifies an actual endpoint M=315,p=307 with radius 3 for a=0,1,2. It also computes a **formal-only** model M=33,p=23 at the excluded p=s−4 endpoint: its stipulated old set gives eight holes and still has full 3-lattice coverage, but σ(33)≠2·33−6 and the stipulated old set is not its divisor-sum set. It is not a counterexample to the actual theorem. The director independently proved the generic range and the surviving endpoint; the induction above is an independent row-joining proof.

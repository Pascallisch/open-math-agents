# Two physical pair deletions at one actual excess

Nonexistence I, 7 December 2026. This uses the director's C-linear crossing theorem, independently checked in `linear-shift-crossing-audit-terra.md`; no fresh rank census was run. All E below are the actual σ(N)−2N, shared by the deletions.

Let N be odd strictly primitive abundant. A least odd weird N has this property: any nondeficient proper divisor of a weird N would be an abundant weird divisor (a semiperfect divisor lifts), contradicting minimality. For every pair of distinct full blocks T=p^a q^b||N, set M=N/T and g=gcd(σ(M),2M). The cited theorem gives, with K=16^6,

    T < K max((2M/g)^6,(2M/g)^4 E/g).

Substitution M=N/T and the monotonicity of positive powers give the equivalent explicit alternative

    T < max( (64 K N^6/g^6)^(1/7), (16 K E N^4/g^5)^(1/5) ).    (1)

The labels p<q are only labels on bases; neither their order nor order of the full powers enters (1). Also g|gcd(2N,E), as g divides σ(N) and 2N, and gcd(g,T)=1. These are exact physical normalizations for each deletion; g need not be the same for different pairs.

If M is nonsquare, σ(M) is even, so g≥2. Thus (1) implies the simultaneous, gcd-free bound

    T < max( (K N^6)^(1/7), (K E N^4/2)^(1/5) ).                 (2)

In particular, if N has at least three prime-power blocks of odd exponent, every two-block deletion leaves M nonsquare, so (2) holds for every pair at the same E. More generally it holds for each pair that leaves any odd-height block, without a hypothesis on gcd(N,E). This removes the stronger assumption gcd(N,E)=1 sometimes used to conclude g=2; even when g>2 the weaker fact g≥2 suffices, and gives an even stronger actual bound in (1). No lower bound on the number of odd-height blocks is asserted for general least odd weird N.

For two deletions i=1,2, if each T_i is at least its own first threshold in (1), then each independently requires

    E > g_i^5 T_i^5/(16 K N^4),

so E exceeds their maximum. One cannot add the two right sides just because the deletions are distinct: they constrain the same E. With g_i≥2 the corresponding common bound is E>2 max(T_1^5,T_2^5)/(K N^4). The largest pair product implies all other instances of (2) when all complements are nonsquare, regardless of which prime base carries which height. This observation alone gives no new rank bound or representation of E.

## Physical ordering control

N=3465=3²·5·7·11 has σ(N)=7488 and E=558. Its four maximal deletions have deficiencies 6,138,54,6 respectively, so it is strictly primitive abundant. Actual pair data include

    T=35, M=99, g=6;    T=45, M=77, g=2;
    T=55, M=63, g=2;    T=77, M=45, g=6.

Hence g is neither forced to increase nor decrease with T, even with a single physical N and true E. This integer is semiperfect, so it is a control on arithmetic implications of primitivity and common excess, not a counterexample inside the weird subclass.

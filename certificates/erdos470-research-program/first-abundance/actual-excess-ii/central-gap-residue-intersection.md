# Central-gap two-row repair as a residue intersection

Terra, 2026-12-07. The exact proper-core complement identity is inherited from `proper-core-two-row-central-gap.md`; this note changes coordinates and identifies a remaining physical intersection problem. No full-rank census or complete-row assumption is used.

Let odd N=p^a h be abundant, with a≥2, gcd(p,h)=1 and h deficient. Let s=σ(h)−h and E=s+t with 0<t<h−s. Let P be the proper-divisor subset-sum set of h, including 0. The exact deletion identity gives h−t=pD, where D=2(N/p)−σ(N/p); consequently t≡h mod p. Put

    I = [ceil(t/p), floor((s+t)/p)] ∩ Z,
    B = P ∩ I,
    C = { (c+t)/p : c ∈ P, c≡−t mod p }.

Every C element lies in I, because 0≤c≤s. The two physical rows hit the actual E if and only if B∩C is nonempty. One direction uses pb−t=c and the unit-row complement of c; the other follows by complementing the unit-row sum. Thus a least remaining abstract problem is to prove this intersection from the full actual hypotheses, including the exact divisor-sum equation, t≡h mod p, and any justified prime-deletion restrictions. It is not enough to prove merely that some residue appears in P: the matched quotient must itself be a physical P digit in the correct interval.

A sufficient rank-independent density test is

    |P ∩ I| + |{c∈P : c≡−t mod p}| > |I|.                   (1)

Indeed b↦pb−t bijects I to the possible c values in [0,s] of the desired residue, so B and C are subsets of I of the displayed sizes. This gives an actual-E representation with incomplete rows, and may be proved from any independent lower bounds on the two actual digit counts. Conversely, failure of (1) is inconclusive: the exact criterion is intersection, not the sum of cardinalities.

Concrete actual control N=945=3³·5·7: h=35, p=3, s=13, d=22, E=30, t=17; P={0,1,5,6,7,8,12,13}. Then I={6,7,8,9,10}, B={6,7,8}, C={6,8,10}; their sizes total 6>5. For b=8 and c=7, the distinct physical witness is 30=(1+5)+3(1+7). N is strictly primitive: its 3-, 5-, and 7-deletion deficiencies are 6,58,30. This has d>(p+1)/2 and a=3; it is not in the earlier rigid branch. The construction itself is an elementary control, not an odd weird candidate.

The same fixed h=35 shows why one cannot throw away actual arithmetic. It satisfies the necessary saturated-abundance inequality ps>h (39>35), but P+3P misses the formal central targets 14 and 17. These targets have t=1 and 4, contradicting t≡h≡2 mod3, so neither is an actual p-layer excess. The core is real; the target misses are formal and do not contradict the theorem above.

The density test is not necessary even at a genuine input: for N=1575, p=3, h=175, s=73, t=1, its interval I has 24 integers, |B|=7 and |C|=10, so (1) fails. Nevertheless B∩C={12,13}, giving the previously recorded true-excess witness at E=74. The least open point in this reduction is therefore a structural intersection proof, or an actual primitive countercontrol; the crude cardinality bound and the saturated-abundance inequality cannot by themselves provide either.

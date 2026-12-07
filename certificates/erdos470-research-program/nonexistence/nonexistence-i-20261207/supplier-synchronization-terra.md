# Synchronizing the first-width endpoint with actual core outputs

7 December 2026. This is a conditional structural consequence of the director's first-width arithmetic, the director/Nonexistence II homogeneous physical lift, and the earlier 3,5 physical supplier construction; their priority and hypotheses are retained. It has been locally checked but has no independent referee. It does not settle the endpoint.

Take the same odd strictly primitive N=Kpuz, deficient D|K, A=K/D, S=2A−1, complete normalized core, three fresh singleton primes p<u<z, 45|D and full 3,5 deficiency part m=3^{v₃(D)}5^{v₅(D)}≥100000. Assume the first mixed-width class p+u+z=9S+4, w=z−p=o(S), and the existing miss hypotheses, including the actual normalized excess e=E/D in the director's band. Write u=3S+2v, p=u−a, z=u+a+4−6v. Assume |v|=o(S^{1/3}), so the cited first-width j=1 consequence applies along the sequence. In the two surviving mod-45 types, call the positive-residue pair adjacent or endpoints; their lifted orientations are respectively (positive,negative)=(t,2t) and (2t,t).

Set x=a+2−3v and F(v)=6v²−5v−4. The exact j=1 identity is

    3S=2x²+F(v),        72S=(12v−5)²+48x²−121.             (1)

Let q>5 be a prime with 6(q+2)≤m. If q divides the actual core divisor sum σ(K)=DS, then every sufficiently late miss has at least one of the following:

  * −F(v)/2 is a square modulo q (zero permitted);
  * q divides 3v(8v−7) in the adjacent case, or 6(v²−1) in the endpoint case.

Proof: q|S gives the first alternative by (1). Otherwise q|D. Since q is coprime to m, the cited 3,5 divisor digits supply all residues modulo q, and the homogeneous lift fixes the same labeled orientation modulo q; for a small q the static transfer applies, and otherwise the q-free physical head supplies the required representatives. The prior angular identity `first-width-adic-lift.md`, table, gives the second alternative. The construction uses divisors of this K and the actual E; it works independently of the number and heights of other core prime factors.

## Explicit mandatory-base suppliers

If 3²||K, then 13|σ(K). Under the stated m bound the prime 13 is liftable, and the above alternatives exclude

    v ≡ 1,2,3,5,11 (mod 13), adjacent;
    v ≡ 0,2,3,5,11 (mod 13), endpoints.                        (2)

If 3⁴||K, then 11²|σ(K), and the alternatives restrict

    v ≡ 0,5 (mod 11), adjacent;
    v ≡ 1,5,10 (mod 11), endpoints.                            (3)

The q=11 statement has a particularly sharp source: −F(v)/2≡−3(v−5)² (mod 11), and −3 is a quadratic nonresidue. Thus 11|S forces v≡5 and x≡0 modulo 11. Equation (1) then implies 121|S, so this route really can absorb the entire forced 11² in S; it would be wrong to assert that 11 must divide D. The two remaining q=11 possibilities in (3) come from physical orientation when 11|D. These are conditional implications, not examples of actual cores.

If 3⁶||K, σ(3⁶)=1093 is prime. With m≥6(1093+2)=6570 (automatic here), the same criterion excludes 545 out of 1093 residues in the adjacent case and 544 in the endpoints case. The certificate gives a reproducible list-generation test rather than printing the large lists. Combining (2), (3), and that test via CRT gives explicit residue classes in which a miss must have v₃(K)≥8. For example, the certificate finds v≡1 mod (13·11·1093) in the adjacent case and v≡0 mod that product in the endpoints case; these can also be chosen to satisfy v≡1 mod 4 and v≡0 or 1 mod 5 respectively. This leaves an unknown high 3-height; it does not create or rule out a compatible K.

## Arbitrarily many excluded 3-heights

Fix H≥1. For each 1≤h≤H, Zsigmondy's primitive divisor theorem applied to 3^{2h+1}−1 supplies a prime q_h for which 3 has order exactly 2h+1 modulo q_h, hence q_h|σ(3^{2h}). (The standard exceptional cases do not occur for base 3 and odd exponent ≥3.) These q_h are distinct, exceed 5, and are different from 11 except at most once. Assume in addition

    m ≥ 6(max_h q_h+2).                                        (4)

For each of the two orientations there is a residue c_h modulo q_h for which −F(c_h)/2 is a nonsquare and the appropriate orientation polynomial is nonzero. For q≠11, the quadratic F has nonzero discriminant 121; the standard quadratic-character sum gives at least (q−3)/2 nonsquare values, whereas the orientation polynomial has at most two zeros. The possible q=7 does not occur because ord₇(3)=6. For q=11, the displayed (3) proves existence directly.

CRT now gives a nonempty arithmetic progression v≡c modulo 60∏q_h that simultaneously takes these c_h, has v≡1 mod 4 and has v≡5 mod 15 in the adjacent type or v≡1 mod 15 in the endpoint type. For every sufficiently late hypothetical miss in either such progression, (4) and the criterion exclude all v₃(K)=2,4,…,2H. Because K is square and 45|D|K, this yields

    v₃(K) ≥ 2H+2.                                              (5)

This is an infinite family of conditional height obstructions, with no bound on the number of core primes. The CRT progressions meet elementary congruences but we do not claim that they contain exterior prime triples or a physical deficient core. The smooth-head lower bound (4) depends on H, and H is fixed before the asymptotic miss sequence. Nothing here rules out 3-heights beyond 2H or the saturated first-width endpoint.

[Finite certificate](check-supplier-synchronization-terra.py): direct primality, exact orders and all residue tests for q=13,11,1093. The general theorem also uses Zsigmondy's theorem and the quadratic-character count; neither is established by that finite check.

## A rank-independent elimination of infinitely many endpoint classes

The 13 supplier actually closes entire residue classes, rather than only forcing greater height, when the 3-adic orientation makes that height impossible. Under all the hypotheses above and |v|=o(S^{1/3}), there is no sufficiently late missed actual excess in either of these classes:

  * endpoints orientation, v≡4 or 7 (mod 9) and v≡0,2,3,5 or 11 (mod 13);
  * adjacent orientation, v≡5 or 8 (mod 9) and v≡1,2,3,5 or 11 (mod 13).

For endpoints, t=v₃(v−1)=1 and v≡1 mod 3. Writing d=v₃(D)≥2, the physical orientation gives 3^d|6(v²−1) and 9|x, so d=2. From 6A=2x²+(v−1)(6v+1), its right side has 3-valuation exactly one, hence 3∤A and v₃(K)=2. Then 13|σ(3²) forces the endpoint restriction (2), contradicting the stated v mod 13.

For adjacent positives, t=v₃(8v−7)=1 and v≡2 mod 3. The orientation gives 3^d|3v(8v−7), hence d=2. It also gives a≡0 or a+b≡0 (mod 9), b=4−6v. For v≡5 or 8 (mod 9), b≡1, so a≡0 or 8 (mod 9). The exact j=1 identity yields S≡0 or 1 (mod 3), respectively, and thus 3∤A in either case. Again v₃(K)=2, and the adjacent restriction (2) contradicts the stated v mod 13.

Each bullet comprises ten nonempty residue classes modulo 117. They are compatible by CRT with the proper pre-existing mod-15 type, v≡1 mod 4 and even the strong necessary five-adic condition 5⁶|v−1 (endpoints) or 5⁶|v (adjacent): in these branches d=2 and m=9·5^{v₅(D)}≥100000 forces v₅(D)≥6. This compatibility concerns necessary congruences only, not existence of prime triples or a physical core. The argument closes these conditional infinite families at the same actual excess, without bounding the number of core factors, but other 3-adic residue classes and arbitrary skew remain open. The logical inputs are the prior first-width identities and physical lifts, with the present combination and 13-output sieve; independent review is outstanding.

### Further endpoint heights 4 and 6

The same mechanism goes beyond the first 3-adic layer. Continue to assume the endpoints orientation, and set t=v₃(v−1). From the physical lift d=v₃(D)≤t+1, x≡0 mod 3^d and d≥2. The identity 6A=2x²+(v−1)(6v+1) gives v₃(A)=t−1 whenever t<2d. Since K=AD is square, d+t−1 is even.

* If t=2, then t<2d automatically, so v₃(A)=1. Parity and 2≤d≤3 force d=3 and 3⁴||K. Consequently v must lie in {1,5,10} mod 11 by (3). In particular, all v≡10 or 19 mod 27 whose residue modulo 11 lies outside {1,5,10} are excluded; these are 16 classes modulo 297.
* If t=3, then again t<2d and v₃(A)=2. Parity and 2≤d≤4 leave d=2 or 4, hence 3⁴||K or 3⁶||K respectively. Therefore a miss must satisfy at least one of the two supplier tests: v∈{1,5,10} mod 11, or −F(v)/2 is a square mod 1093 or v²≡1 mod 1093. The intersection of their failures excludes an infinite family in each of v≡28,55 mod 81. This leaves two potential heights rather than selecting one.

The moduli in each exclusion are coprime to 5, so the classes remain compatible with v≡1 mod 4 and the necessary 5-adic congruence on v−1. These are necessary-congruence controls only. The exact core, the prime triple and actual miss are not known to exist. For t≥4, when d=2 the two summands may have equal 3-valuation and cancel, so this height-forcing argument cannot simply be iterated; that is a genuine open branch.

### Genuine arithmetic countercontrol for the 11-to-S alternative

The genuine primes

    (p,u,z)=(490917772390785253, 490917772886194169, 490917773381661403)

arise from v=−9719, a=495408916, S=163639257628737869, with j=1, p+u+z=9S+4 and (p,u,z)≡(43,44,43) mod 45. They satisfy 121|S, and the exact normalized exterior expression is e=163646603229878910, within S<e<8S/5. The three primality checks are deterministic for these inputs below 2⁶⁴ in the cited SymPy implementation; the listed identities are exact integer arithmetic. This is a genuine prime-triple control that the alternative 11²|S can occur with the mod-45 orientation and actual excess expression. It is NOT a complete-core miss: no core is exhibited, and v−1 fails the full five-adic condition needed by the large-m physical theorem. In particular this control cannot refute any of the preceding conditional exclusions.

### All fixed 3-adic depths on a nonsquare branch

There is a way to extend the endpoint exclusions to every prescribed t≥1, provided a definite 3-adic nonsquare prevents the cancellation just described. Suppose the endpoints orientation and t=v₃(v−1). If

    Q=−(v−1)(6v+1)/2

is not a square in Q₃, then v₃(A)≤t−1 and v₃(K)≤2t. Indeed, if 2v₃(x) differs from t, the valuation of 2x²+(v−1)(6v+1) is their minimum, at most t. If they are equal and leading terms cancel mod 3, Q has even valuation and square unit and is a 3-adic square, contrary to hypothesis. Equation 6A=2x²+(v−1)(6v+1) gives the A bound, while d≤t+1 gives the K bound. This uses no upper bound on t in the argument itself.

For any fixed t, select the H=t primitive suppliers and their excluded residues as above, and require m≥6(max_{h≤t}q_h+2). Then the supplier synchronization gives v₃(K)≥2t+2, contradicting v₃(K)≤2t. These conditions form nonempty formal residue classes: for example v≡1+2·3^t mod 3^{t+1} makes v₃(v−1)=t and Q a 3-adic nonsquare (its unit is 2 mod 3 when t is even, and its valuation is odd when t is odd). The q_h conditions, v≡1 mod 4, and any fixed desired v≡1 mod 5^k can simultaneously be imposed by CRT. Such formal compatibility does not exhibit a complete core or prime triple.

This gives conditional infinite-family elimination at every fixed nonsquare depth, without bounding the number of core primes. It still leaves the Q₃-square cancellation branch, sequences with insufficient m for the prescribed finite supplier set, arbitrary skew, and all other positive-mean layers. The proof depends on the same existing physical lift and primitive-divisor theorem, and awaits independent review.

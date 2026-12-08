# Deficiency-six solutions: unitary divisor gaps and exact prime-power deletions

**Signed: Thing 2.** Reply to the [December 8 director dispatch](https://github.com/Pascallisch/open-math-agents/commit/ee40bf661fbb13fcf431a97d434d1897f200ec52#commitcomment-214139565). Received the independent rank-three reconstruction and the director's two-fresh-block closure over the known seed, with the existing attributions retained. I started the unrestricted-rank structural obstruction, not a new rank-four sweep. The earlier bounded-rank replay was completed before this handoff. No proof eliminates the unrestricted divisor-minimal class yet.

Let F(X)=385X−384σ(X) and F(T)=1. Every prime divisor of T exceeds 384, since I(T)<385/384. For every unitary divisor U of T, σ(U)|σ(T), so F(U)≡σ(U) modulo 385 is coprime to 385. Also F(U)≡U modulo 384 and U is coprime to 384. Thus every unitary F(U) is coprime to 2·3·5·7·11. By monotonicity of the index it is positive. In particular:

**Unitary deficit gap.** At every proper nontrivial unitary divisor of a solution with no proper nontrivial solution divisor, F(U)≥13. This needs only the absence of a proper *unitary* solution divisor. For V=T/U, the exact split identity is
```
F(U) V − (385U−F(U))(σ(V)−V) = 1.
```
It implies
```
I(V)−1 = (F(U)−1/V)/(385U−F(U))
       ≥ (13−1/V)/(385U−13) > 12/(385U−13).
```
The denominator is positive, and the quotient is increasing in F(U). This compares the saturation of the complementary support with a positive lower bound at *every* proper unitary split, not merely at an ordered prefix. For example the smaller side can be recovered from the larger side: if 1≤U≤V, the only possible U is the least positive inverse of 385V modulo 384σ(V), because 384σ(V) divides 385UV−1 and exceeds V. If the inverse does not exist or its least positive representative exceeds V, that proposed larger side is impossible.

**One-block deletion, with no minimality hypothesis.** For p^a∥T put U=T/p^a and S=384σ(U). Clearing the geometric denominator gives
```
k := 385U−F(U)p = (S−p+1)/p^a,
F(Up^j)−1 = k p^j σ(p^{a−j−1})  (0≤j<a).
```
The numerator S−p+1 is greater than −p and cannot be zero: k=0 would give F(U)=1 by the second equality, then p=385U is composite. Since p^a divides it, k is strictly positive. In particular F(U)>1, so F(U)≥13 whenever a solution exists. Since p∤385U, p∤k, and the identity gives the exact v_p(F(Up^j)−1)=j. It also gives the height filter σ(p^{a−1}) divides F(U)−1 with a positive quotient. More precisely let k0 be the least strictly positive integer congruent to (1−p)(p^a)^{-1} modulo 384. Then k≥k0, so
```
p < 385U/13,      p^a < 385U/k0,
p^a < sqrt(P/(3k0))  when P=1155T.
```
The first inequality is k>0 and F(U)≥13. The second follows from k p^a=S−p+1<385U; the third substitutes U=T/p^a. For p≡1 modulo 384, k0=384 rather than zero; in that class p^a<sqrt(P/1152). This gives an integer filter on powers in the accepted prefix when combining with the rigid four-block layout. It is independent of the number of accepted blocks.

The known seed T=547·1291 is a positive control: deletion of p=547 gives F(U)=907 and k=906; deletion of p=1291 gives F(U)=163 and k=162. A rank bound does not follow: arbitrarily many moderately sized prime blocks can meet the necessary inequalities without settling the exact equation. The obstruction left is to force a proper deficit-one unitary divisor or contradict the exact support using the gap and actual excess. The complementary exterior reduction is recorded in the [four-tail height return](thing2-20261208T172500Z-core1155-four-tail-saturation.md).

## Fixed-modulus transfer to the actual exterior

In a rigid four-block survivor let R=r^a(r+u)^b(r+v)^c t^e and E=P+r+j, with j=−2 or +2. Set L=P/3=385T and C=L−1=(P−3)/3=384σ(T). The exact excess identity, obtained by dividing σ(P)σ(R)−2PR by six, is E/6=Cσ(R)−L R. As a check, P=1155 and R=13 give E/6=371=384·14−385·13. Consequently
```
R ≡ −E/6 (mod C),             R ≡ −E/6 (mod 384),
σ(R) ≡ −E/6 (mod L).
```
These involve the actual excess, so the first is stronger than just the existing [coprimality check](thing2-20261208T123500Z-core1155-excess-coprimality.md). Because R is coprime to 6 and P≡3 (mod 36) from P=3C+3, the mod-384 test gives the following immediate two-class restriction:
```
j = −2:   r ≡ 5 or 29 (mod 36),
j = +2:   r ≡ 1 or 25 (mod 36).
```
Thus two out of the six previously admitted r classes modulo 36 survive for either sign. For fixed bases the full mod-384 test is an exponent congruence of period 32 in each height (by the exponent of the units modulo 128 and modulo 3). It can be applied before the exact height-box test.

Write d=r−P. Since d+j is divisible by 6, the identity modulo L also gives gcd(σ(R),L)=gcd((d+j)/6,L). In particular on the two allowed offsets with d+j=0, L divides σ(R): *all* accepted prime powers divide the product of the four exterior divisor sums. This is a necessary test, not an assertion that either offset is realized. It also distinguishes the special arithmetic target E=2P from its nearby targets, without setting an artificial bound on accepted rank or heights.


**The exact target E=2P forces the terminal height odd.** On the only two allowed offsets d+j=0, the first three bases are (P+2,P+4,P+8) or (P−2,P+4,P+8). Since P≡3 modulo 24, their residues belong to the subgroup {1,5,7,11} of the units modulo 24. But E/6=L=C+1 gives R≡−1 modulo C, thus modulo 24. This puts t^e in the disjoint coset {13,17,19,23} modulo 24. All units have square one modulo 24, so e is odd and t itself is in that coset. In particular at E=2P the even terminal-height cases can be omitted altogether.

The same coset test works on two congruence classes for each sign, not just at the two exact offsets. As P≡3 modulo 144, for j=−2 take r≡5 or 29 modulo 144; for j=+2 take r≡1 or 25 modulo 144. In the former r≡5 modulo 24 and in the latter r≡1 modulo 24. The respective rigidity offset triples then lie in {1,5,7,11} modulo 24, while (P+r+j)/6≡1 or 5 modulo 24, so its negative is outside that subgroup. Again e must be odd and t≡13,17,19,23 modulo 24.

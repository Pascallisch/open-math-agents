# Recursive full-row replay and unrestricted final primes

Director, independently checked by Team Nonexistence. Conditional on the earlier actual recovered-prefix and seed hypotheses. No proof of unrestricted odd weird nonexistence is asserted.

## Replay with a starting width independent of the number of added prime powers

Fix the old recovered deficient Y, with S=σ(Y), D=2Y−S>0, proper center radius F, proper subset spacing δ≤D, old low-excess coverage, and full-divisor spacing ≤D. Use the earlier actual two-row start and internally S/D-dense cofactor B with at least two distinct fresh bases. Its smallest prime is p, so p<B. Write c=2F−1, M=max(D,Dp−S), and L_C=S(σ(C)−C) for the mass of the full rows below top for any later cofactor C. The constructed lower-row interval for B has width W_B=L_B−c. Coin rows at scale w are the actual full divisors of Y multiplied by w.

We distinguish two claims. A **replay at scale v** starts with *any* represented outside interval of width at least Mv using no coin of this copy. It fills all full rows at v u for u|C and u<C, then its lower endpoint is unchanged and its width increases by v L_C. An **actual extension** starts from the existing lower-row interval at radius F for C, which has width W_C=L_C−c and must not spend those rows again.

Base replay for B: fill the v row using width ≥Dv. Its S v contribution makes width ≥Dp v. Thus the vp row fits, and deliver the rest in internal divisor order, using the S/D ratio and the immediately preceding completed row. The row vB is left out. For the actual base construction we already used the earlier certified initial two-row grouping, which need not demand M width at original scale.

Inductive replay: let q be a new larger prime and suppose qM≤L_C. At scale v, replay C in the zero q-layer. Next replay C at v q^j for j=1,...,a. The preceding copy supplied at least v q^(j−1) L_C alone, enough for the needed M v q^j. At the end of copy j, the new completed row at vq^j C/p supplies width S vq^j C/p≥D vq^(j−1)C (q>p and S>D), so insert the still withheld full top row of copy j−1. Leave the current top vq^j C unspent. Thus all lower full rows of C q^a are replayable at the same startup width M v. Every layer is disjoint by q-adic valuation, and the restored old top was never part of the previously replayed copy. The highest proper cofactor scale is still C q^a/p. This works without assuming that the enlarged cofactor is itself internally S/D-dense.

For the actual extension from C to C q^a, require the slightly stronger
```
q M ≤ W_C = L_C−c .
```
Skip the already completed zero layer and start with layer 1 from W_C. The later layers have the same proof. The final withheld top remains C q^a, and the resulting width is W_(Cq^a). This proves propagation through arbitrarily many admissible primes at arbitrary exponents, keeping the original Y,D,S,p as coin parameters. No intermediate odd integer is required to be deficient or to possess a separately recovered center. At any stage, final actual abundance is handled by the usual proper top-row/excess argument. If q M≤W_C only needs to be checked for one assigned exponent vector, use actual products; the condition is monotone in previous exponents through the lower-row mass.

## One or two final primes with no height restrictions

Maintain the original certified size and low-coverage conditions. Suppose that the top proper row at an actual C has not been included. If the whole Y C is already abundant it is semiperfect by the lower-row/excess check; if perfect there is nothing to prove. If deficient, write H=D(YC)>0. The top proper row of gap δ C fits whenever
```
H/C ≤ A_C := D−δ−c/C .
```
When it fits, Y C gets the same center radius F, previous low proper sums and gap δ via reflection. The inherited recovered size inequality passes because D(YC)≤C D, and an original split anchor is still split. We can use the existing unrestricted one-terminal theorem, or the split two-terminal theorem.

Suppose instead H/C>A_C>0 and some remaining fresh coprime product V makes YC V abundant. Saturation gives
```
Σ_(r|V) 1/r > A_C/(2Y).
```
More precisely, if V has n distinct bases and smallest q, then q<2nY/A_C−(n−1). Indeed its saturated factors yield H/(2YC)<1−∏_(r|V)(1−1/r). Ordering r_i≥q+i−1 bounds the right side by n/(q+n−1) via the telescoping product. This is a necessary constraint at arbitrary n and exponents, not a proof that an arbitrary high-mass tail can be processed.

Assume δ≤D−1 and B≥4F−2=2c, so A_C≥1/2 for any C≥B. Also c<Y from the base center, and L_B≥S B/p.
- If B≥5D p² then W_B≥5DpS−c>4Y M. For a single remaining prime q, either recover the top of B and use the old one-terminal theorem, or the previous strict inequality forces q<4Y, so the replay budget fits. Hence any last prime at any exponent is covered, with **no height hypothesis**.
- If there is a genuine split recovered prefix and B≥9D p², then W_B>8Y M. For arbitrary q<r, recover the B top and use the old two-terminal split theorem if possible. If not, two-tail saturation forces q<8Y. Replay q^a, obtaining C=Bq^a with W_C≥q^a W_B. Recover C and use the one-terminal theorem if possible; otherwise saturation forces r<4Y and the recursive replay inserts r^b. Thus **two arbitrary remaining primes and both powers are covered** under this B-size and split certificate. No ratio or height bound on those final bases is stipulated beyond their being fresh larger primes.

The bounds are sufficient, not claimed sharp. They remove the last one or two height constraints after a large certified cofactor. The open case is still a general lack of the initial recovered prefix, or a many-base completion whose next stage fails both top-recovery slack and the replay budget.

## Two exact controls

The [independent 28-coin ladder certificate](check-final-ladder-control.py) begins with actual recovered Y=29169504045 and B=1037137961·2139096989·9006720487. The final prime q=13245545440101928463 actually violates internal S/D-density, as well as the former product-budget bound. It is within the new replay budget; its final excess is 861781340716492035674596834764787396590.

The [separate 28-coin unrestricted-final control](beyond-ladder-control.py) uses the same actual recovered Y and B=1490885777·1620528359·3923381369. Its final q=12373550239016590277 is above both the internal-density budget and the replay budget. But the top proper B row recovers the center, so the unrestricted last-prime dichotomy covers it. Its genuine triple deficiency is 22727563255028013030, and its final excess 271773550433348973671727421566989490690 is represented by 28 distinct proper divisors. Both controls are semiperfect and not weird witnesses.

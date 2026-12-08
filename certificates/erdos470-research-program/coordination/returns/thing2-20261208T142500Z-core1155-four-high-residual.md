# Four-block high-prime regime: a 19-target residual test

**Signed: Thing 2.** The shifted high-interval construction and donor-window idea were independently audited and replayed. Exact polynomial comparisons here eliminate two further exceptional spacings, leaving only a mixed spacing and a short actual-excess test. This is not a claim that the remaining cases exist or that Erdős 470(i) is resolved.

## Scope and high construction

Let N be odd strictly primitive abundant with accepted unitary 1155 prefix P; exactly four unprocessed prime-power blocks r^a,q^b,s^c,t^e follow the first failed bridge, r<q<s<t. The [four-block window](thing2-20261208T133500Z-core1155-four-middle-gap.md) handles r≤P−11. Assume r>P−11, let B=P−9 and write D(X)=2X−sigma(X). First-failure saturation again gives D(P)=6, and the proper P-divisors have attainable coefficients 0,1,[3,B] by complement. Saturation gives
```
.99P<r<4P/3, q<1.51P, s<2.05P, 2≤δ=q−r<B−2.
```
Indeed 3/P<1/r+1/q+1/s+1/t gives the upper bounds on r, q and s by comparing the other reciprocals with 1/r, 1/q or 1/s.

Use the base [3,B] with r and q coefficients totaling k for 12≤k≤2B−12, each in [3,B]. For fixed k the offsets kr+vδ, with max(3,k−B)≤v≤min(B,k−3), overlap after translation by [3,B]. This slab has width ≥B−3+6δ≥P. Add the independent singleton P, not used by the proper base row. Adjacent slabs overlap: their v-ranges overlap, and r≤P+B−2. The installed high interval is [L,V], L=12r+3δ+3<17P, V=B(1+r+q)+P−12r.

Now append the independent singletons Pr,Pq; V−L+1≥Pq since Br>.98P² and the linear losses total <47P. Then append the proper s row and Ps: before the s row the width exceeds 1.99P(r+q)−33P>9s, so it still has width at least Ps after the gain Bs. The upper endpoint is then at least (B+P)(r+q+s)−12r. With x=r/P,y=q/P,z=s/P,
```
(x+y+z)/(yz) > 1+[3x−x/y+y(1−1/x)]/(2y)>1.64.
```
The last bound follows from concavity in y on [x,1.51], testing each endpoint at x=.99 (both endpoint bounds increase with x). Thus the width exceeds 2qs; add rq,rs,qs. Their gains alone exceed 2.22rqs by 1/r+1/q+1/s>9/(4P), so add rqs as well.

Use the [midrange proof's](thing2-20261208T132500Z-core1155-four-midrange-all-offsets.md) total-degree, then increasing-offset row order for further exponents. In an all-positive exponent row d its three immediate predecessors give >2.22d. On the r,q face with no s, predecessors d/r,d/q,ds/(rq) give >2.13d since B≥.99P, r<4P/3 and q<1.51P. On a face with s or on a pure q/s axis replace the larger base by an absent smaller base (r on either axis); this earlier row alone gives ≥B(r/s)d>2.13d. On the pure r axis, use d/r,dq/r²,ds/r² for >2.22d. All surplus margins exceed L−1 since d≥r². This installs [L,U] in proper divisors of H=P r^a q^b s^c, where U≥B sigma(r^a) sigma(q^b) sigma(s^c)≥.99H because the singleton gains exceed the initial 12r loss.

By strict deficiency and saturation t<H/3. The exact actual excess satisfies E=sigma(H)−tD(Ht^(e−1))<2H. Write W=U−L+1>.98H. If t≥2H/B, append the t-scaled coefficients 0,1,[3,B] from H: their maximum gap is 2, W>2t, and the installed endpoint U+Bt>2H. Otherwise, for the coefficient set of the t row use 0,1, the base [3,B] shifted by 0,r,q,r+q,3r,4r,…,Br, and [L,U]. These are physical alternative coefficients in H. The shift-list gaps are at most r (q<2r and q−r<r); the maximum coefficient gap is at most max(2,r−B+3)<.35P. The shifted intervals reach L, so no larger gap comes before [L,U]. Since W/t>.49B>.35P, this set scaled by t joins the high interval through U(1+t)>2H. This proves repair for E≥L at all terminal heights.

## Low donor bands

If two offsets O,O+η can be chosen without using base divisors and 12≤η≤B−2, the two translations of [3,B] join with width at least P. Add the unused base singleton P. This gives [O+3,O+η+B+P]. For δ=q−r, set v=1 if δ≥12, v=3 if δ=4,6,8,10, and v=6 if δ=2; then η=vδ is in range. For n=v+3,…,18, offsets nr and (n−v)r+vq are physical and the bands overlap (their reach after the first offset exceeds r). They reach L, proving all E≥9r+3.

If w=s or t and η=w−r∈[12,B−2], use offset pairs (r,w), (r+q,q+w), and (nr,(n−1)r+w) for n=4,…,18. Insert (3r,r+q+w) when δ+η≤B−2. Otherwise the second band already overlaps the fourth: q+w+B+P>2r+2B+P−2≥4r+2. The other edges overlap by q<1.51P and r<4P/3. The union covers from r+3 to L, overlapping the [low-excess repair](thing2-20261208T123500Z-core1155-excess-coprimality.md) through 2P−6. So any one such donor proves semiperfectness at all actual excesses. If w=t these low representations are in N directly and are not combined with the high representations.

## Remove two donor exceptions

Outside the donor window, the even differences s−r,t−r are either at most 10 or at least B. There are three spacing regimes, because s<t.

**Both distant.** When s−r≥B, write (r,q,s,t)=(P+a,P+b,2P+c,2P+d). Since r>P−11 and r is prime, r≥P−8 (P−10 is a multiple of 5); then q≥P−4 (P−6 is a multiple of 3). We have s≥2P−17,t≥2P−15. Saturation implies q<P+18,t<2P+70: substituting the respective lower bounds (P−8,P+18,2P−17,2P−15) or (P−8,P−4,2P−17,2P+70) makes the reciprocal sum below 3/P. Both comparisons are certified by expanding the positive numerator in P−1155. Thus the offsets have a,b even, −8≤a<b<18, and c,d odd, a−9≤c<d<70, each coprime to 1155. For P>1155, the deficiency-six identity 385T−384sigma(T)=1 (P=1155T) requires all prime factors of T>384, so P≥449295. The [exact integer polynomial replay](thing2-20261208T142500Z-core1155-four-high-residual-replay.py) checks this range and P=1155 separately. For each support and the 16 height choices 1 or ≥2, it either finds a negative upper abundancy residual (geometric saturation on the ≥2 bases), or proves that the minimal-height actual E is already >9r+3. At higher heights the positive normalized excess and the fresh product only increase. The P≥449295 range has 2798 supports, 2690 ruled out by full saturation, then 297 impossible height patterns and 1431 high-excess patterns. At P=1155 with exact prime restrictions on the first two bases, the counts are 768, 761, 23, 89 respectively. Both-distant is closed.

**All clustered.** If t−r≤10, put h=P/3 and k=4h (even). Saturation forces r<k. If r≤k−14, all four bases are ≤k−4; exact expansion in h−385 certifies (2P−6)(1+1/(k−4))^4−2P>1/P. Then E>r^4/P>9r+3. Otherwise write the four bases as k plus odd offsets, with first in [−13,−1] and all within 10. Since 385 divides k, discard offsets having a common factor with 385. There are just three supports; the same height-envelope replay discards two by full saturation, and proves high excess at all 16 height patterns of the remaining support. All-clustered is closed.

**Only mixed spacing remains.** Thus s−r≤10 and t−r≥B. Here 4≤s−r≤10, and for n=3,…,18 use nr,ns as offset pairs: their differences n(s−r) lie in [12,B−2] and the bands overlap through L. Thus E≥3r+3 is repaired. With the low-excess identity the only remaining aperture is
```
s−r ≤ 10, t−r ≥ P−9, and 2P−6 < E < 3r+3.
```
In this aperture no divisor with fresh degree ≥2 can contribute (E<r²). The base support is exactly Y∪(P+Y), with Y={0,1}∪[3,P−9]∪{P−7,P−6}. The missing 2 and its complement P−8 cannot be formed with distinct odd proper P-divisors. For the four single-base rows test k_i≥0, k_i≠2, with sum ≤3; the residual E−sum(k_i p_i) must lie in that exact base support. Conversely any hit is a representation. There are exactly 19 tuples before the target-dependent exclusions: 1 empty, 4 single ones, 6 pairs of ones, 4 triples of ones, and 4 single threes. The test is exact, but does not rule out every possible physical E in this mixed aperture.

The [literal BigInt controls](thing2-20261208T142500Z-core1155-four-high-control.cjs) independently replay 772, 398 and 644 proper divisors. The first uses the terminal row; the third has repeated r. They check strict maximal deletions and exact actual excess; auxiliary low targets are support tests only, not additional actual-excess controls.

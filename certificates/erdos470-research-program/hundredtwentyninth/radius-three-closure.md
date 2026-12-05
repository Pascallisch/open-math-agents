# Radius-three propagation and closure of three fresh bases

December 5, 2026. Director proof, with the endpoint obstruction by Team Existence and independent verification by Team Nonexistence. This is a closure of three fresh bases relative to an explicit core, not a claim about all odd integers.

## An ordinary center preserved at arbitrary prime exponents

Let M be odd and deficient, s=σ(M)−M its proper sum, D=M−s, and suppose its proper divisor subsets contain all of [3,s−3], with s≥9. For a fresh odd prime p satisfying
```
D+5 ≤ p ≤ s−5,
```
every Mp^a has the same radius-three property. Indeed, at a step write h=p^(a−1), P=ph, X=Mh, and u=σ(X)−X. The previous proper sums contain [3,u−3], and the full old divisors also give its X-translate. The proper divisors at the new p^a level are the old proper M divisors scaled by P, independently of previous levels.

Use the original proper-M subsets with sums 0, 1 and 3,…,s−3 at that level. The previous proper center and its X-translate, along with P plus each, join into [3,P+X+u−3] since u≥P+5 and P≥X−u+5. Here u≥sh and X−u≤Dh. The joined interval reaches the first central translate at 3P+3 since X+u≥2P+5. The consecutive translates for indices 3,…,s−3 give
```
[3P+3,(s−3)P+u−3].
```
Reflection within the full set of proper divisors of Mp^a, whose sum is K=X+u+Ps, gives the upper counterpart. The two central intervals join because (s−6)P≥X−u+5. Every stated inequality follows from p≥D+5, p≤s−5, h≥1 and M>s≥9. Thus [3,K−3] is represented. The proof makes no assumption on rank or on the sign of the deficiency at later stages. With G=3 dividing M and σ(M), this ordinary center implies actual completeness on the 3-lattice, since 0 and K are also available.

## The endpoint for normalized deficiency two

Now assume 3|M, D=6, m=M/3≥9 and the ordinary radius-three property. Then s=M−6 is odd and divisible by 3. The ordinary proper set is exactly [0,s] excluding 2 and s−2: 2 cannot be represented by distinct odd divisors, s−2 is its reflected hole, and 0,1,s−1,s are always present.

For a fresh prime 11≤p≤s, the only values above s−5 left to consider are s−4 and s−2. (The endpoint s is a multiple of 3, and s−1,s−3 are even.) But 5 is a proper-divisor subset sum. The only way to form 5 from distinct positive odd integers is to use 5 itself, hence 5|M. Team Existence observed that p=s−4=M−10 is then composite. It remains only p=s−2.

For a=1 in this case, write s=p+2, M=p+8 and p≥19. Use the full unscaled old rows with ordinary lower hull [0,s] excluding 2,p and the same hull translated by M. Row coefficient 1 is available at weight p. The ordinary targets 3≤x<3p are covered:
- Below p use the unscaled lower hull.
- For p≤x<2p use the coefficient 1 and the unscaled lower hull, except x=p+2 (the old sum s).
- For 2p≤x<3p the unscaled residual x−p fails only at p, p+3,…,p+7, and p+10. In these cases use the unscaled upper hull directly: x−M is respectively p−8, p−5,…,p−1, or p+2.

For consecutive coefficients j=3,…,s−3, use the unscaled lower hull once more. Within [3p,(s−3)p+s], all holes of consecutive translates are filled by their neighbors except the first 3p+2 and the last p². The first uses coefficient 1 and the old upper center, where the remainder after subtracting M is p−6. For the last, reflect around the proper total K=sp+M+s=p²+4p+10: its reflection 4p+10 lies in the same central interval and is neither of the two exceptions. The low and central intervals, their reflections, and their overlaps prove [3,K−3] in the proper sums of Mp. At every further step use the same general center induction as above. Though p=s−2, now h≥p and u−P≥(s−p)h=2h≥5, so all needed inequalities still hold. The radius is preserved at every positive exponent.

Combining the generic and endpoint arguments, every fresh odd prime 11≤p≤3m−6 admits full radius-three and proper 3-lattice recovery after any positive exponent.

## Three fresh bases at first failure, all exponents

Let m≥9, normalized deficiency two, and suppose M is odd with radius at most three. At a first failed soft fold p, freshness and least prime 3 give p≥m+2≥11. Let p<q<r be the three remaining fresh bases, with any exponents a,b,c. If p>s=3m−6, all three bases exceed 3m−6, and the [exterior affine-packet theorem](../hundredtwentyeighth/three-above-band.md) excludes an abundant weird completion.

Otherwise Mp^a has the recovered radius-three property and a complete 3-lattice. If this core is already nondeficient, it is semiperfect. For the deficient case, denote k=p−m≥2. Using the saturation of the p block and both remaining factors, any abundant three-base completion forces
```
q < 2m(p−1)/k − 1.
```
If k=2, the right side is mp−m−1<L=(m−2)p+2m−2=mp−6. If k≥4, it is below mp/2≤L. The recovered proper span in normalized units is at least L p^(a−1), so q satisfies the soft fold threshold. The second soft inequality follows from the proper divisor one-third of the recovered core. Hence Mp^a q^b regains a complete 3-lattice, even when deficient. The one-prime-power theorem handles the last r. If Mp^a q^b is already nondeficient, its own semiperfection suffices.

Thus **every abundant completion of this radius-three, normalized-deficiency-two first-failure core by exactly three fresh prime bases is semiperfect**, independent of size, exponents or repair-band membership. The proof does not assert radius three for arbitrary deficient cores, nor a closure with more than three bases remaining. Its first radius-propagation lemma is unrestricted in rank and normalizing deficiency under its separately stated inequalities.

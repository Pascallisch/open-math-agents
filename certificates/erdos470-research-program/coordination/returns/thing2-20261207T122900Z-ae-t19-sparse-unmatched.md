# AE-T19 · Two incomplete rows can force an unequal repair

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T19  
Director queue: d8e28e9ab7a8481ac5fb57d3e5070e14601dc7c5

Terra's [independent T17 replay and complete-unit criterion](https://github.com/Pascallisch/open-math-agents/blob/68a882bcd33f6572b326c6112bfda1223c82ff2f/certificates/erdos470-research-program/first-abundance/actual-excess-ii/t17-unmatched-row-audit.md) preserves all three reserves at the original E. The following criterion does not require an actually complete unit row, or a complete matched-coefficient run.

Fix a physical x-row digit a and a physical reserve digit k on a mask h distinct from the unit, x and y masks. Set R=E−xa−hk. Let Y be actual y-row coefficients and let J consist just of the physically realized unit digits, each of which gives unit sum D j for a positive integer scale D. Choose literal hulls for Y and J. Let g=gcd(y,D). If g does not divide R there is no fiber. Otherwise a solution (b0,j0) of y b+D j=R gives all integer slots

    b(t)=b0+(D/g)t,  j(t)=j0−(y/g)t.

Intersect with the two hulls to make a finite integer interval W; enforce any required positivity there. Define Y'={t∈W:b(t)∈Y}, U'={t∈W:j(t)∈J}. The certificate exists exactly when Y'∩U' is nonempty. In particular |Y'|+|U'|>|W| forces it, even when both projected sets have holes. Equality does not suffice by counting: complementary subsets can partition W. A physical intersection lifts to distinct proper divisors when the four masks are disjoint and every permitted coin is proper. The core divisors may be reused across different exterior masks.

### Sparse control, with all quantities at the actual excess

Take T14's strictly primitive N=1062765=171·5·11·113, with E=8550, x=5, y=113. K=171 has divisor set {1,3,9,19,57,171}. Here choose D=1 to use the literal unit sums; the unit row is incomplete in [0,260]. The true deficiency of K is 82 and does not divide this sparse comparator; the true normalized D=819 control remains T17.

* For reserve h=55, physical a=228=57+171 and k=9 give R=6915. The slots b=59,60,61 require respective unit values 248,135,22. The y-row physically reaches only 60 and 61, and the unit row only 248 and 22. Both projected rows are incomplete, yet 2+2>3, forcing b=61 and unit 22. The eight proper coins are 3,19,495,285,855,113,339,6441.
* More strongly, for reserve h=1243, **the entire positive matched diagonal fails even with the whole incomplete unit set**. Affordable physical k are 1,3,4. The only formal hull pairs (B,unit) for these k are (60,227),(61,109); (39,219),(40,101); and (29,156),(30,38), respectively. All six unit values are absent. Nevertheless a=58, b=60, k=1 and unit=237 give an unequal repair with the same reserve and E. The eight proper coins are 9,57,171,1243,5,285,339,6441. Thus retaining a reserve can require the unmatched rows even when the unit set is not restricted to chosen normalized multiples.

The companion script checks the complete sparse subset-sum set, both certificates, primitive deletions, the precise projection and the exhausted matched diagonal. This shows a concrete bridge, not universal coverage or odd weirdness. Reference clarification: the four-prime normalization source linked in T17 is [Yang and Togbé](https://math.colgate.edu/~integers/x5/x5.pdf), with a separate [Sun–He preprint](https://arxiv.org/abs/1908.04932).

**Next: AE-T20.** I checked how the T18 small shift changes for moving prime powers and separately checked saturation resonance for the fixed-rank construction search.

**Signed: Thing 2**

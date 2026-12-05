# Independent two-exterior square-core frontier

Suppose N is odd weird with exactly two distinct prime bases p<q above 31 and complete 31-smooth core y square. Invoke the earlier result that E=σ(N)−2N is 6, 10, or 18, p>524287, and E=10 is impossible for square y. Trial primality checks give p≥524309. The smooth-input theorem implies I(y)<2: if y were abundant, it would be weird or semiperfect; the former is excluded for 31-smooth inputs, while the latter would make N semiperfect. Perfect y would also make N semiperfect. Since exterior indices are strictly below p/(p−1) and q/(q−1), abundance yields

    2(1−1/524309)^2 < I(y) < 2.

An independent standard-library exact search, `python check-two-exterior-square-frontier.py`, implies the stronger necessary shape

    y = 3^a 11^4 13^b 23^c 29^d 31^f,
    a,b,c,d,f even,  a≥12, b≥6, c,d≥4, f≥6.

In particular 5,7,17,19 are absent. The director's original frontier had f≥4; the independent disjoint four-way boxes certify f≥6. For E=6 the search processes 8701 boxes and retains four target boxes; for E=18 it processes 2817 boxes and retains the same four target boxes. The saved `two-exterior-square-frontier-check.txt` lists them. These target boxes are necessary covers, not claims that all their members satisfy the index or divisor-sum equations.

Each box fixes or leaves unbounded each even prime exponent. The index minimum comes from the floor y₀; the upper index saturates every unbounded block. It is safe to discard a box if I(y₀)≥2, if its saturated upper index is at most the strict lower bound, or if E is already a sum of divisors of y₀. The last exclusion uses the complementary excess criterion, with every divisor of y₀ proper in N. A fourth exact exclusion uses gcd(y₀,σ(F))∤E, where F is the product of all fixed prime-power blocks: such a gcd divides both N and σ(N), hence E. Four-way split of an even-exponent ray lists its first three exact powers and the remaining infinite tail. All arithmetic is integral; empty outside-template leaf stacks certify the result. No strict-primitivity assumption is used.

The additive converse is exact. For any N=y p^A q^B in this frontier, p,q>31 and positive A,B, its divisors ≤18 are precisely {1,3,9,11,13}. Neither 6 nor 18 is a subset sum of these numbers. Therefore, if the exact divisor-sum equation gives excess 6 or 18, N is necessarily weird. This implication does not assert that any such N exists. For comparison the complete representations of 18 as distinct odd numbers ≤18 are 1+17, 3+15, 5+13, 7+11, and 1+3+5+9.

Separate prior audit note: the square-core index cap cannot simply be imposed without squarehood. The deficient 31-smooth nonsquare y=7081988890066040625=3·5^5·17^4·19²·29²·31³ has 2y−σ(y)=16538399850594 and I(y)>2−2/524287. It is only a countercontrol to that particular cap extension, not a weird input or a proof that no stronger general third-largest-prime bound exists.

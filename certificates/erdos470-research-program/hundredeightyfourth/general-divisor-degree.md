# Fixed-offset divisor-degree obstruction at any rank

This is a conditional construction theorem, not a witness. It generalizes Claude Duet's three-prime construction and the subsequent director five-digit argument. The number of attached bases is arbitrary, their chosen exponents need not be equal, and the proof compares the actual core subset-sum digits rather than a surrogate function of abundancy.

## A degree theorem

Let odd C have σ(C)=2(C−m) for some m≥2. Let t_i be m distinct nonzero even integers and let p_i=C+t_i be prime. Let e_i≥1 be arbitrary fixed positive integers. Write N=C∏p_i^e_i, A=Σe_i, and form the integer polynomial

    E(X) = (2X−2m) ∏[1+(X+t_i)+⋯+(X+t_i)^e_i] − 2X∏(X+t_i)^e_i.

Set R=max(1,max|t_i|). For C>2R all bases are fresh: p_i>C/2 and p_i≠C. Consequently E(C)=σ(N)−2N. In what follows the offsets and exponents are fixed, and all size thresholds can depend on them.

Suppose E(X) has degree d≥1 and positive leading coefficient λ. Let n_j be the number of tuples (a_i) with 0≤a_i≤e_i and Σa_i=j. Let Y(C) denote the subset sums of all divisors of C. If no sum of n_d elements of Y(C)∩[0,λ] lies in [λ−2n_(d−1),λ], then N is weird for all C beyond the following explicit threshold. Entries in the sum may repeat because they are independent digits of different rows.

Write L=Σ_(i<d)|[X^i]E|. If λ−2n_(d−1)−1≥0, define

    U(X) = (λ−2n_(d−1)−1)(X+R)^d + 2X Σ_(j<d) n_j (X+R)^j,
    B = U(1)−(λ−1).

In this case take C>max(2R, L, 2^(d+1)(λ+L), L+dR(λ+1), L+B). If λ−2n_(d−1)−1<0 omit L+B.

**Proof.** Rows consist of each fixed tuple scale ∏p_i^a_i times all the divisors of C. They are disjoint, and each is assigned one subset-sum digit at most σ(C)<2C. For C>2R each row of degree ≥d+1 has minimum coin >C^(d+1)/2^(d+1)>E(C). This also excludes the full divisor N, since E has degree at most A−1 by the expansion below. For degree d, if the sum of digits were ≥λ+1, its contribution would exceed E by

    (λ+1)(C−R)^d ≥ (λ+1)C^d−dR(λ+1)C^(d−1)>E(C).

Every degree-d digit is nonnegative, hence each is at most λ. If their sum were ≤λ−2n_(d−1)−1, the entire representation would be bounded by U(C). The leading coefficient of U is λ−1 and all the remaining coefficients are nonnegative. Thus U(C)≤(λ−1)C^d+B C^(d−1)<E(C). A negative upper bound on a digit sum already rules out that case. Since C>L ensures positive excess, failure to represent E(C) certifies weirdness by complement in the proper divisors. This uses no assertion that every allowed digit sum lifts to an exact representation.

In particular, if S_λ(C)=Σ_(a|C, a≤λ)a and n_d S_λ(C)+2n_(d−1)<λ, the test fires. A core with all prime factors >λ has S_λ(C)=1, but roughness is not necessary.

## Two leading terms

Put u=#{i:e_i=1}, b_i=1_(e_i≥2), c_i=1_(e_i≥3). In the formal variable z=1/X expand

    log(I(N)/2) = log(1−mz) + Σ log(1+x_i+⋯+x_i^e_i),  x_i=z/(1+t_i z).

Here the formal abundancy expression uses the polynomial definition above, not an assumption that every X is an admissible core. Each geometric factor's log through degree three is

    x_i + (b_i−1/2)x_i² + (c_i−b_i+1/3)x_i³.

The linear term cancels. The coefficient of X^(A−1) in E is therefore

    ν = −2(Σ t_i + u + binom(m,2)).

If ν>0 use d=A−1, λ=ν, n_d=m and n_(d−1)=m−u+binom(m,2). If ν=0 and A≥3, the next coefficient is

    λ = 2[ Σ (t_i² + (1−2b_i)t_i + c_i − b_i) + (m−m³)/3 ].

If it is positive use d=A−2, n_d=m−u+binom(m,2) and n_(d−1)=Σc_i+(m−u)(m−1)+binom(m,3). The row counts come from removing one, two or three units from the coordinatewise maximum. The integer expansion replay uses no formal logarithms. If further leading coefficients vanish, the abstract degree theorem applies to the first nonzero term whenever its degree is at least one.

For any m≥2 and any exponent profile there are locally admissible tuples in the ν>0 branch. For example take t_i=−2Wi where W is a sufficiently large multiple of every odd prime through m+1. Then ν can exceed m+2(m−u+binom(m,2)). The prime forms and the rough-core condition avoid only the zero residue at primes ≤m+1, and collectively forbid at most m+1 residues at larger primes. This alone says nothing about attaining σ(C)=2C−2m. In fact if C≡2 mod3, some prime 2 mod3 occurs to odd exponent, hence 3|σ(C) and m≡2 mod3. Thus some ordinary prime-admissible tuples are impossible on the specified exact core. When m is even, σ(C)≡2 mod4 gives a unique odd exponent, with its base and exponent each 1 mod4, by factoring the geometric sum.

## Two concrete instances

1. At deficiency four, take C≥393, gcd(C,15)=1 and prime C−12,C+6. Both are fresh and the excess is 6C+308. The two-prime row is too large, and any degree-one digit with a divisor other than 1 contributes at least 7(C−12)>E. Even using both singleton rows and the entire unscaled core sum gives only 4C−10<E. This is a direct arithmetic witness implication. The tuple is allowed at 3 and 5 with the core coprimality requirement (both offsets 0 mod3, and C≡1 or 3 mod5); larger primes have still fewer banned residues than their size. The superficially smaller C−8,C+2 pair with the same 7-rough condition is impossible modulo three. Team Existence caught that obstruction. [Published scope of the deficiency-four core census](../literature/rational-shift-terminals.md).
2. At deficiency eight, take C≥5100 and C−12,C−6,C−2,C+10 prime. All singletons, on the ν=0 plane, give E=508C²−4138C+4840. The smallest cubic row (C−12)(C−6)(C−2) exceeds E, and 509(C−12)(C−6)>E. These inequalities hold throughout C≥5100 by direct polynomial comparison, so all degree-two digits are at most 508. If S_508(C)≤83, then the whole representation is bounded by 498(C−2)(C+10)+(2C−8)(4C−9)=506C²+3934C−9888<E. The tuple allows C≡1 mod3 and C≡3,4 mod5. No qualifying core is known.

The [independent integer replay](check-divisor-degree.py) checks 1,089 coefficient and row-count identities, the sharp two-base inequalities and both four-base examples. Team Nonexistence independently checked the general second-cancellation coefficient, row counts, asymptotic digit constraint, quartic example and modulo-three obstruction. Team Existence independently audited the operative C−12,C+6 pair and its local residues, and caught the fatal local obstruction for the earlier C−8,C+2 pair. The general degree argument, first-cancellation branch, and new witness targets are director deductions building on Duet's proof.

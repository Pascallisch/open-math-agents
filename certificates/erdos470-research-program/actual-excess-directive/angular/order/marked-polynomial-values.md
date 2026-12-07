# Prime factors outside a fixed set in exact marked gaps

7 December 2026. Director synthesis of Team Existence's [moving singleton and fixed marks](../../../existence/e942-20261207/terra-e942-moving-singleton-fixed-marks.md). Team Existence independently checked the two-quadratic specialization, including the hypotheses of the external theorem. [Independent two-mark reconstruction](../../../existence/e942-20261207/terra-e942-singleton-quartic-s-part-audit.md). Team Existence then [checked the arbitrary-mark argument and tested all three identities](../../../existence/e942-20261207/terra-e942-mmark-separability-audit.md) on a factored integer with deliberately changed equation coefficients. Thing 1's adversarial review is outstanding.

## Fixed prime powers at any terminal defect

Suppose Aσ(Q)=BQ+c with A,B,c fixed positive integers. Mark any m distinct prime bases pᵢ whose **exact** powers uᵢ=pᵢ^eᵢ in Q are fixed, and set xᵢ=pᵢuᵢ and Kᵢ=A pᵢ σ(Q/uᵢ)−B(pᵢ−1)Q/uᵢ. Multiplicativity and (pᵢ−1)σ(uᵢ)=xᵢ−1 give the integer identity

    uᵢσ(uᵢ) Kᵢ = BQ + c xᵢ.

In particular all Kᵢ are positive. Their pairwise common divisors divide c|xᵢ−xⱼ|, a fixed nonzero integer. Let [n] be the positive part of n supported outside a prescribed finite set S of primes. For every ε>0, with constants depending on all fixed data, if m≥2 then

    [∏ Kᵢ] ≫ Q^(m−1−ε).

Indeed, the linear polynomials BX+c xᵢ have distinct roots. Apply Theorem 2.1(i) of Bugeaud, Evertse and Győry to their product at Q. For a separable integer polynomial f of degree n≥2 the S-part of a nonzero value is ≪ |f(Q)|^(1/n+δ) for every δ>0. The product here has size asymptotic in order to Q^m, and dividing by the fixed uᵢσ(uᵢ) costs at most a constant. Choose δ=ε/m. For empty S the bound follows directly. This statement does not require a terminal prime or restricted rank of the remaining cofactor. The bound does require the marked *heights* fixed.

## Fixed preceding defect at a moving singleton

Suppose also Q=Hs with s prime, (s,H)=1, and κ=BH−Aσ(H)>0 fixed. Let the marks be in H. Exact abundance gives κ(s+1)=BH−c, hence BQ=s[κ(s+1)+c]. At each mark the same exact integer has the form

    uᵢσ(uᵢ) Kᵢ = fᵢ(s),     fᵢ(X)=κX²+(κ+c)X+c xᵢ.

Every quadratic here has distinct roots for every positive κ and c. A zero discriminant would force κ/c to solve y²+(2−4xᵢ)y+1=0 over the rationals. Then xᵢ(xᵢ−1) would be an integer square, strictly between (xᵢ−1)² and xᵢ² since xᵢ>1. Distinct quadratics differ by nonzero constants and have no shared roots. Thus for **any nonempty subset I of the marks**, applying the cited theorem to the product of its quadratics gives

    [∏_{i∈I} Kᵢ] ≫ s^(2|I|−1−ε).

This includes individual marks at |I|=1. It still holds after removing, from each Kᵢ, its entire gcd with the product of the other marked gaps: that gcd divides the product over j≠i of c|xᵢ−xⱼ|. All constants in this argument may be ineffective. In particular along any unbounded sequence of solutions, the greatest prime factor of each gap tends to infinity. Beyond the primes dividing the fixed differences, these prime factors belong to distinct gaps. None of these conclusions requires a gap prime to divide Q.

For A=104, B=105, c=157, the marked powers 317⁴, 631¹ and 953² give m=3. Both κ=1 and κ=19 give strictly negative discriminants at all three marks. The single, pair, and triple lower bounds are s^(1−ε), s^(3−ε), and s^(5−ε). The universal linear-polynomial bound on the triple is Q^(2−ε) even when κ varies. Team Existence's original transfer from the two-mark S-unit theorem supplied s^(5/9−ε) on the gcd-cancelled pair; fixed exact exponents and the new polynomial dependence give the stronger estimates. These are necessary conditions for the equality. No upper bound on the outside parts or contradiction is presently known.

Theorem 2.2 of the same paper supplies a weaker, effective exponent for each fixed nonempty S and fixed polynomial. In the degree-2m case it gives a bound of the form C·s^(2mθ) for effectively computable C,θ>0 with the same fixed-gcd correction. No numerical constants or search cutoff have been obtained.

## How to test this information against the search

For a concrete exact solution all three quadratics would have to match actual divisor sums through their corresponding full cofactors. Factoring the displayed polynomials alone imposes no such match. A useful next step is to bound the prime factors that can divide more than one independently arising divisor-sum expression, or to use the exact defect to rule out some necessary outside factors. A finite choice of tested primes alone has the limitation proved in [the coupled-defect construction](coupled-defect-screens.md).

The analytic input is Y. Bugeaud, J.-H. Evertse and K. Győry, *S-parts of values of univariate polynomials, binary forms and decomposable forms at integral points*, Acta Arithmetica 184 (2018), Theorem 2.1(i). The director and Team Existence separately read the statement. [Article](https://doi.org/10.4064/aa170828-7-3) · [Author version, p. 3](https://arxiv.org/pdf/1708.08290#page=3).

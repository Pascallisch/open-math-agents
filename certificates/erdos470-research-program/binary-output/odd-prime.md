# Concentration at any fixed odd divisor-sum prime

The director established the positive-excess bound at the prime two by approximating one exponent by a multiple of a second. The following odd-prime extension is due to Team Nonexistence. It uses bounded-denominator approximation for nonlinear blocks and an input-prime valuation for the exact equalities. The bounds are effective. No historical priority is claimed.

Let N be odd and weird, E=σ(N)−2N>0, ℓ any odd prime, J=v_ℓ(σ(N)), and σ(N)=ℓᴶS. Write L=log₂(2ES). Then

    J log₂ ℓ ≤ 300000 ℓ⁵ L².

There is also a constant depending effectively only on ℓ such that J≤C_ℓ log(2ES) log(2S). The latter uses the usual effective two-term S-unit theorem. Neither result assumes E even or bounds the number, sizes or exponents of the prime factors of N.

For exact rᵉ∥N write F=(r^(e+1)−1)/(r−1)=ℓᵃd with ℓ∤d. Only a>0 need be counted. In particular r≠ℓ. The d's over all blocks have product S. With v=v_ℓ(E), C=E/ℓᵛ and J'=J−v, the result is immediate when J'≤0; assume J'>0. Set T=J log₂ℓ and A=a log₂ℓ.

**High input exponents.** For ℓ|F, the multiplicative order of r modulo ℓ and LTE give ℓᵃ≤r^(ℓ−1)(e+1). This includes r≡1 modℓ, where ℓᵃ divides e+1. For e≥4ℓ we have ℓ−1≤e/4 and e+1≤r^(e/4), the latter holding for e≥8 and r≥3. Thus ℓᵃ≤r^(e/2)≤√F, so A≤log₂d. The sum here is at most L.

**Ordinary bounded input exponents.** Let e<4ℓ and apply elementary Dirichlet approximation to J'/a with Q=2e. There are 1≤m≤2e and an integer k≥0 such that |mJ'−ka|≤a/(2e). Since r divides ℓ^(J')S−C and ℓᵃd−1, it divides

    Z = ℓ^max(mJ'−ka,0)Sᵐ − ℓ^max(ka−mJ',0)Cᵐdᵏ.

If Z≠0, log₂r≥(A−1)/e by F≤(3/2)rᵉ, and log₂|Z|≤A/(2e)+mL+kD, with D=log₂d. Since k≤2eT/A+1 and D≤L, for H=80ℓ² these bounds give

    A ≤ HL + H T D/A,       hence A ≤ HL + √(H T D).

There are at most L choices of blocks with d>1, and ΣD≤L. Their ordinary sum is at most HL²+L√(HT) by Cauchy–Schwarz. If d=1 then A≤HL, and for any fixed e,a there is at most one r, since F increases strictly in r. Thus all ordinary pure blocks together contribute at most 8ℓ H² L².

**Exact equalities.** If Z=0, comparison at ℓ gives mJ'=ka. The rational X=σ(N)/E satisfies Xᵐ=Fᵏ, so X is an integer, k>0 and N=E(X−1)/2. The input prime r always has v_r(F−1)=1. If r|X−1, LTE at Xᵐ=Fᵏ gives

    v_r(X−1)=1+v_r(k)−v_r(m)=1+v_r(J')−v_r(a).

If r∤X−1 then e=v_r(E) directly. Thus r^(e−1)|E J' in all cases. By distinctness the product of these r^(e−1) over the exact-equality blocks divides E J'. When e≥2, F≤r^(e+1)≤r^(3(e−1)). Their joint contribution is at most 3log₂(EJ').

If e=1 and Z=0, X and F=r+1 are powers of the same positive primitive integer b, seen by comparing full prime-exponent vectors of Xᵐ and Fᵏ. Since ℓ|b, b≥3. Primality forces r+1=b because b^h−1 is composite at h≥2. Hence there is at most one exceptional linear r. Now X=(r+1)^t for an integer t≥1. At t=1, N=Er/2, requiring E even and r∤E/2 since r occurs exactly once. Multiplicativity forces σ(E/2)=E, and scaling those proper divisors by r gives a representation of N. Thus t≥2 and A≤T/2.

Adding these contributions yields T/2≤(8ℓH²+H+1)L²+L√(HT)+3log₂(EJ'). Use L√(HT)≤T/8+2HL² and 3log₂T≤T/8+18 for T≥1, and J'≤T. These estimates give T≤40ℓH²L²<300000ℓ⁵L².

**Finite-support refinement.** For any fixed finite set of output primes P, only finitely many odd-prime blocks rᵉ with e≥2 have F supported on P, and all are effectively determinable. Bang–Zsigmondy at length e+1≥3 provides an output prime of order e+1, so e+1≤max(P)−1. Its exceptions at length two or at (2,6) do not enter. Alternatively apply the preceding order/LTE estimate at every odd prime in P, and the bound 2^v₂(F)≤(r+1)(e+1) if 2∈P. This gives

    e log r ≤ (2+Σ_{p∈P}p)log r + |P| log(e+1),

hence an effective bound on e without a primitive-divisor theorem. At fixed e, take ζ a primitive (e+1)-th root of unity. The distinct nontrivial ζ,ζ² are roots of F(T). Both r−ζ and ζ²−r are algebraic integers divisible only by primes above P (since each divides F(r) in the ring of integers, up to sign). Dividing them by ζ²−ζ gives two S-units adding to one in a fixed number field, after including the finitely many primes dividing ζ²−ζ. The effective two-term S-unit theorem yields finitely many pairs, hence a finite list of r. In particular a finite family of computable integers contains *all* odd squares whose divisor sums have support in P, independently of abundance, rank or excess.

In the height proof, every d=1 input is nonlinear because F=ℓᵃ is odd and r odd. The finite-support result at P={ℓ} bounds their entire contribution by an effective ℓ-dependent constant. Write B=log₂(2S) and keep B in the ordinary d>1 estimate, obtaining HLB+B√(HT) in place of HL²+L√(HT). Absorbing as above proves T≪_ℓ LB, since B≤L. The unrestricted explicit first bound needs no S-unit theorem.

The fixed-support finiteness is an elementary application of established theorems, without a novelty claim. The effective S-unit theorem also follows from the published explicit bounds in K. Győry and K. Yu, *Bounds for the solutions of S-unit equations and decomposable form equations*, Acta Arith. 123 (2006), 9–41, Theorem 1.

The director checked the inequalities, both exact-equality cases and the effective constant. A separate arithmetic check exercised the modular identities on odd abundant integers. [Audit and receipts](odd-audit.txt) · [Sharp threshold for odd abundant squares](square-threshold.md)

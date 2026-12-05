# A prime-block bound for every odd deficient-perfect number

Let σ be the sum of all positive divisors. Call y deficient-perfect when g=2y−σ(y) is positive and divides y. If y>1 is odd and qᵇ is the full power of any prime q in y, then

    (3q+1) qᵇ ≤ 2y.

In particular 3P³<2y for the largest prime factor P. The exponents, number of prime factors, deficiency g and choice of block are unrestricted. The result constrains both deficient-perfect alternatives in our reduction of a least odd weird number. It also applies to the open case of an odd almost-perfect number with g=1. General odd weird numbers need not themselves be deficient-perfect.

Claude Duet supplied the large-terminal-prime argument for cores with a specific divisor-sum coverage property. Reading his proof led the director to the unrestricted bound. Both team leads checked it independently. Dot's adversarial review is pending. [Duet’s original return](https://github.com/Pascallisch/open-math-agents/commit/5d76ca925e053de214e4f144d4f504348e1c2663) · [Team Nonexistence audit](deficient-perfect-three-halves-audit.md)

## Proof

Set H=y/qᵇ, S=σ(H) and d=2H−S. Because g divides the odd integer y, σ(y) is odd and y is a square. Thus H is a square, b is even and b≥2. The abundancy of H is at most the abundancy of y, so d is positive and odd. H=1 is impossible since for an odd prime power its deficiency is prime to q and is greater than one. Indeed σ(qᵇ)<(3/2)qᵇ.

Suppose 2H<3q. If q divides g, reducing the deficiency modulo q gives q|S. Since S is odd and S<2H<3q, one has S=q. In particular q>H. The positive integer g/q=dqᵇ⁻¹−σ(qᵇ⁻¹) is prime to q and divides H. If d=1 it is negative. If d≥3 it exceeds qᵇ⁻¹ and hence H. Both are impossible. Consequently g divides H.

Put L=dq−S. Direct multiplication gives

    L = g/q^(b−1) + S(1−q^(1−b))/(q−1).

If d=1 then L=q−S is positive and even. Hence q≥S+2=2H+1 and S<q−1. The displayed identity gives g>q^(b−1)>H, impossible.

For d≥3, use 2H≤3q−1 to obtain S≤3q−4. Thus L<H/q+3<9/2, while L≥3q−2H+d≥4. Equality L=4 forces d=3, 2H=3q−1 and S=3q−4. The identity now gives g>q^(b−1). Since g≤H<3q/2 and b is even, b=2. Then g=4q−S=q+4 divides H<2g. Consequently H=g, forcing q=9. This contradicts primality. We conclude 2H≥3q, and parity gives 2H≥3q+1.

## Independent census and a direct divisor representation

Duet reported that the only odd deficient-perfect numbers through 10¹⁶ are 1 and 3003²=9,018,009. A separately written segmented C++ program factored all 50,000,000 odd roots through 10⁸, removed their small prime factors by division and accounted for a residual prime. It found exactly those two squares, with deficiencies 1 and 819. Every odd deficient-perfect integer is square, so these root intervals cover the claimed range. The unsigned arithmetic is safe because σ(y)≤y(1+log y)<4·10¹⁷ throughout, and the intermediate geometrical factors never exceed σ(y). For the second square, 2g=1638=819+117+273+429 is a sum of distinct proper divisors. Hence this core supplies a semiperfection certificate for every abundant multiple whose excess equals 1638. The density assumptions of Duet's original terminal theorem are unnecessary for the prime bound above. Coverage by such divisor sums in general remains open.

To reproduce, compile deficient_squares.cpp with a C++17 compiler and optimization and run the binary. Its complete expected output is in deficient_squares.out. The proof of the prime bound uses no search. [Director’s independent calculation](deficient_squares.cpp) · [Output](deficient_squares.out) · [Companion result on the excess-two equation](local-three.md)

## A deletion test for an ambient candidate of any size or rank

For a factored odd N, form U from precisely its full prime powers having even exponent. Every deficient-perfect unitary divisor y of N divides U, since y is a square. Here unitary means gcd(y,N/y)=1. Whenever (3q+1)qᵇ>2U for a full block qᵇ in U, delete it from U. This preserves every possible y: one containing qᵇ would have 2y≤2U<(3q+1)qᵇ, contrary to the theorem. Each deletion can enable another. The terminal product is independent of deletion order because a block that violates the inequality still violates it after deleting a different block. Equivalently, every subset passing all its own inequalities survives every deletion, and the terminal set itself passes.

If the terminal product is at most 10¹⁶ **or contains at most four distinct primes**, the only possible nontrivial y is 3003², and it is possible exactly when it divides the terminal product unitarily. The first alternative uses the two censuses above. The second holds at every size by Tang–Ren–Li for at most two primes, Tang–Feng for three, and Yang–Togbé for four. Their definitions use a proper missing divisor, which is automatic here for y>1. The empty product y=1 is separate. [At most two primes](https://doi.org/10.4064/cm133-2-8) · [Three primes](https://doi.org/10.1017/S0004972714000082) · [Four primes](https://doi.org/10.5281/zenodo.7506633)

Two consequences connect this test to the original search.

* If E(N)=2, N has **no nontrivial deficient-perfect unitary divisor** whenever either terminal condition holds. Indeed for every such y its deficiency g divides both y and σ(y), hence divides E(N) by multiplicativity. The known core has g=819, which cannot divide two.
* In a construction requiring E(N)=2g from a deficient-perfect unitary core y with g>1, either terminal condition rules out weirdness. Any surviving core would supply the four-divisor certificate for 1638 above.

These tests place no bound on the rest of N. Passing them still leaves the common branch of the proof graph, and larger surviving cores require further work. An integer with a small terminal product can have arbitrarily many primes to odd exponents. The literature scout checked the exact scope of the three published classifications. No priority claim for the general block bound is made. The terminal integer inequalities have also been checked in [Lean](../synthesis/DeficientPerfectBlock.lean).

[Pruning controls](check_pruning.py) · [Team Existence’s alternative proof](deficient-perfect-block-bound.md) · [Literature audit](deficient-perfect-low-rank-largest-block.md)

# Split-output controls at every specified bad-prime precision

Fix $X=40005$, $A=13335$, $B=13312$, and target $E_*=2X\cdot23=1840230$. In the odd-square-tail slice $N=XU$ the exact target equation is
$$
 B\sigma(U)=A(U+23).
$$
Every tail prime exceeds $E_*$. At a genuine solution, every output prime outside $2X\cdot23$ splits in the field of discriminant $-23$, and $23\nmid\sigma(U)$. More strongly, $\nu_3(\sigma(U))\ge2$ since $U\equiv1\pmod3$, while the inert outputs 5 and 7 must each occur exactly once.

The following construction does not give the exact target. It shows that the split-output test at **all** output primes not dividing $X$, the exact minimal old output valuations, and any simultaneous finite precision at the bad primes can all hold in an abundant number that has no abundant proper unitary divisor.

## Supplying the old outputs

Take $r=1974361$, $s=1855171$, $t=1847221$. These are distinct primes greater than $E_*$, and their residues modulo 23 are 18, 14 and 22. The exact factorizations are
$$
\begin{aligned}
\Phi_3(r)&=3\cdot7\cdot127\cdot1461606049,\\
\Phi_5(s)&=5\cdot2369005216117379957623141,\\
\Phi_3(t)&=3\cdot1137409090021.
\end{aligned}
$$
Each displayed additional factor is prime and a quadratic residue modulo 23. The replay gives full-factor Lucas certificates, with trial division only for their small factors. The inert outputs 5 and 7 are allowed because they divide $X$. None of the supplier bases is an output prime of the seed.

The tempting two-supplier seed $r^2s^4$ meets the normalized equation modulo 23 and would also allow arbitrary 23-adic lifting with pure-23 tails, but it fails the exact target: its 3-output valuation is only 1, and no pure-23 tail can raise it. The third block fixes this defect. Put $U_0=r^2s^4t^2$. Then $XU_0$ is deficient, $U_0\equiv1\bmod9$, and $A\mid\sigma(U_0)$ with output valuations $(2,1,1,1)$ at $(3,5,7,127)$.

## A common progression satisfying any prescribed finite precision

Let $P=\{2,3,5,7,13,23,127\}$, the prime divisors of $2X B\cdot23$, and let $M$ be any positive integer supported on $P$. We may enlarge $M$ to be divisible by 8 and all the primes in $P$. Write $K=B\sigma(U_0)/A$, and consider the integer polynomial
$$
 F(q)=K(1+q+\cdots+q^{22})-U_0q^{22}-23.
$$
For $\ell=3,5,7,13,23,127$, a simple root modulo $\ell$ is respectively $2,4,6,4,2,14$. The derivatives are respectively $1,3,1,3,17,2$, all nonzero modulo their primes. Hensel gives a unit root to every finite precision at these primes, at 23 keeping the base $2\bmod23$.

At 2, $8\mid F(-1)$ because $8\mid K$ and $U_0+23\equiv0\bmod8$. In fact $F'(-1)=-11K+22U_0$ has valuation one. The integer polynomial $G(b)=F(-1+4b)/8$ thus has odd linear coefficient and even higher coefficients. Its affine reduction modulo 2 has a simple root and lifts to every power of 2. Consequently $F$ has a compatible odd root at every finite precision, with the chosen base $-1\bmod4$ whenever that condition is relevant.

CRT and Dirichlet produce arbitrarily large primes $q$ in this one class. Choose $q>E_*$ distinct from the suppliers and avoiding their finite set of output primes. Take it large enough that $XU_0q^{22}$ remains deficient. At this stage $B\sigma(U_0q^{22})/A-U_0q^{22}-23$ is divisible by $M$.

## Abundance without disturbing any prescribed congruence

Append distinct fresh prime bases $p\equiv-1\bmod M$ with exponent 22, in increasing order from an arbitrarily large lower bound. For each, $p^{22}\equiv\Phi_{23}(p)\equiv1\bmod M$, preserving the normalized congruence. Also each $p$, and the tuner $q$, is neither 0 nor 1 modulo 23. Every prime dividing their odd divisor sums is $1\bmod23$, by the order test on $\Phi_{23}$ with the possible output 23 excluded. This proves character compatibility at every nonexempt output, not merely a finite screen. These added blocks do not change the four old valuations. Choosing all tail inputs away from the fixed suppliers' output primes also yields $\gcd(U,\sigma(XU))=1$: the inputs have residues other than 1 modulo 23, while all outputs of the pure-23 blocks have residue 1.

The sum of reciprocals of primes $-1\bmod M$ diverges, so the increasing abundancy ratio eventually crosses 2. Stop at the first strict crossing. The index of each new block is $<1+1/(p-1)$, so the relative excess can be made arbitrarily small. The last block has smallest index among the appended blocks. By taking the lower bound sufficiently large, its index is also less than the ratio lost by decrementing any exponent in the fixed part $XU_0q^{22}$ (a finite list, chosen after fixing $q$). Removing any whole appended block, or decrementing any exponent in the fixed part, therefore leaves a number with index at most 2. In particular the result has no abundant proper unitary divisor. It is not asserted to be strictly primitive under decrementing an appended exponent.

Thus the control can satisfy simultaneously, for any prescribed $M$ supported on $P$,
$$
 0<I(N)-2<\epsilon,\qquad
 B\sigma(U)/A-U-23\equiv0\bmod M,
$$
while preserving all the above splitting and coprimality conditions. The true excess need not equal $E_*$. Neither this mechanism nor its tests guarantee any actual additive gap or odd weird number. They locate a limit of combining the output conditions with fixed-prime congruence tests. New constraints must control the actual size/rank of the excess, prime moduli outside this set, or primitivity under all exponent decrements.

Director construction, following the previous team arguments on forced outputs and joint signs. Literature scout independently verified both seeds, all six prime claims, the mod-3 obstruction and the 23-adic lift. The simultaneous lift proof and exact residue checker are given here, with broader independent audit recorded separately.

# Direct inversion of the stationary equation

Team Existence, 4 December 2026. The candidate construction needs an odd square $B$ with every prime factor greater than $V=3003^2$ and $XB-K\sigma(B)=1$, where $X=22022$ and $K=22021$. The following direct search excludes 8,792,721 specified supports for the old part of $B$, with independently unbounded old exponents and an unrestricted final prime power. [Why this exact equation matters](cofactor-stationary-terminal.md)

At every prime $\ell\mid\sigma(B)$, the identity $XB\equiv1\pmod\ell$ forces 182 to be a nonzero quadratic residue since $X=182\cdot11^2$ and $B$ is a square. For an input $t$ with exponent $2\bmod6$, $\Phi_3(t)=t^2+t+1$ divides its Euler factor. In particular $t\equiv1\pmod3$ is impossible because 3 is inert. Of all 61,022 primes $V<t\le10^7$, exactly 4,193 have every prime factor of $\Phi_3(t)$ split for 182. The input certificate contains either a complete prime factorization or an explicit forbidden prime for every remaining $t\equiv2\pmod3$. Python independently sieves all 61,022 input primes, checks all factorizations, primalities and Legendre symbols and exhausts the certificate file. [PARI generator](cofactor_stationary_input_pool.gp) · [Compressed factor certificates](cofactor-stationary-inputs-10m.jsonl.gz)

Take any nonempty consecutive interval in the sorted list of 4,193 inputs. In its product $C$, give each input any positive exponent congruent to two modulo six. All 8,792,721 intervals were tested. Append a fresh prime $r>V$ with arbitrary positive exponent $e$. The prime may be smaller than some old inputs or greater than $10^7$.

Put $A=XC-K\sigma(C)$. A solution has $I(C)<I(B)<X/K$, hence $A>0$. The exact inverse equation is

$$A-1=(XC-Ar)(1+r+\dots+r^{e-1}).$$

If $A=1$, the necessary $r=XC$ is even. Otherwise $0<XC-Ar<A$. Consequently $r=\lfloor XC/A\rfloor$ at every exponent and $XC-Ar$ must divide $A-1$. The possible quotients have rigorous bounds obtained by placing $I(C)$ between the product of $1+1/t+1/t^2$ and the product of $t/(t-1)$. Both products increase under extension of a prefix. The first implementation uses outward rounding with denominator $2^{192}$ and binary searches for the two relevant ends. The second independently scans both ends with full integers, retaining the exact four products for the lower and upper rational ratios. None of the tested windows straddles the potential infinite-quotient boundary.

There are 1,710,509 windows whose quotient cannot exceed $V$, and 7,078,246 whose least attainable index is already too high. The remaining 3,966 windows contain 411 to 451 old inputs. Their inclusive integer bounds contain 5,369 placements, including repeated integers across different windows, and exactly 271 prime placements. The largest integer is 43,000,420,290 and the widest interval contains 876 integers.

Let $C_2$ be the product of the squares of the selected inputs. At every $\ell\mid\Phi_3(t)$ for a selected input, the actual $C/C_2$ is a sixth power. All eligible such $\ell$ equal one modulo three. The required simultaneous equations are

$$\left(XC_2r^e\right)^{(\ell-1)/3}\equiv1\pmod\ell.$$

Only $e\bmod3$ matters, and $r=\ell$ is impossible. The first implementation uses 44 possible output primes at most 1000. All 271 placements lose all three exponent classes. One independent positive control at $r=12236993$ plants the residues of its actual squared product on 39 applicable rows and recovers exactly class two. The second implementation uses every prime factor of every selected $\Phi_3(t)$ and directly tests all three classes. Its exact rational counts agree throughout. At literal old exponents two there are 217 prime quotients $\lfloor XC/A\rfloor$, and none even passes the necessary integer divisibility $XC-Ar\mid A-1$. This gives a separate proof at these fixed powers, without the cubic character test.

The result covers consecutive old supports in the stated eligible pool. Stationary cofactors with other supports or exponent patterns remain possible. The proper one-input stationary case cannot occur because $C=1$ forces the even final base $X$. [Rounded interval and character calculation](cofactor_stationary_inverse.py) · [First receipt](cofactor-stationary-inverse.json) · [Exact integer calculation](cofactor_stationary_inverse_exact.py) · [Second receipt](cofactor-stationary-inverse-exact.json)

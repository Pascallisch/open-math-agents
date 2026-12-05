# An all-exponents obstruction for prescribed cofactor kernels

For odd $t$ coprime to $1155$, the exact equation $64\sigma(t)=77t+1$ would give an odd weird integer $231t$ of excess six. Write $t=Kx^2$ with $K$ squarefree. Every odd prime $\ell\mid\sigma(t)$ is prime to $77Kx$, and $77Kx^2\equiv-1\pmod{\ell}$. Hence $-77K$ must be a nonzero square modulo every such $\ell$.

Fix any odd prime $L\mid77K$ and a prime $q$ satisfying
$$
  q\equiv 1\pmod L,\qquad q\equiv -1\pmod{4(77K/L)} .
$$
Suppose $q^a$ is the full block of $q$ in $t$. **Every odd prime $v\mid a+1$ must be a nonzero quadratic residue modulo $L$.** This holds with arbitrary cofactor rank and with no bound on $a$. Additional reduced congruence classes at primes outside $154K$ may be imposed independently.

To prove it, for each odd prime $v\mid a+1$, the odd integer $J=1+q+\cdots+q^{v-1}$ divides $\sigma(q^a)$ and hence $\sigma(t)$, by the geometric factorization. Therefore $J$ is coprime to $77K$ and the Jacobi symbol $(-77K/J)=1$ because every prime factor has symbol +1. Also $J\equiv 1\pmod4$ and $J\equiv 1\pmod{L'}$ for each prime $L'\mid77K$ other than $L$, by alternating signs. Quadratic reciprocity yields
$$
  1=\left(\frac{-77K}{J}\right)
   =\prod_{L'\mid77K}\left(\frac{J}{L'}\right)
   =\left(\frac{v}{L}\right).
$$
This individually excludes all inert prime divisors of $a+1$, even if the product of their symbols is positive. The zero case $v=L$ is also ruled out, since then $L\mid J\mid\sigma(t)$ contradicts the exact equation.

More generally choose a nonempty subset of the odd primes dividing $77K$ at which $q\equiv1$, with $q\equiv-1$ at the other factors and mod 4. Then the product of the symbols $(v/L')$ over the chosen subset must be +1 for every odd $v\mid a+1$. This includes Team Existence’s simultaneous conditions at 7 and 11. Taking $L=7$ proves that at such a prime base in the specified progression the odd prime factors of $a+1$ are all 1, 2 or 4 modulo 7. These are restrictions on each chosen base, and the Chinese remainder theorem and Dirichlet’s theorem supply infinitely many primes in the described reduced classes for any fixed $K$.

## Combination with the compulsory 3-output in the singleton case

When $K=r$ is prime, $r\nmid x$, earlier congruences give $r\equiv19\pmod{24}$ and $3\mid\sigma(t)$. The factor $r+1$ cannot supply the 3. Thus some $p^a\parallel t$ from $x$ has $p\equiv1\pmod3$ and $a\equiv2\pmod6$, because its exponent is even. Apply the preceding result with $L=7$, requiring $p\equiv1\pmod3$ as well. In this reduced progression $v=3$ is forbidden by $(3/7)=-1$. Consequently **a singleton-lane solution needs a base $p\equiv1\pmod3$ outside that excluded progression**. This rules out every square part supported on the prescribed progression together with any primes that are $2\pmod3$, independent of how many are used. Other progressions survive. For a fixed input prime in the first class at a fixed $L$, the permitted exponents have natural density zero among nonnegative integers. Indeed the odd primes with $(v/L)=-1$ have a divergent sum of reciprocals by the prime number theorem in arithmetic progressions. Avoiding finitely many such prime divisors of $a+1$ has density the product of $1-1/v$ for those primes. Letting the finite list grow gives an upper density of zero.

For $K=67$, $q=232891$ is prime, $q\equiv 1\pmod{21}$, and $q\equiv-1\pmod{2948}$; here $13\mid\Phi_3(q)$ and $(-5159/13)=-1$. The prime $8192491$ in the surviving residue class has $\Phi_3(q)=3\cdot1579\cdot4057\cdot3492397$, all split at $-5159$. This checks that the survivor is locally compatible. This is an exclusion on one input exponent, with no claim that an exact solution exists elsewhere. Team Existence proved the first cyclotomic obstruction for $v=3$ and provided exact contrasting kernel controls. The director generalized the factorwise argument to all odd $v\mid a+1$ and combined it with the necessary production of the factor 3. [Team Existence’s exact kernel controls](sparse-231-kernel-characters.md).

## The sharper three-output residue test

The same proof allows any nonzero residue $u=q\bmod L$. Replace $v$ by $1+u+\cdots+u^{v-1}$ in the last symbol. For $u\ne1$, it vanishes exactly when the order of $u$ is $v$. For $L=7$ and $v=3$, testing the six units shows only $u=-1$ can pass. The residues 2 and 4 give a forbidden factor 7 directly. The residues 1, 3 and 5 force a nonsplit prime factor.

In the singleton lane $K=r\equiv3\pmod4$, the factor $-77r\equiv1\pmod4$, so quadratic reciprocity has no sign even when the odd denominator is 3 modulo 4. In particular, in this lane it suffices to take $p\equiv-1\pmod{11r}$, without any condition mod 4. A prime with $p\equiv1\pmod3$ and $p\equiv-1\pmod{11r}$ can supply the mandatory factor 3 with even exponent only if $p\equiv-1\pmod7$. Team Existence independently checked the extension and gave the following full unit-residue table for $L=7$. The literature scout independently checked the scope and reciprocity argument.

| Residue of $q$ mod 7 | Allowed odd prime divisors $v$ of $a+1$ under this test |
| --- | --- |
| 1 | $v\equiv1,2,4\pmod7$ |
| 2 or 4 | $v\equiv1\pmod3$ |
| 3 or 5 | Every $v
e3$ |
| 6 | Every odd prime $v$ |

For the order-three case the geometric sum in the residue field is 0 when $v=3$ and is a nonsquare when $v\equiv2\pmod3$. In the order-six case the possible odd prime residues mod 6 are 1, 3 and 5. At either base 3 or 5 the resulting sums are a square, a nonsquare and a square, respectively. The small arithmetic controls, including the surviving prime from Team Existence, are independently replayed by [the checker](check.py).

# Power restrictions for Posca's deficiency-six core

8 December 2026. Posca derived the fixed congruence for this physical construction. The director used it to test the possible common powers of the entire fresh part. Team Existence independently recreated the base and divisor sum and obtained the same four exclusions. The rank and exponents of the fresh part and the height of the inherited prime are unrestricted. [Posca's P27 source](https://github.com/Pascallisch/open-math-agents/blob/183c69669c0ddae67e985db7711624ecc58d2d35/certificates/erdos470-ae-p1-posca/p27/README.md)

Suppose $P=Vx^bM$ has $\sigma(P)=2P-6$, with $b\ge1$, $\gcd(Vx,M)=1$, and the fixed factors

$$
V=3^2\cdot5\cdot7\cdot317^4\cdot967\cdot991\cdot997\cdot1033\cdot1051\cdot1087\cdot1951\cdot68311\cdot173592403,\qquad x=88494327859513.
$$

**The fresh part $M$ cannot be a square, cube, fifth power or 31st power.** In particular $M>1$ and the gcd of its prime exponents is coprime to $930=2\cdot3\cdot5\cdot31$.

Put $T=\sigma(V)$. Since $T\mid 2P-6$, at any odd prime $\ell\mid T$ other than 3 we have $x^bM\equiv3/V\pmod\ell$. If $M$ is a $k$th power and $k\mid\ell-1$, put $\chi(z)=z^{(\ell-1)/k}\bmod\ell$. Fermat's theorem requires $\chi(x)^b=\chi(3/V)$. The director's modular evaluations give the following constraints.

| $k$ | Modulus $\ell$ | $\chi(x)$ | $\chi(3/V)$ | Permitted $b\bmod k$ |
|---:|---:|---:|---:|:---|
| 2 | 31 | 1 | 30 | None |
| 3 | 499 | 1 | 139 | None |
| 5 | 2,961,121 | 1 | 317 | None |
| 31 | 311 | 169 | 89 | 3 |
| 31 | 2,961,121 | 1,951,614 | 247,917 | 30 |

The two required residues for $k=31$ are incompatible. The independent proof uses $\ell=8539$ for the cube. [Independent arithmetic and executable check](../existence/astra-20261208-971/terra-p27-perfect-power-audit.md)

For P28 write $M=p^a r$ with fresh distinct primes. The same congruence restricts the singleton $r$ before testing large candidate bases. Since $16\mid T$ and $V\equiv x\equiv1\bmod8$, every even $a$ forces $r\equiv3\bmod8$. Posca's separate modulo-three condition $r\equiv1\bmod3$ then gives **$r\equiv19\bmod24$**. For $3\mid a$, the cube character at 499 forces $r^{166}\equiv139\bmod499$. For $5\mid a$, the fifth-power character at 2,961,121 forces $r^{592224}\equiv317\bmod2961121$. These sieve the same candidates Posca owns. The exact deficiency-six equation and the exterior prime conditions still have to hold. [Earlier mixed construction](p28-mixed-uniform-bounds.md)

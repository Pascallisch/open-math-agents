# Local deficiency checks for an odd number equal to three times a square

Suppose a weird candidate $N=3z^2$ has the indicated exact 3- and 5-parts $H=3^a5^b$. In each row $a\equiv1\pmod4$ and $b$ is even. The seed and its divisor sum are coprime. The bounds apply at arbitrary total rank and with arbitrary positive even exterior exponents.

| $a$ | $b$ | Least deficiency passing the stated necessary tests | Required exterior prime count | Every counted prime exceeds |
|---:|---:|---:|---:|---:|
| 5 | 4 | 314 | 157 | 132364 |
| 9 | 2 | 274 | 137 | 423124 |
| 29 | 4 | 1594 | 797 | 37506501229908124 |
| 89 | 8 | 20506 | 10253 | 994395799899963933392063012864655745426825463524 |

Let $W$ be a whole-prime-power prefix obtained starting at $H$. The 3,5 proper-divisor fold joins every next prime at most $s(W)-45$ at a deficient prefix. All these prefixes have squarefree part three and $v_2(\sigma(W))=2$. Therefore $d=2W-\sigma(W)\equiv2\pmod8$. At any odd prime power $l^e\mid\sigma(H)$, the value $6d$ is a square residue since $6d\equiv12W=(6z_W)^2$, where $W=3z_W^2$. The exact positive fringe excesses 2 and 22 are ruled out by the same local tests at $d=-2,-22$; odd fringe excesses are parity-ineligible. Hence every joined prefix of a weird completion stays deficient. [Full 3,5 proof](three-five-full-fringe.md)

There is one additional necessary condition. If $I(H)(1+1/l+1/l^2)>2$, then a deficient $W$ cannot contain this exterior prime $l$ because its exponent would be at least two. Thus whenever $l\mid\sigma(H)$ also, we must have $l\nmid d$. This small-prime test was found independently by the literature scout and Team Existence.

The supplied program checks odd prime powers in $\sigma(H)$ with base below 1000. It finds the least passing positive $d_0$ by valuations and Euler's criterion, then independently enumerates squared residues modulo each selected prime power. The first unjoined prime exceeds $s(W)-45$, and the number $t$ of remaining primes satisfies
$$
 t>\frac{d(W-d-45)}{2W}\ge\frac{d_0(H-d_0-45)}{2H}.
$$
The first bound comes from the exterior reciprocal sum. For the second, $d/W\le110/675$ ensures the quadratic in $d$ increases up to the actual deficiency, and $W\ge H$. We take the next integer above the last rational. All counted primes exceed $s(H)-45$. The table does not assert that any of the local minima occurs as an actual deficiency. [Executable proof](kernel_three.py) · [Prime powers and exact outputs](kernel-three.txt)

The literature scout initiated the square-class argument. The director supplied the general signed-character extension and independently computed these local tables. The scout, Team Existence and director obtained the first row separately. [Arbitrary target and fixed-kernel theory](coprime-seed-characters.md)

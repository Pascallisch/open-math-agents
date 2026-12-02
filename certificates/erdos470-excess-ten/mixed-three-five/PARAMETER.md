# A divisor-sum gap in the two remaining ten-prime families

Let $X=25^a$ and $t=(5\sigma(m)-6m)/2$. The equation for excess ten gives
\[
3m+25=(5X-1)t,\qquad \sigma(m)=2Xt-10,\qquad n=X\big((5X-1)t-25\big).
\]
The integer $t$ is positive and odd since $5\sigma(m)-6m\equiv2\pmod4$.

| First three cofactor primes | Lower bound on $t$ for all $a$ | First power phase that attains this residue |
|---|---:|---:|
| $13,19,31$ | 1,248,973 | 6,465 |
| $13,19,43$ | 1,491,493 | 25,012 |

The last column refers to a modular condition. No prime completion has been found in either row. The table gives $5\sigma(m)-6m\ge2,497,946$ for every ten-prime solution.

Write $h$ for the product of the three listed primes, $s=\sigma(h)$, $r=7$ for the number of remaining primes, and $R=m/h$. For any $r\ge2$ factors $p_i=1+6u_i$ the constant and linear terms in $\sigma(R)=\prod(2+6u_i)$ and $2^{r-1}(R+1)$ coincide. At degree $j\ge2$ their coefficient difference is $2^r3^j(1-2^{j-1})$. Thus
\[
\sigma(R)\equiv2^{r-1}(R+1)\pmod {9\cdot2^r}.
\]
Substitute $\sigma(R)=(2Xt-10)/s$ and $R=((5X-1)t-25)/(3h)$. With $u=2^{r-1}s$ and $M=27\cdot2^r h s$, this gives
\[
[6Xh-u(5X-1)]t\equiv30h+u(3h-25)\pmod M.
\]

One computation runs over the periodic powers $X=25^a\bmod M$ and solves the linear congruence for $t$. Both moduli contain exactly one factor of 5. Thus the powers lie on a cycle beginning at $a=1$. The two cycles have lengths 36,864 and 161,280. The verifier takes the smallest positive residue across all acceptable phases. [Power-first verifier](parameter_floor.py) · [Transcript](parameter-floor.txt)

A separate computation visits $t$ in increasing order and solves for $X$. Since $m$ is odd and $2^{10}\mid\sigma(m)$, one has $t\equiv5\bmod8$. The first displayed identity gives $t\equiv1\bmod3$, hence $t\equiv13\bmod24$. Also $\gcd(t,M)=1$. Any common divisor of $t$ and $h$ must divide 25, whereas $5\nmid h$. A prime dividing $t$ and $s$ must divide 10, whereas $t$ is odd and $5\nmid t$ by the first identity and $5\nmid m$. The prime 3 is already excluded.

Put $C=6h-5u$ and $g=\gcd(C,M)$. For each eligible $t$, the independent verifier solves
\[
CtX\equiv30h+u(3h-25-t)\pmod M
\]
and tests the resulting residue against the complete set of powers of 25 modulo $M/g$. It recovered both first admissible parameters after checking 30,199 and 33,092 coprime integers respectively. [Parameter-first verifier](parameter_floor_reverse.py) · [Transcript](parameter-floor-reverse.txt)

The same coordinate also gives a bounded search across every even $k$. A cap $N$ on $n$ gives $t\le \lfloor(\lfloor N/X\rfloor+25)/(5X-1)\rfloor$. A short list in the prefix congruence determines $R$ and $\sigma(R)$ exactly, after which prime factors can be recovered from their divisors. Wider progressions can be subdivided by the next prime. [Bounded parameter program](parameter.py)

The independent parameter search has completed every exponent and every support size through $10^{32}$. [Completed independent search](parameter-32.txt)

# An odd resultant prevents exact affine-block cancellation

This argument uses only the exact divisor-sum identity and the parity of the marked affine forms. It applies at arbitrary complementary rank. In particular it removes the $J=0$ branch of Duet's paired deficiency-eight construction for all fixed odd affine slopes, not just the twin orientation. It is not a proof that the full deficient core is impossible.

## The general identity and obstruction

Fix any finite nonempty list of integer affine forms $f_i(x)=a_i x+b_i$ with positive odd slopes and all $b_i$ of the same parity, and fixed positive marked exponents $e_i$. At an integer $x$ assume the $f_i(x)$ are distinct odd primes and are the exact indicated blocks of

$$
C=U L(x),\qquad L(X)=\prod_i f_i(X)^{e_i},\qquad F(X)=\prod_i \big(1+f_i(X)+\cdots+f_i(X)^{e_i}\big).
$$

Write Δ=2C−σ$C$≠0. Require that no marked prime divides Δ, for instance that they all exceed $|\Delta|$. We place no restriction on the odd complement $U$ other than the exactness of the marked exponents.

Let $D=|\operatorname{Res}(L,F)|$. Both $L,F$ keep their full degree $n=\sum_i e_i$ modulo 2. Writing $m=X+b_1\pmod2$, they reduce to $m^n$ and $\prod_i(1+m+\cdots+m^{e_i})$. These are coprime over $\mathbb F_2$, since the latter has constant 1 in $m$. The Sylvester determinant is therefore odd. Its integral adjugate gives integer polynomials $P,Q$, each of degree <n, with

$$
L P-F Q=D.
$$

The reduced inverse $T=P/D$ of $L$ modulo $F$ is unique in degree <n. From $2U L(x)-\sigma(U)F(x)=\Delta$, the evaluated coprimality follows: any common divisor of $L(x),F(x)$ divides Δ, but every prime of $L(x)$ is a marked prime. Therefore there is an integer $J$ with

$$
2D U=\Delta P(x)+J F(x),\qquad D\sigma(U)=\Delta Q(x)+J L(x).
$$

If $4\mid\Delta$, then $JF(x)\equiv2\pmod4$, because $D,U$ are odd. **Consequently $J\ne0$ at every height**. If all marked exponents are even, $F(x)$ is odd and $J\equiv2\pmod4$; otherwise $F(x)\equiv2\pmod4$ and $J$ is odd. In particular the cases with at least two odd marked exponents cannot occur at this signed excess at all.

If Δ is odd, there is also a direct obstruction when all marked exponents equal an even $e\ge2$ and their number $s$ is a power of 2. In characteristic two $F=(1+m+\cdots+m^e)^s$ and $m^{s(e+1)}\equiv1\pmod F$, by raising the underlying identity to the $s$-th power. Thus $P\equiv m^s\pmod2$ as reduced polynomials, since $s<es\$ and $D$ is odd. At the actual odd primes $m(x)=1$, proving $P(x)$ odd and $J$ odd. Equality of marked exponents cannot be dropped in this particular reasoning. For example $(2,4)$ gives $P(x)\equiv0\pmod2$ at odd affine evaluations, as the control shows. This example does not exhibit a number with $J=0$.

## Uniform cofactor bounds and exact denominators

If |ΔP$x$|<F$x$, positivity of $U$ first implies $J\ge0$. In the divisible-by-four case with all marked exponents even, the parity result then gives $J\ge2$, so

$$
U>F(x)/(2D),\qquad C>L(x)F(x)/(2D)>L(x)^2/(2D).
$$

In the cases above with only $J\ge1$, require |ΔP$x$|<F$x$/2 to get $C>L(x)F(x)/(4D)$. For prescribed forms and exponents the quantitative thresholds follow from |P$x$|\le\|P\|_1 x^{n-1} at $x\ge1$, and $F(x)>L(x)\ge x^n\prod_i(a_i/2)^{e_i}$ at $x\ge\max_i 2|b_i|/a_i$ when the marked primes exist. Thus the threshold is effective at fixed Δ; it does not follow merely from $f_i(x)>|Δ|$ when the excess also grows with $x$. The coefficient criterion itself is valid without fixing Δ.

For marked shifts $f_i(X)=X+t_i$, let $A_j(z)=1+z+\cdots+z^{e_j}$. Multiplicativity of resultants and evaluation at −t_i give an explicit odd denominator

$$
D=\left|\prod_i\prod_j A_j(t_j-t_i)^{e_i}\right|.
$$

In particular, for two marked shifts $0,t$ and exponents $u,v$, $D=|A_v(t)^u A_u(-t)^v|$ at **every even $t$**. There is no power of two from the leading coefficient of an auxiliary modulus. The exact no-cancellation statement (not necessarily the size bound) remains valid for varying even $t$. The size bound must retain the coefficient criterion or a bound on it uniform in $t$. Earlier variable-gap estimates give useful stronger quantitative conditions in some growing-gap ranges and are not superseded. [Earlier small/growing-gap result](../hundredeightyseventh/variable-gap-inverse.md)

## Duet's exact paired construction and a separate modulo-3 check

For the shared core $C=B\prod p_i^{312}$ with $B=9\cdot313\cdot17047^4\cdot2159636974787^2$ and σ$C$=2C−8, the complement of two marked fresh primes is always odd, and the marked primes exceed 68. Hence the theorem applies to their two affine forms whenever both slopes are odd and the constants have matching parity. Its parity part is universal over that form family at Δ=8. It forces a positive index under the size criterion, not nonexistence of the core. [Original quotient](../hundredeightyfifth/marked-block-quotient.md) · [Duet's paired direction](../hundredninetyfirst/duet-output-reciprocity-review.md)

Team Existence found an independent modulo-3 check for $p=X,r=aX+t$, with $3\nmid a$ and the fixed exponent 312. The inverses really do reduce because the leading coefficients are units and $F_{312}(z)=1$ in $\mathbb F_3$ for $z=0,1,2$; thus the two roots of $L$ cannot be roots of $F$. For $J=0$, $U=4T(x)$ and $3\mid U$, so the value of $T$ must be zero. For $a\equiv1\pmod3$ all shifts are excluded. For $a\equiv2\pmod3$, the shifts $t\equiv0,2\pmod3$ are excluded; for $t\equiv1\pmod3$ the unit $x\equiv2\pmod3$ survives this test. This matters in particular for even slopes, where the odd-resultant proof does not apply. When $3\mid a$ there is a degree drop, so no assertion about direct reduction is made.

The director derived the direct Sylvester inverse and the parity obstruction. Team Nonexistence independently checked the exact identities and identified the essential distinction between odd and even values of $F(x)$, as well as the need for a quantitative size hypothesis. Team Existence independently derived its separate modulo-3 filter. The director replayed that filter with a different polynomial implementation and tested the general identities on exact divisor sums. [Replay](check-affine-inverse.py) · [Output](check-affine-inverse.out). No universal odd-weird-number exclusion is asserted.

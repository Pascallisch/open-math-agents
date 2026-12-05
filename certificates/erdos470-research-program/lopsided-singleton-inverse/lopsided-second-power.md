# A repeated second prime adds no minimal case when the first is singleton

Use the same strong-fringe lopsided hypotheses as the [singleton inverse](lopsided-singleton-inverse.md). Suppose $MPQ^b$ is abundant for some $b\ge2$. Then either $MPQ$ is already abundant, or $MPQ^2$ is semiperfect and all its higher $Q$ multiples are semiperfect. Thus a minimal abundant weird pair in this geometry cannot have first exponent one and second exponent greater than one. This does not exclude an already abundant weird singleton.

Let $X=MP$, $d=D(X)=210(t+1)>0$, and $T=2X-dQ$. Any abundant power requires $T>0$ by saturation. The actual singleton excess is $T-d$. If it vanishes, $XQ$ is perfect, hence semiperfect; if positive, it is the already classified singleton branch. Otherwise $T,d$ are multiples of 210, and $210\le T\le d-210$. The square excess satisfies the exact identities
$$
 E_2=T(Q+1)-d,\qquad \sigma(X)-E_2=(d-T)Q.
$$
Now $t<2L/s_W$, $F\le L/6$ and $Q/P>s_W/2$ give $d+F<Q$ with the stated large $s_W$. Thus
$$
 F+3Q<E_2<\sigma(X)-F.
$$
The proof of the five windows applies to full divisor sums of $X$ independent of the exponent of the new prime. The three numbers $E_2,E_2-Q,E_2-3Q$ all lie in that screened interval. If the square were weird, each would have to be in the five possible windows: the last two alternatives use the unused proper coins $Q$ and $3Q$ respectively. But then the two differences $Q/P$ and $3Q/P$ would both have to lie within less than one of $W$ or $2W$, the same contradiction as in the singleton proof. Hence $XQ^2$ is abundant semiperfect. The larger powers inherit semiperfection.

## Exact inverse endpoint and parity

In the singleton formula the quotient is automatically nonintegral for odd $P,W$: $S(P+1)-PW$ is odd, while $210(t+1)$ is even. Thus its floor plus one strictly enters the gap. Team Existence also gives an exact pre-primality parity test. Write $n=t+1$, and put $b_0=(L-1)(2L-K)\bmod n$ in the least nonnegative convention. The odd remainder of $(S(P+1)-PW)/105$ modulo $2n$ is $b_0$ when $b_0$ is odd and $n+b_0$ otherwise. The seed condition $\nu_2(E)=1$ requires this remainder to be $-n$ modulo 4. This is precisely the condition that the inverse $Q$ be odd, not an independent obstruction after primality. In particular the divisibility sieve in the singleton proof rejects an even inverse.

The director derived the minimal-abundant reduction, and Team Nonexistence independently audited the identities and all interval inequalities. Team Existence independently derived and scoped the inverse parity check. No higher first-exponent box is resolved here.

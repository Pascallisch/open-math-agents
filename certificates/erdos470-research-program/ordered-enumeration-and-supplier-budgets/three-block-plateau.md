# Three fresh blocks: exact inversion and the verified range through 503

Let $C$ be the coprime 61-square-base control in `abundance-control.py` and $T=C/s^2$ for any one of its listed bases $s$. Set $A=77T$, $B=64\sigma(T)$. This calculation finds no solution of
$$
 B\sigma(p^a q^b r^c)-A p^a q^b r^c=1
$$
where $p<q<r$ are odd primes outside the entire 61-base list and $1155$, $p\le503$, and $a,b,c\ge1$. There is no bound assumed on $q,r,a,b,c$. The restored-base case is different and is covered for weirdness in the previous record.

**Deficiency and first-prime screening.** Any proper prefix of a solution must have negative residual. Its extension at a fresh $r$ obeys $R_{j+1}=rR_j+B\sigma(W)$, with $B\sigma(W)>1$. A nonnegative partial residual therefore cannot lead to 1. Saturating the three blocks gives $A(1-1/p)^3<B$, hence $p<3A/(A-B)$. For $p/(p-1)$ saturation that remains deficient, use $A'=A(p-1),B'=Bp$. For a first saturation that crosses, enumerate the finite deficient powers of $p$ and use $A'=Ap^a,B'=B\sigma(p^a)$. Saturating $q,r$, and using $r\ge q+2$, gives $(A'-B')q^2-2B'q-A'<0$. Equality at a one- or two-prime saturation cannot occur since the greatest saturated prime divides the numerator of the saturated index and not its denominator or $A$.

**Plateau for two deficient saturations.** For the frozen ordered pair $p,q$, put $w=(p-1)(q-1)$ and $h=Aw-Bpq>0$. Let $X=Ap^a q^b$, $Y=B\sigma(p^a)\sigma(q^b)$, $G=X-Y$ and $\rho=X/G$. The diagonal and each coordinate increase towards $L=Aw/h$. Put $m=\lceil L\rceil-1$, and find $k\ge1$ with $\rho(k,k)\ge m$. In the northeast region $a,b\ge k$, one has $m\le\rho<m+1$. The exact identity
$$
 wG=h p^a q^b+B(p^{a+1}+q^{b+1}-1)
$$
gives $G>1$. A terminal singleton must have $r=\rho-1-1/G$, so the only integral option is $m-1$. For a repeated terminal block, the singleton prefix must still be deficient and saturation must cross. Thus $\rho-1<r<\rho$, forcing $r=m$. If $m$ is an admissible prime, equality $\rho(k,k)=m$ would give $m\mid A p^k q^k$, impossible. Hence there is a first $c_0$ such that the diagonal prefix with $r^{c_0}$ is nondeficient. By monotonicity and strict deficiency of proper prefixes, only $2\le c\le c_0$ need be tested. The endpoint $c_0$ is included. The two disjoint complementary edges fix one of the exponents at a value below $k$, and use the earlier two-block inversion. That earlier one-coordinate plateau has $G>1$ by its analogous identity $(p-1)G=h'p^a+B$ with $h'\ge1$.

**Crossing saturations.** If the singleton pair is deficient but both saturated together cross, a finite diagonal power pair is nondeficient. Again the only possibilities lie on two disjoint finite-width edges. If $p^2q$ is already nondeficient, simply fix $a=1$.

**Two remaining fixed bases.** After freezing a terminal block, rename the two bases $p<r$ and the rescaled coefficients $A,B$. With $w=(p-1)(r-1)$ and $C=Bpr-Aw$, expansion gives
$$
 (Cp^a-Br)(Cr^b-Bp)=w[Bpr+A(B-w)]=w(C+AB).
$$
Necessarily $C>0$ by saturation, so the constant is positive. Trial $p^a$ only through $[w(C+AB)+Br]/C$ suffices. Check divisibility and recover the other exact prime power. Every reported hit would also be checked against the original equality. All primality decisions use deterministic SymPy below $2^{64}$ and exact trial division otherwise.

**Replay.** `python -BI check-three-blocks.py --first-max 503 --verbose`. The director's run exhausted 482 first-prime cases, including one first-saturation crossing (omission 131, new 137). It checked 174,422 deficient singleton pairs among first saturations that stay deficient, 127,214 double-deficient saturated pairs, 47,208 crossing pairs, 9,849,169 integer divisibility trials, and 355,534 points on reduced one-coordinate edges. The greatest plateau start was 9 and the greatest terminal exponent bound 3. There was no equality. Team Existence audited and reran the separate specialized range $p\le79$, including the diagonal upper endpoint. For the 503 range, Team Existence independently reproduced the first- and middle-prime counts, isolated the unique first-saturation crossing, and checked strict plateau boundaries in a coverage-only replay. The integer divisor loop has one full production replay, not two. No conclusion follows for arbitrary deficient cores, larger first primes or more than three fresh blocks.

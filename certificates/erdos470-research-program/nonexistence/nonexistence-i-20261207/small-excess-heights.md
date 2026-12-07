# Exterior exponent bounds at small actual excess

Fix an integer $r\ge3$. Let $K$ be deficient with $D=2K-\sigma(K)>0$, $S=\sigma(K)/D$ an integer tending to infinity, and $T=\prod_{i=1}^r p_i^{v_i}$ coprime to $K$. Let $e=(\sigma(KT)-2KT)/D$. Suppose $p_i\sim rS$ for all $i$ and $0<e=o(S^2)$. Eventually, in order of increasing exponent, one has
\[
 v_j\le\sum_{i<j}v_i+r-j\qquad(1\le j\le r).
\]
In particular $\sum v_i\le (r-2)2^r+2$. At rank three the possible sorted triples are
\[
 (1,1,1),(1,1,2),(1,2,2),(1,2,3),(2,2,2),
 (2,2,3),(2,2,4),(2,3,3),(2,3,4),(2,3,5).
\]
With a complete normalized core, this applies to the director's proposed wide-support bound $0<e\ll_r S^2/w$ when $w\to\infty$ and $p_i\sim rS$. At that application all the surviving patterns must also satisfy the coprimality test below. This height argument itself uses arithmetic of the integer $S$ and the small positive actual excess.

## The unspecialized saturation gap

Write $P=\prod_i p_i$, $L=\prod_i(p_i-1)$. The positive integer $A=SP-(S+1)L$ satisfies the exact identity
\[
 A=\frac{eL}{T}+SP\left[1-\prod_i(1-p_i^{-v_i-1})\right]. \tag{1}
\]
Indeed $e=S\sigma(T)-(S+1)T$ and $\sigma(T)/T=(P/L)\prod_i(1-p_i^{-v_i-1})$.

We first show that $\min v_i\le r-1$ under the weaker assumption $0<e=o(S^{r(r-1)-1})$. Suppose every exponent is at least $r$ on an infinite sequence. Put $\mu=r^{-1}\sum p_i\sim rS$, and $n_r=\#\{i:v_i=r\}$. The first term of (1) is $o(1/\mu)$ since $T/L\gg_r\mu^{r(r-1)}$. Every exponent equal to $r$ contributes $(1+o(1))/r$ to the single terms in the bracket after multiplying by $SP$. Every larger exponent contributes $O_r(1/\mu)$, uniformly in its height. Intersections of two or more terms total $O_r(\mu^{-r-1})$. Thus $A=n_r/r+o(1)$, and since $A$ is a positive integer, eventually $A=1$ and $n_r=r$.

Now put $x_i=(p_i-\mu)/\mu$, $V=\sum x_i^2$. Here $\max|x_i|=o(1)$ and $\sum x_i=0$. Expanding the saturated product through its second reciprocal degree gives
\[
 \frac PL-1=\frac{r+V+o(V)}\mu
             +\frac{\binom{r+1}{2}+o(1)}{\mu^2}.
\]
The first-order expansion uses $\sum_i(1+x_i)^{-1}=r+V+O_r(V\max|x_i|)$; the degree-two term consists of squares and unordered pairs. As $S(P/L-1)=1+1/L$, it follows that
\[
 \frac{rS}{\mu}=1-\frac Vr-\frac{r+1}{2\mu}
                       +o(V+1/\mu). \tag{2}
\]
All heights now equal $r$, so (1) implies $SP\sum_i p_i^{-r-1}=1+o(1/\mu)$. Two Taylor expansions give
\[
 P/\mu^r=1-V/2+o(V),\qquad
 \mu^{r+1}\sum_i p_i^{-r-1}
        =r+\tfrac12(r+1)(r+2)V+o(V).
\]
Multiplication and substitution of (2) yield
\[
 0=-\frac{r+1}{2\mu}+\frac{r+2}{2}V+o(V+1/\mu).
\]
Absorbing the remainder first shows $V=O(1/\mu)$ and then $\mu V\to(r+1)/(r+2)$. On the other hand (2) gives
\[
 \mu V=\sum_i p_i-r^2 S-\binom{r+1}{2}+o(1).
\]
This is incompatible with convergence to a number strictly between zero and one because $S$ is an integer. This proves the first height bound.

## Freezing the previous heights

Suppose $s=j-1\ge1$ heights have been bounded. Freeze the $s$ smallest at the indicated values, of total $H$, and let $J$ be the remaining index set of size $R=r-s\ge1$. Write
\[
 U=\prod_{i\notin J}p_i^{v_i},\quad V_s=\sigma(U),\quad
 P_J=\prod_{i\in J}p_i,\quad L_J=\prod_{i\in J}(p_i-1),
 \quad T_J=T/U .
\]
Partial saturation gives another positive integer
\[
 \Delta=S V_sP_J-(S+1)U L_J
   =eL_J/T_J+SV_sP_J\left[1-\prod_{i\in J}(1-p_i^{-v_i-1})\right].
\]
If $v_j\ge H+R$, then $T_J/L_J\gg_r \mu^{R(H+R-1)}$. Since $H\ge s$, this exponent is at least $R(r-1)\ge2$, and the first term is $o(1)$. Also $V_s=(1+o(1))\mu^H$, uniformly over the finitely many frozen profiles. Upper-bound the bracket by the sum of its single terms. Its contribution is at most $R/r+o(1)$. Since $R<r$, this contradicts positive integrality. Induction proves the stated recurrence. Iterating the upper bound for the partial total yields $\sum_{j=1}^r2^{r-j}(r-j)=(r-2)2^r+2$.

## The coprime residual

In the complete normalized application $D\mid K$, hence $\gcd(T,D)=1$. From $e=S\sigma(T)-(S+1)T$,
\[
 \gcd(T,e)=1\quad\Longleftrightarrow\quad
 \gcd(T,S)=1\ \text{ and }\ p_j\nmid 1+(p_i-p_j)+\cdots+(p_i-p_j)^{v_i}
                  \quad (i\ne j).
\]
Here $p_i>S$ eventually, making $\gcd(T,S)=1$ automatic. At rank three only cross-orders $2,3,4,5,6$ are possible in this test: for large bases $p_j>6$, and any divisor of the geometric sum with $p_i\equiv1\bmod p_j$ would have to divide $v_i+1\le6$. With singleton exponents the cross-divisor condition is automatic because $p_i+1$ lies strictly between $p_j$ and $2p_j$ when $p_i>p_j$, or strictly below $p_j$ otherwise. With other heights the congruences restrict the offsets, but these ten profiles are necessary possibilities only.

The recurrence improves the [R216 bounded-ratio terminal estimate](../../twohundredsixteenth/clustered-exponent-profile.md) by one at each step under the additional normalized, balanced hypotheses and allows $e$ to grow. R216 already derives uniform finite height lists by successively saturating unfixed primes. The first-height equality exclusion uses the second-order nonintegral limit above. Neither existence of a qualifying weird number nor elimination of the ten residual profiles follows. Independent review is pending.

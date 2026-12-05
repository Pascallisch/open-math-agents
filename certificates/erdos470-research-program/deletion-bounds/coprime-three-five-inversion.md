# Exact positive deficiency minima on four coprime 3,5 cores

Team Existence, 5 December 2026. Team Nonexistence classified the final stalled prime on a deficient $3,5$ prefix. Its candidate at deficiency two is $W(W-2)$ when $W-2$ is prime. Its deficiency-one candidates include $W(W+2)$, with two further possibilities when the proper divisors miss 22. The literature scout supplied the kernel-three and square seed congruences. We inverted the actual divisor-sum equations on four fixed cores. All new prime bases and all positive even exponents range without a numerical ceiling. [Terminal classification](three-five-full-fringe.md) · [Scout’s coprime cores](coprime-seed-characters.md) · [Te Riele on hyperperfect numbers](https://ir.cwi.nl/pub/2569/2569D.pdf#page=1) · [Historical deficiency-two records](https://oeis.org/A191363/internal)

For each core $H$ and each number $r$ of further distinct primes, the table gives the **least strictly positive** $2W-\sigma(W)$ over all $W=HC$ with $C$ an odd square, $(C,H)=1$, and $\omega(C)=r$. All sixteen minima are attained uniquely. The support and true integer at each minimum are in the receipt.

| Exact 3,5 core $H$ | $r=1$ | $r=2$ | $r=3$ | $r=4$ |
|---|---:|---:|---:|---:|
| $3^5 5^4$ | 508,562 | 34,869,386 | 4,794,818,514 | 260,026,338,848,946 |
| $3^9 5^4$ | 31,602,842 | 14,477,998,394 | 28,078,841,722,938 | 3,199,454,194,149,594 |
| $3^{12}5^2$ | 92,741,213 | 1,621,392,449 | 8,302,361,958,441 | 14,525,063,059,168,953 |
| $3^4 5^2$ | 18,893 | 4,119,783 | 674,614,467 | 355,541,915,583 |

The three-input minimum on $H=3^9 5^4$ occurs at

$$W=3^9 5^4\,17^2\,311^2\,811^2=226168250732573416875.$$

Both $W-2$ and $W+2$ are prime. Each has a saved ECPP certificate checked by PARI. The actual deficiency is $d=28078841722938$, so the excess of $W(W-2)$ is exactly $2W-d(W-1)<0$. This gives the requested terminal prime in a genuine extremal construction and determines the sign of the complete product. [Two primality certificates](coprime-three-five-terminal-primes.gp.dat) · [Exact minimum and full arithmetic](coprime-three-five-inversion.json)

## The last prime at a true positive minimum

Write the equation as $X B-K\sigma(B)=s>0$ after dividing the original coefficients by their common factor. For the first two rows $X=H$ and $K=\sigma(H)/2$. For the two square rows $X=2H$ and $K=\sigma(H)$. Let $C$ be a specified cofactor with $d=XC-K\sigma(C)>0$. For a fresh prime $p$,

$$X C p^e-K\sigma(C)\sigma(p^e)=d+(dp-XC)(1+p+\cdots+p^{e-1}).$$

To have a smaller positive deficiency requires $0<XC-dp<d$, hence $p=\lfloor XC/d\rfloor$. If this is an eligible prime, its best even exponent is the largest one keeping the displayed value positive. On the increasing side the best prime is the first eligible prime above $XC/d$, and its best exponent is two. If the ordering of prior inputs imposes a larger lower bound, the same prime choice starts beyond that lower bound. Equality $dp=XC$ would force the fresh prime to divide $XC$. Thus at most two prime choices suffice to **construct the least positive terminal extension of each specified prefix**. The same argument works for unrestricted positive exponents with the corresponding least and largest allowed exponent.

This rule provided explicit positive initial bounds. The searches proving the minima included every smaller positive deficiency and every possible prefix, as follows.

## Finite inversion at fixed rank with no preset prime palette

Assume $X,K$ are positive and of opposite parity. Search odd square cofactors, introducing fresh primes not dividing $X$. This last condition holds for each named seed, because the prime divisors of $X$ are either already fixed or equal to two. The search also permits a whole positive target interval $s_0\le s\le s_1$. At a node let $C$ contain the already fixed full powers, $S$ be the set of introduced primes whose exponents have only even lower bounds, and $r$ the number of unseen prime bases. Put

$$P=\prod_{p\in S}p,\qquad F=\prod_{p\in S}(p-1),\qquad U=K\sigma(C)P,\qquad V_0=XC F,\qquad J=V_0-U.$$

If $S$ is empty, the two quantities defining $J$ have opposite parity. Otherwise the largest prime of $S$ divides $U$ and divides none of $V_0$. Thus $J\ne0$. In a true solution let $B_S=\prod_{p\in S}p^{e_p}$, and let $Q$ be the new part at the $r$ unseen bases. The exact identity is

$$V_0-A=U\prod_{p\in S}(1-p^{-(e_p+1)})I(Q),\qquad A=\frac{sF}{B_SQ},\quad I(Q)=\sigma(Q)/Q.$$

* If $J>0$ and $r>0$, write $q$ for the smallest unseen prime. Dividing the identity by the saturated fresh Euler factors gives $(J-A)/(V_0-A)<1-\prod_{t\mid Q,\ t\ {\mathrm{prime}}}(1-1/t)\le r/q$. Thus $(Jq-rV_0)q^{2r-1}B_S<s_1F$ whenever the left side is positive. This bounds the next prime, even with all pending exponents unbounded. Also $I(CB_S)(1+1/q)<X/K$, giving a lower bound from the least pending exponents.
* If $J<0$, the identity and $I(Q)\ge1$ give $|J|/U<1-\prod_{p\in S}(1-p^{-(e_p+1)})\le\sum_{p\in S}p^{-(e_p+1)}$. Some pending prime therefore satisfies $p^{e_p+1}<|S|U/|J|$. Enumerate every possibility within this bound and resolve one full power.
* If $J>0$ and $r=0$ with $S$ nonempty, the same identity gives $B_S<s_1F/J$. If only one base remains and its value is known, the geometric identity in the previous section directly tests all exponents.

These operations strictly reduce the number of unintroduced bases or resolve a pending exponent. An optional split accelerates a wide last-prime interval. Fix one pending exponent at its current lower bound on one branch, and increase its lower bound by two on the other. Choose the pending prime with least $p^{e_{\min}+1}$. Along a sequence of pure increases every pending lower bound grows. The full prefix’s deficiency then exceeds $s_1$, since it is at least $JB_S/F$. Its recovering prime is the floor of its abundance center, which approaches $V_0/J$ strictly from below. Thus the interval eventually contains at most one integer. No external size bound is used in this refinement.

At a fixed shift, a further check comes from an odd prime divisor of an assigned Euler factor. Whenever it does not divide $s$, $XB\equiv s$ gives the usual quadratic-character necessity at that divisor. The cases over intervals of shifts use no such local filter. In particular the minima are taken over all odd squares on new bases, including squares that fail the character for the separately targeted small shift.

## Exact target searches beyond the minima

On $3^5 5^4$ the scout’s first admissible deficiency after excluding abundant inputs is 314. We tested the true equation $151875 C-142142\sigma(C)=157$. On $3^9 5^4$, the test was $12301875 C-11529122\sigma(C)=1$, equivalent to deficiency two. The seed outputs in this last row are $2^2 11^3\cdot61\cdot71$. Each odd output splits for 3. On $3^{12}5^2$ the test $26572050 C-24711991\sigma(C)=1$ is the true odd almost-perfect equation. Its mandatory outputs are $31$ and $797161$, both split for 2. The earlier odd almost-perfect literature already treats small total ranks. The complete positive-deficiency minima and the planted rank-eight branches above use specified cores and are separate from those general rank results. Earlier project work by Team Existence treated squared terminal primes in the almost-perfect construction.

Each of these three equations was first tested with up to four arbitrary new bases. An additional pair of exact squared primes was then fixed as follows, and zero through four **further** bases were admitted at all positive even exponents. No exact equality occurred. The augmented coefficients are coprime in each case, and every prime divisor of the two extra geometric sums passes the corresponding obligatory quadratic test.

| Target deficiency | Prescribed squared bases | Factorization of the two new divisor sums |
|---:|---|---|
| 314 on $3^5 5^4$ | 173, 269 | $30103$ and $13\cdot37\cdot151$ |
| 2 on $3^9 5^4$ | 131, 167 | $17293$ and $28057$ |
| 1 on $3^{12}5^2$ | 149, 293 | $7\cdot31\cdot103$ and $86143$ |

On $3^4 5^2$ the scout’s first permitted square-kernel deficiency is 7. The true equation $4050 C-3751\sigma(C)=7$ had no solution with at most five further bases. The scope throughout is the displayed exact 3- and 5-valuations and the indicated number of fresh bases. General higher-rank completions remain open.

The Python search assigns the pending prime with the smallest actual $p^{e+1}$ in the negative-gap case. PARI instead assigns the first prime whose exponent lies below the common bound, and raises the minimum exponents of all earlier pending primes. Their terminal interval cutoffs also differ. Four exact constructions at shifted coefficients test rank one through three, including exponents four and six. Both implementations agree on the full factorizations and true shifts of every returned square.

    python coprime_three_five_cases.py --jobs 2 > coprime-three-five-inversion.json

The optional `--gp` argument accepts a PARI/GP executable. [Python inversion](coprime_three_five_inverse.py) · [Independent PARI inversion](coprime_three_five_inverse.gp) · [Case construction and comparison](coprime_three_five_cases.py) · [Full Python receipt](coprime-three-five-inversion-python.json) · [Full PARI receipt](coprime-three-five-inversion-pari.json)

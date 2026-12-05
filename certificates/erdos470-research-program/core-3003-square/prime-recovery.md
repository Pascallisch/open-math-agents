# Recovering a missing prime without knowing the exponents

Consider the two-exterior-prime construction on the base $V=3003^2=9018009$. Its stationary cofactor is a square $B$ satisfying $XB-K\sigma(B)=1$, with $X=22022$, $K=22021$. All prime divisors of $B$ are in $(V,Y]$, $Y=18034354$, and their number $k$ is between 410 and 818. Other constructions for an odd weird integer have different conditions. [Preceding fixed-support theorem](finite-palette.md)

Write $S$ for the prime divisors, $A(S)=\prod_{p\in S}p/(p-1)$, and $D=1-X/(K A(S))$. Then
$$
                       0<D<k/V^3\le d=818/V^3.
$$
Indeed $D=1-\prod(1-p^{-e_p-1})-1/(KBA(S))$. The product loss is at most the sum of the individual losses, and at least their maximum. Some $p^{e_p+1}<B$, since their product is $B\operatorname{rad}(B)<B^k$, and so that maximum exceeds the subtracted term.

## Recovering one prime in either direction

For any known $S\setminus\{t\}$ let $G=X/(K A(S\setminus\{t\}))$. Then $G=(1-D)t/(t-1)>1$ and
$$
       0<\frac{G}{G-1}-t=\frac{Dt(t-1)}{1-tD}<\frac{Y^2d}{1-Yd}< 0.001.
$$
Thus one division and a floor recover the only possible missing prime.

For a set with one spurious prime $h$, let $G=X/(K A(S\cup\{h\}))$. Now $G=(1-D)(1-1/h)$, and
$$
      0<h-\frac1{1-G}=\frac{h(h-1)D}{1+(h-1)D}<Y^2d<0.001.
$$
Here one takes a ceiling. Neither decoder needs the exponents.

All 549830 primes in the interval were included. For a labeled run of length $j$ there are $549830-j+1$ positions, $549830-j$ possible additions and $j$ possible deletions. Different labels can give the same support.

| Construction | Run lengths | Runs | Labeled choices | Passing supports |
|---|---:|---:|---:|---:|
| Run plus one distinct prime | 409–817 | 224630162 | 123370709384614 | 0 |
| Run minus one member | 411–819 | 224629344 | 138141345100 | 0 |

The director used consecutive products of $p$ and $p-1$. For each start, increase the far endpoint until the appropriate decoder enters its full possible output range. The ratio for an uncorrected run strictly decreases as its far endpoint increases, and strictly increases on removal of its first member. Thus the first possible far endpoint never moves backwards between starts. Check every eligible endpoint until the ratio passes the opposite boundary, including the last available prime. For addition, 25 distinct placements pass a deliberately wide 0.001 rounding and primality test. Each fails the exact necessary inequality $D<k/V^3$. For deletion, none of the prime rounding candidates lies inside the proposed run. [Integer-product addition](support_holes.py) · [Addition output](consecutive-plus-one.json) · [Integer-product deletion](run_missing_prime.py) · [Deletion output](missing-prime.json)

The literature scout independently enumerated the same ranges with rigorously rounded logarithms. The five additions surviving its filter failed its exact bound. Each of the seven possible deletions was outside the run. Four shifted rational targets with planted solutions verified that the programs detect successful decodings at both endpoint ranks. Every admissible support in the stated original family therefore has symmetric difference at least two with every run, including the case of a perfectly consecutive support by peeling its last prime. [Alternate proof, programs and controls](palette-run-one-free.md)

## Restrictions between any two possible supports

Let $S,T$ be distinct supports satisfying the defect window, with no assumption about consecutiveness or exponents. Order them so that $a=|S\setminus T|\le b=|T\setminus S|$. Then
$$
                          2\le a\le b<2a.
$$
To see this, the ratio $A(T)/A(S)=(1-D_S)/(1-D_T)$ and its inverse are both less than $1/(1-d)$. Each additional prime contributes a factor at least $Y/(Y-1)>1/(1-d)$, ruling out strict containment. Write $f(p)=p/(p-1)$. If $b\ge 2a>0$, then $A(T)/A(S)\ge [f(Y)^2/f(V+1)]^a>1/(1-d)$. The middle factor exceeds one by more than $10^{-11}$. It remains to exclude swapping one prime for another. For integers $p<q\le Y$, $f(p)/f(q)=1+(q-p)/(q(p-1))>1+1/Y^2>1/(1-d)$.

Consequently all one-prime deletions of all such supports together form an antichain: if $S\setminus\{p\}\subseteq T\setminus\{q\}$, then $|S\setminus T|\le1$, which forces $S=T$, and equality then forces $p=q$. For $n=549830$ let $c_k$ count distinct feasible bare supports of size $k$. A random maximal chain in the subset lattice can meet the deletion family at most once. Each $(k-1)$-set is on the chain with probability $1/\binom n{k-1}$, giving
$$
                  \sum_{k=410}^{818}\frac{k c_k}{\binom n{k-1}}\le1.
$$
In particular any list of nested partial supports, each missing exactly one prime, can complete at most one of them. The actual finite enumerations above use the stronger numerical defect directly. These conditions do not rule out arbitrary nonconsecutive supports. [Exact constants and finite model check](check_shadow.py) · [Model output](shadow.txt)

The scout derived and audited the single-prime addition rule. The director derived the reverse decoder and the cross-rank restrictions. The director and scout independently implemented both enumerations.

# Odd excess ten with one factor of 3 and a positive even power of 5

Write $n=3X m$, with $X=25^a$, $a\ge1$, and $m$ squarefree and coprime to 105. Let $k$ be the number of primes in $m$. The equation under study is $\sigma(n)=2n+10$.

* Every solution has $k\ge10$. At $k=10$, its three least cofactor primes must be $13,19,31$ or $13,19,43$. This covers every exponent $a$ and every size of $n$.
* An independent finite-size search excludes every $n\le10^{35}$ in the family, across every exponent and every $k$. An independent parameter search has reached $10^{32}$, and a third sum-coordinate program has reached $10^{28}$.
* Any solution in this family would be an odd weird number. Only 1, 3 and 5 among its divisors are at most 10, and their sum is 9. A subset of proper divisors sums to $n$ precisely when its complement among the proper divisors sums to $\sigma(n)-2n=10$.

At $k=10$, the two remaining prefixes also force $5\sigma(m)-6m\ge2,497,946$. Two modular computations independently verified this lower bound across all exponents. [Divisor-sum gap](PARAMETER.md)

For every solution with $k\le100$, the parameter $t=(5\sigma(m)-6m)/2$ must exceed 10,000. A solution with smaller $t$ would require an exponent $a$ above $8.24\cdot10^{27}$. [Small-parameter support and exponent bounds](SMALL-PARAMETERS.md)

### Arithmetic restrictions

The case $m=1$ gives $\sigma(n)-2n=-X-1$. For positive $k$, put $s=\sigma(m)$. Multiplicativity gives $(5X-1)s=6Xm+10$, or $X(5s-6m)=s+10$. Thus $5s>6m$. No prime dividing $m$ can divide $s$ because $\gcd(n,\sigma(n))=5$. Reduction of the first equation modulo 3 shows $s\equiv1\pmod{3}$. Each prime divisor of $m$ is therefore 1 modulo 6, and $k$ is even. Reduction of the second equation modulo 25 gives $s\equiv15\pmod{25}$. Exactly one $p+1$ is divisible by 5, and that factor is indivisible by 25. For $k\ge2$, $5s-6m\equiv2\pmod{4}$, giving $X\le(s+10)/2$.

### Unrestricted exponent and support search

For a proper prefix $h$ of the increasing cofactor primes, write $s_h=\sigma(h)$ and $d=6h-5s_h$. Every proper prefix $3Xh$ must be deficient. If it were perfect or abundant, multiplying by a remaining prime $p$ would give excess at least $\sigma(3Xh)>10$, and this excess increases with every later prime. Also $d\ne0$ since $5\nmid h$.

If $d<0$, deficiency gives $X<s_h/(-d)$. If $d>0$ and just one prime $q$ remains, limiting abundance gives $dq<5s_h$ and an upper bound for $X$ follows from the preceding paragraph. With two primes $p<q$ left, $d p^2<10s_h p+5s_h$, so
$$
P=\left\lfloor\frac{5s_h+\sqrt{30h s_h}}{d}\right\rfloor
$$
bounds $p$. Put $H=s_h(P+1)$. When $hp$ crosses the limiting ratio $6/5$, deficiency gives $X\le H$. Otherwise $q<5H$ and $X\le[H(5H+1)+10]/2$. For a longer prefix with $r$ primes still to choose, the Euler multipliers $(p+1)/p$ decrease with $p$. The product for the first $r$ individually eligible primes bounds every extension. This gives the finite support search in [cofactor.py](cofactor.py).

The upper product calculation in [frontier.py](frontier.py) also enforces conflicts among the prospective primes. It takes the smallest individually eligible completion. If no prospective or earlier successor is divisible by 5, it replaces the largest prospective prime with the smallest eligible prime having that property. If two chosen prospective primes conflict, every valid completion omits at least one, so the verifier branches on those two exclusions. An optimistic Euler product at most $6/5$ eliminates the prefix. There are ten possible three-prime prefixes before solving the terminal equations. The first calculation closes every prefix except the two in the first bullet. [Prefix inventory](frontier.txt) · [Completed unrestricted searches](unrestricted.txt)

For fixed $X$, set $A=(5X-1)s_h$, $B=6Xh$, $D=B-A>0$. Two final increasing primes obey $Dpq=A(p+q+1)-10$. Their product $R$ satisfies $B R\equiv-10\pmod{4A}$, $R\equiv1\pmod{6}$, and $D^2R>4A^2$. The last inequality follows from $D R=A(p+q+1)-10>2A\sqrt{R}$. The verifier checks exact quotients near the pole $A/D$, then recovers $p+q$ from each possible $R$ and checks its integer quadratic discriminant. The product $p(A(p+1)-10)/(Dp-A)$ decreases up to $p=q$, by the identity $(Dp-A)(Dq-A)=AB-10D$. [Terminal search](cofactor.py)

A second implementation takes the maximum permitted $X$ over its entire support tree, enumerates the powers of 25 first and independently searches the support at each power. Its terminal equation projects onto $p+q$ modulo $D/\gcd(A,D)$. Its only two declared exceptions for $k=10$ are the two prefixes in the first bullet. This independent search closed the entire complement by checking powers through $25^{40}$. A separate unrestricted pilot also confirmed $k\le8$. [Independent program](independent.py) · [Independent terminal arithmetic](bounded_sum.py) · [Independent transcript](independent.txt)

### Finite-size search

For $r\ge2$ remaining primes with product $R$, $B R+10=Asigma(R)$. Thus $B R\equiv-10\pmod{2^r A}$. The $r$ terms in $\sigma(R)$ omitting exactly one prime have sum at least $r R^{(r-1)/r}$ by AM–GM. The constant term contributes $A>10$, so $D^rR>(rA)^r$. The numerical bound on $n$ supplies $R\le\lfloor n_{\max}/(3Xh)\rfloor$. An empty interval for the product congruence closes the branch. A short list of products is checked by exact divisor and successor-divisor recursions. Wider intervals split on the next prime. At each $k$, the product of the least $k$ allowed primes bounds $X$. Once even the least such product exceeds $n_{\max}/75$, all larger $k$ are excluded. [Product search](bounded_n.py) · [Result through $10^{35}$](bounded-35.txt)

The finite-size sum search uses an independent prime generator, supplies the size bound directly at every support prefix and checks the sum-coordinate terminal equation. It does not require the projected total product at an earlier prefix. Synthetic positive controls require recovery of actual constructed pairs and exact integer-root boundaries. [Independent result through $10^{28}$](bounded-sum-28.txt) · [Controls](controls.py) · [Control transcript](controls.txt)

### Reproduction and open branches

Run with Python 3 and assertions enabled from this directory.

```sh
python3 -BI frontier.py 10 3
python3 -BI cofactor.py 2 4 6 8
python3 -BI cofactor.py 10 --first 13 --second 31
python3 -BI cofactor.py 10 --first 13 --second 37
python3 -BI cofactor.py 10 --first 13 --second 43
for p in 61 67 73; do python3 -BI cofactor.py 10 --prefix 13,19,$p; done
python3 -BI independent.py 2 4 6 8 10
python3 -BI bounded_n.py 35
python3 -BI bounded_sum.py 28
python3 -BI controls.py
```

The remaining two $k=10$ branches can be run separately. A faster terminal projection uses $(p-1)(q-1)\equiv0\pmod{36}$ and balances trial factors against the number of remaining product discriminants. It recovered all 516 constructed positive pairs. [Alternative terminal program](accelerate.py) · [Positive controls](accelerated-controls.txt)

```sh
python3 -BI accelerate.py controls
python3 -BI residual.py 31 residual31 --inventory
python3 -BI residual.py 43 residual43 --inventory
python3 -BI residual.py 31 residual31
python3 -BI residual.py 43 residual43
```

The restart driver splits the two triples into 197 and 39 five-prime prefixes respectively. It saves each completed result atomically and verifies the source digest on restart. The two output directories may be kept across sessions. [Restart driver](residual.py)

Codex prepared the support, bounded-product and independent sum-coordinate searches for Pascal Wallisch. This family is a restricted route to Erdős 470(i). The unrestricted odd weird number question remains open.

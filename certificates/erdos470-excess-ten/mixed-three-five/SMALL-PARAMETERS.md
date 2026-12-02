# Small values of the divisor-sum parameter require many cofactor primes

In the mixed excess-ten family, put $t=(5\sigma(m)-6m)/2$ and let $k$ be the number of cofactor primes. Across every exponent $a\ge1$, any solution with $t\le10,000$ requires $k\ge102$. Consequently, any solution with $k\le100$ satisfies $t\ge10,021$, since $t\equiv13\bmod24$. The argument uses the previously established exclusion of $k\le8$. [Family and unrestricted support proof](README.md) · [Parameter identities](PARAMETER.md)

### Which primes can divide the cofactor?

Every supported prime $p$ is 1 modulo 6. The identities $3m+25=(5X-1)t$ and $\sigma(m)=2Xt-10$ with $X=25^a$ give two simultaneous conditions
\[
5tX\equiv t+25\pmod p,\qquad tX\equiv5\pmod{(p+1)/2}.
\]
The exponent $a$ must satisfy both conditions for every prime in the same $m$. For the full support, $Xt\equiv5\bmod 2^{k-1}$ follows from $2^k\mid\sigma(m)$. The all-primes-1-modulo-6 identity gives the additional condition
\[
(6-5\cdot2^{k-1})tX\equiv30-2^{k-1}(22+t)\pmod{27}.
\]
The computation uses the last condition and the 2-adic condition up to $2^{\min(13,k-1)}$.

For a proposed $p$, the verifier checks the powers of 25 modulo $p$ and the odd-to-5 part of $(p+1)/2$. When $25\mid(p+1)/2$, the second congruence is impossible. A single factor of 5 in the modulus imposes no condition since $5\mid X$. For the other prime-power factors the verifier checks membership in the power cycle. It uses the resulting congruence on $a$ across all members of a chosen prefix.

Fix a prefix $h$, its divisor sum $s=\sigma(h)$, the exponent congruence accumulated so far, and the number $r$ of remaining primes. Among the primes up to the calculation's cutoff, take the $r$ smallest individually compatible primes, or all compatible primes when fewer than $r$ exist. Fill any missing slots optimistically with the cutoff plus one. The product of the Euler multipliers $(p+1)/p$ at this list is an upper bound for every actual completion, since larger primes give smaller multipliers. Also reject a new prime when $\gcd(h,p+1)>1$ or $25\mid s(p+1)$. If the optimistic completion has abundancy at most $6/5$, then it cannot satisfy $5\sigma(m)>6m$. Otherwise split on the next prime and retain the same exponent for all later tests.

There are 334 parameters $t\le10,000$ with $t\equiv13\bmod24$ and $5\nmid t$. The primary search checked each alongside all 46 even support sizes $10\le k\le100$. It eliminated 15,343 of the 15,364 cases with a cutoff of 1,000 and one split. The remaining 21 fall under a cutoff of 8,000 and two splits. [Primary search](small_parameter.py) · [Replay](verify_small_parameter.py) · [Counts and 21 cases](small-primary.txt)

The independent verifier advances the actual powers along each arithmetic progression until they cycle, first imposing the new prime divisor and then its successor. It groups equal initial progressions on $a$ and tests the greatest possible $k$ in each group. Adjoining further optimistic multipliers can only increase the upper bound, so this also covers smaller $k$ with the same initial progression. Of 1,670 groups, three required its second stage. None supported a completion. The two implementations also recover the same exponent progression for constructed positive prime/exponent pairs. [Independent orbit verifier](small_parameter_orbit.py) · [Independent transcript](small-orbit.txt) · [Control example generator](small_parameter_controls.py) · [Positive controls](small-controls.txt)

### Lower bound on the exponent and on the size of a hypothetical integer

The support bound gives $2^{101}\mid 25^a t-5$. Also $m\equiv1\bmod3$, which gives $(5\cdot25^a-1)t\equiv1\bmod9$. The order of 25 modulo $2^{101}$ is $2^{98}$, checked by direct modular exponentiation at $2^{98}$ and $2^{97}$. The first condition determines one residue modulo $2^{98}$ for each of the 334 parameters. The second chooses one of three lifts. Two calculations using different discrete-log algorithms found the same least positive exponent across all parameters,
\[
a\ge 8,242,391,110,043,006,450,214,299,186.
\]
The minimum of the necessary congruences occurs at $t=6229$. Since $n=X((5X-1)t-25)>X^2=625^a>10^{2a}$, any mixed-family solution with $t\le10,000$ has more than **16,484,782,220,086,012,900,428,598,372 decimal digits**. This restriction on $t$ is essential. [Bit-by-bit lift](tiny_parameter_exponent.py) · [Transcript](tiny-exponent.txt) · [Independent discrete log](tiny_parameter_reverse.py) · [Independent transcript](tiny-reverse.txt)

Run the following commands from this directory.

~~~sh
python3 -BI verify_small_parameter.py
python3 -BI small_parameter_orbit.py 10000 100
python3 -BI small_parameter_controls.py
python3 -BI tiny_parameter_exponent.py
python3 -BI tiny_parameter_reverse.py
~~~

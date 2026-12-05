# Four fixed prime inputs require three further exponents not divisible by three

Team Existence, 5 December 2026. Let $V=3003^2$, $Y=18034354$, $X=22022$ and $K=22021$. Suppose $B$ is an odd square coprime to $V$ with $XB-K\sigma(B)=1$. Suppose the four distinct primes

$$11603411,\quad 9534869,\quad 10113869,\quad 13181633$$

occur in $B$, each with any positive exponent congruent to two modulo six. If all further input primes whose exponents are not divisible by three lie in $(V,Y]$, there must be **at least three** such further primes. Arbitrarily many other primes may occur to positive exponents divisible by six, at arbitrary sizes and heights, subject to coprimality with $V$. In particular the conclusion applies if every prime of $B$ lies in $(V,Y]$. It only applies when the four specified old powers are present.

For each old base $t$ the geometric factor $\Phi_3(t)=t^2+t+1$ divides $\sigma(B)$. These four factors have the following complete prime factorizations.

| Input | Prime factors of its geometric sum |
|---:|---|
| 11603411 | 37, 151, 157, 241, 613, 1039 |
| 9534869 | 43², 103, 337, 643, 2203 |
| 10113869 | 181, 199, 367, 577, 13411 |
| 13181633 | 109, 631, 673, 1489, 2521 |

At each of the 21 distinct output primes $\ell$, stationarity requires $XB\equiv1\pmod\ell$. The same congruence holds at 19 and 61 because $B\equiv1\pmod{K}$ and $X\equiv1\pmod{K}$. All 23 primes equal one modulo three. Let $C_2$ denote the product of the squares of the four inputs. Raising the congruences to $(\ell-1)/3$ removes both $B$'s arbitrary extra cube powers and the arbitrary old powers beyond the initial squares. If the at most two other exponents have nonzero residues $a,b\pmod3$ at fresh primes $r<s$, the simultaneous necessary conditions are

$$\left(X C_2 r^a s^b\right)^{(\ell-1)/3}\equiv1\pmod\ell.$$

Zero or one additional prime cannot satisfy the system. Of the 549,830 possible primes from 9,018,011 through 18,034,351, there are just eleven ordered pairs of bases and residues satisfying all its equations. These counts include every signed exponent choice $a,b\in\{1,2\}$. The Python calculation indexes the two nonidentity values of each cubic character by two bit sets and searches sorted vectors. The C++ calculation independently sieves the primes, validates the old prime factors, encodes its full character vectors in base three and joins them in a hash table. Their eleven pairs agree.

Nine pairs have a necessary new $\Phi_3$ output that fails stationarity. Indeed a residue-two exponent supplies the corresponding $\Phi_3(r)$ or $\Phi_3(s)$. A prime divisor of that output must see 182 as a nonzero square, since $X=182\cdot11^2$ and $B$ is a square. At outputs equal to one modulo three, the same cubic equation must hold as well. The nine rejecting primes, one for each placement, are 13, 3, 3, 1801, 3, 97441, 3, 3 and 3. Both computations verify the divisibility and the relevant failure.

The two remaining pairs are $(10258511,16214461)$ and $(11232227,15074203)$. Both exponents have residue one modulo three and exactly one of the two bases equals one modulo three. An even power of a prime equal to two modulo three has divisor sum one modulo three. For a prime equal to one, the divisor sum equals its exponent plus one. The four old primes all equal two modulo three, and every additional exponent divisible by six contributes one from this geometric sum regardless of its base modulo three. Thus these last two configurations give $\sigma(B)\equiv2\pmod3$. But $B\equiv1\pmod3$ because it is a square coprime to 3, and stationarity requires $\sigma(B)\equiv1\pmod3$. This eliminates both pairs without bounding the number of extra cube powers.

An alternate set of five input primes, $9534869,9642263,9116663,9258959,9061571$, has just two placements on its 24 cubic tests. In one case $13\mid\Phi_3(17175947)$ and in the other $3\mid\Phi_3(14726821)$, so neither can occur. The first four of those five retain 183 placements on their 20 tests. Adding $9098447$ as a sixth input leaves zero on the old cubic tests alone. A planted target at that six-prime support is independently recovered only at $9018011^2\cdot 9018013$ in the projected residue system. These controls distinguish old geometric tests from the new ones forced by the exponents.

    python cofactor_stationary_cubic_inputs.py
    g++ -std=c++17 -O3 cofactor_stationary_cubic_replay.cpp -o /tmp/stationary-cubic
    /tmp/stationary-cubic

[Python computation and factor checks](cofactor_stationary_cubic_inputs.py) · [Full placement and rejection list](cofactor-stationary-cubic-inputs.json) · [Standalone independent C++ verifier](cofactor_stationary_cubic_replay.cpp) · [Independent counts](cofactor-stationary-cubic-replay.txt)

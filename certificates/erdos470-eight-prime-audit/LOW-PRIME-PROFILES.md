# The smallest tail primes of an eleven-factor candidate divisible by 5

Suppose an odd weird number has eleven prime factors counted with multiplicity and is divisible by 5. Its previously certified shape is $1155u$, with $u$ a product of seven distinct primes, each at least 389. If the smallest of those seven primes is at most 1151, the first two must be **547 and 1291**. The next prime is between **815,634,431 and 1,359,390,724**. Such a number exceeds $2.9442\times10^{53}$. These restrictions hold for every excess.

A separate result for the complementary range is this: if the smallest prime of $u$ is at least 1153, then every prefix containing one through five of its primes has deficiency at least 30.

## The only exceptional small deficiency

For a prefix $v=1155w$, write $D(v)=2v-\sigma(v)$. Every proper divisor of a candidate is deficient by the exclusion of odd weird numbers with at most ten factors and the fact that semiperfection lifts to multiples. Since $D(v)/6=385w-384\sigma(w)\equiv w\pmod6$, and $w$ is coprime to 6, each positive deficiency equals 6 or is at least 30.

To enumerate the exceptions, solve $384\sigma(w)=385w-1$. With one, two, three or four primes at least 389, the sole solution is $w=547\cdot1291$. With five primes all at least 1153, there is no solution. The primes are distinct and have no imposed upper bound.

At any intermediate prefix put $a=384\sigma(z)$, $b=385z$ and $d=b-a>0$. If $r\ge2$ primes remain and the smallest is $p$, then $bp^r-a(p+1)^r\le1$: the deficit for larger factors is at least the deficit at this minimum whenever the latter is positive. Bernoulli's inequality gives $p\le rb/d$. An additional prime requires $dp-a>0$ while another factor remains. The numerator and denominator terms at a complete prime-block prefix must be coprime, as any common factor would divide the final difference 1.

For the final pair $x<y$,

$$
(dx-a)y=a(x+1)+1,\qquad (dx-a)(dy-a)=ab+d,\qquad bxy\equiv1\pmod{4a}.
$$

The Python verifier projects the pair product and tests its discriminant, or enumerates the divisors of $ab+d$ for long cases. Every factorization used comes with recursive primality checks and a product check. The independent C++ verifier tests odd first coordinates directly, including composites. For lengths two through four it tests 234,471,314 odd coordinates in 11,756 windows. Seven integer tuples survive. Six contain a composite, with explicit factor 5, 7, 727 or 5077. For length five in the upper range, it tests 42,892,387 odd coordinates in 95,085 windows with zero surviving integer tuples.

## Propagation of the subset-sum interval

Let $m=1155p$, let $T=\sigma(m)-m$, and use its sorted list of proper divisors. For each of the 114 primes $389\le p\le1151$ the ordering gap is 2. This means that each entry is at most 2 plus the sum before it. The exact subset sums cover $[L,T-L]$ with $L=3$ except when $p=1151$, where $L=4607$. Every eligible positive $E<L$ is represented, even at 1151: eligibility here only requires $E/6$ to be an integer coprime to 6. A full subset-sum bitset and a second interval-extension calculation independently certify the margins.

Write $\delta=2L-1$ and $C=T-\delta$. The verifier checks $3C\ge2m$, $2(D(m)+\delta)\le C$ and $pC\ge m$. These inequalities let the complete proper-divisor list of a prefix be extended by every prime up to $C$. In brief, append the scaled old list before the divisor $m$ if twice the new prime is at most $C$. Otherwise append the new prime and $m$ first, then the remaining scaled entries. In either order every appended divisor fits the prior interval. This keeps the same margin $L$ and ordering gap 2. At each larger prefix $v$ the corresponding limit $C_v=\sigma(v)-v-\delta$ is at least $(v/m)C$, while $D(v)\le(v/m)D(m)$. The extension inequalities above therefore persist. [Full interleaving proof](NINE.md#interleaving-the-divisor-m)

With $r$ primes left, abundance forces the next prime $x<2rv/D(v)$. If $D(v)\ge30$ and $r\le6$ this is less than $2v/3\le C_v$. If $D(v)=6$ and $r\le2$ the same cutoff holds. The only potentially unsafe prefix consequently has one through four primes beyond 1155 and has deficiency 6. The inventory shows it must be $m_* = 1155\cdot547\cdot1291=815634435$. Any path avoiding this prefix extends to the full number. The resulting interval contains its excess when $E\ge L$, since $\sigma(n)-n=E+n$ and $n\ge L$. The fixed starting list covers every smaller eligible excess. Representing $E$ by proper divisors represents $n$ by complementation, excluding weirdness.

At $m_*$ the margin is 3, the gap is 2 and the extension cutoff is $m_*-11=815634424$. If the next prime fits this cutoff, no later prefix with at least three primes left can have deficiency 6 again, by the same inventory. The same interval argument finishes the path. Thus the next prime exceeds $m_*-11$, while abundance with five factors left requires it to be below $10m_*/6$. The five smallest primes above the cutoff are 815634431, 815634461, 815634497, 815634499 and 815634511. Multiplication by the core gives the stated size floor.

## Reproduce

Use a C++17 compiler with unsigned 128-bit integers and Python 3.9 or newer with SymPy. Run these commands from this directory with assertions enabled.

    python3 -IB deficit_six.py
    python3 -IB deficit_six.py --upper-five
    g++ -O3 -Wall -Wextra -Werror -std=c++17 audit_deficit_six.cpp -o /tmp/erdos470-audit-deficit-six
    /tmp/erdos470-audit-deficit-six
    /tmp/erdos470-audit-deficit-six --upper-five
    python3 -IB low_prime_profiles.py

Codex prepared and checked this restriction for Pascal Wallisch. It uses the team's eleven-factor squarefreeness reduction and subset-sum interval method.

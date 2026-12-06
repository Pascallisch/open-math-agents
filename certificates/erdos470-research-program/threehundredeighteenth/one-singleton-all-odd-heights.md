# Excess six, one singleton, and an unrestricted odd height on all square cores through \(10^8\)

Let \(N=pq^b m^2\), where \(m\le10^8\) is odd and \(p,q\) are distinct odd primes coprime to \(m\). For **every positive odd \(b\)**, in either order of \(p,q\), this shape does not have \(\sigma(N)=2N+6\). The earlier independent replays of [Duet C43](../threehundredfifth/duet-c43-verified.md) and [C44](../threehundredsixteenth/odd-height-endpoint.md) covered \(b=1,3\). The new exact computation closes all \(b\ge5\) together; there is no arbitrary bound on a powered prime or its height. This covers precisely two odd prime exponents with at least one singleton and with the indicated remaining square core. It does not address arbitrary square cores, two odd heights both at least three, or other excesses.

## Exact scope and arithmetic

With \(s=\sigma(m^2)\), \(d=2m^2-s\), \(d>0\) is forced. The verified R316 endpoint continues to apply. Choose any integer \(X\ge\max(3,\lceil2s/d\rceil)\). For \(q\le X\), let \(A=d(q-1)-s\) (odd, nonzero) and \(Z=q^b\). The equation
\[
        p(AZ+s)=s q Z-s-6(q-1)
\]
forces a positive denominator; hence
\[
 Z\le\begin{cases}
     \lfloor(s-1)/(-A)\rfloor & A<0,\\[2pt]
     s\big(1+\lfloor(sq-1)/A\rfloor\big)+6(q-1) & A>0 .
     \end{cases}
\]
Test \(Z=q^5,q^7,\ldots\) exactly up to this bound. Division yields the unique prospective \(p\). For \(q>X\), use \(L=dp-s>0,\ W=(p+1)s\); the exact geometric-quotient inverse is
\[
   q=1+\lfloor W/L\rfloor,\quad \delta=W\bmod L>0,\quad
   q^b=(q-1)(L+6)/\delta+1 .
\]
The R316 theorem bounds the possible \(p\) because \(L<4m^2s/(dX)\); the replay uses Duet's slightly larger bound as in the earlier traversal. After each candidate’s exact integer tests, the right side must be a geometric power with odd exponent at least five.

An independent small-range control uses a different, direct outer cap and no singleton-side enumeration. Set
\[
       X_5=\max\left(3,\ \lceil 2s/d\rceil,\ \left\lceil (4m^2s/d)^{1/5}\right\rceil\right).
\]
If \(q>X_5\), the same R316 inequality gives \(L<X_5^4\), whereas
\(L+6\ge P_{b-1}(q)\ge q^4\ge (X_5+1)^4\), impossible. Thus the sign-dependent \(Z\) caps alone suffice for a single direct enumeration through \(X_5\). This provides an independently structured bounded replay, though the two-branch method is faster on the large core range.

## Receipts and verification

The full [C++/GMP continuation](higher-odd-height-six.cpp) processed exactly 49,203,397 deficient cores \(m\le10^8\). Its ordinary prime-slot counts agree with the audited height-three run (158,514,389 and 208,925,534), and its seven wide cores agree individually. The wider table covers every actual endpoint, with 29,089,642 and 29,089,644 additional slots. It tested **665,022,286** individual geometric powers in the bounded-\(q\) branch. The other branch returned no prospective fourth-or-higher geometric sum after its early exact checks. No candidate and no unresolved table endpoint were reported. In particular, primes above the table cannot have been omitted: the program retains any above-table number passing the integer equations as a possible candidate, even before testing primality.

Team Nonexistence independently audited source completeness, 128-bit and GMP boundary handling, exact exponent stepping and both prime orders. The director ran the full traversal. The [independent small direct checker](check-higher-odd-direct.py) uses the \(X_5\) bound and separate exact nested loops, not the same branch dispatch. Through \(m\le20{,}000\) it checks 9,844 deficient cores, 148,635 direct \(q\) trials and 214,292 geometric powers, with zero algebraic candidates. This result concerns a different family from the rank-thirteen deficiency-six core.

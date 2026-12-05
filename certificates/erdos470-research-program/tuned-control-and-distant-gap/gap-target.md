# A real gap left by arbitrarily distant primes

Let \(N=XU\) be odd abundant, where \(X\) is unitary and \(q\) is the smallest prime factor of \(U\). For \(0\le e<q\), a proper-divisor subset sums to \(e\) if and only if a subset of the (full) divisors of \(X\) does. This follows because any divisor of \(N\) involving a tail prime is already at least \(q\), and all divisors of \(X\) are proper divisors of \(N\) when \(U>1\). It gives two different exact targets:
\[
   0<E\le \sigma(X)\ \text{and }E<q:\quad
     \text{test the finite subset-sum set of the old divisors};
       \qquad
   \sigma(X)<E<q:\quad \text{a verified equality gives a weird witness}.
\]
Here \(E=\sigma(N)-2N\) must be the actual excess. In the latter range it is missing from all proper-divisor subset sums. Also \(h=\gcd(2X,\sigma(X))\) divides \(E\). An \(E\ge q\) is outside the scope of the finite old-divisor argument.

Team Nonexistence used the earlier prescribed-count construction with \(X=40005\) to show that the gap need not shrink under strict primitivity. This \(X\) is deficient, has \(\sigma(X)=79872\), inherits gcd 6, and has the checked interval \([3,39864]\) of proper-divisor sums. There are arbitrarily high-rank strictly primitive semiperfect completions with the least tail prime \(q\) arbitrarily large. In every such completion \([79873,q-1]\) is a gap in the **actual** proper subset sums, even if every divisor of \(X\) is used as a reserve. These examples have actual excess above the gap when the rank is large. They show that neither primitivity nor the inherited gcd forces the old rows to reach \(q\).

One elementary restriction for a witness in the gap is the reciprocal budget. If \(D=2X-\sigma(X)>0\) and \(k\) is the number of distinct new bases, saturation and \(\prod(1-1/p)\ge1-\sum 1/p\) imply \(k>qD/(2X)\). In particular at \(X=40005\), where \(D=138\), any completion with \(q>79872\) has at least 138 new bases counting all exponents without restriction. For general \(X\) a single new prime power is impossible when \(q>\sigma(X)\): eventual abundance requires \(q<2X/D\), whereas \(2X/D\le\sigma(X)+1\) for integer \(D\ge1\). This leaves the genuine arithmetic target of producing or excluding an actual excess in a large gap for multiple tail primes.

Team Nonexistence identified the counterfamily and exact subset gap. The director checked the old seed, the prescribed-count proof and the excess and prime-budget implications. [Counterfamily proof](primitive-distant-prefix-obstruction.md) · [Deficient seed check](check-old-row-bootstrap.py)

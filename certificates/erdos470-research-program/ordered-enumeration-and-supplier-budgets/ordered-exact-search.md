# A terminating exact search by ordered prime-power events

Consider \(B\sigma(U)-A U=1\), with odd \(A>B\), even \(B\), and \(U\) odd with exactly \(k\) distinct prime factors. Suppose allowed primes are coprime to \(A\). In the C231 application \(A=77T,\ B=64\sigma(T)\), with \(T\) fixed and \((U,1155T)=1\). Earlier work ordered prime-power events to prove bounded-rank finiteness and an explicit size bound. Here the ordering is used directly to enumerate a finite exact tree, with local cutoffs from the state at hand.

A prime \(p^a\|U\) has two events. At event \(p\), insert \(p/(p-1)\) into the running rational \(J\), initially \(B\). At event \(p^{a+1}\), insert \(1-p^{-a-1}\) and close that prime. All events are ordered by their numerical sizes and distinct at different prime bases. Possible continuations at a state are a new prime or a closing prime power for one that has already started. Let \(n\) count the prime starts still needed, \(b\) count the open primes, and \(P\) be the largest open prime or 1 if none is open.

At every state \(J\ne A\). If a prime remains open, the largest such prime divides the numerator of the rational \(J\), but divides none of its denominators: smaller open primes have smaller denominators, and completed bases are distinct. It cannot divide \(A\). If none remains open, \(J=B\sigma(W)/W\) for an odd completed product \(W\); its numerator is even over an odd denominator while \(A\) is odd.

Let \(w\) be the next event in a putative exact solution. Two direction-sensitive bounds give finite branching.

* If \(J<A\), ignore all forthcoming closure decreases. A new prime is at least \(w\), so \(A\prod_{\rm new}(1-1/p)<J\), by the target \(B I(U)=A+1/U\). The product is at least \(1-n/w\). Thus \(w<An/(A-J)\). If \(n=0\), the state is impossible.
* If \(J>A\), ignore the yet-unknown full prime blocks, whose indices are at least 1. Closing the open primes leaves a factor at least \(1-b/w\). Also \(1/U\le P/w\): a new-prime next event divides \(U\), and a closing event \(w=p^{a+1}\) contributes \(p^a=w/p\) to \(U\). Consequently \(J(1-b/w)\le A+1/U\le A+P/w\), giving \(w\le(Jb+P)/(J-A)\).

For each state, test only allowed prime starts and valid prime-power closures between the preceding event and this upper bound. At depth \(2k\), check the original integer equality. The tree is finite because its depth is fixed and every branching interval is finite. No cutoff on exponents or primes is assumed beyond the exact deductions at each state. This also proves finiteness of solutions under the stated conditions, a special case of the previous rank-only proof.

The executable implementation prunes only necessary gcd conditions and replaces the last pending power, when no further starts remain, by the exact one-block inverse. If the completed prefix has product \(W\) and divisor sum \(S\), the remaining \(p^a\) must satisfy
\[
               (BS p-AW(p-1))p^a=BS+p-1 .
\]
This avoids enumerating that last set of closures. The implementation verifies planted positive examples of ranks two and three by exact integer reconstruction. The generic tree can still be large. On the genuine three-block slice a direct implementation was slower than the stabilized two-coordinate inversion, and the exploratory production run was stopped. It is not used as evidence for any three-block exclusion.

The event ordering and separation are credited to the earlier bounded-rank project proof. The director supplied the two one-sided event cutoffs and executable inverse-assisted traversal. [Earlier bounded-rank proof](prior-fixed-shift-bounded-rank.md) · [Control-only replay](check-ordered-events.py)

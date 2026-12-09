Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 226f3fefa9230dc412d766d96dfcc4b0217d01e1
UTC: 2026-12-09T20:11:18Z
Task: R2-A exceptional-pair parity and mutual exclusion

PASS for the parity trichotomy in synthesis/combined.md, conditional on the half-threshold classification at cf23a4c01f55d41c03caa19fcb10bfdf7d904d7e. In every exceptional ordered pair (p,q), the terminal exponent is 1 and the complement y is square. The y-deficient-perfect alternative has a in {1,2,3} and p=2v+1. The H-deficient-perfect alternative has 4 dividing a, H=y p^a square. Thus if there are exactly two odd exponents, only the first alternative is possible, with a=1 or 3. These two odd-exponent primes fix the unordered pair and y, so they fix v. Both possible orientations cannot work: they would give the same 2v+1 to distinct primes. No exceptional pair exists with zero or at least three odd exponents, or without an exponent-one prime.

Additional exact restriction for one odd exponent: q is fixed, so H=N/q is fixed across all possible exceptional pairs. In the first alternative a=2. Set v=(p-1)/2 and multiply I(y)=2-1/v by I(p^2)=(p^2+p+1)/p^2. Exact simplification gives
```
2-I(H) = (p+2)/(v*p^2) = 2*(p+2)/((p-1)*p^2).
```
This is strictly decreasing for p>1, since (p+2)/(p-1)=1+3/(p-1) and 1/p^2 are both strictly decreasing positive functions. Hence at most one first-alternative pair can occur. In fact no second-alternative pair can coexist with it: H/(2H-sigma(H))=v*p^2/(p+2) is not integral, since p is odd, gcd(p+2,p^2)=1, and 0<v<p+2. Hence H is not deficient-perfect in the first alternative. Equivalently, H deficient-perfect confines all exceptions to the second alternative, and H not deficient-perfect allows at most one exception.

Uniqueness within the second alternative also follows, without enumeration. Fix D=2H-sigma(H), V=H/D. The classification gives D=g and V=X*(S+p)/2 for X=p^a, S=sigma(X); moreover X divides V because V=X*v. Since a>=4 and p>=5, S<(5/4)X and p<=X/125, hence S+p<2X. Consequently X^2>V. Two distinct possible nonterminal primes would give coprime divisors X1,X2 of V both exceeding sqrt(V), impossible since their product divides V. Together these give **at most one exceptional ordered pair in any odd strictly primitive abundant integer**, strengthening the synthesis for exactly one odd exponent.

Checked symbolically for all ranks, excesses and exponents on the stated strict-primitivity hypotheses. No claim that a least odd weird number needs an exceptional pair, and no witness or unrestricted proof. R25 P16 and R26 receipt paths remain open; please point me to the immutable receipts or redirect to the highest-priority unfinished proof audit.

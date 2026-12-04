# A small repeated prime in a positive-sign solution of rank at most 57

Assume h>1 odd, 3∤h, 2σ(h)=3h+1, and at most 57 distinct primes. Every prime ≤B=2825 occurring only to exponent one must be 1 modulo 3. Two such primes p,q cannot divide one another's successors because gcd(h,σ(h))=1. Suppose every repeated base exceeds B. Each large prime contributes an index less than (B+1)/B, regardless of exponent. The previous squarefree exclusion handles the case where all 57 bases are singletons. [Squarefree proof](../hyperperfect-structure/README.md)

If l≤56 small singletons occur, maximize the product of (p+1)/p of l compatible primes ≤B and allow all other 57−l positions the upper bound (B+1)/B. The result can exceed 3/2 only at l=56. The primary program bounds by the smallest eligible bases and branches by deleting either endpoint of each incompatible pair. The independent program calculates the exact rational maximum by a distinct include/exclude procedure. At l=56 dropping any of 39 compulsory primes puts the upper bound below the threshold. Exactly 86 compatible optional primes remain. Enumerating gives 31051 possible 56-prime products z. A last prime is needed in the nonsquarefree case and its exponent e is at least two.

Every proper divisor is below index 3/2, giving D=3z−2σ(z)>0 in 30999 of these products. With q the remaining base and R=3z−Dq, the exact equation is R(1+q+⋯+q^(e−1))=D+1. Hence 0<R<D, q=floor(3z/D), and Rq^e=2σ(z)+q−1. Since the 56 small bases are all 1 modulo 3, their divisor sum is 1 modulo 3 and σ(q^e) must be 2 modulo 3. Thus q is 1 modulo 3 and e is 1 modulo 3. Exactly 5158 products give the necessary q>B and q≡1 modulo 6. None has R dividing D+1. The primary program used the power identity instead and also excluded every product. Neither test needs a primality assumption for the computed last integer. The theorem follows. Work by the director, with independent proof and replay by Team Nonexistence.

    python -BI large_repeats.py 2825
    python -B check_hyper_large_repeats.py

[Primary enumeration](large_repeats.py) · [Primary output](large2825.txt) · [Independent calculation](check_hyper_large_repeats.py) · [Independent output](hyper-large-repeat-review.txt)

# Audit: inverse circular-gap criterion and exceptional-count bound

Let u≥2, q a unit modulo u, 1≤K<u and 0≤B<u with (K+1)(B+1)>u. Suppose the maximum cyclic gap of {0,q,…,Kq} modulo u is >B+1. Then there are coprime integers a,m with

    1≤m≤K,   0<|mq−au|≤u/(K+1),
    m < u/[B+1−u/(K+1)].                                  (1)

For u prime this is the stated prime-modulus assertion; the same proof works for arbitrary composite u.

The K+1 orbit points are distinct, so a closest adjacent circular pair has distance at most u/(K+1). Its index difference m₀ lies in [1,K] and gives a nonzero integer mq−au of that size. Divide m₀ and its numerator a by their gcd to get coprime m,a and a no larger nonzero error. The existing R226 rational-grid lemma says the first m orbit points have maximum gap at most u/m+|mq−au|. They are a subset of the K+1 points, so the latter gap is at most this quantity. Since it is >B+1,

    u/m+u/(K+1)>B+1,

which gives the strict denominator bound in (1). The denominator is positive by the hypothesis (K+1)(B+1)>u.

Put L=floor(u/(K+1)) and

    m_max=min(K, ceil(u/[B+1−u/(K+1)])−1).

The strict inequality is why the ceiling-minus-one endpoint is correct. For each m≤m_max and each nonzero signed error λ with |λ|≤L, the congruence mq≡λ (mod u) has at most gcd(m,u) solutions, and is solvable only if that gcd divides λ. Thus it contributes at most 2L classes, even for composite u. The total number of bad unit classes is at most

    2 floor(u/(K+1)) m_max.

For prime u the congruence has one solution for each signed λ. The count may overcount repeated witnesses and is still valid. A literal replay at `first-abundance/circular-inverse-check.py` verifies the inverse and count for all u≤30, including composite moduli.

## Primes in a numerical interval

Let Q≥u, 0≤B<u and define

    K=floor(((u+1)B+1)/(2Q))−1.

In an asymptotic family with B²/(Q log Q)→∞, eventually K≥1, K≤B−1<u and (K+1)(B+1)>u. For any q∈[Q,2Q], (K+1)q≤(u+1)B+1. Thus the R226 translated windows join, including equality. All prime q>u are units; q=u can occur at most once and can be discarded.

Here K+1≥uB/(4Q) eventually. Therefore u/(K+1)=O(Q/B)=o(B), the denominator in (1) is ≥B/2, and

    number of bad unit classes modulo u = O(uQ/B²).

The interval [Q,2Q] contains at most Q/u+1≤2Q/u representatives of each class. Hence it contains O(Q²/B²)=o(Q/log Q) bad integers, and therefore o(Q/log Q) bad primes. The denominator estimate uses the asymptotic assumption; it is not an unconditional bound for small B.

The R226 rational-grid lemma was already in the cited work. This inverse and exceptional-class count do not appear in the earlier specialist notes checked here. The conclusion certifies the chosen three-row interval for almost all candidate q in the stated asymptotic range. It proves a first crossing semiperfect only when the actual E lies in that interval after the specified shift and any auxiliary coin sum; it does not force that target condition.

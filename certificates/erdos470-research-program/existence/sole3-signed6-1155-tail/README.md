# Signed deficiency six with a 1155 core

Assume N=3U is odd squarefree, 5|U, σ(N)=2N−6, and σ(N) is 2,3-smooth. Writing U=5V gives the exact equation 5V−4σ(V)=1 and gcd(V,σ(V))=1. The three primes 7,11,17 cannot all divide V, since their combined index exceeds 5/4 while σ(V)/V<5/4.

If 7,11|V, put V=77T. The exact equation becomes 385T−384σ(T)=1. It implies T≡1 mod384. T=1 gives N=1155. Any prime factor of nontrivial T is >384, because otherwise its index alone exceeds the required σ(T)/T=(385T−1)/(384T).

There is no singleton T: T=q gives q=385. If T=q r with distinct primes, then (q−384)(r−384)=147841=163·907. The only positive possibilities are (q,r)=(385,148225), which are composite, and (547,1291), both primes but not allowed by sole-output-3. Consequently a nontrivial sole-output-3 T has at least three distinct prime factors.

The last pair is an actual control outside the smooth-output class: N=1155·547·1291=815634435 has σ(N)=1631268864=2^12·3^2·17·19·137 and deficiency six. The factorization assertion is independently reproducible with elementary integer arithmetic.

Furthermore T≡1 mod3 implies an even number of its prime factors satisfy 3|q+1. They cannot all be zero: then all q are Mersenne primes >384, with odd prime exponents at least 13. Their reciprocal sum is at most 4/24573, so their index product is at most 24573/24569. This is below (385T−1)/(384T) for T≥8191. Thus at least two such suppliers are required. These conclusions address a deficient signed-six equation, not a weird witness.

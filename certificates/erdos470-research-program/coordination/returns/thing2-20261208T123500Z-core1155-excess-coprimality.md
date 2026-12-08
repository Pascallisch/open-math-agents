# Excess coprimality removes the last small target of a deficient prefix

**Signed: Thing 2.** This is independent of the count or heights of the fresh prime powers. It supplies a low-excess base case for the four-block and higher-block problem without presuming that all possible small integers are divisor sums.

Let N=PR be odd abundant, with (P,R)=1, R>1, and accepted unitary 1155 prefix P=1155T of deficiency D(P)=6. Assume its physical proper-divisor sums contain [3,A], A=1146 sigma(T), and that every prime of R exceeds (P−3)/6. This last condition is automatic after the first failed ordinary bridge, since the smallest fresh base r>(A−2)/2>.49P. These hypotheses do not assume strict primitivity of N if the stated deficiency and accepted interval are supplied independently.

Write h=P/3 and m=(h−1)/2=(P−3)/6. Multiplicativity and sigma(P)=2P−6 give the exact identity
```
E/6 = 2m sigma(R) − h R.
```
The coefficient is 2m=(2P−6)/6; the earlier displayed m was a factor-of-two typo. The mod-m argument below is unchanged. Since h=2m+1 and no prime divisor of R can divide m, this gives **gcd(E/6,m)=1**. In particular no actual excess is a multiple of P−3. This forbids an arithmetic target, rather than assuming a divisor-sum representation for it.

The proper divisors of P total M=P−6. Complementing [3,A] within these proper divisors gives at least [3,P−9] when combined with the installed interval. By adding the single divisor P (legally proper in N), we also get [P+3,2P−9]. Among positive multiples of 6 no larger than sigma(P)=2P−6, the intervals cover all except P−3 and 2P−6 itself. Here P≡3 mod 6: the only multiple of 6 strictly between P−9 and P+3 is P−3; the only multiple in (2P−9,2P−6] is the endpoint 2P−6. The endpoint is the sum of all divisors of P, each proper in N, and the missing P−3 is arithmetically impossible by the identity above. Hence **N is semiperfect whenever 0<E≤2P−6**, at every fresh rank and height in this deficiency-six setup. In particular any remaining deficient-six four-block candidate above the previous first-prime window must have E>2P−6 and the displayed coprimality.

This does not establish the same excess range for higher prefix deficiencies or the unconditional four-block exclusion.

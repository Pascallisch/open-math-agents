# First-abundance overlap: first return, 2026-12-06

Scope: odd strictly primitive abundant N; E=σ(N)−2N>0. This is a partial result, not a proof of universal overlap. No claim is made about the positive-count criterion.

## Exact small-excess classification

Let r be the least prime factor of N and suppose E<2r. Then N is semiperfect if and only if one of the following holds:

* E=1;
* E is an odd prime factor of N;
* E−1 is a prime factor of N.

Proof. N is composite. Every proper divisor of N below 2r is 1 or a prime factor: any composite divisor is at least r²≥3r. A sum below 2r can contain at most one prime divisor, because two distinct odd primes dividing N are at least r and r+2. The possibilities are therefore 0, 1, q, or 1+q with q|N prime; every such divisor is proper. Since E>0, this yields exactly the listed cases. Semiperfection is equivalent to representation of E by complementation among the proper divisors.

In particular E=1 always overlaps, and E=r or E=r+1 always overlaps. On the other hand, any first-abundance example with 2≤E<r would itself be an odd weird number; no such example is asserted here. E=2 would be weird for every odd abundant N, because the only odd proper divisor at most 2 is 1. For E=2, σ(N)=2(N+1), gcd(N,σ(N))=1, N is nonsquare, and σ(N) is divisible by 4. The nonsquare conclusion follows from σ(N) odd iff N is a square; the divisibility follows since N is odd. For every p|N, writing h=N/p^v_p(N), one also has σ(h)≡2 (mod p). These are necessary constraints, not an exclusion proof. They show exactly why a general argument cannot simply assume an initial interval of proper subset sums contains 2.

## Local interval/progression overlap certificate

For any p|N write m=N/p, h=N/p^v_p(N), d=2m−σ(m)>0 and E=σ(h)−pd. Pick any K with 0≤K≤floor(E/p) such that [0,K] is contained in S*(m). Suppose an actual subset-sum interval [u,v] is contained in S(h). If

    ceil(max(u,pd)/p) ≤ floor(min(v,p(d+K))/p),

then A∩B is nonempty. Indeed choose an integer j in this range. pj∈S(h), and complementing that subset among the divisors of h gives σ(h)−pj=E−p(j−d)∈S(h). Setting t=j−d puts t in [0,K]⊂A and t in B. This is an adaptive, exact translated-interval certificate; it does not use or imply any global positive margin. In particular, an interval of width at least p−1 is useful only if it actually reaches the progression segment [pd,p(d+K)]; width alone is insufficient.

First abundance gives 0<E=σ(h)−pd<σ(h), and because h is a proper deficient divisor, σ(h)<2h. Thus floor(E/p)<h≤m, so throughout A's truncated range full and proper subset sums of m coincide. This simplification does not show [0,K] exists: for odd m>1, 2 is absent, so a literal full interval beginning at 0 has K≤1. Accordingly the certificate must be applied to translated intervals, residue classes, or sparse selected values if it is to go beyond this limitation.

## More flexible sparse certificate

More generally, if X⊂S*(m)∩[0,floor(E/p)] and Y⊂S(h) are explicitly certified, then any point of

    p(d+X) ∩ Y

is an overlap, by the same complement argument. With X a translated integer interval [a,b], the exact interval test is obtained above by replacing pd,p(d+K) with p(d+a),p(d+b). The translated form allows large central runs without requiring the impossible prefix value 2. Residue-class and finite-union versions follow by testing the indicated arithmetic progression against each certified interval. This is a computational certificate schema, not an existence proof for a suitable p or intervals.

## Remaining obstruction

First-abundance inequalities constrain the target E but have not been shown to force a certified interval/progression hit for any prime. In particular small excess with E<r would require a separate impossibility proof, not merely an estimate of subset-sum density. A concrete N in that regime would require immediate director and Dot verification; none has been found or claimed in this return.

## Finite check

Run `python3 first-abundance/small-excess-scan.py 1000000` from research-race. An odd-divisor-sum sieve followed by all prime-direction predecessor checks returns 324 strictly primitive abundant odd numbers through one million and none with E<2r. The least observed excess is 6 at N=8925=3·5²·7·17 (r=3), at the excluded endpoint E=2r; it is represented as 1+5. This finite check does not establish a general lower bound.

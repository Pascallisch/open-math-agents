# Fixed excess in full odd-prime first crossings

Fix an odd deficient H>1. For x exceeding its prime divisors, multiply H by every odd prime in increasing order starting at x until the first abundant product N=HP; let E=σ(N)−2N. For every fixed bound B, once x is sufficiently large (depending on B and H), any 0<E≤B must equal 2H. If x>2H and E=2H, then N is weird. This handles fixed excess only; it does not eliminate the case E=2H or bound a growing excess.

The eligible block [x,2x] is still part of the deficient prefix for sufficiently large x: its reciprocal prime mass tends to zero while I(H)<2 is fixed. By the prime number theorem in fixed arithmetic progressions, for each finite prescribed collection of odd prime powers r^j there is a distinct q in this block with q≡−1 mod r^j. Include r^{v_r(H)+1} for every r|H and r for every odd r≤B not dividing H.

Consequently, for r|H, the equality E=σ(N)−2N gives v_r(E)=v_r(H): the chosen block makes v_rσ(N)>v_r(H), while all new primes exceed the factors of H. For r≤B not dividing H, r|σ(N) and r∤N, so r∤E. Also the number of new odd primes grows without bound, so 4|σ(N) and E≡2 mod4. If E≤B its only possible odd prime factors are those of H and their valuations match H, while v_2(E)=1. Hence E=2H.

When x>2H, every divisor of N at most E=2H is a divisor of H, and their total is σ(H)<2H. Thus E is not a proper-divisor subset sum and the abundant N is weird.

As a concrete instance, H=5 and M=2 have Dcrit=5/3<2. Every bounded excess is eventually 10; if this exact value is attained, it is a weird witness. This is a conditional exact target, not an assertion that it is attained. The PNT argument is for fixed B and does not address B growing with x.

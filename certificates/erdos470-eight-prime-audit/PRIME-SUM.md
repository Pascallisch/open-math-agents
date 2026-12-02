# The last primes in the three prime-sum alternatives

Let n = Mxyztw, M = 815634435, have five increasing prime factors after M, and suppose E = σ(n)−2n = M+x+y+k with k = −5, −3 or −1. In the surviving large-spread case z−x ≥ M−10, **both t and w must exceed E**. The remaining ranges satisfy

| Quantity | Upper bound |
| --- | ---: |
| x | 864,422,822 |
| y | 917,238,237 |
| z | 1,729,262,360 |
| t | 3,262,537,487 |
| w | 4,893,805,406 |
| E | 2,544,896,778 |

An independent bounded calculation excludes the entire prime-sum family with x ≤ M+100,000. In the outstanding range n < 1.786 × 10⁵⁵. [Nine outer alternatives](OUTER-RESIDUAL.md)

## When more than one prime lies below the excess

Put a = E−M and q = x+y = a−k. The earlier certificate gives E < 3x and 2M+17 ≤ a ≤ 2,157,965,873. If any of z,t,w is less than E, the odd difference E minus that prime must be a hole of the divisor sums of M. The known relation z = a−h with h ∈ {−8,−4,−2,2}, and ordering z ≤ t ≤ w, show that every such prime belongs to the set {a−2,a+2,a+4,a+8}. Equality with the even E is impossible. The congruence on E restricts a to 3 or 27 modulo 36.

If all three primes lie below E, fix three distinct possible values z,t,w and put v = Mztw, C = σ(v) and D = 2v−C. The equation for the remaining two primes is

    Dxy = C(q+1)−E.

A segmented prime sieve and an independent full-interval sieve find 257,112 prime triples. For the three possible q these give 771,336 equations. None has an integral xy.

Next suppose exactly z and t are below E. Fix z,t,q and put v = Mzt, C = σ(v), D = 2v−C. Write P = xy and H = Pw. Then

    2vH+E ≡ 0 modulo 8C,
    C(P+(q+1)w+q+1) = DH+E.

The first statement follows from 8 dividing (x+1)(y+1)(w+1). In the second, put B = (DH+E)/C−(q+1). Then P and (q+1)w are roots of X²−BX+(q+1)H = 0. Integer roots also require q²−4P to be a square.

The allowed x lies between max(M−4,⌊E/3⌋+1,q−(S−23)) and ⌊(q−1)/2⌋, with S = 2M−6. Thus P lies between the values of x(q−x) at these endpoints. For any permitted P,

    w = [C(P+q+1)−E] / [DP−C(q+1)].

The denominator must be positive. Independent bounds on the numerator, denominator and P confine H to an integer interval. Combining this interval with the single residue class modulo 8C/gcd(2v,8C) gives very few possible H. The C++ verifier tested 9,651,018 choices of z,t,q. The gcd permitted 4,031,130; the full product bounds retained 7,083 choices, each with exactly one product. None gave an integral completion. The Python replay uses the narrower interval obtained by monotonicity of H as a function of P. Its derivative has negative numerator whenever DP ≤ 2C(q+1) and C(q+1)>E, which it checks directly.

## Bounds when both primes exceed E

Each upper bound follows by making the primes as small as the specified coordinate allows and evaluating the abundancy ratio. For fixed x, a lower coordinate tuple is

    (x, x+2, 2x−5, M+2x−2, M+2x).

It is deficient when x = 864,422,823. For fixed y use x₀=M−4, q₀=x₀+y and the tuple (x₀,y,q₀−7,M+q₀−4,M+q₀−2). It is deficient at y = 917,238,238.

For fixed a, let l=⌊(M+a)/3⌋+1. For a fixed sum q≥a+1, the product xy with x≥l, x<y is at least l(q−l). Thus the multiplier (1+1/x)(1+1/y) is at most (1+1/l)(1+1/(a+1−l)). This upper bound and the three lower values a−2, M+a+1, M+a+3 decrease the abundancy bound as a grows. At a = 1,729,262,353 the upper bound is at most 2. This gives the displayed z bound and, upon applying E ≡ 6 or 30 modulo 36, the displayed E bound.

Let x₀=M−4, y₀=M+26 and q₀=x₀+y₀. The four coordinates (x₀,y₀,q₀−7,M+q₀−4) are lower bounds for x,y,z,t. They give a deficient prefix u, and w < σ(u)/D(u) by monotonicity of abundancy. To bound t, use the same first three coordinates and the last two t,t+2. The integer checker locates the last value at which this bound can be abundant.

## The bounded all-cases replay

To exhaust x ≤ M+100,000, the condition E < 3x gives y ≤ 2x−M+4. For each prime pair, eligible k and z = x+y+k−h, the exact two-terminal equation is tested independently of the cluster exclusions above. Writing v = Mxyz, C = σ(v), D = 2v−C and H=tw gives 2vH ≡ −E modulo 4C and t+w = (DH+E)/C−1. A bound on H follows from w = (C(t+1)−E)/(Dt−C). The product t·w is decreasing up to the positive diagonal where t=w, as follows by differentiating. The search handled 2,216,877 prime-triple and excess choices, of which 597,295 passed the gcd. None reached even the smallest admissible product. This leaves x > 815,734,435 in the three prime-sum alternatives.

## Reproduce

Use Python 3.9 or newer, a C++17 compiler, and GMP with C++ headers.

    python3 -IB prime_sum_three_close.py
    g++ -O3 -Wall -Wextra -Werror -std=c++17 audit_prime_sum_three_close.cpp -lgmpxx -lgmp -o /tmp/erdos-three-close
    /tmp/erdos-three-close
    g++ -O3 -Wall -Wextra -Werror -std=c++17 prime_sum_one_close.cpp -lgmpxx -lgmp -o /tmp/erdos-one-close
    /tmp/erdos-one-close
    python3 -IB audit_prime_sum_one_close.py
    python3 -IB prime_sum_bounds.py
    python3 -IB prime_sum_window.py 100000

Codex prepared and checked these reductions for Pascal Wallisch, using the team's nine affine alternatives and previous prime-gap exclusions.

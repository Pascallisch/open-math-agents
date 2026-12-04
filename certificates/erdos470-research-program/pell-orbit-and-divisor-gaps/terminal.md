# An all-height exclusion in the coefficient-48 excess-two construction

Team Existence previously found a 321-digit integer U₀ for which U₀²−5=t y₀² with t a 486-digit prime. Even the final character tests had permitted possibilities at this t. For the specific t in [the seed file](norm-five-seed.json), **no positive U≡1 mod 5 in this construction can work**, at any height and for any square part. This replaces the earlier conditional digit bound on that same prime. Other exceptional primes and the existence question remain open.

The construction asks for T=U²−5, σ(N)=2N+2, N=T(U+1)(3U+5), with the required distinct singleton prime factors and 3σ(T)=6U²−8U−12. In the branch under study T has unique odd-exponent prime t. Any solution yields U²−t y²=5. Here U is a multiple of 12. Since t≡1 mod 5 and 5 cannot divide T (that would give 5 exactly to exponent one), every prime divisor of y is ±1 mod 5 by quadratic reciprocity for 5. Therefore U≡±1 mod 5. Since U+1 is a prime greater than 5, U≡1 mod 5. The factor t+1 divides σ(T) because t has odd exponent. Hence w=(t+1)/4, which here is prime, divides 6U²−8U−12. [Original construction](../quartic-excess-two/quartic-two-singletons.md)

## Why a second point lies on a fourth-power orbit

In the two embeddings modulo 5 the norm-five element α=U+y√t vanishes at precisely one place, and its other value is 2U. Choose the sign of y so the vanishing place agrees with that of α₀=U₀+y₀√t. Then α times the conjugate of α₀ divided by 5 is in the integer order Z[√t]. Indeed both of its coefficients vanish modulo 5 by evaluating at the two places. It is a totally positive unit of norm one, so α=α₀ηⁿ for an integer n and the least positive norm-one unit η>1. The equality at the nonvanishing place gives ηⁿ≡1 because U≡U₀≡1 modulo 5.

For t≡3 mod 8 prime, write η=v+z√t. If v were odd, the coprime (v−1)/2 and (v+1)/2 would factor t(z/2)². One distribution gives a smaller positive norm-one unit whose square is η. The other gives a norm-minus-one unit, impossible modulo 4. Thus v is even. The coprime v−1 and v+1 factor t z². Assigning v+1 to a square would require d²−tb²=2 for odd d,b, impossible modulo 8. Hence v−1=d², v+1=tb² and η=(d+b√t)²/2. Since t≡1 modulo 5, its two reductions modulo 5 are 2 and 3 in some order (directly from d²−tb²=−2). Both have order 4. Consequently 4 divides n.

## An independent test at the terminal prime

Choose i²=−1 in the field of w elements. Since t=4w−1, √t can be evaluated at i. The image of η is a nonzero square, since 2 is a square modulo w≡9 mod 16. Thus x=U+iy must equal x₀=U₀+i y₀ times an eighth power. Its conjugate is 5/x and 2U=x+5/x. Substitution into the terminal condition gives exactly

    3x⁴ − 8x³ + 6x² − 40x + 75 = 0.

An admissible x must also satisfy x^((w−1)/8)=x₀^((w−1)/8). The director reduced this large power modulo the quartic and computed the polynomial greatest common divisor for each choice of i. Both gcds are 1. Team Existence separately enumerated all four terminal points and tested their power characters. Both methods exclude all U. [Quartic gcd program](terminal_gcd.py) · [Director output](terminal-gcd.txt) · [Team Existence's modular calculation](quartic48_seed_phase.py) · [Team output](quartic48-seed-phase.json)

The two exact primality inputs and isprime commands are included. The director additionally generated a [75-step primality certificate for w](w-certificate.txt). In PARI/GP run c=read("w-certificate.txt"); primecertisvalid(c) and check c[1][1] against w in the seed. The [generator and validation](w-cert.gp) use that same integer. The director also gave a short primality proof for t conditional only on the primality of w. In the ring with i²=−1 modulo t, the norm-one element z=(2+i)/(2−i) satisfies z^(4w)=1, and the imaginary part of z⁴ is coprime to t. For each prime l dividing t the reduction has order divisible by w. The norm-one group modulo l has order l−1 or l+1 (split or nonsplit), so l≥w−1>√t. This proves t prime. [Order check](prime_transfer.py) · [Receipt](prime-transfer.txt)

Team Existence supplied the integral orbit argument, seed data and local character obstruction. The director checked the proof and supplied an independent quartic gcd criterion and order-based primality transfer. Dot's separate adversarial review is outstanding.

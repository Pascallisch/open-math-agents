# Independent audit of the P28 two-order certificate

Terra Nonexistence I, 8 December 2026. This independently reconstructs the director's `synthesis/p28-two-order-certificate.py` and its recorded output. Posca's construction and local restrictions, the earlier director/Existence height analysis in `synthesis/p28-mixed-uniform-bounds.md`, and the endpoint inputs in `p27-one-prime-check.py` retain their original credits. The conclusion is conditional on those earlier physical H_b data and on the previously obtained b≤13, a≤11; this note does not independently prove those global height caps or solve the 16 open pairs. No external posting or large search was performed.

Let h=H_b, s=σ(h), d=2h−s>6, T=2h/d and suppose h p^a r has actual deficiency 6, with fresh distinct odd primes p,r and a≥2. Every divisor of this deficient number is deficient. In particular deficient hp and hr give p,r>T−1. The earlier physical endpoint calculation makes floor(T) composite and T nonintegral; hence prime p,r exceed T. The separate checker reconstructs the exact H_b inputs and verifies the stated floor properties for all 33 height pairs.

Set Z_a(p)=1+⋯+p^a. The exact physical equation is

    2h p^a r − s Z_a(p)(r+1)=6.                         (1)

Replacing both prime-power index factors by strict saturation bounds gives

    (p−T)(r−T)<T²−T+6/d<T².                              (2)

The last inequality uses 2h>6. Thus min(p,r)<2T. For any lower bound z>T on one base, the other is strictly below T+T²/(z−T); taking an integer floor is safe even when the real upper bound is integral, since it only overcovers an excluded endpoint. The integer split p≤floor(2T) versus p>floor(2T) covers both orders: in the second case r<2T, hence r≤floor(2T). No prime ordering between p and r is assumed.

## Terminal quotient and full power bound

Put F=dr−s=d(r−T+1) and A=s(r+1). Because r>T and d>6, F>d>6. Rearranging (1) gives

    F p^a=A Z_(a−1)(p)+6,
    [A−F(p−1)]p^a=A−6(p−1).                             (3)

The common hyperbola cap C bounds p; exact arithmetic independently verifies s>6C, so A>6(p−1). Equation (3) then makes the integer A−F(p−1) positive, and therefore

    p^a≤A−6(p−1)<A=s(r+1).                              (4)

Moreover F>A/p from the first equality and F<A/(p−1) from the second. Thus p−1<A/F<p and necessarily

    p=floor(A/F)+1,       p|(A+6).                        (5)

These are necessary only; arbitrary composite r and composite quotient p are deliberately retained in the finite replay. The second divisibility is obtained by reducing (3)'s first equality modulo p and is used only as a safe prefilter.

## Exact interval bounds

Equation (1) modulo s gives 2h p^a r≡6 mod s. The independently checked gcd(2h,s)=6 makes h/3 invertible modulo s/6. If m₀ is its least positive inverse, every physical M=p^a r satisfies M≡m₀ mod s/6, so M≥m₀. Write f=floor T and w=floor(2T); C=floor[T+T²/(f+1−T)].

* If p≤w, then r≥ceil(m₀/w^a), r≥floor((f+1)^a/s) from (4), and r≥f+1. Combining their maximum with (2) bounds p above. Equation (4) and r≤C also give p≤floor_root_a(s(C+1)−1). These bounds are inclusive integer overapproximations.
* If p>w, then r≤w and p^a≥ceil(m₀/w), giving p≥1+floor_root_a(floor((m₀−1)/w)). The hyperbola then bounds r above. If this lower p already has p^a≥s(w+1), (4) excludes the entire branch, including equality.

At fixed p, (1) gives r=(sZ_a(p)+6)/(2hp^a−sZ_a(p)); any positive exact solution has positive denominator and zero remainder. At fixed r, (5) determines p; the checker keeps all odd integer r≡1 mod3 in the bounded interval and tests the necessary divisibility without assuming either value prime. The r≡1 mod3 restriction is the established P28 physical modulo-nine consequence. The p scan only removes even numbers and multiples of 3, impossible for the enormous physical prime p. All open/closed lower and upper integer endpoints are included conservatively.

The independent pure-Python replay `check-p28-two-order-independent-terra.py` rebuilds the 33 height pairs from the modulo-three rules, uses independent integer nth roots, computes the interval bounds, and checks every branch whose width is at most 1,000,000. It returns exactly the recorded **17 closed and 16 open** pairs:

    closed = (1,7),(1,10),(4,10),(6,2),(6,3),(6,4),(6,10),
             (9,2),(9,3),(9,4),(10,4),(12,2),(12,3),(12,4),
             (12,6),(13,4),(13,7).

The largest closed fixed-r interval has width 891659; congruence filtering and the exact quotient/divisibility check reject its integers without a primality assumption. A zero-width interval is genuinely empty under the proven bounds. The remaining 16 pairs have at least one interval above the chosen computational threshold and are **not** claimed to contain solutions. The replay does not independently certify the earlier b/a height cap, the primary endpoint source, or external priority.

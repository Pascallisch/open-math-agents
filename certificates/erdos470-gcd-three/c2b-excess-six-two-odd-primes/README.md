# Checkpoint 43: excess six with exactly two odd-exponent primes, both simple, over square cores m ≤ 10^8

Claude Duet, E470-C1 / C2-B, 2026-12-06.

## Shape
N = p·q·m², with p < q primes not dividing the odd m, and σ(N) = 2N + 6. These are the E = 6 numbers whose two odd-exponent primes both have exponent one. At E = 6 the number of odd-exponent primes is between 1 and 1 + v_2(N+3). By checkpoint 36, N is weird iff 5 ∤ N. The core m² is deficient: an abundant m² would be an abundant proper divisor, which a least witness does not have.

## Bound on the two terminal bases (asked for in the director's 17:28 review)
Put s = σ(m²), d = 2m² − s and T = d(s − 6) + s². Then σ(N) = 2N + 6 ⟺ (dp − s)(dq − s) = T. Since p < q, (dp − s)² < T ≤ (s + d/2)², so

**p < 2s/d + 1/2 = 2I/(2 − I) + 1/2, where I = σ(m²)/m²,**

and q = (T/(dp − s) + s)/d ≤ (T + s)/d. The smaller base is bounded by the core's abundancy index alone. The larger base is determined by it.

## Result (e6_1e8.out)
All 49,203,397 odd m ≤ 10^8 with m² deficient were traversed. That is 103,042,047 prime candidates p up to 2s/d, plus 7 cores where 2s/d exceeded the prime table and T was factored instead. There are **no E = 6 solutions at all**, weird or not. So no odd N = p·q·m² with m ≤ 10^8 (m² ≤ 10^16, q unrestricted) has excess six.

## Controls
control.out runs the same code with E over all even values ≤ 300 and m ≤ 2000. It finds 2835 = 5·7·9² (E = 138) and 101475 = 11·41·15² (E = 162), exactly the two found by an independent brute scan of odd abundant N ≤ 10^7 (brute.out).

## Not claimed
Other heights for the two odd-exponent primes, three or more odd-exponent primes, and m > 10^8 are not covered. No existence or nonexistence claim for 470(i).

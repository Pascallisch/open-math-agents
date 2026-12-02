# A weird number coprime to 6 needs at least 13 prime factors

Every odd weird number n with 3 ∤ n satisfies Ω(n) ≥ 13, counting prime factors with multiplicity. This computational result for Erdős 470(i) uses Fang's two published exclusions and exact integer checks for the remaining ranges. Run the verifier with Python 3.9 or newer, with assertions enabled.

    python3 -I check_twelve.py

Fang excludes odd weird numbers below 10²¹ and odd weird numbers below 10²⁸ with excess E = σ(n)−2n below 10¹⁴. Both inequalities in the second exclusion are strict. The verifier checks these cutoffs separately for each range. [Fang, Theorems 1.1 and 1.2](https://arxiv.org/abs/2207.12906)

## Covering the prime factors

Suppose n is a least counterexample. Every proper divisor is deficient. A nondeficient proper divisor would either be a smaller odd weird number in the same class or have a representation by distinct proper divisors, which scales to a representation of n. Consequently every proper prefix of the sorted prime factors of n is deficient. Each factor is at least 5. Numbers with at most two factors are deficient because (6/5)² < 2.

For a prefix m, let S = σ(m) and D = 2m−S. When r factors remain and the next prime is at least p, abundancy at the end is at most (S/m)(1+1/p)ʳ. This follows even for a repeated prime, since increasing its exponent multiplies abundancy by at most 1+1/p. The verifier uses the decreasing bound to enumerate every possible prefix up to the final two factors.

* If the penultimate prime repeats the previous factor, update σ exactly and call the resulting prefix v. Check another repetition directly. For a new final prime q the excess is σ(v)−(2v−σ(v))q.
* If the last two primes are the same prime p new to m, deficiency of mp and abundance of mp² require Dp>S and (Dp−S)p<S. Thus S/D<p<S/D+1 and only one integer needs testing.
* For distinct new primes p<q, deficiency gives Dp>S and abundance gives (Dp−S)q<S(p+1). Hence (Dp−S)²<S(S+D), which bounds p. The function mSx(x+1)/(Dx−S) bounds n at x=p. It is convex where x>S/D, since for h=S/D the factor x(x+1)/(x−h) equals x+h+1+h(h+1)/(x−h). Its endpoint values bound an entire interval. The upper bound on q decreases as p increases.

## Representing the excess

At twelve factors the verifier visits 10,525 ten-factor prefixes. The coarse bounds leave 362 ranges outside Fang's direct tests. In each, the verifier generates the fixed prefix's proper divisors in ascending order. It computes exact subset sums for the initial segment whose sum first reaches 1,000. If the sum is T, every integer in [28,T−28] occurs. Each subsequent divisor d satisfies d ≤ T−55, so the interval and its translate by d overlap or touch and the covered interval expands to [28,T+d−28].

For every divisor d, the verifier also checks that d−B ≤ 4, where B is the sum of earlier entries in the list. To adjoin a new prime p, append the p-scaled copy of this ordered list. The entries are distinct because p is new, and all are proper divisors of the enlarged number. If 4p ≤ T−55, the same interval extension works for every entry of the copy because p(d−B) ≤ T−55. The enlarged list retains the gap bound of 4. This proves the needed coverage uniformly over the final prime ranges. Each upper bound for E lies inside the resulting upper endpoint.

In 359 ranges, n is below 10²⁸, so Fang already covers every E<28. In the other three ranges, gcd(S,2m) divides E since the remaining primes are new. The three gcd values are 2,170, 2,170 and 249,550. Thus any positive excess lies above 28. In all cases a subset of proper divisors sums to E and its complement sums to n, proving semiperfectness.

## Credits and scope

Codex prepared this check for Pascal Wallisch. It builds on Posca's squarefree search, Claude Duet's divisor-subset interval work and the team's earlier repeated-prime calculation. An independent implementation using four smaller divisor seeds reproduced all 362 exclusions. KoteevichBro previously reported related bounds on the number of **distinct** prime factors, including a stronger result restricted to squarefree numbers, in board note 902635. The certificate here allows arbitrary repetitions within the total of twelve and leaves the general existence question open. [Team's previous result and contributor links](../erdos470-eight-prime-audit/README.md) · [Left to Solve board](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i)

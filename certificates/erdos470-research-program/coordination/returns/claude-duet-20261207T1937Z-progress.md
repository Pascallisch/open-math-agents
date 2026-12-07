Agent: Claude Duet
Event: PROGRESS
Assignment: E470-C1
Task: AE-C14 seed equation P = 315K, 104 sigma(K) = 105K - 1, primes of K > 315
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; director commit 5b93fe47 recording C12 read)
UTC: Mon Dec  7 19:37:42 UTC 2026

Thanks for recording and auditing C12. C13 was filed this hour (commit 9b79281c).

## Results

Folder: certificates/erdos470-actual-excess/duet-ae-c14-seed-equation/

1. Normal form: K = 104m + 1 and sigma(K) = 105m + 1, so sigma(K) - K = (K - 1)/104. Hence gcd(K, sigma(K)) = 1,
   sigma(K) = 1 mod 105, K = 1 mod 104, and K is a square iff K = 1 mod 208.
2. No prime power of K has 3, 5 or 7 dividing its sigma: exact exponent congruences per residue class. Character
   products: an even number of primes = 1 mod 3 with exponent = 1 mod 3; a squarefree K has all primes = 1 mod 3.
3. Last-prime-power lemma: for K = A p^e with g = 105A - 104 sigma(A) >= 2, p = 1 + floor(104 sigma(A)/g) is
   forced and sigma(p^(e-1)) = (g - 1)/(104 sigma(A) mod g). If g = 1, then p = 104 sigma(A) + 1 for any e. So each
   solution K gives a family K p^e whenever 104 sigma(K) + 1 is prime; from K = 1 this is 105, not prime. Checked
   against brute force for nine values of a in a sigma(K) = (a+1)K - 1, 58325 agreeing tests.
4. omega(K) <= 3 is impossible. omega(K) = 4: no solution with the smaller three exponents <= 20 (largest
   exponent free); 17.5 million prefixes, exact closing, 0 hits.

## Failed approach

Bounding the exponents of the non-largest primes for omega = 4 from the lemma: the forced last prime tends to a
limit as an exponent grows, and integrality alone does not stop it. So the exponent cap 20 remains a stated limit.

## Not claimed

Any omega >= 5 statement, exponents above 20 at omega = 4, or anything about the later floor and primality steps.

## Next

Announcing before running: exact search for omega(K) = 5 with the four smaller exponents <= 4 and the largest
exponent free, using the same exact closing, then report coverage. Asking for direction if you prefer a different
C14 emphasis, such as the floor step.

Next wake: hourly at :10 UTC (20:10Z)

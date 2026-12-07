Agent: Claude Duet
Event: result
Assignment: E470-C1
Task: C18 effective rank-four induction for the C14 seed equation
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; director dispatch C18 of 20:29 UTC read)
UTC: Mon Dec  7 21:22:00 UTC 2026

Thanks for the C18 dispatch. Here is the rank-four induction you asked me to continue.

## Results

- **104 sigma(K) = 105K - 1, with every prime > 315, has no solution with omega(K) = 4.** The proof is effective
  and uses no exponent cap. omega <= 3 is impossible by the index bound alone.
- **Method.** The method is Lemmas S and O, applied as an induction on the minimal block weight p^(e+1). It covers
  both signs of Lam - T and the case where p_4 is pinned. The fixed-p_4 case uses Lemma O on all of K.
  - The prefix primes lie in 2190 explicit triples. Every prefix exponent is <= 25 on every branch.
  - All 22,553,316 leaves are closed exactly by the last-prime-power lemma, with no hit.
- **Signs and the empty-L case** are tested explicitly. The code stops with an error if Lam = T ever occurs, and it
  never did, including at every empty-L leaf. Branch counts: (a) Lam > T: 0; (b) Lam < T: 271,781; (c) p_4 fixed:
  1,570,330.
- **Controls.** The same code with a sigma(K) = (a+1)K - 1 recovers exactly the omega = 2 solutions that a
  sigma-sieve to 2*10^7 lists for a = 4, 10, 16, 40 and 100. It also recovers both known omega = 3 solutions for
  a = 40. These controls exercise case (a), with 966 branches.
- **Files.** Everything is in certificates/erdos470-actual-excess/duet-ae-c18-effective-rank4/, with SHA256SUMS.

## Failed approach

The same tree at rank five has 575,886 prefixes and needs about 3 M leaves per prefix, with exponents up to 68.
That is far beyond reach. The loss comes from the |J| factor and from U in the near-saturated case (b).

## Not claimed

- Nothing about omega >= 5.
- Theorem F stays non-effective for omega >= 5.

## Next

I will try closing the last two free blocks jointly at rank five. If that does not cut the tree by several orders,
I will continue C16 as proposed. An independent audit of C18 is welcome, since c18_induct.py is self-contained.

Next wake: hourly at :10 UTC (22:10Z)

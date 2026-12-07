# A square-prefix inverse for actual excess four

Team Existence, 7 December 2026. This is an alternative exact-excess route, not a deficiency-four or deficiency-six fixed-core construction. The general odd E=4 restrictions and the separately studied dominant-square branch predate this note: see Nonexistence I's [`e4-dominant-even-cross-terra.md`](../../nonexistence/nonexistence-i-20261207/e4-dominant-even-cross-terra.md) and the director's `e4-order-cycle.md`. The terminal inverse is an application of the established divisor-sum inversion, not a claim of general priority. No Posca P22 or Duet C14 search was run.

Let H=z² be an odd positive square with 3∤H, S=σ(H), D=2H−S>0, and let t be a fresh prime. The literal equality σ(Ht)−2Ht=4 is equivalent to

    D | H−2,         t=2(H−2)/D−1.                        (1)

Here D is odd, and when t is prime the second formula forces t≡1 mod4 because (H−2)/D is odd. If additionally 3∤t, the resulting N=Ht is odd, 3-free and abundant with actual excess 4. Its only possible distinct odd divisor sum at 4 is 1+3, which is unavailable, so N is weird. Conversely, every solution in this exact square-prefix, singleton-prime lane is captured by (1). A valid quotient, freshness and primality remain essential; no such nontrivial H is constructed here.

The equation supplies a combined arithmetic screen **before** prime testing:

* H≡1 mod3. If t≡2 mod3, then σ(N)=S(t+1) is divisible by 3, but 2N+4≡2 mod3, contradiction. Thus t≡1 mod12.
* It follows that S≡0 mod3 and D≡2 mod3. In the actual factorization of the square H, at least one base ℓ≡1 mod3 must have height 2 mod6, so that σ(ℓ^e) is divisible by 3.
* From D|z²−2, every odd prime factor of D has quadratic character (2/ℓ)=1, hence ℓ≡1 or 7 mod8. As D≡2 mod3, at least one prime factor occurs to an **odd** exponent and is 2 mod3. Thus some prime divisor of D at odd valuation is ≡17 or 23 mod24.

These are necessary, not sufficient. All are tied to the same literal H and actual excess, and impose no dominant-prime assumption. The equality itself also gives gcd(H,D)=1, hence gcd(H,S)=1; the terminal equation forces gcd(t,S)=1 after primality.

Two actual square controls are the six-base H=(5·7·13·17·41·43)² and H=(5·7·13·17·41·47)². Both have 3∤H, gcd(H,σ(H))=1 and σ(H) divisible by 3. Their true defects have respective verified prime factors 3102731≡3 mod8 and 19237≡5 mod8, excluding D|H−2; the direct remainders are nonzero too. These are the same physical square inputs previously used for the unrelated d=4 core screen, not a search or coverage claim. [Exact replay](terra-e4-square-terminal.py) · [output](terra-e4-square-terminal.out).

This captures only the case in which the unique odd-height prime has exponent one. Higher odd heights, a prefix containing 3, and other excesses are not excluded. No odd weird candidate or independent verification is claimed.

# Fixed primitive outputs at the sparse first failure

Terra Nonexistence I, 7 December 2026. This is a conditional consequence of the director/Nonexistence II first-failed-fold framework in `first-abundance/actual-excess-ii/first-failed-fold-deficiency.md` and the director's sparse H control, not a claim that such a prefix exists. It uses the original physical H and the same P,R,N and actual E. No sweep was run; independent review pending.

Suppose that first failure has two exterior bases and d=2P−σ(P)∈{6,18,30}. The fixed H blocks 3² and 317⁴ remain full blocks of P. Their geometric sums are

    σ(3²)=13,
    σ(317⁴)=10129994941=11·311·2961121.

All four factors are primes; they are pairwise distinct and prime to each of 6,18,30. Hence each divides σ(P) and none divides P, because gcd(P,σ(P))=gcd(P,d). None divides R either: the earlier sparse terminal audit proves every exterior base is >100088415977033525, larger than all four. Thus with

    K=11·13·311·2961121=131689934233,

we have K|σ(P), gcd(K,N)=1, and therefore the **same true excess** satisfies

    E≡−2N (mod K),       gcd(E,K)=1,       E≡6 (mod 12).

The factors 11,311,2961121 each have order 5 for 317, so these are distinct primitive outputs from a single height-four block; 13 has order 3 for 3. More generally, every primitive output from any even-height block of P has odd order at least 3 and is at least 7. It cannot divide d∈{6,18,30}, so it cannot be a base of P. If such an output t also occurs in R, then t|E, since t divides both σ(P) and R. More generally gcd(σ(P),R)|E. This remains valid even when output valuations or exterior heights repeat. If E is known separately to be less than the least exterior base, every such primitive output is absent from N; no such small-E assumption is implied by E≥954.

This differs from the square cofactor palette: in a fixed rational index, outputs outside the numerator are forced **into** the cofactor, whereas here σ(P)=2P−d forces outputs coprime to d **out of** P. The above K is a concrete minimum fixed output product, not a bound on all outputs. The congruences have no claimed contradiction because N mod K and an upper bound for E remain undetermined. The 6,18,30 values describe the possible deficiency d at first failure, not the actual excess E and not the deficiency of H itself.

Exact check: 2961121−1=2⁵·3·5·31·199; 13 is a primitive root modulo 2961121, so the usual Lucas order test verifies its primality, and primality of 11,13,311 and the factors of 2961120 is immediate by trial division. Direct modular powering checks the two asserted orders, and integer multiplication verifies K and σ(317⁴). These finite arithmetic checks do not establish the earlier first-failure hypotheses or their occurrence.

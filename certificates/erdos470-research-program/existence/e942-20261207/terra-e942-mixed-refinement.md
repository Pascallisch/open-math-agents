# E942 mixed fourth-power/square: terminal filter and true-excess control

Internal working note. This continues the mixed-prefix construction in terra-e942-mixed-four-square.md and uses its H, prior prime certificates and notation. The seed and certificate attribution is recorded there. It is not a solution or a proof of weirdness.

For a hypothetical solution Q=H p⁴q²s to 104σ(Q)=105Q+157, reduce the actual equation modulo 13. Since 104≡0, 105≡157≡1, Q≡−1 mod 13. The fixed H is 8 mod 13 and is nonzero there, so p,q,s are nonzero mod 13, and p⁴q² is a square. Thus

    (s/13) = (−H⁻¹/13) = (8/13) = −1.

The already recorded mod-3 rule gives s≡1 mod3. Combining these with primality, freshness and the earlier lower bound s≥9009009009150351, fourteen integers survive below 9009009009150613. The replay checks a literal nontrivial divisor of each of the fourteen; it does not rely on a probable-prime test. Hence every physical solution in the fixed-p family has s≥9009009009150613.

Substituting this stronger lower bound into the previous monotone inequality and checking the two integer endpoints gives

    9009009009150352 ≤ q ≤ 308852647105033613603945475406.

This is a necessary interval for q, still much too large to treat by a broad local enumeration. At the output filters, q≡2 or 4 mod 7 and q≡12 or 144 mod 157 are also excluded because q²+q+1 would share a factor 7 or 157 with the forbidden output filter. These are necessary conditions only. No primes in the large interval were enumerated.

A positive physical control uses p=359683477262617, q=1000000000000000079, and s=9090909091052017. All are distinct, fresh primes, with Pocklington witness 2; for s the proven factors 13275019·14266943 of s−1 exceed √s. For the literal Q=H p⁴q²s and literal σ(Q), direct integer arithmetic gives

    gcd(Q,σ(Q)) = 1,
    gcd(σ(Q),105·157) = 1,
    104σ(Q)−105Q−157 =
      64412930701504928769628592820830839236114113952874199619360524645371848282708201339742642178765177163930537838152313713954752773944570.

Consequently the actual excess of N=315Q, using σ(315)=624 and gcd(315,Q)=1, is

    σ(N)−2N =
      386477584209029572617771556924985035416684683717245197716163147872231089696249208038455853072591062983583227028913882283728516643668362.

This is positive and much larger than 942. The whole-number gcd gcd(N,σ(N)) equals 3; the two coprimality statements above concern Q and the project's specified output filter. The control obeys the named mod-3 and mod-13 conditions, but does not establish inaccessibility of its actual excess.

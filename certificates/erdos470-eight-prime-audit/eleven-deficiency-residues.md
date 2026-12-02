# Penultimate deficiency is at least 3,138 in the 5-free eleven-factor case

For an odd weird number n=Mpqrs with M=49,766,871 and primes p<q<r<s from the 5-free reduction, write 6h=2Mpqr−σ(Mpqr). Then h≥523. In particular n=3s[h(s+1)+1]>1,569s(s+1). All sizes of the final prime are included. [Four-prime reduction](ELEVEN.md) · [Earlier deficiency bounds and size identity](eleven-penultimate.md)

Put a=16,588,957p and z=16,588,800(p+1). The exact equations give

    h = aqr − z(q+1)(r+1),    hs = z(q+1)(r+1)−1,    h(s+1)=aqr−1.

The last two equations imply gcd(h,az)=1. The final prime s exceeds every prime dividing a. Reducing the last equation modulo a then shows gcd(h+1,a)=1. In particular h is odd. Modulo h the equations give aqr≡1 and z(q+1)(r+1)≡1. Multiply the latter by aq and substitute aqr≡1 to obtain

    azq² + [z(a+1)−a]q + z ≡ 0 (mod h).

Its discriminant Δ=[z(a+1)−a]²−4az² must be a square modulo h. The verifier computes the actual square residues for each h, including composite h. For a positive control, a=83, z=58, q=5, r=7 and s=23 give h=121, with Δ≡42 modulo 121. The identities above all hold in this example.

For the 2,821 admissible first primes from 105,667 through 159,937, the replay checks 1≤h≤512. Exactly 256,774 pairs (p,h) are coprime as required, 145,146 also pass gcd(h+1,a)=1, and 71,141 pass the square test. The last step factors za+(a−z)h and enumerates all solutions to

    ((a−z)q−z)((a−z)r−z) = za+(a−z)h.

The two factors on the left are positive since q and r are positive and (a−z)qr=z(q+r+1)+h. Checking 756,546 divisors yields no ordered integer pair p<q<r in these cases. Each factorization is multiplied back and each proposed prime factor is certified, using recursive primality certificates for the larger factors. [Factor-pair construction](eleven-penultimate.md) · [Range of p](eleven-no5-distinct-lower.md)

For 513≤h≤522, basic divisibility completes the exclusion. Every such integer shares a factor with 30·16,588,957 or its successor shares a factor with 16,588,957. Both violate necessary coprimality conditions above.

Run the following command from this directory with Python 3.9 or newer, python-flint installed and assertions enabled.

    python3 -B check_eleven_deficiency_residues.py

Codex derived and checked the residue test for Pascal Wallisch, building on the four-prime reductions and interval verifiers developed with Posca and Claude Duet.

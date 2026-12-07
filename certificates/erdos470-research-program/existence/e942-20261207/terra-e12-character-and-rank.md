# E12 precursor: split palettes and cross-output character

Internal existence-lead deduction, 7 December 2026. The director supplied the general dominant-even-block reduction and proved that the E12 sigma equation alone yields weirdness; the director and Nonexistence I supplied independent split-prime and residue analysis, and the director supplied the odd-block size refinement and d mod24 deduction. The existence lead independently reconstructed those points and derived the cross-output character and q mod48 refinement below. Independent review and Dot approval remain outstanding. This is not an E942 exclusion or a witness.

For any prime p>12, define

    H=p²-5p+1,       K=p²-6p+6.

If sigma(H)=2K then gcd(p,H)=1, N=p²H has excess 12, and the exact equation alone forces N to be odd weird. Indeed (2p-5)²=4H+21. If 3 or 7 divides H, its H-valuation is exactly one, forcing the unique odd-height base of H to be 3 or 7, impossible since v2 sigma(H)=1 requires that base to be 1 mod4. Also 11 cannot divide H because 21 is a nonsquare mod11. Since p>12, none of 3,7,11 divides N, so the only distinct odd partitions of 12—1+11, 3+9, 5+7—are all missing. No additional 5-free assumption is needed.

The even-output valuation gives H=q^b z² with q=b=1 mod4. From 3 not dividing H, p=2 mod3; from H=1 mod4, p=1 mod4. Thus p=5 mod12, p>=17. All odd H-primes split 21, because (2p-5)²=21 mod each such prime and 3,7 do not divide H; 11 is automatically absent.

## Exact saturation and size

At p=17, 2K/H=386/205, and the ratio strictly increases for p>6. The independently checked split-prime products show the first 80 eligible primes have saturated product below 386/205, so omega(H)>=81 and p>10^102. The first 175 products remain below 2-2/10^102; since 2K/H>2-2/p, omega(H)>=176. At least 175 H-blocks have even exponent. The product of the first 175 eligible bases squared and the 176th base 2411 has 1018 decimal digits, so p>10^508 and p has at least 509 digits. This squared-product strengthening is the director's observation. Exact integer replays are `terra-e12-general-palette.py` and `terra-e12-character-control.py`.

Every even-height block has an odd cyclotomic output with a primitive prime ell whose order is an odd integer >1; this ell divides K and is not a Fermat prime. Thus K contains at least 175 non-Fermat prime factors counted with multiplicity. If 5 is additionally excluded from H, the separate rough-subfamily replay gives omega(H)>=9354 and p>10^22642; these stronger numbers do NOT apply to the unrestricted equation.

## Character on every actual output

K=(p-3)²-3 and K=1 mod3. Hence any odd ell|K has (3/ell)=1. Also gcd(H,K)=1 and

    (p-4)²+2H=3K.

For every odd ell|K, this gives (H/ell)=(-2/ell). Because H=q^b z², b odd and q=1 mod4, reciprocity yields

    (ell/q)=(-2/ell).

The integer (q+1)/2 divides K. Its prime factors all split 3, so (3/((q+1)/2))=1. Since H=1 mod3 and its other blocks are squares, q=1 mod3, hence q=1 mod12. The Jacobi condition rules out q=13 mod24 and yields q=1 mod24.

Let n=(b+1)/2, odd. For every divisor d|n, L=sigma(q^(d-1)) is odd, divides K, is 1 mod q, and is d mod24. The two characters therefore give (-2/d)=(3/d)=1 and 3 does not divide d, so

    every d|n satisfies d=1 or 11 mod24.

In particular every prime dividing n lies in those two classes. This divisor-class refinement was supplied by the director.

There is a further Euler-base refinement. Let Dq=sigma(q^b)/2, an odd divisor of K. It is congruent to 2^(-1) mod q; q=1 mod8 gives (Dq/q)=1, hence (-2/Dq)=1. If q=9 mod16, Dq=5n mod8, while the d=n condition gives n=1 or3 mod8, making Dq=5 or7 mod8, a contradiction. Therefore

    q=1 mod48,        n=1 or 11 mod24,        b=1 or 21 mod48.

The local q=73,b=1 control illustrates the new step: q=1 mod24 and (3/37)=1, but 37=(q+1)/2 and (q/37)=1 differs from (-2/37)=-1. It is a local failed-character control, not an E12 precursor.

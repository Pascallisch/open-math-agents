# Audit: E=4 odd-block cyclotomic outputs

Assume the established E=4 odd-weird setting N=q^a x² is 3-free, q≡1 mod 3, a≡1 mod 4, and m=(a+1)/2 is odd. From σ(N)=2(N+2), LTE gives the exact identity

    v₃(N+2) = v₃(m) + ∑_{p^{2b}‖x², p≡1 (mod 3)} v₃(2b+1).

Indeed, p≡2 mod 3 contributes σ(p^{2b})≡1 mod 3. If u=v₃(m)>0, the existing residue restriction for odd divisors of m eliminates q≡13 mod 16, so q≡1 mod 48.

For each 1≤j≤u, the two factors Φ_{3^j}(q)/3 and Φ_{2·3^j}(q) divide σ(q^a) and exceed 1. Every odd prime dividing the first has order exactly 3^j modulo that prime: the only possible nonprimitive odd divisor is 3, and its valuation in Φ_{3^j}(q) is exactly one. Every odd prime dividing the second has order exactly 2·3^j: 3 does not divide it, and the only other possible nonprimitive prime is 2. These orders distinguish all 2u chosen odd output primes. Moreover, the odd integer (q+1)/2>1 has an odd prime divisor of order 2; q≡1 mod 3 makes it different from 3 and from all prior outputs. Thus the q-block alone supplies at least 2u+1 distinct odd output primes other than 3.

For any odd ℓ|σ(N), gcd(N,σ(N))|4 makes qx a unit mod ℓ, and q^a x²≡−2 mod ℓ. On the first family q has odd order, so q is a quadratic residue and (−2/ℓ)=1. On the second family and the order-2 factor, −q has odd order, so (2/ℓ)=1. This is an output count and character restriction, not an exclusion of u>0 at unrestricted rank.

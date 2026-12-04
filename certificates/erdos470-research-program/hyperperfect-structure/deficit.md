# A dominant prime power in an odd number of deficiency two

Let c>3 be odd, σ(c)=2c−2, c=p^a m, p∤m and p^a≥m. For a=1 the only possibility is p=2m+1 and σ(m)=2m−1. At a≥2 one must have

    m=y²,     2y²=S+2p,     σ(m)=p^a+2(p−1),     S=1+p+…+p^a.
    p≡1 (mod 24),     a≡15 (mod 16),     p>100000000.

To derive the equalities, S divides 2p^a m−2. Since p^(a+1)≡1 modulo S, this implies S divides 2m−2p. At a≥2 the latter is strictly between −S and 2S; it cannot be zero since p∤m. Its quotient is one. Substitution gives the odd value of σ(m), hence m is square. At a=1 the quotient is negative and greater than −2, giving the stated alternative. In both cases the squarefree kernel of c is p. In particular if 3 divides c exactly once, its only possible dominating block is 3 itself and c=3. Every larger such c has all its full prime powers below its square root.

The equation S=2(y²−p) forces a odd and 2y²≡1 modulo p, giving p≡1 or 7 modulo 8. If p≡7 modulo 8 then S has 2-adic valuation two although p+1 divides S. Thus p≡1 modulo 8 and v₂(S)≥4. By the geometric sum formula v₂(S)=v₂(a+1) at these primes. The case p=3 is excluded by the quadratic test. If p≡−1 modulo 3, reduction of S modulo p+1 forces y²≡−1 modulo 3. Hence p≡1 modulo 24. Also 2y²≡a modulo 3, so n=a+1 is 0 or 1 modulo 3.

The two computations below exhaust every positive exponent at every eligible prime p≤10⁸; neither imposes any bound on m. For an odd prime ℓ∤p, test whether (S_n(p)+2p)/2 is a square modulo ℓ, including zero. If ℓ divides p^(n−1)+2(p−1) then ℓ divides σ(c) and c≡1 modulo ℓ; as c=p^a y² and a is odd, p must be a quadratic residue there. Here S_n has n terms. A modulus is used for a whole class n modulo 5040 only when the evaluated power and the geometric sum are both periodic with that period. In the C++ program, composing the length-16 update 315 times must give (power,sum)=(1,0) before any such exclusion is used. It sieves all 719781 prime bases 1 modulo 24 through 10⁸. Each has no possible exponent class.

The independent Python implementation first uses 16|n. For ℓ=5,17 and p≠1 modulo ℓ, the geometric sum vanishes and p must be a square. The case p=1 modulo these primes is already a square. For every odd ℓ≤5000 with p^16≡1 and p nonsquare modulo ℓ, S_n(p) vanishes and the base is eliminated for all n. This explicit order sieve leaves 18507 primes. A second, independently implemented geometric and divisor-sum check modulo primes through 1201 closes every one, with period 5040. Exact integer arithmetic is used throughout. [C++ result](native-100m.txt) · [Python result](stages-100m.txt)

```
c++ -O2 -std=c++17 period_check.cpp -o /tmp/deficiency-period
/tmp/deficiency-period 100000000
python3 -BI deficiency_order_sieve.py 100000000 5000 orders.json
python3 -BI period_deficiency.py orders.json 5040 1201 periods.json
```

Thus in the repeated-block case c=p^a(S+2p)/2>p^(2a)/2>5·10²³⁹. In the single-prime case m>1 is odd almost-perfect and Alekseyev's reported absolute exclusion below 10⁹⁰ gives c=m(2m+1)>2·10¹⁸⁰. These heights are specific to deficiency two and the dominance condition. The literature scout derived the signed dominant-block identities. The director and both teams checked the structural restrictions; the director supplied the 2-adic strengthening and numerical all-exponent exclusion. [Alekseyev, §5.1](https://arxiv.org/pdf/2601.17832v2#page=8)

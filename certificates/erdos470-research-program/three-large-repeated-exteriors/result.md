# Two large prime factors must repeat in the three-prime excess-two construction

Let N be odd with σ(N)=2N+2. Suppose precisely three distinct prime divisors of N exceed 31 and each exceeds 1,205,257. **At least two of those three primes occur to exponent two or higher.** There is no bound on N or on the exponents in this statement. At excess two any odd solution is weird, since two cannot be a sum of distinct odd positive divisors. Whether such a solution exists remains open.

The [earlier reductions](../deficient-gaps-and-repeated-primes/repeated-body.md) fix the part on primes at most 31 as H=3⁷·7³·13⁴·19³=146952546135759 with S=σ(H)=293904846080000. If at most one of the ordered exterior primes r<p<q repeats, the four exponent triples left were (1,2,1), (1,3,1), (1,4,1), (1,1,2). Put R=3600000 and P=250669916. We have r≥1205287 and r<R, since S R³≤2H(R−1)³ even when saturating all three Euler factors. In these four cases r has exponent one. After that prefix the two remaining Euler factors have product strictly below (p+1)/(p−1). This follows by saturating one and bounding the other by its singleton factor, or, when q repeats, by replacing q with p in its saturated factor. Thus p<(2Hr+S(r+1))/(2Hr−S(r+1))≤250648291 by monotonicity in r. The looser P suffices. All inputs share 3|N and S≡2 mod 3. No singleton exterior prime is −1 modulo 3, and a repeating prime of exponent two must be −1 modulo 3.

## A repeated middle prime

Fix p and b∈{2,3,4}. Write h=Hpᵇ, s=Sσ(pᵇ), d=2h−s, g=gcd(d,s), W=rq, V=r+q+1. The original equation is

    dW+2=sV,             (dr−s)q=s(r+1)−2.

Here d>0 by bounding the abundancy at the smallest possible p; every individual replay also handles or checks its sign. Both methods discard g∤2. The two small-variable reconstructions are different.

* The product calculation determines W modulo s/g. For W<s/g only its least residue is possible. Recover r+q and test the square discriminant. For W≥s/g, one has 0<dr−s<g r(r+1). Each retained p satisfies d>gR(R+1), so r=⌊s/d⌋+1 is the only possibility. Test it by exact division.
* The sum calculation determines V modulo d/g. For V<d/g recover W from the first identity. For V≥d/g, q≥d/g−R−1. The individual checks d(d/g−R−1)>s(R+1) and d/g>R+1 again give 0<dr−s<d. Test the resulting r by exact division.

The first calculation uses an odd sieve and reduces modulo three before the arithmetic. The second uses a segmented sieve, skips that reduction and examines all 13,620,642 possible prime bases for each exponent. Each returns zero integer pairs in the required ordering. The familiar fixed-core divisor-pair factorization is also recorded by Pollack, Pomerance and Thompson in equation (4.2) of *Divisor-sum fibers*. Our literature scout identified that source. [Paper](https://math.dartmouth.edu/~carlp/divisor-sum-fibers-5.3.pdf)

## A repeated largest prime

Now N=Hrpq². Set u=Hrp, v=S(r+1)(p+1), δ=2u−v. Multiplication of the original equation by q−1 gives (2u−δq)q²=v+2(q−1). The right side is positive and the coefficient on the left is even. Set it equal to 2z. Substitution gives the exact identities

    zq²−q+1 = S(r+1)(p+1)/2,       z(q²+q+1)−q = Hrp.

Consequently zq²≡q−1 modulo 2S and z(q²+q+1)≡q modulo H. Every possible q is coprime to both moduli. Also z≡2 modulo 6, by the two congruences and q≡2 modulo 3. Put B=S(R+1)(P+1)/2. Then zq²≤B+q−1. In particular q≤364158788041069, and for q>C one may take z≤⌊B/C²⌋+1.

The first calculation below C=10¹⁰ sieves all primes q and computes z modulo 2S. Since r+1,p+1≤q, the size bound forces z≤S/2+1<2S. Of 227,482,710 eligible primes, 153,788 residues pass the size test. Zero satisfy the congruence modulo H. Above C it enumerates z, recovers all q modulo H by the Chinese remainder theorem and tests every size-eligible lift modulo 2S. There were 29,137 locally soluble z classes and zero final pairs.

The independent calculation uses C=8·10⁹. Below C it includes composite bases as well as primes. It enumerates the residues of q on a wheel, obtains z modulo H, tests every lift allowed by the size bound and checks modulo 2S. Above C it enumerates z and reconstructs q modulo 2S. That modulus exceeds the upper limit on q. Nine reconstructions passed the joint size and ordering cutoffs used there. Zero satisfied the remaining congruence modulo H. Both proofs cover the cutoff itself in their lower part. The five prime-power factors of 2S and four of H are coprime across the two moduli.

The director derived and executed both reductions and their separate replays. The literature scout independently supplied a fixed-core small-factor analysis and the historical reference. Dot's adversarial review is pending. Subsequent work can allow two exterior primes to repeat or target a different excess.

## Reproduce

Use a C++17 compiler, GMP with its C++ bindings, Python 3, NumPy and SymPy. Run these commands in the directory containing this note. All computations use deterministic integer arithmetic.

    g++ -O3 -std=c++17 product.cpp -lgmpxx -lgmp -o product && ./product
    g++ -O3 -std=c++17 sum.cpp -lgmpxx -lgmp -o sum && ./sum
    g++ -O3 -std=c++17 middle-control.cpp -lgmpxx -lgmp -o middle-control && ./middle-control
    g++ -O3 -std=c++17 largest_low.cpp -o largest_low && ./largest_low
    g++ -O3 -std=c++17 largest_high.cpp -o largest_high && ./largest_high
    g++ -O3 -std=c++17 terminal_wheel.cpp -o terminal_wheel && ./terminal_wheel
    python -BI terminal_audit.py
    python -BI controls.py

[Product output](product.txt) · [Sum output](sum.txt) · [Large-product control](middle-control.txt) · [Lower prime sieve](largest-low.txt) · [Upper inversion](largest-high.txt) · [Lower wheel audit](largest-wheel.txt) · [Upper independent audit](largest-upper-audit.txt) · [Exact boundary and positive algebraic controls](controls.txt)

# The eight-prime excess-six family has at most 50 possible fifth primes

**Subsequent result.** Two independent searches have now excluded all 2,215 possible first tail primes in this family, including the final 50. The computations below are intermediate bounds. [Completed exclusion](COMPLETE.md)

Assume n is odd, σ(n)=2n+6, and n=3ᵃm with a≥2 and m squarefree, coprime to 15, and having exactly eight prime factors. The exponent and prefix certificate forces n=65,058,147·pqrs with 23,371≤p<q<r<s primes, each 1 modulo 6. Every solution of the resulting equation is an odd weird number. The paired searches here leave 50 possibilities for p, with p≤24,697. Every remaining candidate lies between 3.3445×10³⁰ and 10⁵³. The full list is in the archived coverage report. [50 remaining primes](coverage.txt) · [Exponent and prefix proof](../EIGHT.md)

Put A=21,685,120 and B=21,686,049. The four primes must satisfy A(p+1)(q+1)(r+1)(s+1)=Bpqrs+1. The original prefix tests select 2,215 possible p. Earlier paired computations eliminate the 1,500 choices at least 45,000. Their transcripts for these intervals are collected in earlier-bands.txt. The current independent programs eliminate all 665 choices from 24,700 through 44,999. They agree on the count of eligible pairs (p,q) at every p and cover 3,669,176 such pairs.

For fixed p put z=A(p+1), g=Bp−z. Deficiency of the proper prefix gives gq>z and ordering implies z(q+1)³>Bpq³. Given eligible p,q, put a=Bpq, b=A(p+1)(q+1), d=a−b, K=ab−d. With r<s the original equation is equivalent to (dr−b)(ds−b)=K with 0<dr−b<√K. For a fixed r, recover s by the exact division (b(r+1)−1)/(dr−b). Over the ordered interval, both r+s and rs decrease with r along this rational curve. Indeed their derivatives are respectively 1−K/(dr−b)² and (b/d)(1−K/(dr−b)²).

One verifier checks a short interval of r directly, then selects the cheaper residue progression for r+s or rs. The reductions are b(r+s+1)≡1 modulo d and a·rs≡−1 modulo 4b. It also enforces r+s≡2 and rs≡1 modulo 6. For expensive pairs (p,q), it completely factors K and enumerates its smaller divisors. The independent replay uses a separate prime sieve and separate bounds on q. It writes r+s=6w+2, so 6bw≡1−3b modulo d. It checks a direct interval followed by a single progression for w, or enumerates the larger divisors of K. Both programs verify every factorization with proven prime factors and their product. They also enumerate and report composite ordered roots if any occur. A separate brute-force check constructs 548 positive equations, replays both solvers at six strategy limits and recovers every solution, including the five additional ordered solutions in the controls.

For the lower size bound put T=qrs. The relation gT+1=z(qr+qs+rs+q+r+s+1) and AM–GM give n>3Bp(3z/g)³. The right side decreases throughout the surviving interval: its derivative has the sign of (B−A)p²−(2(B−A)+4A)p−A, which is negative for p≤24,697. At that endpoint the integer floor is 3,344,503,248,726,015,647,414,003,018,570.

For the upper bound, the separate factorization and direct-size verifiers use n=3Bpqrs. With x=b/d, the divisor identity implies r<2x+1 and s≤x+b(x+1). The ratio x decreases with q for fixed p, so an entire q interval can be omitted when a conservative upper bound for 3Bp qrs falls below 10⁵³. The factorization verifier reaches 840,513 pairs and factors 74 products, with 1,396 divisors in total. The independent direct verification uses the threshold to give a lower bound for s and thereby an upper bound for r. It checks 4,528 odd r across 90 q. Both find zero ordered odd completions at or above the threshold. These upper-size methods were adapted from the no-5 team to the repeated-3 coefficients here.

Run the following commands in this directory with assertions enabled. The search programs use python-flint, and check_direct.py uses SymPy. In the existing exponent and prefix certificate, the earlier fifths.py driver reproduces earlier-bands.txt using the interval 45,000 to 93,319.

    python -B four.py 24700 44999
    python -B four_verify.py 24700 44999
    python -B four_controls.py
    python -B check_coverage.py
    python -B ../upper/check_factors.py 53
    python -B ../upper/check_direct.py 53

Codex prepared this computation for Pascal Wallisch. The conclusion is restricted to the stated repeated-3 family. The surviving primes still permit an exhaustive search.

The upper-bound verifiers and the archived outputs are in the adjoining directory. [Factorization run](../upper/factors53.txt) · [Direct run](../upper/direct53.txt)

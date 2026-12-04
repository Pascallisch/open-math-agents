# Two square–cube tests for odd weird numbers

Let N be odd, σ its positive-divisor sum, and E=σ(N)−2N>0. Michael Bennett and Amir Ghadermarzi solved Y²=X³+k in integers for every nonzero |k|≤10,000,000. The literature scout proposed using their complete tables to decide which of these points can come from abundance. The director and Team Nonexistence conducted independent inversions of the tables. Neither test bounds the size or number of prime divisors of N. [Published classification](https://doi.org/10.1112/S1461157015000182) · [Original tables, both signs](https://personal.math.ubc.ca/~bennett/BeGa-data.html)

## Every positive excess

Take any positive integer F such that FN is a cube and Fσ(N)/2 is an integral square, or FN is a square and Fσ(N)/2 is an integral cube. If N is odd weird then **E·F > 20,000,000** in both cases.

For the first orientation set X³=FN and Y²=Fσ/2. Then Y²−X³=FE/2. For the second set Y²=FN and X³=Fσ/2, giving the opposite sign. All involved coordinates are strictly positive. Conversely at a listed positive point put C=X³ or Y² according to the sign. Every admissible scale divides gcd(C,2|k|); each divisor F yields just N=C/F and the required excess 2|k|/F. The director checked every odd quotient by multiplicativity of σ. Team Nonexistence independently reduced the ratio of the two sides and enumerated its possible common factors. The literature scout's original fixed-kernel tests, proofs, and separate code are included.

Of 3,433,314 signed points in the positive tables, 1,138,918 odd assignments gave four exact matches for three distinct N. For negative k the 2,005,197 signed points gave 1,095,055 odd assignments and zero matches. The three exceptions to the inequality for odd *abundant* numbers are all semiperfect. At N=7875 the excess is 474=1+35+63+375. At N=385875 it is 39450=5+5145+8575+25725. At N=394875 it is 5226=351+4875. Every summand is a distinct proper divisor. Removing them from all the proper divisors represents N itself.

For each orientation such an F always exists. At every prime including 2, write n=v_p(N) and t=v_p(σ(N)/2), allowing t=−1 at 2. In the first orientation choose the unique exponent 0≤r<6 with r+n divisible by 3 and r+t even. In the second interchange 2 and 3. At 2 the congruence on r+t forces r≥1 when t=−1. Their product F=∏p^r is the least positive scale in the chosen orientation. All other integral scales are F times a sixth power. The estimate is usually strongest at the least scale.

## Rational scaling for excess through 1,000

Let D=gcd(2N,σ(N)), A=2N/D, B=σ(N)/D and δ=B−A. Write c(m) for the cubefree part and s(m) for the squarefree part, obtained by reducing each prime exponent modulo 3 or 2. If N is odd weird and 0<E≤1000 then **both** inequalities hold:

    δ c(A)² s(B)³ > 10,000,000
    δ c(B)² s(A)³ > 10,000,000.

The reduced abundancy pair A,B is coprime. Its least common multiplier making A a cube and B a square is H=c(A)²s(B)³. Thus X³=HA and Y²=HB is an integral point at k=Hδ; reversing A,B gives the other magnitude. Conversely each eligible point above has coprime pair A=C/g and B=A+|k|/g where C is the lower of X³,Y² and g=gcd(C,|k|). At a fixed ratio and excess, N=A·E/(2δ). This formula bounds the needed multipliers even though their denominators are unrestricted. Enumerating D≤1000/δ with AD/2 an odd integer, the director observed 11 genuine N from the positive orientation and eight from the negative, with 16 distinct overall. Team Nonexistence independently computed all ratios and exact inputs by another implementation. It found the same 11 and eight integers, including all repeated appearances from nonminimal curve parameters. Each has an explicit proper-divisor omission. The inequality at arbitrary E for arbitrary rational scaling is open in this work. [Every omission, verified by trial divisors](omissions.txt)

For example, at E=2 the reduced pair is N,N+1. Hence c(N)²s(N+1)³ and c(N+1)²s(N)³ must both exceed ten million. The conclusions quantify the shape of the prime exponents on the two sides. The number of digits of N is unrestricted throughout.

## Reproduction and credit

Use Python 3, SymPy and Poppler's pdftotext. From this directory run the following commands. The first two retrieve or reuse the authors' twenty PDF tables. Both of the director's checks read their PDF input directly. Preserve the original sources and compare all SHA-256 digests in the receipts. Team Nonexistence's independent audit uses the adjacent pdftotext files.

    python mordell-output.py /tmp/e470-scout-mordell
    python mordell-dual.py /tmp/e470-scout-mordell
    python mordell_scale.py positive /tmp/e470-scout-mordell 1 10
    python mordell_scale.py negative /tmp/e470-scout-mordell 1 10
    python reduced_excess.py positive /tmp/e470-scout-mordell 1000
    python reduced_excess.py negative /tmp/e470-scout-mordell 1000
    python verify_exceptions.py
    for file in /tmp/e470-scout-mordell-{p,n}{1..10}.pdf; do pdftotext -layout "$file" "${file%.pdf}.txt"; done
    python mordell_multiplier_ratio.py /tmp/e470-scout-mordell 1
    python mordell_multiplier_ratio.py /tmp/e470-scout-mordell -1
    python mordell_rational_shifts.py /tmp/e470-scout-mordell 1 /tmp/erdos470-positive.json --cap 1000
    python mordell_rational_shifts.py /tmp/e470-scout-mordell -1 /tmp/erdos470-negative.json --cap 1000

The literature scout identified the sources, obtained the initial fixed-kernel inequalities and derived the reduced scaling formula. The director derived the unrestricted integral-scale census, performed both exact inversions and found the divisor certificates. Team Nonexistence independently enumerated both the integral-scale assignments and the rational-scale inputs whose excess is at most 1000. The original classification belongs to Bennett and Ghadermarzi. The question of existence of an odd weird number remains open.

Both reduced Mordell parameters of a least odd weird number would exceed 1000 at every possible excess. Two computations checked all 921 slopes. [Proof and exact replay](primitive.md)

The two independent primitive censuses now reach |k|≤10000 at arbitrary excess. [Extended proof and receipts](primitive.md)

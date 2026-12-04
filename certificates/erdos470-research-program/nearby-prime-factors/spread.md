# The spread of a singleton prime and two squared primes

Let k=πu²v² with π,u,v distinct odd primes, x their minimum, w their maximum minus x, P their sum, Σ=σ(k), and s=Σ−k. Put G=(P+4)s−9Σ. There are exact inequalities

    (w−3)²/[2(x+w)] < G/s < 2w²/(3x).

The bounds are independent of a cofactor. In particular take an odd C coprime to k with positive deficiency D=2C−σ(C). For E=σ(Ck)−2Ck define F=D(P+4)−18C. Then

    F+9E/s = D G/s.

This follows by expanding E=2Cs−DΣ. If D is odd and 0<9E≤s, F is odd and F>−1, so F≥1 and w²>3x/(2D). This is a necessary condition for a construction at any positive excess in the indicated range. It allows any number of primes in C.

### The actual excess-two witness equation

Suppose D=5, 9|C, E=2, and x>3. Here C is a square because it is odd and σ(C) is odd. Also 5∤C since otherwise 5|σ(C) and 5|Ck. Modulo 3 the divisor sum of Ck forces π≡1 and u,v≡2. Modulo 9 then Σ≡P+3: expand π=1+3c, u=−1+3a, v=−1+3b. Since σ(C)≡4 and σ(Ck)≡2 modulo 9, this gives P≡2. Thus F is 3 modulo 9 and is odd. Modulo 5 it equals 2C. Consequently F is **3 modulo 90** when C is 4 modulo 5, and **57 modulo 90** when C is 1 modulo 5. Since s>18, F is positive. It follows that w²>9x/10 in the first case and w²>171x/10 in the second. Every solution of the full excess-two equation here would be odd weird. Also π≡31 modulo 48. Indeed Ck=πz² with z odd. The divisor-sum equation gives v₂(π+1)=1+v₂(πz²+1). Since z²≡1 modulo 8, this is impossible unless π≡7 modulo 8, in which case the right side is at least four. Combine π≡15 modulo 16 with π≡1 modulo 3.

### The auxiliary deficiency-five to four equation

In the [three-prime deficient terminal](../three-prime-deficiency-five/terminal.md), D=5, 9|C and E=−4. Here σ(C)≡4 and σ(Ck)≡5 modulo 9, hence P≡5. The same reasoning now gives F≡27 modulo 90 when C≡1 modulo 5, and F≡63 modulo 90 when C≡4 modulo 5. Direct polynomial bounds absorb the shift 36/s and yield

    5(w−3)²/[2(x+w)] < F < 10w²/(3x).

Thus w²>81x/10 or w²>189x/10 respectively, at any integer size. More generally, only discrete bands of widths can occur: an admissible F must lie strictly between the displayed endpoints. The rank, least-prime and minimality assumptions in the linked terminal theorem remain necessary to reduce that problem to this shape.

### Proof of the polynomial inequalities

Let t=5G+36. Four polynomials suffice: 2w²s−3xG, 2(x+w)G−(w−3)²s, 10w²s−3xt, and 2(x+w)t−5(w−3)²s. Each has degree at most six. Order the three bases by size. Set the least to 2+i and the two adjacent gaps to 2+j and 2+j+l in either order with i,j,l nonnegative. There are three positions for the singleton and two gap orderings; these exhaust all inputs. In each of the six cases every monomial coefficient of each polynomial is nonnegative and the constant is strictly positive. [Direct coefficient expansion](coefficients.py) · [Exact coefficients summary](coefficients.txt)

A separate verification uses the integer Newton basis. It evaluates each polynomial on i+j+l≤6 and checks all 84 mixed forward differences at the origin. The coefficient of binom(i,a) binom(j,b) binom(l,c) is exactly the corresponding difference of orders a,b,c. These basis functions are nonnegative at nonnegative integers, and the strictly positive constant suffices even on the boundary. [Independent Newton calculation](verify.py) · [Output](verified.txt)

Team Nonexistence's initial square-root spread bound motivated these inequalities. The director derived the two explicit bounds, their signed form for actual candidate searches, and the modulo-nine restrictions. Team Nonexistence independently verified both signs, the integral polynomial coefficients and the positive-excess residue conditions. The modulo-sixteen filter is Team Nonexistence's. These results concern a specific factor pattern and give no global lower bound on every odd weird number.

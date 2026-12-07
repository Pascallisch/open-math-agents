# Prime-power descent trap and a new square prefix

Internal exact construction, 2026-12-07; not an E942 solution or Dot approval. This is a single-prefix all-height monotonicity argument, distinct from the earlier fixed-pair repeated-power termination and external rank traversals. The accompanying script checks the integer inequalities, factorization-based primality certificate, actual divisor sums and gcd filters.

Let H be the certified positive-defect prefix from the earlier singleton descent, with

    H=334327308492315994556868331522501109405319923070673,
    S=sigma(H)=337541994150894980134074313910589794092818781700096,
    A=104S, d=105H−A=101494527446163161277901905438625610681.

For any fresh prime q and exponent e>=1 the actual new defect is

    d_e(q)=d q^e−A(1+q+...+q^(e−1)),
    (q−1)d_e(q)=q^e[d(q−1)−A]+A.

The exact divisibility q^e | A sigma(q^(e−1))+d_e(q) also follows; equivalently q^e | A−(q−1)d_e(q). These conditions use the entire actual divisor sum, and are additional to primality and the project gcd filters.

Put q0=floor(A/d)+1=345874484812138. It is even. It is the only integer q for which a singleton can produce 0<d_1(q)<d. Direct exact arithmetic gives

    d_2(q0)   =−33103853087816416664428572503708689265502815181514812 < 0,
    d_2(q0+1) = 2000514303876774331905464252979498935930049769777841 > d.

These two inequalities settle every height without a finite exponent cutoff. If q<=q0, d_e(q)/q^e=d−A sum_{j=1}^e q^(−j) is at most d_2(q0)/q0²<0. If q>=q0+1, the normalized square defect increases with q and is positive at q0+1, so d_2(q)>=d_2(q0+1)>d. Moreover d_(e+1)(q)−d_e(q)=q^e[d(q−1)−A]>0 in this range. Thus no fresh prime power at any positive exponent strictly lowers this prefix's absolute positive defect. No primality test was needed for the all-height obstruction.

The adjacent base q=q0+1=345874484812139 is actually prime. The script verifies q−1=2·88169·1961429101; it proves both odd factors prime by trial division and verifies Pocklington's conditions with witness 2 and certified factor product 88169·1961429101>sqrt(q). It follows that H'=H q² is a genuine new factored prefix, with

    sigma(H')=S(q²+q+1),
    d(H')=2000514303876774331905464252979498935930049769777841>0,
    gcd(H',sigma(H'))=gcd(sigma(H'),105·157)=1.

Although the absolute defect increases, d(H')/H' is smaller than d(H)/H by a factor exceeding 10^15. Its exact actual excess is E(315H')=−6d(H'), so H' remains deficient. The sole possible singleton descent integer from H' is 2099213161697851959866945626629, divisible by 3. The actual terminal equation requires d(H') | 104sigma(H')−157, but its remainder is

    1709179881880751616369208531034458416770813300380319,

so an exact fresh singleton completion of this H' is impossible even before primality. These are finite failed lifts, not a claim about other prefixes or multi-block completions.

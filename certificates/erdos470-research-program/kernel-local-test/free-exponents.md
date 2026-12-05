# Free exponents at excess two and the six-prime case without five

Write σ for the sum of positive divisors and write an odd positive integer as N=u z² with u squarefree. Both statements below concern the exact equation σ(N)=2N+2. Any solution would be weird, since its proper divisors have total N+2 and no two distinct odd positive divisors can sum to 2, nor can one odd divisor equal 2.

1. If u≤250000, at least three distinct primes divide N to a positive even exponent. All prime exponents, including those on primes of u, are unrestricted. The earlier publication fixed the original odd powers at their minimal tested values. Here every permitted higher power was searched.
2. If N has at most six distinct prime factors, then 5 divides N. Equivalently every odd solution coprime to 5 requires at least seven distinct prime factors. This has no squarefree-part or size bound. It specializes to excess two. Li, Ma and Zhang proved the six-prime lower bound without restricting divisibility by 5. [Li–Ma–Zhang, Theorem 1.1](https://publi.math.unideb.hu/paper/1759/download/10_5486_PMD_2013_5125.pdf) · [Earlier kernel criterion](kernel-gate.md)

## Two exhaustive searches on the squarefree part

The prior criterion gives 8341 minimal rows on 8269 odd squarefree parts in 1<u≤250000. For a row with donor 1 allow all odd exponents on the primes of u. For a row with donor p>1, that prime has exponent 3 modulo 4 and all the others have positive odd exponent. The necessity argument in the earlier criterion places every possible N in at least one such row. A square has odd σ(N), ruling out u=1.

For each row the director checked exactly 0, 1 and 2 additional distinct odd primes, each with positive even exponent. A Python search of exponent intervals and a second implementation derived from Team Existence's PARI signed inversion found zero exact solutions. At two additional primes the traversals made 9584167 and 46860 visits respectively. They detected real nearby positive-excess inputs, including N=3⁵·73·5²·17² at excess 21362 and 3⁴·7³·17·11² at excess 1570338. A third control exercises the donor progression. These controls have exactly the nonminimal powers shown.

## Six prime divisors, 5 absent

A previously verified computation requires at least three different primes above 31 at excess two. Consider six primes with 5 absent. For each possible set S of up to three primes at most 31, multiply the limiting factors p/(p−1) on S and on the smallest 6−|S| eligible primes above 31. The product is a strict upper bound on abundancy. Only S={3,7,11}, {3,7,13}, {3,7,17} can exceed 2. The numerator and denominator comparisons use integers. [Earlier three-exterior-prime theorem](../smooth-input/smooth-two-e2.md)

For each surviving S the Python search first enumerates the two smallest exterior primes q<r. To retain q, it is necessary that I∞(S)(q/(q−1))³>2. To retain r it is necessary that I∞(S∪{q})(r/(r−1))²>2, where I∞ is the product of the limiting factors. Each loop stops at its first failed bound. The ratio before each loop is strictly less than two. For the second loop this follows even with q=37 on each of the three supports. This gives 116, 23 and 2 five-prime prefixes respectively. Each is searched with a sixth prime larger than r, and every exponent on all six bases is positive and unrestricted. The PARI implementation instead starts at the three small primes, freely chooses the three larger primes in order and splits the exponent ranges independently. Both traversals find no solution. Two nearby exact controls on the same five fixed primes recover the largest prime to exponent one or two.

## Bounds and coverage

During a recursion write F for the product whose powers have been fixed, s=σ(F), and p₁,…,pₘ for chosen primes whose exponents are still variable. Maintain a lower exponent for each. The remaining unknown primes are fresh, in increasing order and greater than the last chosen exterior prime. Denote by X,Y the value and divisor sum at the lower exponents before choosing further primes. Abundancy is increasing under division in the sense that I(X)≤I(N) whenever X divides N. Accordingly an abundant lower corner of excess greater than the target can be discarded, and one exactly at the target has no strictly larger solution. A perfect proper divisor is impossible for an odd excess-two solution because its multiples are semiperfect. At excess 1, a strict odd multiple multiplies positive excess by at least three. To prune by coprimality in the second calculation, if a currently known prime divides N and does not divide the target, then it cannot divide σ(N). An entire fixed divisor-sum block is a factor of σ(N).

Let U=s∏pᵢ and V=2F∏(pᵢ−1). With at least one pending prime U≠V: the largest pending prime divides the first and is coprime to the second. With no pending powers, equality is the perfect-prefix case.

* When U<V, the existing powers alone cannot reach abundance. If h unseen primes remain, their least base q satisfies (1−1/q)^h<U/V and thus q<hV/(V−U). When the minimal prefix is deficient, the additional necessary lower bound q≥ceil((Y−E)/(2X−Y)) follows by adjoining q once at the lower exponents. A positive excess greater than E there cannot subsequently fall to E. For a single remaining prime and a wide interval, one may split a pending exponent between its current value and its next allowed value. For a fully fixed deficient F and E=2, exponent one gives q=(s−2)/(2F−s). For exponent at least two the geometric-series equation restricts q to floor(2F/(2F−s)). An integer prime candidate is checked against the equation.
* When U>V, increasing every pending exponent eventually produces excess greater than E. In Python a finite upper corner is grown to exceed E, giving a disjoint split by the first exponent below this corner. PARI bounds the smallest pᵢ^(aᵢ+1) directly. Put t=min pᵢ and L=min pᵢ^(aᵢ+1). Any viable prefix has excess at most E. Dividing by the product of the powers gives U−V≤UΣpᵢ^(−aᵢ−1)+E∏((pᵢ−1)/pᵢ^aᵢ)≤(mU+Et(t−1))/L. Every solution therefore fixes some exponent within a finite list. When a single chosen exponent remains, the equality is linear in p^a and integrality, valuation, range and step decide it.

The searches on the five prescribed primes use the same bounds, with step one in place of even increments. For the final-prime interval split when h=1, repeatedly increasing a lower exponent without fixing it also terminates: its saturated limit either crosses the target threshold and fixes some exponent or has a finite fresh-prime range. In the latter case, splitting the weakest pending precision (smallest p^(a+1)) ultimately tightens the upper and lower bounds to within a constant of the same quotient. Independently, the squarefree-part Python program requires no such interval split. The recorded outputs include the exact arithmetic positive controls. No unrestricted solution to the original problem has been established.

## Reproduction

Use Python with SymPy and PARI/GP. The accepted.tsv in this directory comes from the two independent kernel enumerations at the preceding checkpoint. The following commands run from this directory.

    python free-powers.py 0 --rows accepted.tsv
    python free-powers.py 1 --rows accepted.tsv
    python free-powers.py 2 --rows accepted.tsv
    python controls.py
    gp -fq kernels-replay.gp
    check_census("accepted.tsv")

For the six-prime theorem run the following independent searches.

    python six-no-five.py 11
    python six-no-five.py 13
    python six-no-five.py 17
    python six-controls.py
    gp -fq six-replay.gp
    for(i=1,3,S=[3,7,[11,13,17][i]];print(six(S,2,3)))

Team Existence developed the earlier signed-inversion engine. The director derived the new exponent-box calculation, adapted the independent replay to both unrestricted searches, and checked their controls. The earlier above-31 reduction credits the literature scout and director. Dot's external referee review of this extension is pending.

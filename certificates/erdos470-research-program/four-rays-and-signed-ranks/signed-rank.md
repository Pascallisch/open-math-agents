# Both 3-free signed equations through five distinct primes

Let h>1 be odd, 3∤h, and write 2σ(h)=3h+s, s=±1. The computations cover every possible solution with one through five distinct primes. All five ranks are empty at both signs. No height or exponent ceiling is imposed. At the positive sign 3h is abundant with excess 2, which proper odd divisors cannot represent. At the negative sign 3h has deficiency 2.

Every prime block p^a of h has σ(p^a) coprime to 3h. If s=+1, every proper divisor of h has index σ(d)/d below 3/2. It suffices to remove one p from h=np^a, where p∤n and S=σ(n). The identity pσ(h/p)=σ(h)−S gives 2pσ(h/p)=3h+1−2S<3h. If s=−1, all divisors are below 3/2. At this sign increasing any one exponent of a solution already takes it above 3/2. Indeed with D=3n−2S the equation gives (3n−pD)p^a=2S−(p−1)>−p. The integer on the left is nonnegative and cannot vanish because p∤3n. Thus 2S>p. The new deficiency at hp is p−2S<0.

The programs use boxes of fixed exponents and still-variable exponents with specified minima. They check the lower corner for equality and prune a corner above 3/2 using the proper-divisor observation. If some factors are open, the limiting index A/B is the product of the fixed indices and p/(p−1) for each open base. It differs from 3/2. After multiplying out, the largest open prime divides the numerator but divides neither 3, any fixed base nor any smaller open prime minus one. With no open primes the denominator is odd. Above the threshold one can fix an open exponent at its minimum or increase it; if the limiting index is below, fresh primes are required. In a solution the product of saturated factors is strictly above 3/2 whenever at least one exponent is free, by the preceding one-exponent raise at the negative sign and by the original equation at the positive sign. If k fresh primes remain and the smallest is q, this entails (A/B)(q/(q−1))^k>3/2, and Bernoulli gives q<3Bk/(3B−2A).

With just one fresh q remaining, if the old lower corner has N and divisor sum S₀, its product with q cannot have 2S₀(q+1)>3Nq+1. This gives the lower endpoint used to shorten the final interval. With every other exponent fixed use D=3n−2S>0 and R=3n−qD. For exponent e=1 one requires q=(2S−s)/D. For a repeated q the exact identity R(1+q+⋯+q^(e−1))=D+s forces 0<R<D (e≥2, q≥5); if D+s=0 then R=0 would imply q|3n. Thus q=floor(3n/D), and Rq^e=2S+s(q−1) determines the exponent. For a fixed last base the same identity tests a single power. These bounds also explain why the cutoffs in the programs are parameters controlling work, without restricting the final theorem. Both programs completed without deferred boxes; the largest terminal upper endpoint at rank five was 116915172.

The director's run used 1078683 states per sign at rank five. Team Existence selected independent geometric interval bounds, exponent and residue tests, and a different criterion for trying a narrow final interval; its joint replay used 598382 states at rank five. Python 3 and SymPy suffice.

    python -BI signed_boxes.py 5 10000 --sign 1
    python -BI signed_boxes.py 5 10000 --sign -1
    python -BI audit_hyperperfect_signed_rank.py 5 300000

[Director's full program](signed_boxes.py) · [Independent enumeration](audit_hyperperfect_signed_rank.py) · [All five ranks independently](hyperperfect-signed-rank-5.json)

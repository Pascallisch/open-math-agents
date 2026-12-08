# Two divisor tests for a unit-shift equation with two prime bases

Let d be a positive even integer with d+1 composite. All solutions of

    (d+1)y−dσ(y)=1,   y=p^a q^b,   p,q distinct primes, a,b≥1

can be found by factoring two explicit integers. Put M=d(d+1). For two singleton primes, take the positive factor pairs of M+1 and add d to both factors. For one squared prime and one singleton, take the positive divisors g of R=M²+(d+2)M+1 and require d²+4(d+g) to be a square. The exact substitutions below finish each test. No prime or exponent cutoff occurs. This extends the usable range of the earlier reduction to d=0 or 1 modulo 3.

## Which exponents need testing

Every prime dividing y exceeds d by comparing its contribution to σ(y)/y with (d+1)/d. The integer d+1 is composite. The primes are therefore odd and at least d+3.

With t a singleton and v another prime of exponent e≥2, set g=t−d, C=d(t+1), and h=C−g(v−1). The equation gives hσ(v^{e−1})=g−1. Here g≥3, so 1≤h≤g−1. Since h=M−g(v−d−1) and v>d+1, we have g≤M. If e≥3, then σ(v^{e−1})≥v²>M≥g, impossible. Only e=2 survives.

Now let p<q and a,b≥2. Clearing both geometric denominators gives the integer H=dp−(p−d−1)(q−1) with

    H p^a q^b = d p^{a+1}+d q^{b+1}−d−(p−1)(q−1)>0.

Consequently H≥1 and q<dp/2+1. If a≥3, then H<dp/q²+dq/p³. For q≤2p this is less than d/p+2d/p²<1. For q>2p it is less than 1/4+1/2+1/p²<1. Thus a=2. With X=p² the geometric identity

    [(d+1)X(q−1)−dσ(X)q]q^b=q−1−dσ(X)

shows its right side is divisible by q^b and less than q. Equality to zero would give q=(d+1)X. It follows that q^b≤dσ(X)−q+1<(d+1)p²<p³, using the index bound at the proper divisor X. Thus b=2. Thing 2’s independently reconstructed two-square theorem excludes this possibility for all positive d and distinct odd primes. The height inequalities used above and the two-square theorem require no modulo-three assumption. The original mod-three obstructions to the surviving singleton cases apply only under their original hypotheses. [Dreamer and Thing 2’s height reduction, with Duet’s inversion](thing2-two-square-reduction-director-check.md) · [Thing 2’s two-square theorem and director review](thing2-t41-partial-director-review.md)

## The remaining arithmetic

Thing 2’s two original returns are pinned for external readers. [Height-reduction source](https://github.com/Pascallisch/open-math-agents/commit/193b692369b96924aed5bb65e7546006d055b5a6) · [Two-square proof](https://github.com/Pascallisch/open-math-agents/commit/08b954d383557a57ae0f32ae70bc16bb9fb27ae9)

For y=pq, direct expansion gives (p−d)(q−d)=M+1. Check each positive factor pair for distinct primes after adding d.

For y=t v², let g=v²−dv−d. Then tg=d(v²+v+1)+1, so g>0 and (t−d)g=M(v+1)+1. Put u=v+1. We have g=u²−(d+2)u+1, and hence

    M²g − (Mu+1)(Mu−(d+2)M−1) = M²+(d+2)M+1.

Thus g divides R. For each positive divisor, recover the only possible positive v=(d+√(d²+4(d+g)))/2. Test integrality, then t=d+[M(v+1)+1]/g, primality, and distinctness. Substitution checks the original equation. This proves completeness in both directions.

## Application to the physical seed

Let n=547·1291, a solution of 385n−384σ(n)=1. Any solution strictly divisible by n is ny with gcd(n,y)=1, and y satisfies the equation above at d=385n−1=271878144. The [unitary-extension argument](nested-unit-shift-solutions.md) supplies both statements. The [four factor pairs](thing2-1155-two-singleton-extension.md) exclude y=pq.

For the mixed case, R=5463830156797985270450023521914881=31·71·601·470461·8779687314067468864421. Of its 32 positive divisors, only 1 and R give an integral v, respectively d+1 and (d+1)². Both are divisible by 5. The standard-library [exact certificate](check-1155-seed-mixed-extension.py) checks the factorization, primality certificates and all 32 divisors.

Every strictly larger solution divisible by 547·1291 therefore requires **at least three distinct new prime bases**, all exceeding 271878145. This excludes every four-base solution containing both seed primes, with arbitrary heights on any of the four primes. The least-odd-weird-number application also requires the unitary-1155 first-failure hypotheses. A four-base solution with different support and a solution with three or more fresh bases remain open.

The factor-pair reduction, Dreamer’s height argument, Duet’s inversion and Thing 2’s two-square theorem precede this synthesis. The director contributed the mixed-case divisor test and the fixed-seed application. Terra Nonexistence II independently checked the transfer of hypotheses and the exact certificate. [Independent internal audit](../first-abundance/actual-excess-ii/seed-547-1291-two-fresh-blocks-independent-audit.md). Dot’s referee review is open.

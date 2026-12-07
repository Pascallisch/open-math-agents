# A real E942 prefix with a strict singleton-defect descent

Internal construction, 2026-12-07; not an exact E942 solution or Dot approval. No external rank traversal was repeated. The accompanying standalone script tests the first 123 primes in the displayed small targeted lift and proves their primality by trial division; its output records all exact arithmetic.

For any fully factored odd prefix T put A=104 sigma(T) and d=105T−A>0. If q is a fresh prime then the actual updated defect is

    d(Tq)=dq−A.

There is at most one integer q that can make this positive and strictly less than d: q=floor(A/d)+1, and it works precisely if the remainder A mod d is nonzero. That integer must additionally be a fresh prime and pass all output/gcd tests. This criterion uses the true sigma(Tq)=sigma(T)(q+1).

Take the previously certified prefix

    V=317⁴·631·1423·1447·1453·1471·1531·1543·1319².

Its true defect is 74733972933804496973302869588781841 and the sole possible lowering base is 161927=193·839, so it cannot descend immediately by a singleton. The targeted lift tests the first 123 primes at or above that threshold, retaining positive defect and both project gcd filters before checking the next unique lowering base. Among 36 eligible first steps the first successful pair is

    r=163417,  q=17751121.

Both are proven prime by trial division. For T=Vr the exact defect and the next actual defect are

    d(T)  =111406256244652501916685996530617833193,
    d(Tq) =101494527446163161277901905438625610681.

The latter is positive and strictly smaller. The final true input and full true output are

    Tq         =334327308492315994556868331522501109405319923070673,
    sigma(Tq)  =337541994150894980134074313910589794092818781700096.

The program verifies gcd(Tq,sigma(Tq))=gcd(sigma(Tq),105·157)=1. Its actual excess is E(315Tq)=−6d(Tq)=−608967164676978967667411432631753664086; it is deficient. The insertion of r itself increased the absolute defect relative to V; only the following q step is claimed to lower it.

The next possible strict-lowering base at Tq is 345874484812138, an even composite, so this direct chain has no further singleton-lowering move. This finite failed lift is not an exclusion of other supports or completions.

For a structurally different two-prime attempt, if T has defect d and q,r are fresh primes, the identity

    (dq−A)(dr−A) = A²+dA+d·d(Tqr)

is equivalent to using the same actual divisor sum. It asks for two prime-producing factors in a short interval when one seeks 0<d(Tqr)<d, but no such stronger lift is asserted here.

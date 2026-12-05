# Two fresh prime factors can restore semiperfection

Let D(B) denote the subset sums of all positive divisors of B, and P(B) the subset sums of its proper divisors. All sums use each divisor at most once. Write S=σ(B) and h for the number of integers missing from D(B) in [0,S].

**Theorem.** Suppose B−g belongs to P(B), with g a positive integer. Put L=3h+1. Let r<q be distinct primes coprime to B satisfying

    L < r,    gr ≤ S+1,    Lq ≤ rS.

Then Brq is semiperfect. In particular, if B−1 belongs to P(B), at most one prime in (3h+1,S] can divide a weird multiple of B. These conclusions hold for any positive B and at arbitrary total rank.

For k=1,…,L consider gr−k, the integer quotient of kq by r, and its remainder. Each list lies in [0,S]. Here r≤S+1 follows from gr≤S+1 and g≥1. Each list has distinct entries: the first decreases by one, the quotients increase since q>r, and the remainders are distinct since q is invertible modulo r and L<r. At most 3h choices of k hit any hole. For a surviving k write kq=ry+x. Then

    Brq = rq(B−g) + q(gr−k) + ry + x.

Use a proper B-divisor representation for B−g and full B-divisor representations for the three other coefficients. The four rows use pairwise disjoint divisors distinguished by which fresh primes divide them. Every term is a proper divisor of Brq. Multiplying the representation by any positive integer gives semiperfection for every multiple. For the interval assertion take g=1; when r<q≤S and r>L, all hypotheses hold.

**A bound on the excess with two growing primes.** The same decomposition works with k in any interval of 3h+1 consecutive integers, as long as the three coefficients stay in [0,S] and the remainders stay distinct. Suppose B is deficient, d=2B−S, Br is also deficient, and j=dr−S>0. The proper divisors of B sum to B−d, so g=d is available without an additional subset-sum hypothesis. Assume 3h+1≤r≤S+1 and 3h≤S. Try k=j,…,j+3h. Then dr−k runs from S down to S−3h. Whenever (j+3h)q<r(S+1), every quotient is at most S. The argument above again represents Brq. Therefore, if Brq itself is weird under these hypotheses, its excess obeys

    E(Brq) = S(r+1)−jq ≤ S−r+3hq.

This applies, in particular, to any least odd weird number with two singleton prime divisors r<q satisfying the displayed bounds on its cofactor. Every proper divisor of a least odd weird number is deficient: a perfect or semiperfect divisor makes the original semiperfect, and an abundant nonsemiperfect divisor would be a smaller weird number.

At B=315, r=107, q=1399 both one-prime extensions are deficient. Here S=624, d=6, j=18, h=9. The interval of k from 18 through 45 supplies an explicit proper-divisor representation of the odd strictly primitive abundant integer 47,153,295. The accompanying certificate and verifier give its exact value and divisors. [Odd positive control](shifted-control.json)

**Application to the 3,5 families.** Take an odd W divisible by 675, write d=2W−σ(W), s=W−d, and suppose P(W) contains [0,s] except possibly 2,7,11,22 and their reflections about s/2. Take either d=1 and p=W+2 prime, or d=2 and p=W−2 prime. Write B=Wp and S=σ(B). If B divides a weird number then B is weird, since it is abundant and each multiple of a semiperfect integer is semiperfect. The terminal calculation gives E(B)+1∈P(B), where E(B)=σ(B)−2B. Complementing in the proper divisors gives B−1∈P(B). Team Nonexistence's terminal theorem fixes the original exponents of W and excludes any other fresh prime at most p. [Terminal theorem and its hypotheses](terminal-second-prime.md)

In the first case D(B) has at most 336 missing values and in the second it has at most 254. Any other fresh prime r≤S in a weird multiple must occur among 49 specified quadratic polynomials in p in the first case, and 27 in the second. In particular r≥p²−13p−1 and r≥p²−9p−11, respectively. All primes above S already exceed these lower bounds. If an r≤S does occur then **every other fresh prime q>r must satisfy q>rS/1009 or q>rS/763, respectively**. Thus at most one further prime can lie below or at S. The lower bound for q grows as the fourth power of W in these two cases. The hypothesis r≤S is essential to the argument.

The one-prime conclusion also holds for the other two terminal choices, d=1 and p=W+22 or p=2W−23. Put S₀=2W−1. There are at most 16 holes in D(W). For integers n<p(S₀+1), the quotient and remainder modulo p are valid digits in [0,S₀]. At most 16(p+S₀+1) pairs can have a missing digit. There are just S₀−p+1 remaining integers through S=σ(B). Thus D(B) misses at most 17(S₀+1)+15p≤64W values. Since σ(W) is odd, W is a square, and 675 divides W, so W=2025u² for odd u. The value W=2025 has deficiency 299. Every eligible W therefore exceeds or equals 18,225. The preceding terminal theorem gives r>pS₀/49>192W+1. Whenever an additional prime r≤S occurs, every further fresh q>r exceeds rS/(192W+1), giving a cubic lower bound in W. Taken together, **all four exceptional terminal cases admit at most one further distinct prime at or below σ(Wp)**. No cubic or quartic separation is asserted between two primes both already above that cutoff.

**Computing the possible quadratic expressions.** Use the largest permitted missing set for P(W). The corresponding lower bound D for D(W) is P∪(W+P), with P this modeled proper set. Its omitted set A consists of f, s−f, W+f, 2W−d−f for f in {2,7,11,22}, and the d−1 middle gaps. These omitted values are isolated. Put S₀=2W−d. The resulting lower bound for D(B) is D+pD. In a fixed residue x, 0≤x<p, its attained quotients constitute D+J, where

    m=floor((S₀−x)/p),    J={i in [0,m] : x+ip belongs to D}.

If J=[0,m] and m≥1, the interval [0,S₀+m] is filled because A has isolated elements. Hence it suffices to process the residues of A modulo p, and the four possible single-digit columns at d=1 where x>p−5. In these columns J is nonempty. Taking its least element i, the only candidate missing quotients are A+i and the at most m boundary values outside [i,S₀+i]. Test these directly against all shifts D+j. The program certifies polynomial comparisons by expansion about the smallest p in each row. This establishes 336 and 254 as upper bounds for true divisor sums even when some modeled low holes are represented.

Each remaining prime r must be a hole. We remove forms equal to a multiple of p or divisible by 2,3,5, reducible forms with factors strictly larger than one, and the primes below Team Nonexistence's quadratic cutoff. For every remaining k with kr≤S, if kr is represented in D(B) and E(B)+k is represented in D(W), complement the representation of kr among B divisors and add r times the latter sum. This represents E(Br), so Br is semiperfect. The earlier cutoff bounds k by 53. The resulting lists of 49 and 27 include polynomials that may be composite or fail other requirements. The largest possible missing sets and polynomial counts were derived independently by Team Nonexistence. The director additionally checked the representative digit calculations by literal bitset unions. [Director's uniform proof and enumeration](terminal_columns.py) · [All retained forms](columns.txt) · [Direct model and divisor certificate checks](check-transfer.py)

**Positive controls.** The even weird B=17,272 has E(B)=16. In the upper half of [0,σ(B)] the five primes 23,833, 28,151, 30,259, 30,293 and 32,503 are missing from D(B). Each Br is weird at every positive power of r, since no nonzero multiple of r is a full B sum. Nevertheless each of the ten products Brq from distinct pairs of these primes is semiperfect. The published certificates list the actual distinct proper divisors summing to each product. The first product is 11,588,178,307,976. Team Nonexistence found the even control and checked the first pair independently. The director constructed certificates for all ten. [Numerical replay](transfer.txt) · [All ten divisor lists](certificates.json)

The two-prime theorem was derived by the director from Team Nonexistence's three-list counting method. Both checked the proof. An odd example meeting the conditional terminal hypotheses would require a separate existence argument.

[Team Nonexistence’s independent polynomial enumeration](check-terminal-hole-polynomials.py) · [Independent counts](terminal-hole-polynomials.txt) · [Shifted certificate generator](check-shift.py)

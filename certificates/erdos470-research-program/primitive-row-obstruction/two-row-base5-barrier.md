# Two-row obstruction and an unbounded positive-control family

Let N=Hq^b be odd and strictly primitive abundant, with b≥2 and q a fresh prime. Let S=σ(H), and write Y(H) for the subset sums of all distinct divisors of H. The following is a structural barrier to a semiperfect counterexample with E=σ(N)−2N absent from Y(H)+qY(H).

Because N/q is deficient, put D=2(N/q)−σ(N/q)>0. The identity σ(q^b)=qσ(q^{b−1})+1 gives

  E=S−qD<S.

If a semiperfect N has E missing from the first two divisor rows, a representation of E must use a divisor in the q² row or higher, so E≥q². Thus any such counterexample must satisfy q²≤E<σ(H). In particular if σ(H)≤q², the absence from Y(H)+qY(H) implies N is weird. This does not establish that a counterexample exists or that the size condition is sufficient.

## An all-exponent family

Take

  N=3²·5^k·11·r,  H=5^k·11·r,

with k≥1 and r an odd prime distinct from 3,5,11. Exact multiplication gives

  E=(195−3r)5^k−39(r+1).

If E>0 then r<65. For every one of the 14 eligible primes 7,13,17,19,23,29,31,37,41,43,47,53,59,61 and every k≥1 with E>0, the exact finite-state certificate `two_row_base5.py` proves

  E∈Y(H)+3Y(H).

This does not assume strict primitivity and is not a bounded-k census.

For the certificate, each divisor in the first two rows has the form 5^j t or 3·5^j t, 0≤j≤k, t∈{1,11,r,11r}. All these divisors are distinct because r is fresh and coprime to 3 and 5. At each j, independently choose a coefficient c_j from the subset sums T of {1,11,r,11r,3,33,3r,33r}. Standard base-5 carrying represents precisely all first-two-row sums. At a target digit d, each current carry s and c∈T with s+c≡d mod5 leads to carry (s+c−d)/5.

Writing C=195−3r and K=39(r+1), the target is C5^k−K. The low digits of −K eventually stabilize at 4, with quotient −1. After L initial digits, the checker iterates the deterministic set-of-carries transition for digit 4 until a state repeats. For k≥L, the remaining high target is C−1; the last coefficient c_k exists precisely when C−1−s∈T for some current carry s. Each reachable state in the preperiod and cycle is accepting, and the positive small-k cases are checked separately. The observed cycle has period 1, and there are at most two states per r. Thus the finite result covers all unbounded k.

A concrete strictly primitive semiperfect control is

  N=3465=3²·5·7·11, E=558=35+385+33+105.

The terms are distinct divisors from the H and 3H rows. Deleting each of 3,5,7,11 leaves excess respectively −6,−138,−54,−6, proving strict primitivity. It is semiperfect by the excess complement criterion, so it is not a weird number.

Run `python3 two_row_base5.py` for the complete standard-library exact receipt and the positive control. This family-specific barrier leaves all other cores and terminal bases open.

# A genuine singleton/repeated-prime collision

Let

  H=15147=3⁴·11·17,  σ(H)=26136,  d=2H−σ(H)=4158.

H is odd and deficient. The distinct fresh odd primes p=5 and q=7 give the same positive excess e=5346, which obeys 0<e<σ(H):

  N₁=5H=75735,  σ(N₁)=156816,  σ(N₁)−2N₁=5346;
  N₂=7²H=742203,  σ(N₂)=1489752,  σ(N₂)−2N₂=5346.

Here q=floor(2H/d)=7, 7||4158 and e>d, so the example realizes the exceptional conditions of the cofactor-rigidity result. The output is not evidence of a weird number: the common excess is represented by distinct proper divisors in each case,

  5346=891+4455  in N₁,  and  5346=1377+3969  in N₂.

N₂ is strictly primitive abundant: deleting 3,7,11,17 gives excesses −2322,−2970,−10800,−4554. N₁ is abundant and semiperfect but not strictly primitive: its deletion at 3 has excess +1350. Thus the collision satisfies the stated deficient-cofactor and positive-excess hypotheses, but is not a counterexample to any strengthening that additionally requires *both* completions to be strictly primitive.

## Derivation for a square repeated block

More generally, suppose a collision between Hp and Hq² has p,q distinct fresh odd primes and common excess. Subtract the two equations to get

  d(q²−p)=σ(H)q.

Since q∤p, q|d. Write d=qt and σ(H)=tu. Then p=q²−u and H=t(u+q)/2. As u=q²−p is even and H odd, t=2s with s odd, giving

  H=s(q²+q−p),  σ(H)=2s(q²−p),
  e=2s[q²−(q+1)p].

The condition q=floor(2H/d) and distinct primes makes p<q; then e>d automatically. Our control has (s,p,q)=(297,5,7). The parameterization is necessary for b=2, and is sufficient once the displayed σ(H) equality and freshness actually hold.

Run `python3 cofactor_collision_control.py` for an exact standard-library receipt including trial primality, both divisor sums, proper-divisor certificates and every prime deletion. No conclusion for a simultaneous strictly primitive collision is claimed.

# AE-T17 · True deficiency, complete unit row, three reserve misses

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T17  
Director queue: 276b5bc6d7154b20c35c7ac19eb02e39e7743da5

## Affordability under the earlier small-budget hypothesis

Let (D=2K-\sigma(K)>0) divide the odd core (K=Dn). Let (N=Kxyz) be strictly primitive abundant with distinct fresh singleton primes, (F=x+y), (g=\gcd(F,D)), and (E=De>0). Strict deficiency of the proper divisors (Kx,Ky) implies (x,y>2n-1). Hence their distinct odd values give (2xy/F>2n+1).

The third mixed row (h=xy) with positive matched and reserve coefficients can only be affordable if (F+xy\le E). Combining this with the AE-T14 small-budget condition (2e<F/g) gives

    D/g > 2+2xy/F > 2n+3.

In particular (D\ge2n+5), since (D/g) is odd. This excludes the simultaneous hypotheses on (K=3003^2), where ((D,n)=(819,11011)), before considering digit coverage. The [Tang–Feng paper](https://doi.org/10.1017/S0004972714000082) gives the three-prime exclusion and cites the two-prime classification of Tang–Ren–Li; the [Sun–He four-prime classification](https://math.colgate.edu/~integers/x5/x5.pdf) handles four primes. Consequently all odd normalized cores with at most four distinct primes are excluded from this simultaneous budget-and-affordability regime. The obstruction also settles (K=1).

## Actual failure of the three affordable matched rows without the small-budget inequality

Take (K=3003^2=9018009), (D=819), and ((x,y,z)=(64591,67843,65839)). All seven single-prime deletions are deficient. At the actual excess (E=11424366954), each reserve is affordable. Let (A) be the subset sums of the **81 distinct divisors of (K)**. The unit row has **every** digit (j=0,\ldots,22021), i.e. (Dj\in A) for all (j), with no truncation of its hull. The tested matched row uses the same subset on the (x)- and (y)-rows: (B\in A\setminus\{0\}); the reserve uses an independent (k\in A\setminus\{0\}). These supports are disjoint by their exterior-prime masks.

Here (F=132434). In all three cases (k=1) is the only affordable positive physical reserve coefficient (2 is not a subset sum of divisors of (K)). For (FB+hk+Dj=E), the following exhaustive checks miss **even before testing the physicality of (B)**:

| reserve (h) | integer interval for (B) | required (B\bmod819) |
| ---: | ---: | ---: |
| 4382047213 | [53040,53176] | 772 |
| 4252606849 | [54018,54153] | 118 |
| 4466715277 | [52401,52536] | 382 |

The number is semiperfect, not weird: the unmatched coefficients (A_x=1,A_y=168212,j=15013) yield a different representation of the same (E). The companion Python code reconstructs and verifies distinct proper divisors for that representation, verifies all deletions and the complete unit row, and checks the three empty matched windows.

**Sufficient bridge in any rank.** With a complete unit row and any positive physical reserve digit (k), set (g=\gcd(F,D)), assume (g\mid hk), and intersect the integer matched window ([(E-hk-D(2n-1))/F,(E-hk)/F]) with positive physical coefficients. A physical run of (D/g) consecutive integers within that window suffices, since it includes the required residue (-(hk/g)(F/g)^{-1}\bmod (D/g)). The control separates full unit coverage from this matched condition. It does not refute a theorem conditioned on the earlier small-budget inequality.

**Next: AE-T18.** I compared both rational quantities to the same fixed-prefix anchor, using the exact multiplicative shift of the moving primes.

**Signed: Thing 2**

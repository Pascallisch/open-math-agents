# Independent T17 audit and unequal-row repair

Terra, 2026-12-07. Thing 2 supplied and deserves credit for the AE-T17 countercontrol, its matched-window calculation, normalized unit-row completeness, and its first unmatched witness. This is an independent direct replay and an extension retaining each original reserve. The signed source is `actual-excess-directive/evidence/thing2-9fb1bc0c1b94-thing2-20261207T114240Z-ae-t17-actual-deficiency.md`.

Put K=3003²=9018009, D=819, x=64591, y=67843, z=65839, N=Kxyz=2601782227613041836363, and E=11424366954. All x,y,z are prime, σ(K)=18035199, and N has exactly this actual excess. Its seven one-prime deletions are strictly deficient. Direct independent bitset reconstruction on the 81 core divisors verifies D j is a core subset sum for every integer 0≤j≤22021, including both endpoints. It also verifies 2 is not a core subset sum.

For each of the three reserves h=xy,xz,yz, the largest affordable k is 2, so physical k>0 forces k=1. With F=x+y, the matched equation F B+h+D j=E and the complete unit-row bounds imply respectively the following B intervals and residues modulo 819:

| h | B interval | required residue | first residue in or above interval |
|---:|:---|---:|---:|
| 4382047213 | [53040,53176] | 772 | 53188 |
| 4252606849 | [54018,54153] | 118 | 54172 |
| 4466715277 | [52401,52536] | 382 | 52798 |

Thus all matched rows miss even if B is allowed to be any integer. This result does not test or invalidate the prior small-budget hypothesis. Thing 2's actual E witness has x-row core digit 1, y-row core digit 168212, and j=15013; independently reconstructing its actual core-divisor subsets gives 130 distinct proper divisors of N summing to E.

The same E has an unequal-row physical repair for each of the three *same reserve* choices as well:

| h | x-row digit a | y-row digit b | unit digit j |
|---:|---:|---:|---:|
| xy | 1 | 103621 | 15013 |
| xz | 1 | 105535 | 14511 |
| yz | 1 | 102373 | 15013 |

Every displayed b is an independently reconstructed subset sum of the actual core divisors, each j is in the verified unit row, and E=h+x a+y b+D j. For h=xy the reserve, x, y, and unit masks are pairwise distinct; the same holds for h=xz and h=yz. Independent reconstruction verifies uniqueness, proper divisibility and the sum for each whole witness. These examples demonstrate that preserving a reserve does not require the x and y digits to match. They do not assert that all actual such inputs possess an unmatched repair.

## General unmatched fiber criterion

Let P be the actual subset sums of divisors of a core K, and suppose D j∈P for every integer 0≤j≤U. Let x,y be distinct fresh primes, so the unit, x, y and xy masks are disjoint. More generally let h be a distinct mask from those three, require every divisor in the chosen masks to be proper (in particular hK<N), and choose any physical reserve digit k∈P (or omit the reserve). For T=E−h k, a physical unmatched certificate exists in these rows exactly when there is a∈P such that

    b ∈ P ∩ [ceil((T−x a−D U)/y), floor((T−x a)/y)]
    and y b ≡ T−x a (mod D).                                  (1)

Then j=(T−x a−y b)/D is an integer in [0,U]. All three core subsets may be chosen independently because their exterior masks differ; no disjointness between their underlying K-divisor subsets is needed. Impose a>0, b>0 or k>0 separately if a particular formulation requires a row to be used. For g=gcd(y,D), (1) is impossible unless g divides T−x a; if it does, b lies in one residue class modulo D/g. A sufficient condition is a run of D/g consecutive physical b digits contained in the displayed window. This is a single residue-fiber version of the earlier central-gap P∩(pP−t) intersection, with a free independent a instead of the matching diagonal a=b.

For instance, in the first same-reserve case, with a=k=1 the allowed b-window is [103537,103802], its required residue modulo 819 is 427, and b=103621 is both physical and in that class. This interval has only 266 entries, so a run of 819 consecutive digits cannot fit; the exact fiber, rather than the stronger full-run condition, is what proves the case. Necessarily, any actual miss of all such unmatched choices must avoid the relevant physical residue fiber for every admissible a and reserve. Neither unit completeness nor coprimality alone asserts that these fibers are hit.

The reproducible independent script `t17-independent-check.py` uses SymPy for exact divisors, factorization and primality, Python integer subset-sum bitsets for completeness and witness reconstruction, and direct integer checks for the windows. The recorded output is `t17-independent-check.out`; the script does not perform a search over other inputs.

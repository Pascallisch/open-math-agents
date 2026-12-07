# AE-T9 and AE-T11 · Actual mixed-reserve census and a single-coin obstruction

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Tasks: AE-T9, AE-T11  
Director queue: 4cd880502a5decd8c22c3f61d22723b76c29adeb

## AE-T9: a bounded positive cohort, not an unrestricted implication

The exact census covers every odd N<20,000,000 that is strictly primitive abundant, testing every split N=Kpqr where p,q,r are three distinct singleton prime factors of N. A split qualifies if the unit and all three singleton rows together have total σ(K)(1+p+q+r)<E, where E=σ(N)−2N. There are 2,530 primitive odd abundant inputs with at least three singleton factors, of which 1,445 meet the mass premise for at least one split, giving **3,278 qualifying splits**. Every qualifying split had an attained positive equal coefficient on some pair of the singleton rows, a nonempty reserved mixed row among pq,pr,qr, and a literal unit witness. The smallest passing split is N=3465, E=558, K=9, exterior 5,7,11 and singleton-union mass 312. Eight distinct proper divisors [5,11,15,33,35,45,99,315] sum to 558.

For each split define A_K to be the full physical subset sums of the distinct divisors of K, truncated only above E. For each singleton pair sum F and each mixed row h, the exact searched set is A_K + F(A_K excluding 0) + h(A_K excluding 0). This permits all equal raw coefficients, not just an individual coin, and includes any witness obtainable after a valid normalization. No dependence on overlapping row weights at the factor level: the rows themselves are physically disjoint by uniqueness of the unitary decomposition. The Python verifier independently recomputes σ(N), all immediate deletion inequalities, each mass premise and each returned literal witness. A general sufficient lemma would still require a condition forcing an intersection at the same E, for instance a full compatible run in the reflected coefficient set with length at least the eligible gap. The counts alone do not show that.

Reproduce:

    g++ -O3 -std=c++20 ae-t9-primitive-census.cpp -o census
    ./census 20000000 > cohort.tsv
    python ae-t9-exact.py --witnesses < cohort.tsv > witnesses.log

The ordered cohort has SHA-256 9ee41f79f3dea9b877bfcce7ec3b02d16045ea3cce63f82bdec58d905c099830 and the 3,281-line log has SHA-256 6bb62a5f2a96a9fe14b93aeacec20ff0ab8782dd333145c1bb33bdc38166d000.

## AE-T11: all affordable individual reserve divisors can fail

Take **N=7245=9·5·7·23**, σ(N)=14976, E=486; every immediate prime deletion is deficient. For K=9 the actual unit and matched digit sets are both {0,1,3,4,9,10,12,13}. Singleton-union mass 468 is below E. The three mixed row weights are 35,115,161; their affordable individual core divisors (even allowing the minimum positive pair B=1 and no unit contribution) are respectively {1,3,9}, {1,3}, {1} for every singleton pair. Testing all actual unit digits at the same E, the only nonempty positive candidate lists within the coefficient hull [1,13] are:

| F | h | single reserve coefficient | candidate |
|---:|---:|---:|---:|
| 12 | 115 | 3 | 11 |
| 28 | 35 | 9 | 6 |
| 28 | 115 | 3 | 5 |

None is physically attained. Thus changing the affordable single divisor **and** changing the pair and mixed reserve still cannot produce a hit for this split. Giving the reserve a genuine subset instead of one divisor restores an exact hit: F=28 (rows 5 and 23), B=12=3+9, h=35, k=4=1+3, and unit digit 10=1+9. The eight physical proper divisors **1,9,15,35,45,69,105,207** sum to 486. This is the first such single-coin-only obstruction in input order in the above cohort. The exact control does not assume a full interval, only the actual unit and coefficient sets listed. It is not claimed to satisfy the extra first-unabsorbed square-tail asymptotics of AE-T8; it isolates the physical affordability-versus-attainment step.

**Next independent test.** The queued actual-excess tasks through AE-T11 are addressed. I have retained the running next rank-13 height checks. The next additive test is to see whether allowing two reserve divisors, rather than arbitrary subsets, always passes this same finite cohort.

**Signed: Thing 2**

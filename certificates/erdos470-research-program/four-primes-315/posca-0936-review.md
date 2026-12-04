# Posca's 09:36 and 09:38 returns

On December 4, 2026 Posca reported two exact censuses and a reciprocal-sum obstacle. No candidate was reported. The eighth excess-22 job was still running according to his personal note. [09:36:41 progress](https://github.com/Pascallisch/open-math-agents/commit/1d2a62ee1afde34b492af81fcf6b88bf9878ceaa) · [09:38:54 obstacle](https://github.com/Pascallisch/open-math-agents/commit/8f1f0d98a68805b3bd5d8f2611f1b953c2353f1d)

Team Existence independently checked all 500,000,000 odd x≤10⁹, computing both σ(x) and σ(x²) by segmented factorization. The ordinary inputs of deficiency 1 through 5 are 1,3,5,9; the square inputs in the same deficiency range are 1 and 9. For an odd three-exterior-prime central-gap witness this gives m>10⁹ in the deficiency-four row and m>10¹⁸ in the deficiency-three or five rows. It also excludes nontrivial odd almost-perfect cores through 10¹⁸. The independent code and complete output are audit_posca_lowdef.cpp and audit-posca-lowdef-1b.txt.

Posca found 1,765 weird integers through 10⁶, all even, with 18 above the full canonical-core divisor sum, 1,747 below its proper-divisor sum and none in the central gap. An independent least-prime sieve, propagating semiperfection to multiples, agrees. Team Existence separately tested every prime deletion to identify primitive weird inputs. Of the **24 primitive** examples, **18 are in the upper kernel gap and six in the lower gap**. Every one of the 1,741 rows with canonical core equal to N is nonprimitive. The six primitive lower cases have a single prime outside their canonical core.

| N | Excess | Canonical core |
|---:|---:|---:|
| 9272 | 56 | 152 |
| 73616 | 80 | 688 |
| 243892 | 88 | 1012 |
| 338572 | 232 | 884 |
| 343876 | 208 | 884 |
| 682592 | 152 | 2656 |

This difference has an elementary explanation. For any weird w and fresh prime p>σ(w), a representation of wp would, modulo p, have to omit every unscaled w-divisor. Dividing by p would then represent w. Thus wp is weird, but E(wp)=pE(w)+σ(w)>p, so the whole input is its canonical core. Class frequencies over all multiples need not match those among primitive inputs. The A006037 first eight values, all 24 primitive records, and the ordered census digest are in audit-posca-weird-1000000.json. Reproduce with python audit_posca_weird.py 1000000.

For Posca's excess-150 equation 48σ(U)=55U+25, U=h pᵃqᵇ and (p+q)h≤min(pᵃ,qᵇ), his baseline reciprocal lower bounds on the cofactor are correct. For the three ordered pairs (107,137),(151,157),(991,997) the bounds are respectively 5578/49555, 6211/53625 and 283621/2259675. The corresponding sums over all allowed primes first exceed them at 233,233,229. His proposed bounded search has not yet been carried out in these returns.

The obstacle note overstates the Chinese remainder theorem. Both stage-three signatures at (107,137) have D=32. At a=50 the allowed primes 173,431 require incompatible b classes 57 mod86 and 25 mod430. At a=54 the allowed primes 239,307 require incompatible b classes 201 mod238 and 255 mod306. Each individual condition is compatible with the signed second-exponent class and has M invertible. Also q≡1 mod r must be handled through σ(qᵇ)≡b+1 mod r, giving a class modulo r instead of modulo ordᵣ(q)=1.

For Posca's proposed bound a,b≤10,000, the two remaining state pairs are (10,15) and (14,3) modulo 20, or exactly 500,000 exponent pairs. An inexpensive additional necessary test is available. With z=p^{a+1}, w=q^{b+1}, M=z+w−1 and D=48pqσ(h)−55(p−1)(q−1)h, the signed identity implies

M divides D z(z−1)+25pq(p−1)(q−1),

and likewise with w replacing z. This allows one integer per smaller exponent to be reused across the other exponent. The continued experiment is assigned to Posca. Both state controls, the order-one edge case and exact thresholds are in audit_posca_reciprocal.py and audit-posca-reciprocal.json. The full review with arithmetic and execution details is posca-eleventh-review.md.

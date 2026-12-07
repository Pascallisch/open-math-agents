# A bound for every exponent in the gap-six construction

Director, December 7, 2026. The two inputs H and their divisor sums are specified in gap6-split.py and the Existence team's gap-six quartic note. Write A=104σ(H), B=105H, d=B−A. Consider the exact construction Q=Ht^a r(r+6) with distinct fresh primes t,r,r+6 above 942, gcd(Q,σ(Q))=gcd(σ(Q),105·157)=1 and 104σ(Q)=105Q+157. This note treats all a≥2 on both inputs. The case a=1 is separate.

## All exponents

Set P=A(r+1)(r+7). The exact equation reads P(1+t+⋯+t^a)=B t^a r(r+6)+157. The prefix Ht^a must be deficient relative to the threshold B/A, i.e. A(1+t+⋯+t^a)<Bt^a: otherwise the final difference is at least Bt^a(2r+7)>157. Consequently A(1+1/t+1/t²)<B, and the previous square-prefix lower bound t≥y=⌊A/d⌋+2 applies on each physical seed. The script checks its boundary at y−1 and y. On both inputs G=dy−B>0. Since (1+1/t+⋯+1/t^a)<y/(y−1), the normalized exact equation forces G r(r+6)<Ay(2r+7). Write R for the last integer meeting this strict inequality. This is exactly the same R at every exponent.

Multiplying by t−1 gives the integer identity

    t^a [tP−B(t−1)r(r+6)] = P+157(t−1).

The right-hand side is positive, so the bracket is a positive integer. Since t>314 and a≥2, 157(t−1)<t^a/2. In particular

    y^a ≤ t^a < 2P ≤ 2A(R+1)(R+7).

The trap has y=345874484812139 and R=4198426323395916923607387600051, giving a≤7. The rank-14 input has y=359683477262843 and R=321882673747560580737016179801, giving a≤14. These are bounds on unrestricted exponents, obtained without search over any exponent above the bounds. The argument also applies with other positive coefficients, shift and singleton gap if the corresponding prefix and saturation inequalities hold.

The exact same-tuple residue check gap6-heights.py tests units t,r,r+6 and the original equation, forbidding zero divisor-sum factors at primes dividing H·105·157. The projected counts are not multiplied to exclude an exponent. An individual empty modulus certifies each exclusion. On the trap the surviving exponents a≥2 are contained in {2,3}; modulus 25 excludes 4,6 and modulus 27 excludes 5,7. On the rank-14 input they are contained in {2,3,9,10,14}; among the most economical certificates, moduli 25,27,64 eliminate 4,5,6,7,8,11,12,13. Existence of points in any surviving case remains open. The outputs describe prime-power checks through 157, not searches over prime bases.

## A practical coordinate split for a=2

The Existence lead originally gave an exact single-coordinate test with 9,227,310,600,870,145,564,523,995,551 and 707,434,447,796,834,860,153,981,657 residue positions respectively. The director instead divides the region at c=⌈6A/d⌉. For r<c keep r as coordinate. Write T=B r(r+6)−P. We need T>0 and the original quadratic Tt²−Pt−(P−157)=0 has a unique positive root. Test that its discriminant is square and the positive root integral.

For r≥c, note that (1+1/t+1/t²)(1+1/r)(1+1/(r+6))>B/A and the last two factors decrease with r. Thus T(c)t²<P(c)(t+1), giving an exact upper endpoint on t in addition to y. For each such t put S=A(t²+t+1), D=Bt²−S>0 and x=r+3. The original equation becomes

    (Dx−S)² = S²+D(9D+S−157).

The sign is fixed: the negative root of the quadratic in x is strictly negative. Recover x using the positive square root, check integrality and r=x−3≥c, then test all prime, freshness, divisor-sum, gcd and equality conditions. An input with r=c lies exclusively on the second arm. No candidate is lost by changing coordinates. The Existence lead independently derived the endpoint and sign checks and found a less costly cut for its own modular filters at ⌈4A/d⌉.

| Input | Exact r positions below c after the selected local filters | Exact t positions in the other arm after its local filters |
| --- | ---: | ---: |
| Trap | 6,685,660,098 | 13,569,488,831 |
| Rank-14 | 9,538,175,258 | 15,759,573,969 |

These are exact counts of positions passing specified necessary modular filters, before reconstructing the other coordinate. They measure the cost of the two searches. No full search of either gap-six input has been carried out here. The older T22 fourth-power-plus-singleton returns concern a different pattern.

For each small prime power, gap6-split.py enumerates the local equation before projecting onto either coordinate. It counts the resulting CRT classes inside the finite intervals using two lists. With coprime products m,n, a pair of partial residues corresponds to the sum of two CRT contributions in [0,mn), reduced modulo mn. Sorted pair-sum counts in [0,u] and [mn,mn+u] count a partial period; full periods and endpoint subtraction give the exact result. The script tests wraparound on a small exhaustive example. Each arm may use a different set of necessary filters. The combined bounds do not assume independence of the two coordinates.

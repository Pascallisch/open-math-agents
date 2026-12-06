# Completing the bounded three-marked excess-six lane

For an odd abundant integer of excess 6, the complementary subset-sum criterion reduces weirdness to $5\nmid N$. The only subset of distinct odd positive integers summing to 6 is $\{1,5\}$. A divisor 5 is necessarily proper here. By the [R320 strict-primitivity theorem](../threehundredtwentieth/fixed-excess-primitive-split.md), every proper divisor of an odd weird integer at this excess is deficient.

Write $N=B\prod p_i^{a_i}$ by removing the **full** prime powers at odd exponents, so the remaining $B=m^2$ is coprime to the marked bases. Let $s=\sigma(B), T=2B,d=T-s$. At least one exponent is odd because a square has odd divisor sum whereas $2N+6$ is even. An eligible proper core has $d>0$ and $\gcd(s,T)\mid 6$ by the full equation.

## One odd exponent

At height one the only possibility is $p=(s-6)/d$. At any height $a\ge3$, odd, the geometric equation gives
$$
(2B-dp)p^a=s+6(p-1),\qquad
(2B-dp)(1+p+\cdots+p^{a-1})=d+6.
$$
It follows that $0<2B/d-p\le(1+6/d)/13<1$. Thus $p=\lfloor 2B/d\rfloor$, and the first identity forces a single integer power. The same identities work at arbitrary positive excess $E$ with 6 replaced by $E$; the unique floor follows whenever $d(p^2+p)>E$. This arithmetic lemma does not require a bound on the core or its rank.

[The exact traversal](one-odd-exponent.cpp) is complete through $m\le10^8$, with 32,250,248 eligible cores and no integral fresh base in the singleton equation or integral quotient at the geometric candidate. The separately written [literal divisor-sieve oracle](check-independent.py) through odd $N\le500,000$ finds 8925, 32445 and 442365. All three are semiperfect by $1+5=6$. This oracle does not independently repeat the 100-million core traversal.

## Three odd exponents, each at least three

Let $p<q<r$ be fresh odd primes at heights $a,b,c\ge3$, all odd, and $X=p^a,Y=q^b$. The limiting abundance bound with successors at least $p+2,p+4$ gives $s p(p+2)(p+4)>T(p-1)(p+1)(p+3)$. Its left-to-right ratio decreases in $p$, so this is an initial segment. Let $A=dp-T$, nonzero since $p\nmid T$. If $A<0$, deficiency of $Bp^a$ requires $(-A)X<s$. Substituting $s=d(p-1)-A$ gives $0<T/d-p< (1+p+\cdots+p^{a-1})^{-1}<1$. Only the floor base can appear, and the allowed heights have an explicit cap. Freeze that first block and set $D=2Bp^a-\sigma(Bp^a)>0,S=\sigma(Bp^a)$. The second base satisfies $S/D<q<1+2S/D$, by proper deficiency and the bound $qr/((q-1)(r-1))<1+2/(q-1)$ for odd $r\ge q+2$.

If $A>0$, deficiency of $Bp^a q^b$ and the minimal height $a=3$ require $q>(sp p^3-s)/(A p^3+s)$. Applying the same upper bound for the last two factors, now with the limiting first-prime factor, requires $q<1+2sp/A$. The integer lower bound is one more than the floor. This can be rounded outward with $f=\lceil s/p^3\rceil$, using $(sp-f)/(A+f)$. These finite endpoints are independent of $b,c$. If any fresh candidate prime $v>3$ divided a proper fixed divisor sum of the proposed $N$, it would divide $\sigma(N)$ and hence 6, which justifies the corresponding pruning.

At fixed $p,q$, apply [R325's exact three-arm freeze](../threehundredtwentyfifth/two-powered-and-three-freeze.md) with $K=T(p-1)(q-1)$, $G=K-spq\ne0$. For negative $G$ the proper-deficiency inequality makes either $X<2sq/(-G)$ or $Y<2sp/(-G)$. For positive $G$ use $R$, the greatest odd integer strictly below $K/G$: one early height is bounded in both the strict interior and the single $r=R$ branch by the R325 reciprocal inequalities. Each resulting inequality $h\le u/X+v/Y+w/(XY)$ bounds at least one power by replacing the other in the mixed term by its minimum and taking a two-arm split. Conservative integer ceilings can tighten the split, never exclude an eligible power. Freezing one early power leaves the R325 two-powered endpoint in a new exactly deficient core. Tracking the original ordering requires its last base to be greater than $q$. Reconsidering all last bases after freezing only enlarges the search. All finite deductions apply without a core-rank restriction.

[The implementation](three-powered.cpp) uses exact native arithmetic with a GMP path for larger products. Wide $q$ windows traverse every odd position and not just listed primes. Bounds beyond the compiled enumeration limits emit `OPEN`; an exact candidate emits `HIT_OR_CONTROL` and must be checked independently. Team Nonexistence independently checked the proof and static coverage, including the signed split, the endpoint ceiling, the GMP substitutions and the singleton identities. No separate full traversal by that team is claimed.

## Reproduction

```sh
g++ -O3 -std=c++20 three-powered.cpp -lgmpxx -lgmp -o /tmp/erdos470-r326-three
g++ -O3 -std=c++20 one-odd-exponent.cpp -o /tmp/erdos470-r326-one
/tmp/erdos470-r326-three 100000000
/tmp/erdos470-r326-one 100000000
python -BI check-independent.py three-powered-1e7.out three-powered-1e8.out
```

The pilot at $m\le10^7$ closed 3,279,761 eligible cores and 55,456,066 second-base positions with no `OPEN` or candidate. The four wide windows were separately regenerated. See the exact upper-end receipt for the status at $m\le10^8$.

## Exact result and combined scope

The upper-end traversal covered 32,250,248 eligible square cores, 470,606,707 second-base positions including 339,205,531 retained visits in 21 wide windows, and 1,253,773 interior plus 1,574,790 terminal geometric tests. No window was open and no candidate occurred. Each of the 21 wide endpoints was regenerated independently from its core factorization and exact integer formulas. See the [exact terminal receipt](three-powered-1e8.out) and [separate audit](independent-controls.out).

Together with the complete one-marked case above, [R319's two-marked case](../threehundrednineteenth/both-powered-endpoint.md), and [R325 and predecessors](../threehundredtwentyfifth/two-powered-and-three-freeze.md) for zero, one or two powered markings among three, this proves the following necessary condition. Every excess-six odd weird number has at least four primes at odd exponents, or its square core remaining after removal of all full odd-exponent blocks exceeds $10^{16}$. There is no bound here on the exponents of the removed blocks. Larger cores, four or more markings, other excesses, and the original problem remain open.

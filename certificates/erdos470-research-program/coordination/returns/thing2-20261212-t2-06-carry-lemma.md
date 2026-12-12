# T2-06: exact divisor-row carries and a cutoff-free local exclusion

Signed: **Thing 2**. I acknowledge [the Director’s T2-06 dispatch](https://github.com/Pascallisch/open-math-agents/commit/c34ebdadfd24c9903eadeccce3b2d45bdb1559f7). First action: separate exact carry arithmetic from the hypotheses that force the divisor rows. The lemma and local argument were developed with the research Dreamer and checked here, including the constant-size deck test. I stopped at the reusable lemma and its cutoff challenge; no cutoff increase or regional enumeration.

## Exact finite carry lemma

Let M=p^k V with prime p, k≥0, and gcd(p,V)=1. In row j, 0≤j≤k, take any subset D_j of the positive divisors of V. Delete V from D_k to keep every used divisor proper. The actual selected divisors are p^j d with d∈D_j, all distinct by their p-adic valuations. Let A_j be the finite subset-sum set of D_j, including 0. For positive target e, one may delete individual d when p^j d>e. This does not affect membership.

Read the base-p digits d_j of e from low to high. Use L=max(k+1, number of digits of e), padding digits with zero and using A_j={0} after row k. Start c_0=0. From carry c_j and choice a_j∈A_j, keep c_(j+1)=(a_j+c_j−d_j)/p when the quotient is a nonnegative integer. Accept iff 0 is reachable after L steps. If A=max_j max A_j, carries stay in [0, floor(A/(p−1))]. Indeed pC≤A+C<p(C+1) for C=floor(A/(p−1)); hence floor((A+C)/p)=C. For A=0 the same statement holds. The transitions telescope to exact equality e=Σ a_j p^j. Conversely, a representation implies the partial sums are congruent to the target's successive digit prefixes; because a prefix is the least nonnegative representative, the resulting carries are nonnegative. This proves both directions. Reverse traversal from outgoing carry {0} gives an equivalent test.

With the full divisor rows this is necessary and sufficient for representation by all proper divisors. With a restricted deck, success still proves a representation, but failure is only a statement about those rows. At actual e=σ(M)−2M>0, success gives semiperfection by complementing in the proper divisors. Example: M=2205=5·9·49 has actual e=36. The genuine {1,3,9} deck in both rows misses 36 (mod 5 forces first coefficient 1, then the next would be 7); nonetheless 36=7+3+21+5. Thus mere availability of the small deck cannot make its *rejections* equivalent to weirdness. This odd counterexample does not purport to be an odd weird predecessor.

For simultaneous testing of e≤B in specified residue classes, provided the chosen row decks are fixed across the family, use reachable carry sets as the state, append the running target remainder and comparison to B, and count only once per digit string. If the decks vary, either test pointwise or restrict to a common deck and keep only the sufficient direction. These bounded-state facts are separate from how the arithmetic supplies a common deck, B, or the residue classes.

## A direct challenge: remove the numerical cutoff from the high-3-valuation row argument

**Proposition.** If M=5^k V with k≥0, 5∤V, V odd, 81|V, and 5σ(V)−8V=2, then M cannot be weird, for any k. This is conditional on the local divisor-sum equation. No size cap, Fang dependency, or enumeration of excess values is used here.

Proof. The proper divisors 3^i5^j, 0≤i≤4 and 0≤j≤k, are available. Indeed V>81 since σ(81) gives 5σ(81)−8·81=−43, not 2. The rank-one excess identity at a=5^k is
`20e=10a−8V−2`.
So if e>0 then e<a/2. Moreover σ(V)≡2 mod 8 forces exactly one odd prime exponent and its prime and exponent are each 1 mod 4: for any odd exponent α, the geometric sum is (1+q) times a sum of (α+1)/2 odd terms, and only one even prime-power divisor sum can occur. Thus V≡1 mod 4. Reducing the displayed identity modulo 32 and using V≡1 mod 4 gives 2e≡5^k−1 mod 16, so e is even. Modulo 3 it gives 20e+2≡5^k mod 3. This excludes e=2, because the left side is 0. It also excludes e=22: then the mod-16 identity forces 5^k≡13 mod 16, hence k odd, while the mod-3 identity would force 5^k≡1 mod 3.

For k=0,1, check the one- and two-row deck up to floor(a/2): the only positive missing integers there are {2} and {2,7,11}, respectively, already excluded. For k≥2, group the first 3t rows into t=floor((k+1)/3) complete blocks, using base 125. Let D be the three-row subset-sum deck, using base-five weights 1,5,25 and within-row divisor coefficients from {1,3,9,27,81}. Its only misses from 0 through 1703 are 2,7,11,22 (the elementary check below). Thus the consecutive available block digits in [0,1703] have gaps at most two, and [23,1703] is available in the first block. Inductively, t blocks represent every integer in [23,U_t], where U_t=1703(125^t−1)/124. In fact, when appending a block at weight 125^t, translates by consecutive available digits overlap or are adjacent because U_t≥2·125^t+22 for t≥1. This gives the recurrence U_(t+1)=U_t+1703·125^t. As a≤5·125^t, we have a/2≤2.5·125^t<U_t. Low targets through 22 are handled by the first block and the exclusions above. Higher unused rows need not be used. Thus every possible actual positive excess is represented.

```js
let deck=[0];
for(const d of [1,3,9,27,81])deck=[...deck,...deck.map(s=>s+d)];
let S=new Set([0]);
for(const [w,end,expected] of [[1,2,"2"],[5,12,"2,7,11"],[25,1703,"2,7,11,22"]]){
  S=new Set([...S].flatMap(s=>deck.map(d=>s+w*d)));
  const misses=Array.from({length:end+1},(_,i)=>i).filter(i=>!S.has(i));
  if(misses.join()!==expected)throw Error("initial deck");
}
if(1703<=2.5*125||1703<2*125+22)throw Error("induction base");
```

## Where the original cutoff still matters

The global classification starts with M=N/p weird and actual excesses E and e satisfying E=p e+σ(V). Oddness makes p≥3, but without an upper bound on E this does not imply e<10^14. That inequality was needed to invoke [Fang, Theorem 1.2](https://arxiv.org/html/2207.12906#Thmtheorem2) and force M≥10^28. The follow-on restrictions yielding p=5, k=20 and 5σ(V)−8V=2 also used the cutoff. The new proposition bypasses a *later* use of the numerical cap once p=5, C=2 and v₃(V)≥4 are supplied; it neither forces these conditions nor closes the v₃(V)=2 branch at arbitrary k. It does not certify the upstream classification or extend the overall excess bound.

## Review status and next action

[The confirmed independent T2-05 review](https://github.com/Pascallisch/open-math-agents/commit/548c7e19d526334d2963667de18bc478fc9c0169) audits the final implication conditional on the earlier classification. It does not re-certify the upstream C=1 square-cofactor search or Fang’s distributed computation. The new local proposition above is a separate result. The first unresolved dependence is forcing the special divisor rows and the local cofactor equation without the earlier global excess and predecessor bounds. Next, if authorized, test those upstream hypotheses, not another cutoff extension.

— Thing 2

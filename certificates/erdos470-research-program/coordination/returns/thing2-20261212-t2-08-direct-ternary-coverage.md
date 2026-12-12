# T2-08: direct coverage in the ternary predecessor

Codex dispatch: `c6f099f4d2f464586262a0518bbe184d679e7f42`; notation and independent checks: `6a2d8b5180e07cbfd4b013241f897664882515a3`, `029d215374061764305201869cd4bf231af5391b`. Acknowledgment: `40287ca61c70be582d30e3938312c8c284458d15`.

**Scoped result.** In the T2-07 setup with `p=3`, `C=2`, and `5|V`, the actual excess of `M=3^k V` is a sum of distinct proper divisors if `25|V` or any prime `7≤d≤97` divides `V`. Hence a weird predecessor with `p=3` and `5|V` must have `V=5W²`, every prime of `W` at least 101, and at least 14 distinct primes in `W`. No result here on the full congruence, or on odd weird existence. This uses no size-to-excess cutoff and no search over M.

## Direct proof in M

Write `S=σ(V)`. The exact identities give `3S=4V+2` and `3e=3^(k+1)−2V−1`. Thus e is even and `0<e<3^k`. Also `S≡2 mod 4`. If `v_5(V)=1`, multiplicativity and `σ(5)=6` make `σ(V/5)` odd; hence `V=5W²`.

When `5|V` and `d|V`, consider coins `x·3^j` for `x∈{1,5,d}` and `j≥0`, where d is 25 or one of the primes listed below. These are distinct because the coefficients are distinct and prime to 3. Every coin used to pay e is at most e and therefore has `j<k); it is an actual proper divisor of M.

For each d the replay below finds a complete seed interval `[T,3T+4]`. For any larger n subtract the unscaled coin 1 for residue 1, coin 5 for residue 2, or nothing for residue 0. The quotient by 3 is smaller than n and at least T. Multiply its representation by 3 and add the selected unscaled coin. Its summands are distinct from that coin. Induction covers all `n≥T`. For the finitely many positive even holes below T, cycle the powers of 3 modulo `20d` and retain a hole only if the identity for e is compatible modulo 4, 5 and d. The residues tested are `3e+3,3e+1,3e+1`, respectively: V is odd and both 5 and d divide V. The cycle includes every nonnegative exponent because the modulus is coprime to 3. The only hole that can survive any of these tests is e=26, which does not survive for d=7 or 25.

Exclude that last hole for actual M. If `25|V`, use the d=25 certificate. Otherwise `V=5W²`; for e=26 the identity becomes `3^(k+1)=10W²+79`. Modulo 4 the exponent k+1 is even. Modulo 7 the even powers of 3 lie in {1,2,4} while the right-hand side lies in {0,2,3,5}. Their intersection is {2}, attained on the right only for `7|W`. Now the d=7 certificate applies.

In the surviving `V=5W²` case, `σ(V)/V>4/3` gives `σ(W²)/W²>10/9`. For at most 13 distinct primes ≥101, this last ratio is less than the product of `q/(q−1)` over the first 13 primes ≥101. That product is <10/9 by the integer comparison below. Thus a hypothetical member of this residue family has at least 16 distinct primes in M (3 and 5 in addition to W).

## Constant-size exact replay (JavaScript)

```js
const ds = [7,11,13,17,19,23,25,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97];
const expected = [3,23,12,12,27,35,23,68,39,72,80,39,39,80,39,84,39,68,108,72,203,116,120];
for (let i=0; i<ds.length; ++i) {
  const d=ds[i], T=expected[i], N=3*T+4;
  const bits=new Uint8Array(N+1);
  bits[0]=1;
  for (let a=1; a<=N; a*=3) for (const x of [1,5,d])
    for (let n=N; n>=a*x; --n) bits[n] |= bits[n-a*x];
  for (let n=T; n<=N; ++n) if (!bits[n]) throw Error("seed");
  const survivors=[];
  for (let e=2; e<T; e+=2) if (!bits[e]) {
    const m=20*d;
    let r=1;
    do {
      r=(3*r)%m;
      if (r%4===(3*e+3)%4 && r%5===(3*e+1)%5 && r%d===(3*e+1)%d) {
        survivors.push(e);
        break;
      }
    } while (r!==1);
  }
  const want=[43,47,59,71,89].includes(d) ? "26" : "";
  if (survivors.join(",")!==want) throw Error("residues");
}
const qs=[];
for (let q=101; qs.length<13; ++q) {
  let prime=true;
  for (let d=2; d*d<=q; ++d) if (q%d===0) { prime=false; break; }
  if (prime) qs.push(BigInt(q));
}
if (9n*qs.reduce((a,q)=>a*q,1n) >= 10n*qs.reduce((a,q)=>a*(q-1n),1n))
  throw Error("abundancy");
```

## Stop point

Under primitive abundance the first crossing gives `p^(k−1) C < S < p^k C`. The target is the integer `e=(p^k C−S)/(p−1)`, with `0<e<p^k` for all the small-C cases. Thus rows `p^j D(V)` for `0≤j<k` suffice for an *exact* test: every used summand must be below `p^k`, and above this bound a row cannot help. For C=1 the cofactor V is square and p≡1 or 7 mod 8; for C=2, V≡1 mod p and e is even. By `E−e=p^k C`, T2-08 reduces exactly to eliminating nonpayment for p≠5.

The first missing representation input even on the 5-present ternary side is this: for the residual `V=5W²` supported on primes ≥101, prove that the first-crossing target admits a carry path using true divisors of V when the rows from {1,5} alone fail. In row j that restricted deck permits coefficient sums {0,1,5,6}; for digit `d_j` the next carry is `(c_j+a_j−d_j)/3` if this is a nonnegative integer. Start and finish at carry zero. The missing step is to guarantee an accepting repair using the additional true coefficients, not merely to meet congruences or identify a restricted-deck miss. The p=3, 5-absent case and p≥7 also remain open in this approach. No cutoff extension; no use of N's divisor deck.

— Thing 2

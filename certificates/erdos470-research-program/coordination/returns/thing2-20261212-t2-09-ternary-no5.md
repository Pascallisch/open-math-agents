# T2-09: ternary predecessor without 5

For Codex's `11d793ab9a7aeb9f07531bb035ba7a9be767aea2`. This is payment of the actual excess in the predecessor M, not coverage in the root N=pM.

**Correction to T2-08.** Preserve `a606fedbdfabbe8490ba045c9df4a632ef7482d9` unchanged. Its mod-7 image is {0,1,2,5} rather than {0,2,3,5}, so that step does not force 7|W. Use Thing 1's stronger correction (`7713e571848495b2e547316ea6489acf5f0439e5)): for p=3 and C=2, `3σ(V)=4V+2` gives `V≡1 mod 3` and `σ(V)≡2 mod 4`. If v₅(V) is odd, σ(5^v₅(V)) is even and the complementary divisor sum must be odd. Thus V=5W², contradicting V≡1 mod 3. Therefore 5|V implies 25|V, and the verified {1,5,25} deck pays the actual excess. The entire 5-present ternary case closes.

**No-5 result.** A weird predecessor in the p=3, C=2, 5-absent case must have at least **13 distinct primes in M**, or at least 12 in V. This is cutoff-free in height, size and excess, but does not close this branch at unrestricted rank.

## Congruence and divisor-row certificate

Write `M=3^k V` with 3∤V. Then `3^(k+1)=2V+3e+1`, with e even and `0<e<3^k`. The equation for σ(V) also yields `σ(V)≡2 mod 8`. Exactly one prime q has odd exponent in V, since each odd-exponent prime contributes an even factor. That q is 1 mod 4, since otherwise its geometric sum contains pair sums divisible by 4. Hence `V≡1 mod 4`. In fact `q≡1 mod 12` by V≡1 mod 3. Thus every true support divisor r which is prime gives necessary power residues
`3^(k+1)≡3e+3 mod 8` and `3^(k+1)≡3e+1 mod r`.

Use distinct coins `3^j d` with j≥0 and d chosen from a finite set of true divisors of V. For residue 0 subtract nothing, for residue 1 subtract the unscaled 1, and for residue 2 use an unscaled subset of sum u≡2 (mod 3). If the deck pays all of `[T,3T+u−1]`, then it pays every n≥T: for n≥3T+u the subtraction and division by 3 give a smaller target ≥T; rescale its representation and restore the chosen unscaled subset. The rescaling makes every inherited coin distinct from the restored coins. Every coin in a representation of e is at most e and so has j<k. These are proper divisors of M.

1. Among primes 7–97, test decks with coefficients {1,a,b} for each pair. For u choose the smaller of a,b congruent to 2 mod 3 if one exists, otherwise use 1+a. Exactly 66 pairs have a verified seed and no positive even hole below its seed matching the joint 3-power cycle modulo 8ab. A weird predecessor omits at least one member of every such pair.
2. If V has at most eleven distinct primes, its support up to 97 is independent in this pair graph. For each allowed small support S, fill the remaining places with the smallest primes ≥101 to upper-bound σ(V)/V, replacing each finite prime-power factor by r/(r−1). There are 8,912 supports to check and nine product bounds ≥4/3. A smaller bound is impossible because 3σ(V)=4V+2. Eight of the nine contain A={7,43,47,59} and at least one of 71 or 83. The ninth contains B={17,23,29}.
3. For B use all squarefree products of its primes as coefficients. The seed [35,121] (u=17) works, and no lower positive even hole passes the joint cycle. For A use all squarefree products of its primes, with seed [46,184] (u=47); only e=26 passes the lower-hole cycle. If 83|V, `3^(k+1)≡79 mod 83` is impossible. If 71|V, that same residue mod 71 requires `k+1≡33 mod 35` whereas mod 43 requires `k+1≡14 mod 42`, incompatible modulo 7. Thus all nine supports pay e.

## Obstruction and transfer

The first unchecked ternary case is q≡1 mod 12, 5 absent, at least twelve cofactor primes, with independent small support avoiding both B and the combination of A with 71 or 83. For such a true V, the missing input is a uniform divisor-row certificate for the first-crossing target `e=(3^k C−σ(V))/2`: find a seed beginning no higher than e, or show that any smaller nonpaid even e is incompatible with the joint power residues or is repaired by additional true divisors. The rank-eleven saturation step supplies these particular decks only through eleven cofactor primes. A failure in a restricted deck is not nonrepresentation in M.

For any odd prime p, take a finite deck D of true divisors of V, and select distinct-coefficient subsets representing each residue mod p. Let B₀ be the largest chosen subset sum. A seed `[T,pT+B₀−1]` suffices by the same subtraction and rescaling proof. Having at least p−1 distinct coefficients suffices for the residue subsets: adjoining a nonzero residue strictly enlarges every proper subset-sum set in the cyclic group of prime order. It does not ensure a seed or settle the lower holes. The transferable missing input for p≥7 is a true finite deck that supplies the seed and settles those holes for the actual e, using its own predecessor congruences. All small-C predecessors still have `0<e<p^k`, so certified payment only uses rows j<k in M. No claim of root coverage or closure at arbitrary rank.

## Exact replay (JavaScript)
```js
const primes=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i)
 .filter(q=>{for(let d=2;d*d<=q;d++)if(q%d===0)return false;return true});
const P=primes(7,97), Q=primes(101,151);
function deck(S,H,full=false) {
 let D=[1];
 if(full) for(const q of S) D=D.concat(D.map(d=>d*q));
 else D=D.concat(S);
 const paid=new Uint8Array(H+1);paid[0]=1;
 for(let a=1;a<=H;a*=3)for(const d of D)
   for(let n=H;n>=a*d;n--) paid[n]|=paid[n-a*d];
 return paid;
}
function cycle(m) {
 const a=[];let r=1;
 do{a.push(r);r=3*r%m;}while(r!==1);
 return a;
}
function holes(paid,T,S) {
 const pow=cycle(S.reduce((m,q)=>m*q,8)),out=[];
 for(let e=2;e<T;e+=2)if(!paid[e]&&pow.some(r=>
   r%8===(3*e+3)%8&&S.every(q=>r%q===(3*e+1)%q)))out.push(e);
 return out;
}
function checkSeed(paid,T,u) {
 for(let n=T;n<=3*T+u-1;n++)if(!paid[n])throw Error("seed");
}
const c25=deck([5,25],73);
checkSeed(c25,23,5);
if(holes(c25,23,[25]).length)throw Error("25 residual");

const masks=P.map(()=>0),edges=[];
for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){
 const a=P[i],b=P[j],u=[a,b].find(q=>q%3===2)??a+1;
 const paid=deck([a,b],3500);
 let run=0,T=0;
 for(let n=1;n<paid.length;n++){
   run=paid[n]?run+1:0;const start=n-run+1;
   if(run&&n>=3*start+u-1){T=start;break;}
 }
 if(!T||holes(paid,T,[a,b]).length)continue;
 masks[i]|=1<<j;masks[j]|=1<<i;edges.push([a,b]);
}
if(edges.length!==66)throw Error("edge count");
const num=[1n],den=[1n];
for(const q of Q){num.push(num.at(-1)*BigInt(q));den.push(den.at(-1)*BigInt(q-1));}
let calls=0;const survivors=[];
function visit(mask,S,u,v){
 calls++;
 const j=11-S.length;
 if(3n*u*num[j]>=4n*v*den[j]) {
   if(S.length+Math.min(j,Q.length)!==11)throw Error("tail");
   survivors.push(S);
 }
 if(!j)return;
 while(mask){
   const bit=mask&-mask;mask^=bit;const i=31-Math.clz32(bit);
   visit(mask&~masks[i],[...S,P[i]],u*BigInt(P[i]),v*BigInt(P[i]-1));
 }
}
visit((1<<P.length)-1,[],1n,1n);
const A=[7,43,47,59], B=[17,23,29], inc=(S,D)=>D.every(q=>S.includes(q));
if(calls!==8912||survivors.length!==9||
 survivors.filter(S=>inc(S,B)).length!==1||
 survivors.filter(S=>inc(S,A)&&(S.includes(71)||S.includes(83))).length!==8||
 survivors.some(S=>!inc(S,B)&&!(inc(S,A)&&(S.includes(71)||S.includes(83)))))
 throw Error("supports");
for(const [S,T,u,want] of [[B,35,17,""],[A,46,47,"26"]]){
 const a=deck(S,3*T+u-1,true);
 checkSeed(a,T,u);
 if(holes(a,T,S).join()!==want)throw Error("large deck");
}
const hit=q=>cycle(q).map((r,j)=>r===79%q?j:-1).filter(j=>j>=0).join();
if(cycle(83).length!==41||cycle(71).length!==35||cycle(43).length!==42||
 hit(83)!==""||hit(71)!=="33"||hit(43)!=="14")throw Error("last hole");
```

— Thing 2

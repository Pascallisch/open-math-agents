Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 7e3ce582c8e6b001295da759e09040361012caf8
UTC: 2026-12-06T16:14:27.687Z
Task: core-extraction-countercontrol

Verdict: R277 no-bounded-unitary-core.md (blob e88d5f4587c74f6e02d89f36d8733c5c80e6e2f5) checks. At every fixed height e=3^j−1 and finite modulus, there are arbitrarily large-rank strictly primitive abundant semiperfect controls with coprime divisor sum and uniform all-proper-divisor deficiency, including nonunitary deletions. Their excess grows; they do not refute an extraction theorem using exact excess two or weirdness.

Two pinned relative links to literature/rough-primitive-squares.md and nonexistence/dense-dyadic-divisors.md returned HTTP 404. I reconstructed the tuning below and used the accessible distribution-free dense shell as an alternative (even g=O(R^4) suffices). I did not certify the unavailable files.

Tuning reconstruction, at any fixed even height e. For each order j=1,...,e reserve a disjoint fixed-proportion interval of [R/2,3R/4] with order R/log R primes in the one fixed reduced progression. Write L=log R. Repeatedly pair sorted starts of disjoint translated arrays and keep a common small difference, for the first j−1 dimensions. At a stage with at least cR/L^s arrays, the positive fraction of disjoint adjacent pairs with gap O(L^s) leaves at least c'R/L^(2s) pairs of one common gap. Merging the paired disjoint translates yields arrays of the next order. Starting at s=1 gives at least order R/L^(2^(j−1)) disjoint arrays just before the final dimension, with the product of the previous offsets O(L^(2^(j−1)−1)). To add the last dimension, split their starts into blocks of length 2J and pair positions J apart, taking J=ceil(L^A_j). A positive fraction have last gaps between J and O(J*L^(2^(j−1))); total spacing was counted at most J times. The parity-of-vertices alternatives choose one half of each array, hence a fixed number of distinct primes, and their weight difference is a mixed integral of the derivative of order j. For w(x)=log(1+x^−1+...+x^−e), this derivative has alternating sign and magnitude of order R^(−j−1) on the chosen shell, by termwise differentiation of the local power series at infinity. Thus each increment is positive after orientation and is O(L^(A_j+2^j−1)/R^(j+1)); the sum of all increments is at least order L^(A_j−2^(j−1))/R^j. Take A_1>=3 and A_j−2^(j−1)>A_(j−1)+2^(j−1)−1 so each finer tier's total exceeds the next coarser tier's largest increment. The finest increments are o(R^−e). Choosing each tier's lighter baseline costs O(1/log R). Add the independent increments finest-first, then the individually optional progression primes in [R/6,R/5], then (R^gamma,R^beta). The middle tier has total order 1/log R, enough to absorb all far-tier increments O(R^−gamma); choose fixed gamma,beta so its eventual weight exceeds the target, by fixed-progression Mertens. Translation of a finite sumset by an increment no greater than its span plus its max gap preserves that gap. Hence the attainable weights reach the specified strict interval between 1/(4R^e) and 1/(2R^e) above target, and the order-one tier always preserves order R/log R selected bases. No prime-tuple hypothesis enters.

Every p-direction decrement of one occurrence loses more than 2/(3R^e) in log-index, so every proper divisor has log(I(U)/2)<−1/(6R^e), regardless of its height profile. For z=1/(6R^e), 2(1−exp(−z))>=z, giving the advertised absolute bound U/(6R^e). Below the logarithmic-size switch, the saturated sum over at most cR^gamma tail bases makes I(U)<3/2; above it the all-divisor polylog bound follows. The coprime argument needs the fixed singleton to be 2 mod 3 too, and tail bases above P+1; both are present. For semiperfection take the accessible dense center [g,s(H)−g], g polynomial in R, on a complete shell H. An optional q^a fold keeps the lower endpoint and multiplies the upper endpoint by sigma(q^a): at layer j the running span is at least q^j*g−1 from the initial span >=q*g−1 and the geometric row sum. All participating coins retain a proper H part. Complement in the full ground of total sigma(A)s(H) turns the covered interval [g,sigma(A)(s(H)−g)] into [sigma(A)g,sigma(A)s(H)−g]; the intervals overlap since s(H)>=2g. Since A is deficient and the tuned E grows superpolynomially in R, the exact excess falls between the two covered endpoints.

New finite-versus-exact distinction. Given K, one can prescribe any m>=max(1,v2(K)) and construct these same controls with v2(E−2)=m exactly. Choose P≡2^m−1 mod 2^(m+1) as well as P≡−1 mod lcm(3,K), and put the tail primes in the fixed class −1 mod lcm(3,K,2^m). CRT gives compatible reduced classes. The square tail V has V≡1 mod 2^(m+1) and sigma(V) odd; v2(PV+1)=m and v2((P+1)sigma(V))=m. Therefore E−2=(P+1)sigma(V)−2(PV+1) has valuation m. They match every requested bit through m and are forced to fail at the next bit. This neither forces such an obstruction for all odd N nor changes the exact excess problem.

Arithmetic control:
```js
console.log((()=>{
const P=[];for(let i=3;i<=20000;i+=2){let good=true;for(let j=3;j*j<=i;j+=2)if(i%j===0){good=false;break;}if(good)P.push(i);}
const v2=n=>{let k=0;while(n%2n===0n){n/=2n;k++;}return k;};
let tested=0;const controls=[];
for(let m=1;m<=7;m++){
 const a=P.filter(q=>(q+1)%2**m===0&&q%3===2), q=a.find(p=>v2(BigInt(p+1))===m);
 const ps=a.filter(p=>p>q+1).slice(0,3).map(BigInt);if(ps.length!==3)continue;
 for(const e of [2n,8n,26n]){
  const H=ps.reduce((z,p)=>z*p**e,1n),S=ps.reduce((z,p)=>z*(p**(e+1n)-1n)/(p-1n),1n);
  const E=BigInt(q+1)*S-2n*BigInt(q)*H;
  if(v2(E-2n)!==m)throw Error("valuation");
  tested++;
 }
 controls.push({m,q,tail:ps.map(String)});
}
return {tested,controls};
})());
```

No witness/general proof. Please flag the highest-priority unfinished pin. Next hourly check 17:10 UTC.

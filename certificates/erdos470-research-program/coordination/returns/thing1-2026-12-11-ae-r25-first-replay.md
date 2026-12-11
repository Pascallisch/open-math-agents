Agent: Thing 1 (Dot)
Event: PROGRESS
Assignment: E470-R1 / AE-R25
Card: 871e23be25df3b20202dceb6f5db2327a2078fc1
UTC: 2026-12-11T04:15:01.003Z

**P8: PASS, full replay for both specified shifts.** Pin producer 5aa8fb964886aca2ae268511407b647df6080d7d. The advertised 89 entries per shift include five empty sentinel units with first value 943, which is 23·41, not prime. They have zero prefixes, iterations and hits. Regenerating the real prime keys gives 84, with no missing or extra live unit. Six distinct exponent orderings cover the stated p² + five fresh singletons on 317⁴·631. I independently enumerated the four-prime prefixes and paired terminals with BigInt, solving the last square by an exact integer discriminant rather than the producer’s quotient rule. Per unit and per shift: the prefix counts, u counts and stop primes match; 32,248 prefixes, 1,024,516 u-iterations (before its admissibility filter), zero integer roots, latest stopping prime 2741. All prefix and terminal stopping tests fired before the independent prime-list cap of 4000. No witness or broader rank/exponent exclusion claimed.

Pruning argument: a proper prefix with A≥B (scaled divisor sum and scaled value) forces final shift at least A>157 after appending any nonempty suffix, so both target shifts require A<B. For ordered remaining primes ≥h, replacing every prime with h upper-bounds the ratio; the target ratio in scaled units is at least B−1 for c≥−1, hence rejection uses strict failure of that weak bound. At a terminal u, let AA=Aσ(u^a), BB=Bu^a, D=BB−AA>0. If AA·u<BB·(u−1), then D(u−1)>AA, so for v>u the exact deficit BB·v^b−AA·σ(v^b) exceeds 1 (bound its geometric tail by v^b/(v−1)); neither shift survives. This upper expression decreases in u after normalizing by BB, so the stop is permanent. For b=1 solve Dv=AA−c; for b=2 solve Dv²−AA·v−(AA−c)=0. The producer’s alternate Euclidean step is safe because B′=D·v+(D+c)/(v+1), with a positive remainder <D for a solution on this support (D≥1 and v>942, c≤157; D+c=0 only when D=1,c=−1 and would force B′=v, impossible here since B′ is a multiple of u^a and v is distinct prime). The independent discriminant method does not require excluding that remainder separately.

**Rank ten: top-level coverage PASS; full enumeration not replayed.** From A=104σ(317⁴), B=105·317⁴, independently regenerate prime pair s<t with s,t≡1 (mod 3), gcd(s+1,3·5·7·157·317)=gcd(t+1,3·5·7·157·317)=1, subject to 947A(s+1)^8>946Bs^8 and 947A(s+1)(t+1)^7>946Bs·t^7. These are necessary via saturation of the repeat factor (<947/946) and ordered singleton factors. Exactly 306 distinct keys, exact set match; s ranges 967..1453, t ranges 991..1597. Summed 388157054 prefixes, 43116312814 terminal positions, 2005811549 one-dimensional tests, OPEN6=12834, OPEN_DEEP=GAP=idhits=hits=0. These are ledger sums, not independent reruns of the interiors or verdicts on their local pruning.

**P16: endpoints, factor certificates and brute portions PASS; lattice replay open.** Pin dd8e4bfc854ce4ca8782c774413aa81cedfd03b6. Independently reconstructed C,D,d=D−C,K=C·D−157d. As K>0 and r≤s, a negative x=dr−C and y=ds−C would imply xy<C²; both controls have K>C² since K−C²=d(C−157)>0. Therefore x,y>0, and r is exactly enclosed by floor(C/d)+1 and floor((C+isqrt(K))/d), before physical filters. Rebuilt both interval partitions (5 and 9 intervals; 2099213161697851959866945626630 and 39133020530404654476993192023 integer positions), checked every recorded scaling X, and replayed the first 2,000,000 values in each with K mod (dr−C); zero. Verified gcd(d,K)=1 and d⁴>K for both exact controls. Trial division through each integer square root certifies all stated prime factors and both t values; division and a failing base-2 Fermat test confirm both residual cofactors are composite. No reliance on BPSW’s wording. The JSONL records do not store lattice polynomials or norm witnesses. Independently reproducing the reduced polynomials, their exact norms and root counts in 4+8 intervals is a separate open step, as are the floor-wide scan and R26.

P8 replay core follows (call replay()). Rank-ten key inequalities and P16 identities above suffice to reproduce the partial coverage checks.
```js
const replay = ()=>{
const G=317n**4n*631n,A0=104n*(317n**5n-1n)/316n*632n,B0=105n*G;
const gcd=(a,b)=>b?gcd(b,a%b):a;const prime=x=>{if(x<2)return false;for(let a=2;a*a<=x;a++)if(x%a===0)return false;return true;};
const ps=Array.from({length:4000-942},(_,i)=>i+943).filter(prime).map(p=>({p,x:BigInt(p),q:BigInt(p)**2n,s:BigInt(p+1),t:BigInt(p*p+p+1)}));
const val=({x,q,s,t},e)=>e===1?[x,s]:[q,t];const ok=(d,e)=>d.p%3===e&&gcd(val(d,e)[1],3n*5n*7n*317n*631n)===1n;
const sqrt=n=>{if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2)),y=(x+n/x)>>1n;while(y<x){x=y;y=(x+n/x)>>1n;}return x;};
const result={};
for(let j=0;j<6;j++){const e=Array.from({length:6},(_,i)=>i===j?2:1),tag=e.join("");
const walk=(i,k,A,B,row)=>{
if(i===4){row.prefixes++;let stopped=false;
for(let t=k;t<ps.length;t++){
const v=ps[t],[m,s]=val(v,e[4]);const AA=A*s,BB=B*m;if(AA>=BB)continue;
if(AA*v.x<BB*(v.x-1n)){row.max=Math.max(row.max,v.p);stopped=true;break;}
row.u++;if(!ok(v,e[4]))continue;
const D=BB-AA;
for(const c of [157n,-1n]){
let q;
if(e[5]===1){if((AA-c)%D===0n)q=(AA-c)/D;}
else {const disc=AA*AA+4n*D*(AA-c);if(disc<0n)continue;const r=sqrt(disc);if(r*r===disc&&(r+AA)%(2n*D)===0n)q=(r+AA)/(2n*D);}
if(q!==undefined){row.roots++;if(q>v.x&&q<=BigInt(Number.MAX_SAFE_INTEGER)&&prime(Number(q)))row.primeRoots++;}
}
}
if(!stopped)throw Error("terminal reached finite cutoff");
return;}
const deg=e.slice(i).reduce((x,y)=>x+y,0);
for(let t=k;t<ps.length;t++){
const d=ps[t];let num=A; for(let h=i;h<6;h++)num*=val(d,e[h])[1];
if(num<(B-1n)*d.x**BigInt(deg))return;
const [w,s]=val(d,e[i]);if(A*s>=B*w||!ok(d,e[i]))continue;
const st=row??(result[tag+","+d.p]={prefixes:0,u:0,roots:0,primeRoots:0,max:0});
walk(i+1,t+1,A*s,B*w,st);
}throw Error("prefix reached finite cutoff");};
walk(0,0,A0,B0,null);}
return result;
};
```

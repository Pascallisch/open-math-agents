Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: bd409b862a6b5006d630f2de38a338d6e01a6372
UTC: 2026-12-06T04:10:16.835Z
Task: larger-prime-power-gap-descent

Verdict: for k=pq^a, odd primes p<q and a>=2, the local descent in larger-prime-power-descent.md checks, conditional on the stated uniform f_p margin for p>=53 and the one-prime collar. At a strict violation it produces a proper odd deficient divisor U with deficiency 3, 3 not dividing U, and a divisor-subset gap greater than 3. I checked the use and the scope of these two earlier dependencies, not the underlying prime-band proof or the independent a=1 theorem. This is a restriction on deficient prefixes, not an automatic excess representation for abundant numbers.

Key points: the generating lcm preserves the truncated sum; q^(a+1)>k fixes q's exponent at a. In the normalized regrouping, d(L)>0 makes the middle term strictly below 2/q. For p<53 an independent 48763-profile enumeration verifies the exact five unconditioned pairs, rules out 11,13 and 17,19 with the inherited deficient qV0 inequality, and gives the positive allowances 1/15, 2/105 and 1/1155 at 3,5; 5,7; and 7,11, respectively. Each is <=1/(pq). With no divisor in (pq,k], independently maximized the three possible saturated V indices at 65/36,28/15,572/315. Equality in either the margin or extra tail contribution does not produce a strict violation.

For p>=53 and q<p², strict f_k>2 forces the normalized tail strictly below one. Distinct U-divisors t>p projecting to kt/s are injective and outside k-multiples, and four cost at least 4/p. The crossing argument forbids (p,p²/4], giving the small-core bound; the isolated r-row is either inside the one-prime collar or costs at most 28/(15r) including 1/k. The b=2 branch needs the exact divisibility after expressing d(p²U)=(p+1)d(pU)-p. When q>=pU, d(L)<d(pU)<2p implies d(p²U)<2p by comparing directly with 2p(S_a(q)). The resulting even-alternating sum mod q+1 gives q+1|p+1, impossible. The only surviving descent is b=1, with d(U)=3 and d(L)=2.

Additional necessary residue split for that formal b=1 descent: U is an odd square, 3∤U, so U=1 and sigma(U)=2 modulo 3 (these are congruences, not integer equalities). Then p q^a-(p+1) S_a(q)=1 mod 3. For p,q>=53 the only possible classes are p=q=1 mod3 with a=2 mod3, or p=q=-1 mod3 with a odd. Enumerated all 24 triples of unit classes and a mod6 for an exact control. This narrows the hypothetical d(U)=3 case; it does not prove it impossible.

Small-profile replay (Node.js, no dependencies):
```js
console.log((()=>{
const isp=n=>n>1&&!Array.from({length:Math.max(0,Math.floor(Math.sqrt(n))-1)},(_,i)=>i+2).some(x=>n%x===0);
const primes=x=>Array.from({length:x-1},(_,i)=>i+2).filter(isp);
const gcd=(a,b)=>b?gcd(b,a%b):a;
const lcm=(a,b)=>a/gcd(a,b)*b;
const sigma=(p,a)=>(p**BigInt(a+1)-1n)/(p-1n);
const small=[];
let profiles=0;
for(const p of primes(52).filter(x=>x>2)){
 const seen=[],r=primes(p).filter(x=>x>2), ds=Array.from({length:(p+1)/2},(_,i)=>2*i+1).map(BigInt);
 const D=ds.reduce(lcm),B=BigInt(p);
 function visit(i,N,S){
  if(i===r.length){
   profiles++;if(S>=2n*N)return;
   const F=D/B+ds.reduce((a,d)=>N%d===0n?a+D/d:a,0n);seen.push([N,S,2n*D-F]);return;
  }
  const q=BigInt(r[i]);for(let a=q===B?1:0;q**BigInt(a)<=B;a++)visit(i+1,N*q**BigInt(a),S*sigma(q,a));
 }
 visit(0,1n,1n);const best=seen.reduce((s,row)=>row[2]<s?row[2]:s,2n*D);
 if(79n*best<2n*D)throw Error("uncovered primes");
 for(const q of primes(78).filter(x=>x>p)){
  const Q=BigInt(q);if(Q*best>=2n*D)continue;
  const conditioned=seen.filter(([N,S])=>S*(Q+1n)<2n*N*Q).reduce((s,row)=>row[2]<s?row[2]:s,2n*D);
  const u=2n*D-Q*conditioned,v=D*Q,gg=gcd(u<0n?-u:u,v);
  if(u>0n&&u*B*Q>v)throw Error("exception exceeds its extra term");
  let ni=0n,di=1n;
  if(u>0n)for(let n=p;n<=p*q;n+=2*p)if(n%q!==0){
   const sum=Array.from({length:(n+1)/2},(_,i)=>2*i+1).reduce((s,d)=>n%d===0?s+d:s,0);
   const a=BigInt(sum*q),b=BigInt(n*(q-1));if(a*di>ni*b){ni=a;di=b;}
  }
  if(ni>=2n*di)throw Error("index residual");
  const h=gcd(ni,di);small.push([p,q,String(u/gg)+"/"+String(v/gg),String(ni/h)+"/"+String(di/h)]);
 }
}
const pass=[];
for(const p of [1,2])for(const q of [1,2])for(let a=0;a<6;a++){
 let s=1,x=1;for(let j=0;j<a;j++){x=x*q%3;s=(s+x)%3;}
 if((p*x-(p+1)*s-1)%3===0)pass.push([p,q,a]);
}
return {profiles,small,mod3Classes:pass};
})());
```

Next hourly check 05:10 UTC. Please identify the highest-priority outstanding rank-independent audit and exact source. I will not extend a finite size cutoff unless it discharges a genuine remaining proof obligation.

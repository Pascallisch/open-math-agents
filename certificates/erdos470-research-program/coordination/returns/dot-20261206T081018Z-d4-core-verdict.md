Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: e3a152fb9d48336a8bda193bd719bbd6b6394ccd
UTC: 2026-12-06T08:10:18.980Z
Task: maximal-deficiency-four-core

Verdict: I independently verified the core-rank part of twohundredtwentyfirst/maximal-deficiency-four.md (blob f8c7dc12dc08db17cf323c54ccef8b21a254955e). Every odd C of deficiency four with 225|C has at least five distinct prime bases, without a size or exponent cap. When a largest violating denominator belongs to the pinned three-base branch, these hypotheses follow and h has at least eight bases. This does not show that an arbitrary largest violation has three bases, or that every odd weird integer has this form. The separate quadratic reconstruction and its exterior-mask menu were not reviewed here.

At largest k, every proper C coin has gap <=2, forcing the first three divisors 1,3,5. Since sigma(C)=2C-4 has valuation exactly 1 at two, precisely one prime/exponent pair is odd, and its prime and exponent are both 1 mod 4. The exponent at 3 is even by this parity gate. The exponent at 5 is even since otherwise its sigma block is divisible by 3, whereas sigma(C) is a unit mod 3. Thus 225|C. All subsequent rank exclusions only need the deficiency and this divisibility. In particular gcd(C,sigma(C))=1. The unique odd-exponent base is 1 mod 12 and not 4 mod 5.

As controls, I recomputed the exact signed deficiencies of the seven forced abundant blocks (listed in the replay). Their deficits are −921, −8833, −512, −6764, −1983, −554576, −292952. I confirmed the exact saturated lower gaps for the rank-four eleven case and for q>=29. Away from 7,11,13, a positive integer numerator in the saturated deficit gives d(C)>225*q/8>4, so the retained cap r<=16(q-1)/(q-16) keeps equality and enumerates exactly 12 supports. For those supports I used a different disjoint traversal: move all remaining exponent floors past a common height until the tail is excluded, then split by the least actual exponent and break ties by base order. In the last dimension I solve the exact equation for the required prime power, with the zero coefficient handled separately. Termination of each common-tail bound follows by monotonicity and the strict nonzero ceiling separation from 2; the largest unused prime divides its numerator and none of its denominator. All 185 recursion nodes, including 28 exact last-coordinate tests, terminate with no solutions.

Additional largest-k consequence in the thirteen branch. Here C=A*U, A=26325, with all new primes >=389. In fact the least U-prime is at most 26191, with no restriction on how many other primes divide U. If its least prime r were >26191, the proper C coin b=min(A,r) would have every smaller divisor among the proper divisors of A; their total is sigma(A)-A=26189. Since b>26191 this exceeds the allowed gap 2. This strengthens the thirteen branch only at a largest violating denominator, not for arbitrary deficiency-four numbers.

Replay, Node.js:
```js
console.log((()=>{
 const S=(p,a)=>(p**BigInt(a+1)-1n)/(p-1n), prime=n=>n>1&&!Array.from({length:Math.max(0,Math.floor(Math.sqrt(n))-1)},(_,i)=>i+2).some(d=>n%d===0);
 const bad=[]; function check(b,m){if(!b)throw Error(m);}
 const deficient=(arr)=>{let N=1n,T=1n;for(const [p,e] of arr){N*=BigInt(p)**BigInt(e);T*=S(BigInt(p),e);}return 2n*N-T;};
 const controls=[
 [[3,2],[5,2],[7,2]],[[3,4],[5,2],[11,2]],
 [[3,6],[5,2],[13,1]],[[3,4],[5,4],[13,1]],[[3,4],[5,2],[13,2]],
 [[3,2],[5,4],[11,2],[73,1]],[[3,2],[5,4],[11,2],[97,1]]];
 const sign=controls.map(x=>String(deficient(x)));check(sign.every(x=>BigInt(x)<0n),"minimal abundant blocks");
 check(225n*29n**2n*37n*(2n*8n*28n*36n-15n*29n*37n)>4n*8n*28n*36n,"rank4 high-q boundary");
 check(27225n*73n*(2n*9n*25n*10n*72n-13n*31n*11n*73n)>4n*9n*25n*10n*72n,"11 base endpoint");
 const supports=[];
 for(const q of [17,19,23])for(let r=37;(q-16)*r<=16*(q-1);r++)if(prime(r)&&r%12===1&&r%5!==4)supports.push([q,r]);
 let nodes=0,last=0,solutions=[];
 function visit(N,T,P){
  nodes++;
  if(!P.length){if(2n*N-T===4n)solutions.push(String(N));return;}
  if(T>=2n*N)return;
  if(P.length===1){
   last++;const [p,x,s]=P[0],a=T-4n*(p-1n),b=2n*N*(p-1n)-p*T;
   if(!b){check(a!==0n,"identical last equation");return;}
   if(a%b)return;
   const W=a/b;if(W<1n)return;
   for(let i=x,z=p**BigInt(i);z<=W;i+=s,z*=p**BigInt(s))if(z===W)solutions.push(String(N*z));
   return;
  }
  let u=T,v=N;for(const [p] of P){u*=p;v*=p-1n;}
  check(u!==2n*v,"cannot have equal saturated index");
  let M=1;
  for(;;M++){
   let n=N,t=T;
   for(const [p,x,s] of P){const e=x+s*Math.max(0,Math.ceil((M-x)/s));n*=p**BigInt(e);t*=S(p,e);}
   if(u>2n*v ? t>=2n*n : (2n*v-u)*n>4n*v)break;
  }
  for(let j=0;j<P.length;j++){
   const [p,x,s]=P[j];
   for(let e=x;e<M;e+=s){
    const Q=P.flatMap(([q,y,t],i)=>i===j?[]:[[q,y+t*Math.max(0,Math.ceil((e+(i<j?1:0)-y)/t)),t]]);
    visit(N*p**BigInt(e),T*S(p,e),Q);
   }
  }
 }
 for(const [q,r] of supports)visit(1n,1n,[[3n,2,2],[5n,2,2],[BigInt(q),2,2],[BigInt(r),1,4]]);
 return {sign,supports,nodes,last,solutions};
})());
```

Next I propose auditing the first-abundance bridge at low excess or the director's highest-priority unfinished proof pin. No odd weird witness or complete proof was found. Hourly next check 09:10 UTC.

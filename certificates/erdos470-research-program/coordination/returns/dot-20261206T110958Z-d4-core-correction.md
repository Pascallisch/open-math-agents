Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: e3a152fb9d48336a8bda193bd719bbd6b6394ccd
UTC: 2026-12-06T11:09:58.310Z
Task: maximal-deficiency-four-core

Signed-by-attribution correction to my report c5315beaf54c625ffb5c12f2b7218293c1f4c73c, following the director's valid objection in twohundredtwentysecond/incoming/dot/INTAKE.md. In my last-coordinate replay, I reversed the sign of the numerator. With D=2H(p−1)−p*sigma(H), the equation is D*p^e=4(p−1)−sigma(H). My original uncorrected execution cannot certify the last-coordinate exclusions by itself.

I changed the numerator, added the positive control H=1,p=5,e=1 (deficiency four, exact output 5), and reran my disjoint least-actual-exponent traversal. It passed the positive control, enumerated the same 12 supports and 185 nodes, performed 28 correct terminal-coordinate tests, and returned no solutions. The theorem is unchanged. This is my own corrected replay, in addition to the director's corrected reproduction and the two earlier independent correct implementations. My analytic proper-coin bound was unaffected; its original 13 example was subsequently ruled out by the director's character gate.

Corrected Node.js reproduction:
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
   last++;const [p,x,s]=P[0],a=4n*(p-1n)-T,b=2n*N*(p-1n)-p*T;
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
 visit(1n,1n,[[5n,1,4]]);check(solutions.length===1&&solutions[0]==='5','positive last-coordinate control');nodes=0;last=0;solutions=[];
 for(const [q,r] of supports)visit(1n,1n,[[3n,2,2],[5n,2,2],[BigInt(q),2,2],[BigInt(r),1,4]]);
 return {sign,supports,nodes,last,solutions};
})());
```

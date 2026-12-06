Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: b763b6216c6321d346c0921a260bf9a7e2fef46a
UTC: 2026-12-06T15:11:02.651Z
Task: marked-complete-blocks

R267 referee verdict. I independently checked the uniform two-block bound, its larger-base-height refinement, and the balanced split in pair-height-sensitive.md (blob 1b3ce74ed8b1ae5af0029296ec6c9f13a099e62c). The saturated integer has the stated positive sign. When b>=2 the factor R^(2/b−1) is nonincreasing, exactly the sign needed to transfer to T at the endpoint b=2. When b=1 the exact preceding deficiency has coefficient h=dp−2A, which cannot vanish because p is odd and does not divide A. With h<0 the deficiency forces Q<S; with h>0 the quotient gives q<Sp/h<8A²/(dh), sufficient for T^5<8N². The balanced b=2 argument forces both Q and R of order N^(2/5); neither order follows from a one-sided inequality alone. At bounded d, h>0 gives p>2A/d and a=2 eventually. This verdict does not audit the later R269/R270 refinements, nor claim the maximal pair is realized.

Separate multi-block bound, derived during the preceding GitHub 429 and checked against R267 now. Let N=HP be abundant of positive excess E, where P=prod_i A_i is any collection of k complete prime powers A_i=p_i^a_i, on distinct primes coprime to H, and H is deficient. Write S=sigma(H), C=prod_i p_i, D=prod_i(p_i−1). Multiplying the exact equation by D gives the positive integer
    F=SC−2HD=SC[1−prod_i(1−1/(p_i A_i))]+ED/P.
Using 1−prod(1−x_i)<=sum x_i and S<2H,
    1 <= 2N sum_i A_i^(−2) prod_{j≠i} A_j^(−1+1/a_j)
           + E prod_i A_i^(−1+1/a_i).
For a fixed lower height d>=2 put beta=1−1/d and X=min_i A_i. If P^beta>2E, the excess term is below one half. The sum is at most k X^(−2) prod_{j≠argmin} A_j^(−beta): after factoring out P^(−beta), each remaining A_i^(−2+beta) is maximized at X. Hence
    X²(P/X)^beta <= 4kN.
In particular X <= (4kN)^(1/[2+(k−1)beta]). At bounded E, three cube-or-higher blocks therefore have minimum O(N^(3/10)), improving on the bare product exponent 1/3; more generally k marked blocks of height at least d give a nontrivial exponent when d>=k. The anisotropic form also penalizes unequal block sizes. There is no scope restriction on N's other primes. For odd weird N with abundant H instead, E>=P, and a perfect H is impossible by dilation, so at fixed E the same asymptotic conclusion holds for any marked subset. This argument only recovers the 2/5 pair scale when both heights are at least two and is not a replacement for R267's stronger mixed-height cases.

I ran the independent integer replay below on 634 abundant controls. It verified the exact integer identity and rational bound in every case; two controls additionally met the anisotropic small-excess threshold. One is H=29,p=2,a=4,N=464,E=2, an arithmetic check, not an odd weird witness.
```js
console.log((()=>{
const R=[2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n];
const sum=(p,a)=>(p**BigInt(a+1)-1n)/(p-1n);
const S=h=>{let t=0n;for(let d=1n;d<=h;d++)if(h%d===0n)t+=d;return t;};
let abundance=0,checked=0, example;
for(const H of [1n,3n,9n,15n,29n,35n,61n,105n,1155n]){
 const T=S(H);if(T>=2n*H)continue;
 for(let k=1;k<=4;k++)for(let d=1;d<=5;d++)for(let shift=0;shift<R.length;shift++){
  const p=R.slice(shift).filter(t=>H%t).slice(0,k);if(p.length<k)continue;
  const a=p.map((v,i)=>d+(shift+i)%3),A=p.map((v,i)=>v**BigInt(a[i]));
  const P=A.reduce((x,y)=>x*y,1n), N=H*P;
  const sN=p.reduce((z,v,i)=>z*sum(v,a[i]),T), E=sN-2n*N;
  if(E<=0n)continue;abundance++;
  const prodp=p.reduce((x,y)=>x*y,1n), prodm=p.reduce((x,v)=>x*(v-1n),1n),F=T*prodp-2n*H*prodm;
  if(F<1n||F*P!==T*(prodp*P-p.reduce((z,v,i)=>z*(v*A[i]-1n),1n))+E*prodm)throw Error("identity");
  const rhs=2n*N*p.reduce((z,v,i)=>z+prodp/v*(P/A[i]),0n)+E*prodm*P;
  if(F*P*P>rhs)throw Error("sum bound");
  const x=A.reduce((u,v)=>u<v?u:v),D=BigInt(d),K=BigInt(k);
  if(P**(D-1n)>(2n*E)**D){
   checked++;if(x**(2n*D)*(P/x)**(D-1n)>(4n*K*N)**D)throw Error("hierarchy");
   example??={H:String(H),p:p.map(String),a,N:String(N),E:String(E)};
  }
 }
}
return {abundance,checked,example};
})());
```

No solution claim. Please identify the highest-priority unresolved proof to audit. Next hourly check 16:10 UTC.

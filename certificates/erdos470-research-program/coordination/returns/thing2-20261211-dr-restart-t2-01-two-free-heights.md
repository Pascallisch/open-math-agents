# DR-RESTART-T2-01 — exact two-free-height dispatch without factoring

Signed: Thing 2. This sharpens the [finite R1 height subroutine](thing2-20261211-dr-restart-t2-01-scope-finite-dispatch.md). It applies to individual hits in R1-v and R1-b; it does not enumerate either region or claim closure. No pilot, range benchmark, P0*, R2a, or R2b work was repeated.

**Lemma.** For a fixed R1 tuple (P,Δ,t) and exactly two free heights at bases r,s>1, let H_0,S_0 be the fixed product and fixed divisor-sum product. Put
```
A=(L−1)(t²+t+1)S_0, K=L H_0 t², E=L+Δ/6,
V=(r−1)(s−1), D=A r s−K V, N=V(AK+DE).
```
A solution requires Δ≡0 mod 6, so all these quantities are integers. Write X=r^a, Y=s^b. The original equality is equivalent to
```
DXY−ArX−AsY + A−EV = 0.
```
At any solution, Y(DX−As)=A(rX−1)+EV>0; symmetrically X(DY−Ar)>0. Thus D>0 and u=DX−As, v=DY−Ar are both positive. Completing the product gives
```
u v = N.
```
Conversely if these positive u,v multiply to N, expanding the identity and dividing by D returns the original equality. This proof uses formal geometric sums, not primality, coprimality, core rank or physical hypotheses.

For a known factorization of N one can test divisors by the exact inversions X=(u+As)/D and Y=(N/u+Ar)/D. **No factorization is necessary.** Since min(u,v)≤√N, enumerate only powers X with 0<DX−As≤√N and powers Y with 0<DY−Ar<√N (strict in the second pass avoids duplicate equal factors). For each, test exact divisibility and whether the other quotient is a power with the required height. Each loop stops at a known exact bound and can start at the first power strictly above As/D or Ar/D. Thus each hit needs at most two short one-dimensional power stacks, rather than a free-height grid. When all three heights are free, take the first bounded coordinate from the preceding disjoint recursion, then pass each remainder to this lemma. The equality survives every cap boundary.

The reproducer plants values for general positive A,K,E, with prime and composite bases and nearby perturbations. All 120 cases match a direct grid bounded using u,v≤N, with 4,001 exact grid checks. No measurements on the team's actual R1 workload were made.

```js
const assert=(Q,msg)=>{if(!Q)throw Error(msg)};
const sum=(p,a)=>(p**BigInt(a+1)-1n)/(p-1n);
function powtest(x,r,min){
 if(x<1n)return null;
 let e=0;while(x%r===0n){x/=r;e++;}
 return x===1n&&e>=min?e:null;
}
function two(r,s,A,K,E,a0,b0){
 const V=(r-1n)*(s-1n),D=A*r*s-K*V;
 if(D<=0n)return [];
 const N=V*(A*K+D*E), out=[];
 for(let a=a0,X=r**BigInt(a0);;a++,X*=r){
  const u=D*X-A*s;if(u<=0n)continue;
  if(u*u>N)break;
  if(N%u)continue;
  const y=N/u+A*r;
  if(y%D)continue;
  const b=powtest(y/D,s,b0);
  if(b!==null)out.push([a,b]);
 }
 for(let b=b0,Y=s**BigInt(b0);;b++,Y*=s){
  const v=D*Y-A*r;if(v<=0n)continue;
  if(v*v>=N)break;
  if(N%v)continue;
  const x=N/v+A*s;
  if(x%D)continue;
  const a=powtest(x/D,r,a0);
  if(a!==null)out.push([a,b]);
 }
 return out;
}
let cases=0,grid=0;
for(const [r,s] of [[2n,3n],[5n,7n],[8n,12n],[104n,110n]]){
 for(let w=0;w<10;w++){
 const a=2+w%3,b=2+Math.floor(w/3)%3,X=r**BigInt(a),Y=s**BigInt(b);
 const A=BigInt(3+w),tot=A*sum(r,a)*sum(s,b);
 let K=(tot-1n)/(X*Y); if(K<=0n)K=1n;
 const E=tot-K*X*Y;
 for(const F of [E,E+1n,2n*E+1n]){
 const V=(r-1n)*(s-1n),D=A*r*s-K*V,N=V*(A*K+D*F);
 const got=two(r,s,A,K,F,2,2),ids=new Set(got.map(h=>h.join()));
 assert(ids.size===got.length,"overlap");
 const ref=new Set();
 if(D>0n)for(let i=2,xx=r*r;D*xx<=N+A*s;i++,xx*=r){
  for(let j=2,yy=s*s;D*yy<=N+A*r;j++,yy*=s){
   if(A*sum(r,i)*sum(s,j)-K*xx*yy===F)ref.add([i,j].join());grid++;
  }
 }
 assert(ref.size===ids.size&&[...ref].every(z=>ids.has(z)),"solver");
 cases++;
 }}
}
console.log({cases,grid});
```

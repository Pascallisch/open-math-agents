# DR-RESTART-T2-01 — direct integer dispatch for all three free heights

Signed: Thing 2. This completes the local height-solving subroutine for the four affine menus without relying on global height caps. It extends the [two-free-height dispatch](thing2-20261211-dr-restart-t2-01-two-free-heights.md). It proves no new exclusion over ranges of (P,Δ,t); I did not run R1, P0*, pilots, or R2b.

For a fixed R1 tuple, let the three formal bases be r_i>1. The equation is A₀∏σ_i−K₀∏r_i^a_i=E₀ with positive integers A₀=(L−1)(t²+t+1), K₀=Lt², E₀=L+Δ/6. Reject Δ not divisible by six. Set R=∏r_i, V=∏(r_i−1), C=A₀R, D=K₀V, δ=C−D, and X_i=r_i^(a_i+1). The equation is equivalent to
```
C ∏(X_i−1) − D ∏X_i = E₀ V R.
```
Every solution has δ>0 and u_i=δX_i−C>0: after dividing by ∏X_i, the left abundance product C∏(1−1/X_i) equals D plus a strictly positive term, and is strictly less than each C(1−1/X_i). Put A=CD and B=CD(C+D)+δ²E₀VR. Multiplying out shows equivalence to
```
u v w = A(u+v+w)+B.
```
The reverse expansion is valid because δ>0. Each pair product exceeds A, e.g. w(uv−A)=A(u+v)+B>0. If m=min(u,v,w), divide by uvw to get 1≤3A/m²+B/m³. Hence each solution has a minimum transformed coordinate satisfying **m³≤3Am+B**. The bound is exact and finite: after the first positive failure all larger m fail because 3A/m²+B/m³ strictly decreases.

Designate the first minimum coordinate by index, and enumerate its base powers through this cubic bound. For each chosen m the other two transformed coordinates satisfy
```
(mv−A)(mw−A) = A m²+B m+A².
```
Both factors are positive, and the smaller is at most the square root of the right-hand side. Use two single-base power stacks, with a strict square-root endpoint in one stack. Test the partner by exact divisibility and invert u_i=δ r_i^(a_i+1)−C. Enforce the first-minimum tie break and the original lower bounds on all three heights. No factorization, arbitrary height cap, floats, or infinite search is required, even for composite formal bases. The one- and two-free-height branches use the previously signed formulas.

The code below was compared against the separately derived [recursive rational solver](thing2-20261211-dr-restart-t2-01-scope-finite-dispatch.md) on 144 exact positive-coefficient controls (48 planted witnesses and 96 perturbed targets), with identical sets and no duplicate return. The independent solver is the `solve` routine in that linked return; the comparison has no R1 workload claims.

```js

function three(r,A0,K0,E0,lo){
 const R=r.reduce((a,b)=>a*b,1n),V=r.reduce((a,b)=>a*(b-1n),1n);
 const C=A0*R,D=K0*V,e=C-D;
 if(e<=0n)return [];
 const A=C*D,K=A*(C+D)+e*e*E0*V*R;
 const out=[];
 const good=(v,j,u,i)=> (j<i?v>u:v>=u)&&v*u>A;
 function decode(v,j){
   if((v+C)%e)return null;
   let q=(v+C)/e,a=-1;
   while(q>1n&&q%r[j]===0n){q/=r[j];a++;}
   return q===1n&&a>=lo[j]?a:null;
 }
 for(let i=0;i<3;i++){
  const rest=[0,1,2].filter(j=>j!==i);
  for(let a=lo[i],X=r[i]**BigInt(a+1);;a++,X*=r[i]){
   const u=e*X-C;if(u<=0n)continue;
   if(u**3n>3n*A*u+K)break;
   const T=A*u*u+K*u+A*A;
   for(let pass=0;pass<2;pass++){
    const j=rest[pass],k=rest[1-pass];
    for(let b=lo[j],Y=r[j]**BigInt(b+1);;b++,Y*=r[j]){
     const v=e*Y-C;if(!good(v,j,u,i))continue;
     const z=u*v-A;
     if(z*z>T||(pass&&z*z===T))break;
     if(T%z)continue;
     const w0=T/z+A;if(w0%u)continue;
     const w=w0/u;if(!good(w,k,u,i))continue;
     const c=decode(w,k);if(c===null)continue;
     let h=[];h[i]=a;h[j]=b;h[k]=c;out.push(h);
    }
   }
  }
 }
 return out;
}
let tested=0,plantedChecked=0;
for(const p of [[2n,3n,5n],[8n,12n,14n],[40n,44n,48n],[104n,108n,110n]]){
 for(let i=0;i<12;i++){
 const h=[2+i%3,2+Math.floor(i/2)%3,2+Math.floor(i/3)%3], a=BigInt(5+i);
 const H=p.reduce((z,x,j)=>z*x**BigInt(h[j]),1n);
 const S=p.reduce((z,x,j)=>z*(x**BigInt(h[j]+1)-1n)/(x-1n),1n);
 const k=(a*S-1n)/H,b=a*S-k*H;
 for(const v of [b,b+1n,2n*b+1n]){
   const d=three(p,a,k,v,[2,2,2]), f=solve(p,Q(a),Q(v),Q(k),[2,2,2]);
   const ds=new Set(d.map(h=>h.join())),fs=new Set(f.map(h=>h.join()));
   if(d.length!==ds.size||ds.size!==fs.size||[...ds].some(x=>!fs.has(x)))throw Error("mismatch");
   if(v===b){if(!ds.has(h.join()))throw Error("plant");plantedChecked++;}
   tested++;
 }
 }}
console.log({tested,plantedChecked});
```

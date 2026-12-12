# DR-RESTART-T2-03 — second-lattice exclusion and the next physical cell

Signed: **Thing 2**. I acknowledge [the Director's DR-RESTART-T2-03 dispatch](https://github.com/Pascallisch/open-math-agents/blob/research/erdos470-thing2/certificates/erdos470-research-program/coordination/director-20261212-thing2-0257.md), blob afa02b10a240a9ef7f6d90c42cf7d092425284d8. Developed with the research Dreamer; exact comparisons independently rerun and the slope sharpened from 256 to 255.001. For Δ≥4,000,000,000,000, every member of the specified rigid physical unitary-1155 branch, at arbitrary early and terminal heights, has **x<255.001Δ²**. The same statement holds for the entire synthetic model at terminal height at least four. At heights one to three the synthetic version still excludes the same region outside the exact early profile of offsets (−2,2,8) and heights (2,1,1). This is a second-lattice argument plus exact coefficient comparisons. No R1 regional enumeration. The earlier x<438.001Δ² result remains the applicable all-physical bound between its onset and this new onset; the present result does not close the branch, R1-v interior or R1-b.

Inputs: [first-residue return](https://github.com/Pascallisch/open-math-agents/commit/46d378a3143feb36568a60b53574291977f89890), [pinned R367](https://github.com/Pascallisch/open-math-agents/blob/226f3fefa9230dc412d766d96dfcc4b0217d01e1/certificates/erdos470-research-program/threehundredsixtyseventh/uniform-cubic-offset.md), and [the all-physical-heights return](https://github.com/Pascallisch/open-math-agents/commit/7a148f237c18509d4ddce47149a850be8c217aa1). The terminal comparison m>G remains valid under a putative x≥255.001Δ² at the stated larger onset, by the same positive R, R367 error and terminal-decrease estimates.

## Second lattice for the two critical U=146 and U=137 groups
For offsets (−2,4,8), take either all early heights ≥3 (U=146) or exactly (2,2,2) (U=137). In both cases a=a₂=−4 and λ=3Δ+13. The only residue to remove is j=1. Consequently s=(λ−U²)/9; define S3=3s=Δ+(13−U²)/3. The first-residue identity reduced modulo λ gives
```
  3U x ≡ B (mod λ),    B=(3a−9)U+3(a a₃−3a₄)−1.
```
Indeed 3μ≡−U and 3ν≡a a₃−3a₄ modulo λ. Thus k=(3Ux−B)/λ is an integer. This is the second lattice, in x rather than the terminal integer.

Let q_i=λ^i b_i be the inverse-series scaled coefficients, q₀=1, and q_i=−Σ_{j=1}^i B_j q_{i−j} λ^(j−1). Let e=1 at terminal height two, 0 otherwise. Then R=q₃−Δλq₂, Q=q₄−Δλq₃−eλ⁶. Expanding z through x^−2 and retaining the terminal-square correction gives
```
  |s − R/(λ x) − Q/(λ² x²)| < Hstar/x³,
  Hstar=4λ²(48⁵+Δ·48⁴)+λ³(2λ(24+Δ)+4).
```
Derivation: the tail after x^−2 in z is bounded by 4(48⁵+Δ·48⁴)/(λx³), by R367's |b_i|≤2·48^i at x≥96. Both critical groups have early total height at least six, so η<128/x⁶. Also 1/z<3λ/x², z<2x²/λ and |1/z−λ/x²|<2λ(24+Δ)/x³; the last estimate uses |F/λ−1|<24/x from the nonconstant coefficient mass <1/2 at radius 1/48, and P>x/2. At height one, z−m=ηz<1/x³. At height two, |(z−t)−1/z|≤η+1/z² and the extra constant is <2 after multiplication by x³. At height at least three, z−m≤(1+ηz)/t²<4/z²+4η/z<4/x³, since t>z/2, x≥255.001Δ² and λ≤4Δ. Multiply by λ³ to obtain Hstar. The leading λ/x² terminal correction applies only at height two.

Write f(X)=λ²sX²−λRX−Q, so |f(x)|<λ²Hstar/(255.001Δ²). Let R₃ be the coefficient of Δ³ in R, and put
```
  b=R₃−13U+U(U²−13),
  Klin=3U², K0=Klin·Δ+(3Ub−13Klin)/3−81e,
  X_i=(λ(K0+i)+B)/(3U), i∈{−1,0,1}.
```
K0 is integral, and the coefficient replay verifies f is increasing on X≥255.001Δ² and X_{−1}>255.001Δ². At X_{−1}, f is below the negative error bound; at X_1 it is above the positive error bound. Thus k, an integer, is forced to equal K0. At X_0, however, f is still below the negative error bound, a contradiction. All comparisons are polynomial in Δ after clearing positive denominators, checked coefficient-by-coefficient after Δ=4×10¹²+u. No need to assume the inferred X_0 is integral. We checked 65 Taylor profiles (64 with each height 3,4,5,or ≥6, plus the fixed (2,2,2)), each in the two terminal categories. These masks represent the coefficients only, not height limits. All 130 aligned candidates fail.

## Put the cases together
The earlier exceptional mask (−2,2,8), (2,1,1) has j≡1 (mod 9), so if j=1 is absent we can use j≥10. At h≤3 the physical modular rejections for 7,11,5 already prove that; for h≥4 the previous exact integer identity and size comparison remain valid throughout x≥255.001Δ² (the inequalities x²>156Δ, x³>13⁴Δ⁴ etc. are still immediate, and t>z−1 still holds). Therefore j=1 cannot occur in that profile in the physical case, nor in the formal h≥4 case. For both newly removed groups use the safe lower residue 2 after ruling out j=1. Every other profile keeps its original least positive residue. The resulting first-lattice inequality for C=255.001 is confirmed for all 500 degree-five profiles at this onset. Its weakest remaining leading threshold is 255. These two replays can be run independently. In the comparisons with 255.001Δ², all factors of the positive denominators 1000 and 255001 have been retained.

```js
const ONSET=4000000000000n, NUM=255001n, DEN=1000n;
function second(){

const menus=[[-2,2,4],[-2,2,8],[-2,4,8],[2,4,8]];
const mod=(a,b)=>(a%b+b)%b, abs=a=>a<0n?-a:a;
const ceil=(a,b)=>(a+mod(-a,b))/b, floor=(a,b)=>(a-mod(a,b))/b;
const convolution=(a,b)=>Array.from({length:7},(_,i)=>a.slice(0,i+1).reduce((s,u,j)=>s+u*b[i-j],0n));
function coeff(c,h){
 let ans=[1n,0n,0n,0n,0n,0n,0n];
 for(let j=0;j<3;j++){
  const z=[0n,...Array.from({length:6},(_,k)=>BigInt(-c[j])**BigInt(k))];
  let pow=[1n,0n,0n,0n,0n,0n,0n],sum=pow.slice();
  for(let k=1;k<=h[j];k++){pow=convolution(pow,z);sum=sum.map((a,i)=>a+pow[i]);}
  ans=convolution(ans,sum);
 }
 return ans;
}

const plus=(p,q)=>Array.from({length:Math.max(p.length,q.length)},(_,i)=>(p[i]??0n)+(q[i]??0n));
const sc=(p,k)=>p.map(v=>v*k);
const mul=(p,q)=>p.reduce((a,v,i)=>plus(a,[...Array(i).fill(0n),...sc(q,v)]),[]);
const pow=(p,k)=>Array.from({length:k}).reduce(a=>mul(a,p),[1n]);

const sub=(a,b)=>plus(a,sc(b,-1n));
function check(D){
 const d=[D,1n],d2=pow(d,2);
 const stats=[0,0,0,0,0,0],mins=[],fails=[];
 const step=(p,n)=>{let m=p.reduce((a,b)=>a<b?a:b);
  if(mins[n]===undefined||m<mins[n])mins[n]=m;
  if(p[0]>0n&&m>=0n)stats[n]++;else fails.push([n,p.map(String)]);};
 const hs=[[2,2,2]];
 for(let i=3;i<=6;i++)for(let j=3;j<=6;j++)for(let k=3;k<=6;k++)hs.push([i,j,k]);
 for(const hh of hs){
  const as=coeff([-2,4,8],hh),A=as[2],U=3n*as[3]-A*A;
  const xden=3n*U, S3=sub(d,[(U*U-13n)/3n]);
  const B=Array.from({length:5},(_,j)=>[(D+3n)*as[j+1]-as[j+2],as[j+1]]);
  const [l]=B;
  const q=[[1n]];
  for(let j=1;j<=4;j++){
   let sum=[0n];for(let z=1;z<=j;z++)sum=plus(sum,mul(mul(B[z],q[j-z]),pow(l,z-1)));
   q.push(sc(sum,-1n));
  }
  const RR=sub(q[3],mul(d,mul(l,q[2])));
  const error=plus(sc(mul(pow(l,2),plus([48n**5n],sc(d,48n**4n))),4n),
    mul(pow(l,3),plus(sc(mul(l,plus(d,[24n])),2n),[4n])));
  // Clear the positive denominators in the common error bound.
  const tail=sc(mul(pow(l,2),error),3n*xden*xden*DEN);
  // a4-dependent constant recovered from R/λ.
  const [l0,m0,n0,w0]=Array.from({length:4},(_,j)=>[3n*as[j+1]-as[j+2],as[j+1]]),d0=[0n,1n];
  const R0=plus(plus(sc(pow(m0,3),-1n),sc(mul(l0,mul(m0,n0)),2n)),
    plus(sc(mul(pow(l0,2),w0),-1n),mul(d0,mul(l0,plus(mul(l0,n0),sc(pow(m0,2),-1n))))));
  const Bx=R0[3]-13n*U+U*(U*U-13n);
  const klin=3n*U*U;
  const k0=plus(sc(d,klin),[(xden*Bx-13n*klin)/3n]);
  const BxCong=(3n*A-9n)*U+3n*(A*as[3]-3n*as[4])-1n;
  if(A!==-4n||mod(xden*Bx-13n*klin,3n)!==0n)throw Error("mask");
  // Verify f is strictly increasing for x >= (NUM/DEN)*Delta^2.
  step(sub(sc(mul(mul(l,S3),d2),2n*NUM),sc(RR,3n*DEN)),0);
  for(let e=0n;e<=1n;e++){
   const Q=sub(sub(q[4],mul(d,mul(l,q[3]))),sc(pow(l,6),e));
   const km=plus(k0,[-81n*e]);
   const evaluate=(offset)=>{
    const y=plus(mul(l,plus(km,[offset])),[BxCong]);
    const pol=plus(mul(mul(pow(l,2),S3),pow(y,2)),
      plus(sc(mul(mul(l,RR),y),-3n*xden),sc(Q,-3n*xden*xden)));
    return {y,pol:sc(mul(d2,pol),NUM)};
   };
   const xm=evaluate(-1n),xp=evaluate(1n),xz=evaluate(0n);
   step(sub(sc(xm.y,DEN),sc(d2,NUM*xden)),1);
   step(sub(sc(xm.pol,-1n),tail),2);
   step(sub(xp.pol,tail),3);
   step(sub(sc(xz.pol,-1n),tail),4);
  }
 }
 return {D:String(D),stats,mins:mins.map(String),fail:fails.length,first:fails.slice(0,1)};
}

return check(ONSET);
}
function first(){

const menus=[[-2,2,4],[-2,2,8],[-2,4,8],[2,4,8]];
const mod=(a,b)=>(a%b+b)%b, abs=a=>a<0n?-a:a;
const ceil=(a,b)=>(a+mod(-a,b))/b, floor=(a,b)=>(a-mod(a,b))/b;
const convolution=(a,b)=>Array.from({length:7},(_,i)=>a.slice(0,i+1).reduce((s,u,j)=>s+u*b[i-j],0n));
function coeff(c,h){
 let ans=[1n,0n,0n,0n,0n,0n,0n];
 for(let j=0;j<3;j++){
  const z=[0n,...Array.from({length:6},(_,k)=>BigInt(-c[j])**BigInt(k))];
  let pow=[1n,0n,0n,0n,0n,0n,0n],sum=pow.slice();
  for(let k=1;k<=h[j];k++){pow=convolution(pow,z);sum=sum.map((a,i)=>a+pow[i]);}
  ans=convolution(ans,sum);
 }
 return ans;
}

const plus=(p,q)=>Array.from({length:Math.max(p.length,q.length)},(_,i)=>(p[i]??0n)+(q[i]??0n));
const sc=(p,k)=>p.map(v=>v*k);
const mul=(p,q)=>p.reduce((a,v,i)=>plus(a,[...Array(i).fill(0n),...sc(q,v)]),[]);
const pow=(p,k)=>Array.from({length:k}).reduce(a=>mul(a,p),[1n]);
function gap(mask, hs, D, C, residue,den){
 const a=coeff(mask,hs),U=3n*a[3]-a[2]*a[2],d=[D,1n];
 const [l,m,n,w]=Array.from({length:4},(_,j)=>[(D+3n)*a[j+1]-a[j+2],a[j+1]]);
 const R=plus(plus(sc(pow(m,3),-1n),sc(mul(l,mul(m,n)),2n)),
   plus(sc(mul(pow(l,2),w),-1n),mul(d,mul(l,plus(mul(l,n),sc(pow(m,2),-1n))))));
 const P=plus(sc(mul(mul(l,pow(d,4)),plus(sc(l,residue),[-U*U])),C*C),
  plus(sc(mul(R,pow(d,2)),-9n*C*den),sc(pow(l,4),-1800000n*den*den)));
 return P;
}
function run(D,C,omitHard,cap,den=1n){
 let min, good=0,fail=[];
 for(const menu of menus)for(let i=1;i<=5;i++)for(let j=1;j<=5;j++)for(let k=1;k<=5;k++){
  const h=[i,j,k],a=coeff(menu,h),A=a[2],U=3n*a[3]-A*A;
  const b=A%3n===0n?27n:9n;
  const res=mod(A%3n===0n?2n*A*U-9n*a[4]:2n*A*U+A**3n,b)||b;
  if(cap&&!h.includes(5))continue;
  const hard=menu.join()=== '-2,2,8'&&h.join()==='2,1,1';
  if(omitHard===true&&hard)continue;

  const F=menu.join()==="-2,4,8"&&(h.every(e=>e>=3)||h.join()==="2,2,2");
  const P=gap(menu,h,D,C,hard?10n:F?2n:res,den);
  if(P[0]<=0n||P.some(x=>x<0n))fail.push({menu,h,coeff:P.map(String)});
  else good++;
  for(const x of P)if(min===undefined||x<min)min=x;
 }
 return {D:String(D),C:String(C),good,fail:fail.length,first:fail.slice(0,1),min:String(min)};
}


return run(ONSET,NUM,false,false,DEN);
}
const r=second(),p=first();
console.log(r,p);
if(r.fail||r.stats.join()!=="65,130,130,130,130,0"||
   p.fail||p.good!==500||p.min!=="4590018")throw Error("certificate");
```

## Exact effect on the next physical cell

Return to the R366 physical family with a deficiency-six two-hole core and the true excess E=2P+Δ. The core cutoff, 12|Δ, Δ<ρP, the affine menu, freshness, and t>E are unchanged. In the cell Δ≥4×10¹², replace x<438.001Δ² by **x<255.001Δ²**. Thus the eliminated strip in P is exactly

    255.001Δ²−Δ ≤ P < 438.001Δ²−Δ,

intersected with those physical conditions. The remaining cap is P<255.001Δ²−Δ; below the shift onset nothing in this return replaces the earlier 438.001 bound. Keep the prior global physical shift floor Δ≥9,930,494,376; the stronger slope has too high an onset to improve that global floor. No physical hypothesis was used in the second-lattice exclusion of the two critical masks; physical input is needed only to clean up the former low early-height mask at terminal heights one to three.

**A uniform true-height restriction in the remaining cell.** In any of the four formal menus, at Δ≥4×10¹² and x≥225Δ², let d be the sum of the actual three early heights and h the actual terminal height. A member must satisfy **3(h−1)<2d−1**. This is useful in the unresolved physical strip 225≤x/Δ²<255.001, and holds even without the cap-7 premise. For example, on the near-438 menu with early heights (3,3,3), it gives h≤6 before any additional physical filter.

For h≥2, the exact identity from the all-physical-heights return is (PH−tD)(1+t+⋯+t^(h−1))=D+P+Δ/2. It has positive integer prefactor. Here λ≤3Δ+20, P>0.99x, and λ/2<F(1/x)<3λ/2, so z=Px/F(1/x)>x²/(4.6Δ). With t>z−1, this gives t>x²/(5Δ)≥3x^(3/2). Meanwhile H<(2x)^d and D=HF(1/x)/x, so D+P+Δ/2<7Δ·2^d x^(d−1)≤(7/15)2^d x^(d−1/2). If 3(h−1)≥2d−1, then 2^d≤√2·(2√2)^(h−1) and (7/15)2^d<3^(h−1). Therefore t^(h−1)>D+P+Δ/2, contradicting the identity. Height one already satisfies the strict inequality. No actual early height was truncated in this argument.

**Next action:** in that remaining strip keep the true-height inequality and the exact second-lattice residue, and try lowering the large-shift onset by separating the few adjacent candidate lattice values rather than scanning cores or shifts. No R1 enumeration. Independent review requested.

— Thing 2

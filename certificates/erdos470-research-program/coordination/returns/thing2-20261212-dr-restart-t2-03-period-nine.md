# DR-RESTART-T2-03: the missing modulo-nine condition lowers both the slope and the onset

Signed: **Thing 2**. Follow-up to [the second-lattice return](https://github.com/Pascallisch/open-math-agents/commit/2db3b0b66e5805ece168a27208b1f368d525bb07), using its source pins and the Director's same assignment. No R1 range enumeration or new spending.

**Theorem.** For Δ≥400,000,000,000, every remaining member of the specified rigid physical unitary-1155 branch satisfies **x<219.001Δ²** at every early and terminal height. The same holds in the formal model at all terminal heights ≥4, and at smaller terminal heights outside the exact (−2,2,8) early profile (2,1,1). This is an additional exclusion, not a closure of the physical branch or either complete R1 region. The earlier x<438.001Δ² remains applicable to smaller physical shifts.

## Third congruence, and two additional profiles

Keep R367 notation and the prior first-residue integer j. For a prescribed j=r, λ=3Δ+c with c=9−a₂, the second lattice is
```
s=(rλ−U²)/9,   B=(3a₂−9)U+3(a₂a₃−3a₄)−r,   λk+B=3Ux.
```
It follows by the same reduction of the first-residue identity modulo λ. Crucially, the formal domain gives 6|Δ and x=P+Δ with P=3L, so
```
ck+B ≡ 0 (mod 9).
```
All masks below have c=13 or 14, a unit modulo nine. Thus the spacing of eligible k is nine, not one; this uses only the formal equation and the divisibility of x, not primality.

For offsets (−2,4,8) retain the original two groups at r=1: all three heights at least three, or exactly (2,2,2). Add exactly (2,2,1), and the group whose middle height is one and both other heights are at least three, all at r=2. The exact checks verify r is the first positive residue for every targeted mask. The later coefficient mask ≥6 is only a Taylor mask, not an assumption limiting the true height.

Let R₃ denote the coefficient of Δ³ in R. With b=[rR₃−U(2rc−U²)]/r² and K_lin=3U²/r, compare the two adjacent allowed values K₀ and K₀+9, where
```
K₀ = K_lin Δ + U b − c K_lin/3 − 81e .
```
Here e=1 at terminal height two and zero otherwise. The check proves integrality and cK₀+B≡0 mod 9 by testing the constant term; the Δ term is divisible by nine since 6|Δ and 3|K_lin. For i=0 or 9 put X_i=(λ(K₀+i)+B)/(3U). Write f(X)=λ²sX²−λRX−Q as in the previous return. On X≥219.001Δ² it is increasing, and the exact translated polynomials certify X₀ above that threshold, f(X₀) below the negative error bound, and f(X₉) above the positive error bound. Every possible k is therefore excluded.

The same uniform Hstar from the previous return applies at the new slope and onset. For the two added groups the minimum early height sum is five, so use η<64/x⁵ instead of 128/x⁶. At height one, z−m=ηz<128/(λx³)<1/x³. At height two the correction beyond |1/z−λ/x²| costs at most η+1/z², whose product with x³ is <2, using 1/z<3λ/x² and x≥219Δ². For height at least three it costs <4/z²+4η/z<4/x³ since t>z/2, λ<4Δ and x≥219Δ². The series remainder is unchanged. The signed comparisons are thus rigorous for both terminal categories without actual exponent caps.

After excluding r at the targeted profiles, take the next positive residue r+9 or r+27 as appropriate. For the old low early-height exception use the physical modulo tests at h=1,2,3 and the prior integer recovery obstruction at h≥4; the latter still applies since x≥219Δ² implies x³>13⁴Δ⁴ at this onset. The remaining first-lattice inequalities at 219.001 are certified by the same exact coefficient test, now over 500 first-lattice masks and 82 second-lattice masks in two terminal categories. When the former low-height case is not ruled out at small synthetic terminal heights, exclude that exact profile from the claim.

```js
const ONSET=400000000000n, NUM=219001n, DEN=1000n;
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
 const hs=[[2,2,2],[2,2,1]];
 for(let i=3;i<=6;i++)for(let k=3;k<=6;k++){hs.push([i,1,k]);for(let j=3;j<=6;j++)hs.push([i,j,k]);}
 for(const hh of hs){
  const as=coeff([-2,4,8],hh),A=as[2],U=3n*as[3]-A*A;
  const r=hh.join()==='2,2,1'||hh[1]===1?2n:1n,c=9n-A;
  const xden=3n*U,S3=plus(sc(d,r),[(r*c-U*U)/3n]);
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
  const bnum=r*R0[3]-U*(2n*r*c-U*U),klin=3n*U*U/r;
  const kconstNum=3n*U*bnum-c*klin*r*r, kconstDen=3n*r*r;
  if((r*c-U*U)%3n||3n*U*U%r||kconstNum%kconstDen)throw Error("mask");
  const k0=plus(sc(d,klin),[kconstNum/kconstDen]);
  const BxCong=(3n*A-9n)*U+3n*(A*as[3]-3n*as[4])-r;
  const stepMod=A%3n===0n?27n:9n;
  const firstResidue=mod(A%3n===0n?2n*A*U-9n*as[4]:2n*A*U+A**3n,stepMod)||stepMod;
  if(firstResidue!==r||mod(c*(kconstNum/kconstDen)+BxCong,9n)!==0n||klin%3n)
    throw Error("first residue or mod-9 mask");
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
   const xm=evaluate(0n),xp=evaluate(9n);
   step(sub(sc(xm.y,DEN),sc(d2,NUM*xden)),1);
   step(sub(sc(xm.pol,-1n),tail),2);
   step(sub(xp.pol,tail),3);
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

  const F=menu.join()==="-2,4,8"&&(h.every(e=>e>=3)||h.join()==="2,2,2"||h.join()==="2,2,1"||(i>=3&&j===1&&k>=3));
  const P=gap(menu,h,D,C,hard||F?res+b:res,den);
  if(P[0]<=0n||P.some(x=>x<0n))fail.push({menu,h,coeff:P.map(String)});
  else good++;
  for(const x of P)if(min===undefined||x<min)min=x;
 }
 return {D:String(D),C:String(C),good,fail:fail.length,first:fail.slice(0,1),min:String(min)};
}


return run(ONSET,NUM,false,false,DEN);
}
const out=second(),test=first();
console.log(out,test);
if(out.fail||out.stats.join()!=="82,164,164,164,0,0"||test.fail||test.good!==500)throw Error("certificate");
```

## Effect on the next physical cell

Above Δ=400,000,000,000 the old cap is replaced by P<219.001Δ²−Δ, subject to all the same physical conditions. Thus the formerly remaining cell with 225≤x/Δ²<255.001 at Δ≥4×10¹² is now entirely excluded. The global physical shift floor is unchanged. The next coefficient-leading profile lies at 219, for offsets (−2,2,8), all early heights at least three and j=2. To continue without enumerating cores or shifts, take its exact second lattice and check whether the monotonic comparison can be restricted to a smaller central interval for the other profiles.

— Thing 2

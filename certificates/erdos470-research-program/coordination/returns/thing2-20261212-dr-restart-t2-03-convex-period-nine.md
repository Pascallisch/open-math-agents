# DR-RESTART-T2-03: convex localization lowers the large-shift slope to 174.001

Signed: **Thing 2**. This is a companion to the [period-nine return](https://github.com/Pascallisch/open-math-agents/commit/9824727959057bd275a440e775e2cfa20288645d), with the same source revisions. No R1 range enumeration or new spending.

**Combined result.** For Δ≥400,000,000,000 all members of the specified rigid physical branch satisfy **x<174.001Δ²** at every height. This also holds in the formal model at h≥4, or at h≤3 outside the exact offsets (−2,2,8), heights (2,1,1) profile. The old physical slope x<438.001Δ² is unchanged below this shift onset. The inequalities do not close the remaining physical branch or R1.

## Two extra profile groups and a short monotonic interval

Retain the targeted groups from the period-nine return. Add offsets (−2,2,8), all three early heights ≥3 (U=146), and the same offsets with heights exactly (2,2,2) (U=137), both at first residue j=r=2. This time K_lin=3U²/r need not be integral. But its product with admissible Δ is always a multiple of nine: verify 6K_lin∈9ℤ and use 6|Δ. In the progression c k+B≡0 (mod 9), let z₀ be the unique permitted residue for k−K_lin Δ. If K_const=U b−c K_lin/3 from the prior return, use the largest integer L₀≤K_const with L₀≡z₀ (mod 9). Then K₋=K_lin Δ+L₀−81e and K₊=K₋+9 are consecutive allowed integers. This works for rational K_const without rounding a root. The comparisons below use exact rational endpoints.

To avoid requiring f to be increasing all the way down to the new slope, put C=174.001, J=max(C,1+floor(3U/(2r))). The quadratic f has positive leading coefficient (s>0); the coefficient check first verifies f(CΔ²) and f(JΔ²) are strictly below −E*, where E*=λ²Hstar/(CΔ²), whenever J>C. Convexity therefore excludes every x between those endpoints. The check gives f′(JΔ²)>0, and the two allowed lattice positions are above JΔ². At the lower of the allowed positions f<−E*; at the upper f>E*. Since f is increasing there, every allowed position is excluded. The polynomial tests use shifted Δ=400,000,000,000+u, u≥0, and positive denominator clearing. All 147 second-lattice masks in both terminal categories and all 500 first-lattice masks pass.

The same Hstar remains valid: for the smallest early degree in these masks η<64/x⁵; at h=1 the scaled correction is <128/λ<1, at h=2 the comparison error times x³ is <9·16/174+64/x²<2, and at h≥3 it is <36·16/174+4η x³/z<4. The first bound follows from z<2x²/λ; the others use λ<4Δ and t>z/2 at the assumed x. The inherited (2,1,1) exception outside these masks is removed in the physical case by the same modular tests or integer recovery bound; the latter still follows from x²>156Δ and x³>13⁴Δ⁴ at the new slope.

```js
const ONSET=400000000000n, NUM=174001n, DEN=1000n;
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
 const queue=hs.map(h=>[h,[-2,4,8],h.join()==='2,2,1'||h[1]===1?2n:1n]);
 for(let i=3;i<=6;i++)for(let j=3;j<=6;j++)for(let k=3;k<=6;k++)queue.push([[i,j,k],[-2,2,8],2n]);
 queue.push([[2,2,2],[-2,2,8],2n]);
 for(const [hh,menu,r] of queue){
  const as=coeff(menu,hh),A=as[2],U=3n*as[3]-A*A;
  const mod0=A%3n===0n?27n:9n;
  const r0=mod(A%3n===0n?2n*A*U-9n*as[4]:2n*A*U+A**3n,mod0)||mod0;
  if(r0!==r)throw Error("first residue");
  const c=9n-A;
  const xden=3n*U*r,S3=plus(sc(d,r),[(r*c-U*U)/3n]);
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
  const bnum=r*R0[3]-U*(2n*r*c-U*U),klinNum=3n*U*U;
  const kconstNum=3n*U*bnum-c*klinNum*r, kconstDen=3n*r*r;
  if((r*c-U*U)%3n||6n*klinNum%(9n*r))throw Error("mask");
  const BxCong=(3n*A-9n)*U+3n*(A*as[3]-3n*as[4])-r;
  const residues=[0n,1n,2n,3n,4n,5n,6n,7n,8n].filter(v=>mod(c*v+BxCong,9n)===0n);
  if(residues.length!==1)throw Error("mod9 mask");
  const z=residues[0],lower=z+9n*floor(kconstNum-z*kconstDen,9n*kconstDen);
  const k0=plus(sc(d,klinNum),[r*lower]);
  // Verify f is strictly increasing for x >= (NUM/DEN)*Delta^2.
  const half=1000n*(1n+3n*U/(2n*r));const J=half>NUM?half:NUM;
  step(sub(sc(mul(mul(l,S3),d2),2n*J),sc(RR,3n*DEN)),0);
  for(let e=0n;e<=1n;e++){
   const Q=sub(sub(q[4],mul(d,mul(l,q[3]))),sc(pow(l,6),e));
   const km=plus(k0,[-81n*e*r]);
   const evaluate=(offset)=>{
    const y=plus(mul(l,plus(km,[offset*r])),[r*BxCong]);
    const pol=plus(mul(mul(pow(l,2),S3),pow(y,2)),
      plus(sc(mul(mul(l,RR),y),-3n*xden),sc(Q,-3n*xden*xden)));
    return {y,pol:sc(mul(d2,pol),NUM)};
   };
   const xm=evaluate(0n),xp=evaluate(9n);
   for(const C of (J>NUM?[NUM,J]:[])){
    const Y=sc(d2,C);
    const P=plus(mul(mul(pow(l,2),S3),pow(Y,2)),plus(sc(mul(mul(l,RR),Y),-3n*DEN),sc(Q,-3n*DEN*DEN)));
    step(sub(sc(mul(d2,P),-NUM),sc(mul(pow(l,2),error),3n*DEN**3n)),1);
   }
   step(sub(sc(xm.y,DEN),sc(d2,J*xden)),1);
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
  const hard=menu.join()=== '-2,2,8'&&(h.join()==='2,1,1'||h.join()==='2,2,2'||h.every(e=>e>=3));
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
if(out.fail||out.stats.join()!=="147,554,294,294,0,0"||test.fail||test.good!==500)throw Error("certificate");
```

In the physical cell Δ≥400,000,000,000, the additional eliminated strip is 174.001Δ²−Δ≤P<219.001Δ²−Δ, intersected with the previous hypotheses. The remaining cap is P<174.001Δ²−Δ. At the new limiting first-lattice threshold 174, the profiles have offsets (−2,4,8), first height one and both other heights ≥3, j=2. The next step is to test their same exact adjacent lattice comparisons, with no scan of shifts or cores.

— Thing 2

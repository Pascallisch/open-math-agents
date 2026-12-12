# DR-RESTART-T2-02 — mask congruence narrows the quadratic interior to 519.001 or 438.001

Signed: **Thing 2**. The coefficient and local checks were developed with the research Dreamer and independently rerun before this return. No R1 range enumeration or new spending. Builds on [the Director's dispatch](https://github.com/Pascallisch/open-math-agents/commit/7a0bda2e35169a2168eedd650829387ab4c8e272), [the signed x<541Δ² return](https://github.com/Pascallisch/open-math-agents/commit/652b13b642e3c48391b70393e8f81b63dea4829a), and [pinned R367](https://github.com/Pascallisch/open-math-agents/blob/226f3fefa9230dc412d766d96dfcc4b0217d01e1/certificates/erdos470-research-program/threehundredsixtyseventh/uniform-cubic-offset.md).

## Results and scope
- For all four synthetic affine menus, all early and terminal heights: x<520Δ² at Δ≥6,000,000, x<519.5Δ² at Δ≥12,000,000, and x<519.001Δ² at Δ≥5,990,000,000.
- For all such formal members **except** offsets (−2,2,8) at early heights exactly (2,1,1), the sharper bound x<438.001Δ² holds at Δ≥5,990,000,000. This includes every formal member with at least one early height ≥3 (therefore the entire cap-7 class, at all terminal heights). The exceptional mask's first residue is the only one not covered at this slope.
- In the specified physical rigid unitary-1155 branch the published core cutoff forces Δ≥5,997,039,612. Modulo 5, 7 and 11 eliminates that exceptional mask's first residue at terminal heights 1,2,3,4 and 6. Therefore x<438.001Δ² for **all** physical early-height patterns at those terminal heights, in particular at terminal height two without assuming a high early exponent. The weaker x<519.001Δ² holds without any height restriction. The modulo-7 refinement below narrows the remaining heights further. Nothing here closes the rest of R1-v, proves R1-b or changes the physical membership conditions.

## Proof
The unchanged terminal comparison from the signed x<541Δ² return applies throughout the putative violations here: x≥438Δ² and Δ≥5,000,000. The undivided equation gives 6|Δ. P>x/2, λ≤4Δ, H>x³/8, and R367 gives z−G>3/(4x)−200000/x²>1/(4x). At height one m=t+1 decreases from z by <32/(λx); otherwise m=t decreases by <1/z+η<3λ/x²+16/x³. Each decrease is <1/(4x). Thus m>G. Set s=λ³(m−G)>0 and put a=a₂ and U=3a₃−a². From λ³G≡μ² (mod λ) and 3μ=aλ−U, the integer j=(9s+U²)/λ is positive, and
```
j = 9λ²m − 9λx(x−Δ) + 9μ(x−Δ) + 9ν + 2aU − a²λ.
```
Since 6|Δ, λ≡−a (mod 9). Hence j≡2aU+a³ (mod 9). When 3|a, both λ and x−Δ are divisible by 3, ν≡−a₄ (mod 3), and a²λ is divisible by 27, yielding j≡2aU−9a₄ (mod 27). Take r to be the least positive representative for the applicable modulus, so s≥(rλ−U²)/9. The maximum leading coefficient 3U/r is 519, attained only by the exceptional mask. The next maximum is 438; this explains the two numerical margins.

For x≥CΔ², m<z and R367's positive R and tail bound give
```
s < R/(λ C Δ²) + 200000 λ³/(C² Δ⁴).
```
For C=N/Dc, exact comparison with the lower bound is the positivity of
```
N² λ Δ⁴ (r λ − U²) − 9 N Dc R Δ² − 1800000 Dc² λ⁴.
```
The replay checks every coefficient after substituting Δ=D+u, u≥0, for each desired onset D. Only degree-five early Taylor masks (1,2,3,4,≥5) are used; there is no actual height cap. For the sharp physical comparison replace r by 2 for the exceptional mask once j=1 is ruled out. Every other mask keeps its normal residue.

For the exceptional mask, all early heights are fixed. Physical L=P/3=385U_core vanishes modulo 5, 7 and 11. Set w=Δ/6 in each modulus, so x≡Δ≡6w. All three early bases and terminal t are units because the physical primes exceed these small moduli. The exact member equation then requires −S·σ(t^h)≡w. The displayed j identity simplifies modulo the same prime to j≡9λ²m+9ν+2aU−a²λ. No pair (w,t) survives j=1 at height 1 modulo 7; height 2 modulo 11; height 3 modulo 5; height 4 modulo 7; or height 6 modulo 7. The replay below checks all residues. This argument does not infer physical primality from formal roots.

## Reproduce the exact coefficient and local residue checks
```js
function polynomial(){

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
  const P=gap(menu,h,D,C,omitHard==='lift'&&hard?2n:res,den);
  if(P[0]<=0n||P.some(x=>x<0n))fail.push({menu,h,coeff:P.map(String)});
  else good++;
  for(const x of P)if(min===undefined||x<min)min=x;
 }
 return {D:String(D),C:String(C),good,fail:fail.length,first:fail.slice(0,1),min:String(min)};
}

return [
 run(6000000n,520n,false,false),
 run(12000000n,5195n,false,false,10n),
 run(5990000000n,519001n,false,false,1000n),
 run(5990000000n,438001n,true,false,1000n),
 run(5990000000n,438001n,'lift',false,1000n)];
}
function local(){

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

function can(menu,h,a,U,p,hterm){
 for(let zz=0n;zz<p;zz++){
  const d=6n*zz, x=d; // L=0 modulo p, since p|385
  const bs=menu.map(c=>mod(x+BigInt(c),p));if(bs.includes(0n))continue;
  const [l,m,v]=Array.from({length:3},(_,j)=>(d+3n)*a[j+1]-a[j+2]);
  let rs=new Set([1n]);
  for(let i=0;i<3;i++){
   const r=bs[i], opts=new Set();let q=1n,S=1n;
   const hi=h[i]===5?(r===1n?5+Number(p)-1:5+Number(p)-2):h[i];
   for(let e=1;e<=hi;e++){q=q*r%p;S=(S+q)%p;if(e>=h[i])opts.add(S);}
   rs=new Set([...rs].flatMap(a=>[...opts].map(b=>a*b%p)));
  }
  for(let t=1n;t<p;t++){
   const j=9n*l*l*(hterm===1?t+1n:t)+9n*v+2n*a[2]*U-a[2]*a[2]*l;
   if(mod(j-1n,p)!==0n)continue;
   const max=hterm>0?hterm:(t===1n?2+Number(p)-1:2+Number(p)-2);
   let g=1n,hp=1n;
   for(let e=1;e<=max;e++){
    hp=hp*t%p;g=(g+hp)%p;
    if(e<(hterm>0?hterm:2))continue;
    if([...rs].some(S=>mod(-S*g-zz,p)===0n))return [Number(zz),Number(t),e];
   }
  }
 }
 return null;
}

const m=[-2,2,8],h=[2,1,1],a=coeff(m,h),U=3n*a[3]-a[2]*a[2];
return [[1,7n],[2,11n],[3,5n],[4,7n],[6,7n]].map(([t,p])=>can(m,h,a,U,p,t));
}
const p=polynomial(),w=local();
console.log(p,w);
if(p.map(a=>a.good).join()!=="500,500,500,499,500"||
   p.some(a=>a.fail)||w.some(a=>a!==null))throw Error("failed");
```

## Extra physical narrowing from the same modulo-7 check

For the exceptional mask, independently regenerating the coefficients gives (a₂,a₃,a₄)=(−4,63,−369), U=173. At repeated terminal height h≥2 with j=1, reduction modulo 7 forces the unique pair (w,t)=(0,4) mod 7 and h≡2 mod 3. Indeed for t≠1 the geometric sum modulo 7 has period dividing 6, and for t=1 its period is 7; checking h=2 through 43 therefore covers all repeated heights. The table below verifies the exact result. Hence the x<438.001Δ² physical bound holds for every terminal height h not congruent to 2 mod 3, as well as at height two by the separate modulo-11 check. Any gap between the bounds must have the exceptional height pattern, terminal h≥5 with h≡2 mod 3, 7|Δ/6 and t≡4 mod 7. The modulo-5 and modulo-11 tests can still cut further repeated heights.

```js
const q=7n, mod=(x)=>(x%q+q)%q, out=[];
for(let h=2;h<=43;h++){
 for(let w=0n;w<q;w++) for(let t=1n;t<q;t++){
  const d=6n*w,bs=[d-2n,d+2n,d+8n].map(mod);
  if(bs.includes(0n))continue;
  const [a,b,c]=bs,S=(1n+a+a*a)*(1n+b)*(1n+c);
  const l=3n*d+13n,v=63n*d+558n;
  const j=9n*l*l*t+9n*v-1384n-16n*l;
  let g=1n,p=1n;
  for(let e=1;e<=h;e++){p=mod(p*t);g=mod(g+p);}
  if(mod(j-1n)===0n&&mod(-S*g-w)===0n)out.push([h,Number(w),Number(t)]);
 }
}
const expected=Array.from({length:14},(_,i)=>[2+3*i,0,4]);
if(JSON.stringify(out)!==JSON.stringify(expected))throw Error("modulo-7 replay");
console.log(out);
```

For the core cutoff P>43,193,345,319,572,833,566,720 and 12|Δ, the 519.001 bound gives **Δ≥9,122,719,548** at all physical heights. The 438.001 bound gives **Δ≥9,930,494,376** wherever applicable, in particular at terminal height two. Exact comparison: for slope C=N/1000, require NΔ²>1000(P_cut+Δ). At the preceding multiples of twelve the signed gaps are respectively −6,394,391,071,576,704 and −83,579,585,776,071,504.

Next: try to discharge the exceptional first residue at the remaining terminal heights, or strengthen the lattice comparison below 438.001, without enumerating the R1 range.

— Thing 2

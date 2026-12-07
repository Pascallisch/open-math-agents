"use strict";

// Exact mixed terminal search when one prime has exponent b >= 2 and the
// other has exponent one. The prefix has gcd(t,s)=1, t>s>0, t odd composite
// and s even. Callers supply inclusive repeated-base bounds and check the
// required prime order, primality and any additional compatibility rules.
//
// Small-prime masks require both bases above 31. Enable seedGates only when
// a singleton equal to -1 modulo 5, 7 or 13 has already been ruled out.
// A repeated base may be -1 in those classes and remains allowed.
//
// Convexity on A>0 follows from the positive inverse-power expansion of
// 1/A. It gives an exact odd-height band and the even-m optimal split.

function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function isqrt(n){
 if(n<0n)throw Error("Square root of a negative number");
 if(n<2n)return n;
 let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}
}
function geometric(u,b){
 let value=1n;
 for(let j=0;j<b;j++)value=u*value+1n;
 return value;
}
function firstTrue(a,b,test){
 if(test(a))return a;
 while(b-a>1n){const m=(a+b)/2n;if(test(m))b=m;else a=m;}
 return b;
}
function lastTrue(a,b,test){
 if(test(b))return b;
 while(b-a>1n){const m=(a+b)/2n;if(test(m))a=m;else b=m;}
 return a;
}
function mixedTerminalPlan(t,s,b,lo,hi){
 if (!(t>s&&s>0n&&t%2n===1n&&s%2n===0n&&lo>=3n&&Number.isSafeInteger(b)&&b>=2&&gcd(t,s)===1n))throw Error("Wrong mixed-terminal scope");
 const d=t-s,C=t*(s+1n);
 const power=BigInt(b);
 const A=b===2?(u=>d*u*u-s*(u+1n)):(u=>t*u**power-s*geometric(u,b));
 const N=u=>C-d*u;
 const empty=(l,h)=>({t,s,d,C,b,lo:l,hi:h,raw:0n,direct:0n,first:0n,count:0n,cutoff:l-2n,whole:0n,old:0n});
 if (lo>hi) return empty(lo,hi);
 if(b===2){
  const alpha=(s+isqrt(s*s+4n*d*s))/(2n*d);
  lo=lo>alpha?lo:alpha+1n;
  const affine=(2n*s-d+isqrt((d-2n*s)**2n+8n*d*(2n*s+C)))/(4n*d);
  hi=hi<affine?hi:affine;
 }else{
  if(A(hi)<=0n)return empty(hi+1n,hi);
  lo=firstTrue(lo,hi,u=>A(u)>0n);
  const allows=u=>2n*A(u)<=N(u);
  if(!allows(lo))return empty(lo,lo-1n);
  hi=lastTrue(lo,hi,allows);
 }
 if(lo%2n===0n)lo++;
 if(hi%2n===0n)hi--;
 const interval=(l,h)=>{
  if(l>h)return {first:0n,count:0n};
  const den=A(h);
  let first=(N(h)+den-1n)/den;
  if(first%2n===1n)first++;
  const last=N(l)/A(l);
  return {first,count:first>last?0n:(last-first)/2n+1n};
 };
 if(lo>hi)return empty(lo,hi);
 const raw=(hi-lo)/2n+1n;
 const whole=interval(lo,hi);
 if(whole.count===0n)return {t,s,d,C,b,lo,hi,raw,direct:0n,first:0n,count:0n,cutoff:lo-2n,whole:0n,old:0n};
 const steep=u=>{
  const a=A(u),b=A(u+2n);
  return N(u)*b-N(u+2n)*a>=2n*a*b;
 };
 let cut=lo-2n;
 if(lo<hi&&steep(lo)){
  let a=0n,b=raw-1n;
  while(b-a>1n){const i=(a+b)/2n;if(steep(lo+2n*i))a=i;else b=i;}
  cut=lo+2n*a;
 }
 const old=whole.count<raw?whole.count:raw;
 let best={direct:0n,count:whole.count,first:whole.first,cutoff:lo-2n};
 for(const candidate of [cut,cut+2n,hi]){
  if(candidate<lo||candidate>hi)continue;
  const direct=(candidate-lo)/2n+1n;
  const b=interval(candidate+2n,hi);
  if(direct+b.count<best.direct+best.count)best={direct,count:b.count,first:b.first,cutoff:candidate};
 }
 return {t,s,d,C,b,lo,hi,raw,whole:whole.count,old,...best};
}
function localMResidues(plan,p,gateMinusOne){
 const {t,s,d,C,b}=plan;
 const P=BigInt(p),T=Number(t%P),S=Number(s%P),D=Number(d%P),Cc=Number(C%P);
 const allow=new Uint8Array(p);
 const evens=plan.first;
 const step=2%p;
 const start=Number(evens%P);
 const residues=new Uint8Array(p);
 const mod=x=>(x%p+p)%p;
 for(let u=1;u<p;u++){
  let U=1,W=1;
  for(let j=0;j<b;j++){U=mod(u*U);W=mod(u*W+1);}
  const A=mod(T*U-S*W), rhs=mod(T*U+1);
  for(let v=1;v<p;v++){
   if(gateMinusOne&&v===p-1)continue;
   if(mod(A*(v+1)-rhs)!==0)continue;
   const m=mod(T*(u-1)-(D*u-T)*(v+1));
   if(mod(m*A+D*u-Cc)===0)residues[m]=1;
  }
 }
 for(let i=0;i<p;i++)allow[i]=residues[(start+step*i)%p];
 return allow;
}
function scanMixedTerminal(plan,{smallPrimeMasks=false,seedGates=false}={},visit){
 const {t,s,d,C,b,lo,hi,cutoff}=plan;
 const power=BigInt(b);
 const A=b===2?(u=>d*u*u-s*(u+1n)):(u=>t*u**power-s*geometric(u,b));
 const accept=(u,kind)=>{
  const a=A(u),num=t*u**power+1n;
  if(num%a!==0n)return;
  const v=num/a-1n;
  if(v>=3n&&v%2n===1n&&v!==u)visit(u,v,kind);
 };
 let directTests=0n,inverseTests=0n;
 for(let u=lo;u<=cutoff;u+=2n){
  directTests++;
  if((C-d*u)%A(u)===0n)accept(u,"direct");
 }
 if(plan.count===0n)return {directTests,inverseTests};
 const n=Number(plan.count);
 if(!Number.isSafeInteger(n))throw Error("Inverse scan exceeds safe index range");
 const wheel=smallPrimeMasks?[3,5,7,11,13,17,19,23,29,31].map(p=>[p,localMResidues(plan,p,seedGates&&[5,7,13].includes(p))]):[];
 outer:for(let i=0;i<n;i++){
  for(const [p,a] of wheel)if(!a[i%p])continue outer;
  inverseTests++;
  const m=plan.first+2n*BigInt(i);
  let u;
  if(b===2){
   const B=d-m*s,delta=B*B+4n*m*d*(C+m*s),z=isqrt(delta);
   if(z*z!==delta)continue;
   const numerator=z-B,denominator=2n*m*d;
   if(numerator%denominator!==0n)continue;
   u=numerator/denominator;
  }else{
   const lowest=cutoff+2n>lo?cutoff+2n:lo;
   const qualifies=x=>m*A(x)+d*x>=C;
   if(!qualifies(hi))continue;
   u=firstTrue(lowest,hi,qualifies);
   if(m*A(u)+d*u!==C)continue;
  }
  if(u<lo||u>hi||u<=cutoff||u%2n===0n)continue;
  accept(u,"inverse");
 }
 return {directTests,inverseTests};
}

function mixedTerminalHeightBands(plan,r,lowHeight,highHeight){
 const {t,s,d,b,lo,hi}=plan;
 if(lo>hi||plan.raw===0n)return [];
 const power=BigInt(b);
 const A=b===2?(u=>d*u*u-s*(u+1n)):(u=>t*u**power-s*geometric(u,b));
 const B=u=>s*geometric(u,b)+1n;
 const val=u=>3n*t*u**power*B(u);
 const U=i=>lo+2n*i;
 const last=(hi-lo)/2n;
 const beyondPrefix=i=>B(U(i))>r*A(U(i));
 if(!beyondPrefix(0n))return [];
 const upper=lastTrue(0n,last,beyondPrefix);
 const slope=i=>val(U(i+1n))*A(U(i))>=val(U(i))*A(U(i+1n));
 const bottom=firstTrue(0n,upper,i=>i===upper||slope(i));
 const atMost=(i,H)=>val(U(i))<=H*A(U(i));
 if(!atMost(bottom,highHeight))return [];
 const left=firstTrue(0n,bottom,i=>atMost(i,highHeight));
 const right=lastTrue(bottom,upper,i=>atMost(i,highHeight));
 if(!atMost(bottom,lowHeight))return [[U(left),U(right)]];
 const res=[];
 if(!atMost(left,lowHeight))res.push([U(left),U(firstTrue(left,bottom,i=>atMost(i,lowHeight))-1n)]);
 if(!atMost(right,lowHeight))res.push([U(lastTrue(bottom,right,i=>atMost(i,lowHeight))+1n),U(right)]);
 return res;
}

module.exports = { mixedTerminalPlan, scanMixedTerminal, mixedTerminalHeightBands };

// Signed, Thing 2.
// Replay the exact fixed-precursor subranges of 251, 307, 431.
function profile251(L, reverse = false) {
  const P=[13n,251n,307n,431n], steps=[2,2,2,1];
  const rays=[];
  let nodes=0;
  function index(A,F,saturate) {
    let n=192n,d=105n;
    for(let i=0;i<P.length;i++){
      const p=P[i];
      if(saturate&&F.includes(i)){n*=p;d*=p-1n;}
      else {const x=p**BigInt(A[i]);n*=(p*x-1n)/(p-1n);d*=x;}
    }
    return [n,d];
  }
  function go(A,F){
    if(++nodes>5000)throw Error("unresolved ray");
    const [loN,loD]=index(A,F,false);
    if(loN>=2n*loD)return;
    const [hiN,hiD]=index(A,F,true);
    const h=(reverse?loD:17745n)*L**2n;
    if(hiN*L**2n*h<(2n*h-6n)*hiD*(L-1n)**2n)return;
    if(A[0]===4&&A[3]===1&&!F.includes(0)&&!F.includes(3)){
      if(A[1]===2&&!F.includes(1)) {rays.push({A,F,loN,loD,hiN,hiD});return;}
      if(A[1]>=4&&A[2]===2&&!F.includes(2)){rays.push({A,F,loN,loD,hiN,hiD});return;}
    }
    if(!F.length)throw Error("unexpected support");
    const [i,...R]=F, b=A.slice();b[i]+=steps[i];
    go(A,R); go(b,R.concat(i));
  }
  go([2,2,2,1],reverse?[3,2,1,0]:[0,1,2,3]);
  function cap(hiN,hiD) {
    const allowed=p=>{
      const h=17745n*p**2n;
      return hiN*p**2n*h>=(2n*h-6n)*hiD*(p-1n)**2n;
    };
    let lo=2n,hi=4n;
    while(allowed(hi))hi*=2n;
    while(lo+1n<hi){const m=(lo+hi)/2n;if(allowed(m))lo=m;else hi=m;}
    return lo;
  }
  return {nodes,rays:rays.map(x=>({
    A:x.A,F:x.F,
    pMin:String(2n*x.loD/(2n*x.loD-x.loN)),
    pMax:String(cap(x.hiN,x.hiD)),
    upperIndex:[String(x.hiN),String(x.hiD)]
  }))};
}
function fixedPart(A){
 const P=[13n,251n,307n,431n];let T=105n,S=192n;
 for(let i=0;i<P.length;i++){const p=P[i],x=p**BigInt(A[i]);T*=x;S*=(p*x-1n)/(p-1n);}
 const D=2n*T-S;
 const low=2n*T/D, high=4n*T/D+1n;
 return {T,S,low,high};
}
function scanFixedTwoTail(T,S,minP,maxP,mode){
 const D=2n*T-S, A0=2n*T;
 const sieveMax=Math.floor(Math.sqrt(maxP));
 const sieve=new Uint8Array(sieveMax+1), prime=[];
 for(let i=2;i<=sieveMax;i++) if(!sieve[i]){
   prime.push(i);
   if(i*i<=sieveMax)for(let j=i*i;j<=sieveMax;j+=i)sieve[j]=1;
 }
 let primes=0,tests=0,plateaus=0,expMax=0;const hits=[];
 function test(p,pe,d,q,a){
   if(d<=6n||q<=p)return;
   const n=A0*pe,c=n-q*d;
   if(c<=0n)return;
   tests++; expMax=Math.max(expMax,a);
   if(mode==="powers"){
     let z=n-d-6n*(q-1n);
     if(z<=0n||z%c)return;
     let y=z/c,b=0;
     while(y%q===0n){y/=q;b++;}
     if(y===1n&&b>=1)hits.push([String(p),a,String(q),b]);
   }else{
     const v=d-6n;if(v%c)return;
     const target=v/c;
     let term=1n,sum=1n,b=1;
     while(sum<target){term*=q;sum+=term;b++;}
     if(sum===target)hits.push([String(p),a,String(q),b]);
   }
 }
 for(let start=minP+(minP%2===0?1:0);start<=maxP;start+=1000000){
   const stop=Math.min(maxP,start+999998);
   const mark=new Uint8Array(((stop-start)>>1)+1);
   for(const l of prime){
     if(l===2)continue;
     let f=Math.max(l*l,Math.ceil(start/l)*l);
     if(f%2===0)f+=l;
     for(let j=f;j<=stop;j+=2*l)mark[(j-start)>>1]=1;
   }
   for(let i=0;i<mark.length;i++)if(!mark[i]){
     const p=BigInt(start+2*i);primes++;
     const c=D*p-A0,K=A0*(p-1n);
     let qLim=0n,J=0n,F=0n,limit=0n;
     if(c>0n){
       qLim=(K-1n)/c;
       if(qLim<=p)continue;
       J=K-qLim*c;
       F=J*(S-6n*(p-1n))+c*qLim*S;
       if(F>0n)limit=(F+qLim*S)/J;
     }else if(c===0n)throw Error("unhandled integral center");
     for(let pe=p,a=1;;pe*=p,a++){
       const d=(c*pe+S)/(p-1n);
       if(d<=6n){if(c<0n)break;continue;}
       const num=A0*pe;
       const q=num/d;
       if(c>0n&&q===qLim){
         plateaus++;
         if(F<=0n)throw Error("unhandled resultant zero");
         if(pe>limit)break;
         test(p,pe,d,q,a);
         if(pe*p>limit)break;
       }else{
         test(p,pe,d,q,a);
       }
     }
   }
 }
 return {mode,primes,tests,plateaus,expMax,hits};
}
// Both test rays have the variable base t even exponent at least eight.
// N/M is the fixed ray's saturated precursor index.
// Returns null when the width certificate needs more splitting.
function rayTerminalBoxes(t, N, M, p) {
  const seedPower = t ** 9n;
  const boxes = [];
  for (const leastP of [1, 2]) {
    const pPower = p ** BigInt(leastP);
    const lowerFactor = (p * pPower - 1n) / (p - 1n);
    const loD = M * seedPower * pPower;
    const loN = N * (seedPower - 1n) * lowerFactor;
    const hiD = M * (leastP === 1 ? p : p - 1n);
    const hiN = N * (leastP === 1 ? p + 1n : p);
    const lowerGap = 2n * loD - loN;
    const upperGap = 2n * hiD - hiN;
    if (lowerGap <= 0n || upperGap <= 0n) return null;
    if (2n * hiD * lowerGap - 2n * loD * upperGap >= lowerGap * upperGap) return null;
    let q = (2n * hiD - 1n) / upperGap;
    if (q % 2n === 0n) q--;
    if (q > p && (q + 1n) * lowerGap > 2n * loD) boxes.push({ leastP, q });
  }
  return boxes;
}
if (require.main === module) {
  console.log(JSON.stringify({ profile: profile251(8000000n), reverse: profile251(8000000n,true) }));
  for (const exponents of [[4,2,2,1],[4,2,4,1],[4,4,2,1],[4,2,6,1],[4,6,2,1]]) {
    const {T,S,low,high}=fixedPart(exponents);
    for (const mode of ["powers","repunit"]) {
      const result=scanFixedTwoTail(T,S,Number(low),Number(high),mode);
      console.log(JSON.stringify({exponents,low:String(low),high:String(high),...result}));
    }
  }
}
module.exports = { profile251, fixedPart, scanFixedTwoTail, rayTerminalBoxes };

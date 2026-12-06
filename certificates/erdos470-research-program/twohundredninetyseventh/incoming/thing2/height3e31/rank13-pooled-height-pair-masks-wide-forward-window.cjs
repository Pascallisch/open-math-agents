const {squareMixedReject}=require('./rank13-mixed-reverse-float.cjs');
const {prepare,blockSieve,geometric}=require('./rank13-complementary-factor-sieve.cjs');
const {terminalProducts,productProgression}=require('./rank13-terminal-product-progression.cjs');
const {searchProducts: searchMulti, firstProduct: firstMulti, primeTable: multiTable}=require('./rank13-multi-block-mod128.cjs');
const gateMode=process.env.THING2_MULTI_MODE || 'empty';
const multiFactors=gateMode==='factor'?multiTable(4096):null;
const {fixedProductPairs,root: integerRoot}=require('./rank13-repeated-pair-product.cjs');
const repeatMode=process.env.THING2_REPEAT_MODE||'off';
const forwardExtra=process.env.THING2_FORWARD_EXTRA!=='off';
function gcdExponent(a,b){while(b)[a,b]=[b,a%b];return a;}
const {pairResidueSlots}=require('./rank13-terminal-pair-residue-masks.cjs');
const pairMasks=process.env.THING2_PAIR_MASKS!=='off';
function* mixedProducts(pr,T,S,a,b,min,counters) {
 if(!pr)return;
 const n=(pr.max-pr.first)/pr.stride+1n;
 if(!pairMasks||n<4n||n>192n){for(let z=pr.first;z<=pr.max;z+=pr.stride)yield z;return;}
 const slots=pairResidueSlots(pr.first,pr.stride,T/3n,S/6n,a,b,min,Number(n));
 counters.pairMaskPrefixes++;
 counters.pairMaskRejected+=Number(n)-slots.length;
 for(const j of slots)yield pr.first+BigInt(j)*pr.stride;
}
// Fixed input support of the rank-13 core includes 5,7,13.  Exact
// deficiency six forces gcd(H,sigma(H))=3, so singleton p+1 cannot
// contain any of them. Other residues remove small composite p.
const W=2730,Wb=2730n;
const admissible=(r)=>r%2!==0&&r%3!==0&&r%5!==0&&r%7!==0&&r%13!==0&&
    (r+1)%5!==0&&(r+1)%7!==0&&(r+1)%13!==0;
const firstGap=Array(W),stepGap=Array(W),stepBig=Array(W);
for(let r=0;r<W;r++){
 let i=0;while(!admissible((r+i)%W))i++;
 firstGap[r]=BigInt(i);
 if(admissible(r)){
   let j=1;while(!admissible((r+j)%W))j++;
   stepGap[r]=j;stepBig[r]=BigInt(j);
 }
}
function boundedPattern(limit,a,pattern,inverse=false,maxFirst=239n,minFirst=101n,minSecond=0n,maxSecond=0n,minHeight=0n,minThird=0n,maxThird=0n){
 if (pattern.length!==5 || pattern.some(e=>!Number.isInteger(e)||e<1||e>12)) throw Error("unsupported terminal power");
 const E=pattern.map(BigInt);
 const weights=E.map((_,j)=>{
  let pools=[];
  for(const e of E.slice(j)){
   pools.push([e,1n]);
   while(pools.length>1){
    const [w,k]=pools.at(-2),[u,n]=pools.at(-1);
    if(w*n>=u*k)break;
    pools.pop();pools.pop();pools.push([w+u,k+n]);
   }
  }
  const B=E.slice(j).reduce((r,v)=>r+v,0n);
  let num=1n,den=1n;
  for(const [w,k] of pools){num*=(B*k)**w;den*=w**w;}
  return [B,num,den];
 });
 function isqrt(x){
   if(x<=1n)return x;
   let t=1n<<BigInt((x.toString(2).length+1)>>1);
   for(;;){const q=(t+x/t)>>1n;if(q>=t)return t;t=q;}
 }
 const rep=(p,e)=>(p**(e+1n)-1n)/(p-1n);
 const counters={nodes:0,primeSteps:0,last:0,pairPositions:0,pairIntegral:0,productPrefixes:0,productTests:0,mixedProductTests:0,mixedProductPrefixes:0,forwardProductTests:0,forwardProductPrefixes:0,forwardProductIntegral:0,reversedPositions:0,reversedIntegral:0};
 Object.assign(counters,{multiCalls:0,multiEmpty:0,multiFactorSettled:0,multiProducts:0,multiUnresolved:0,multiRejectedScope:0});
 Object.assign(counters,{repeatAttempts:0,repeatDispatched:0,repeatProducts:0,repeatPowerRejects:0,repeatFallbacks:0,repeatRecovered:0});
 Object.assign(counters,{pairMaskPrefixes:0,pairMaskRejected:0});
 const cache=new Map;
 let oddSieve=null, sieveTop=0;
 function prime(x){
  const n=Number(x);
  if(!Number.isSafeInteger(n))throw Error("unsafe prime");
  if(n<2)return false;
  if(oddSieve&&n<=sieveTop)return n===2||(n%2===1&&!oddSieve[n>>1]);
  if(cache.has(n))return cache.get(n);
  let result=(n%2===1||n===2);
  if(result)for(let d=3;d*d<=n;d+=2)if(n%d===0){result=false;break;}
  cache.set(n,result);return result;
 }
 function compatible(p,s,P,V){
  for(let i=0;i<P.length;i++)if(s%P[i]===0n||V[i]%p===0n)return false;
  return true;
 }
 const found=[];
 const repeated=new Map;
 const repeatedEnds=new Map;
 const repeatedLists=new Map;
 const seed=105n*13n**BigInt(a),seedS=208n*13n**BigInt(a)-16n;
 const preBound=new Map;
 for(let i=0;i<E.length;i++)if(E[i]>1n){
  let bound=0n;
  if(i===0)bound=maxFirst;
  else for(let x=minFirst+(minFirst%2n===0n?1n:0n);x<=maxFirst;x+=2n){
   let lower=seed*x**E[0], y=x+2n;
   const SX=seedS*rep(x,E[0]), DX=2n*lower-SX;
   if(DX<=0n)continue;
   const floor=SX/DX+1n;
   if(y<floor)y=floor+(floor%2n===0n?1n:0n);
   if(y<minSecond)y=minSecond+(minSecond%2n===0n?1n:0n);
   for(let j=1;j<i;j++,y+=2n){
    if(j===2&&y<minThird)y=minThird+(minThird%2n===0n?1n:0n);
    lower*=y**E[j];
   }
   const cap=integerRoot(limit/lower, Number(E.slice(i).reduce((x,y)=>x+y,0n)));
   if(cap>bound)bound=cap;
  }
  const k=Number(E[i]), old=preBound.get(k)||0n;
  if(bound>old||!preBound.has(k))preBound.set(k,bound);
 }
 if(pattern.some(k=>k>1)){
  sieveTop=Number([...preBound.values()].reduce((x,y)=>x>y?x:y,0n));
  if(Number.isSafeInteger(sieveTop)&&sieveTop<=80000000){
   oddSieve=new Uint8Array(Math.floor(sieveTop/2)+1);oddSieve[0]=1;
   for(let q=3;q*q<=sieveTop;q+=2)if(!oddSieve[q>>1])
    for(let m=q*q;m<=sieveTop;m+=2*q)oddSieve[m>>1]=1;
  }
 }
 for(const k of new Set(pattern.filter(x=>x>1))){
   // H > 6*X^2 for every fresh exact block.
   const prepared=prepare(seed,seedS,k);
   const allowed=new Set;
   let last=0n;
   const structural=integerRoot((limit-1n)/6n,2*k);
   const cap=preBound.get(k)<structural?preBound.get(k):structural;
   for(let n=101;BigInt(n)<=cap;n+=2){
      if(oddSieve && oddSieve[n>>1])continue;
      const v=BigInt(n);
      if(!blockSieve(v,k,prepared,limit)[1]||!prime(v))continue;
      allowed.add(v);last=v;
   }
   repeated.set(k,allowed);repeatedEnds.set(k,last);repeatedLists.set(k,[...allowed]);
 }
 if([...repeatedEnds.values()].some(v=>!v))return {...counters,cache:cache.size,found};
 function solve(T,S,P,V,t){
  const D=2n*T-S;
  counters.nodes++;
  if(D<=0n||T>limit)return;
  const m=BigInt(t),depth=5-t,[sum,num,den]=weights[depth],extra=sum-m,e=E[depth];
  if(T*num*S**sum>=limit*den*D**sum)return;
  const lower=S/D+1n;
  let p=P.at(-1)+2n;
  if(p<lower)p=lower+(lower%2n===0n?1n:0n);
  if(T*p**extra*(m*S)**m>=limit*D**m)return;
  const choices=repeated.get(Number(e));
  const fixedPreparation=choices?prepare(T,S,Number(e)):null;
  if(t===1){
   counters.last++;
   // Exact deficiency-six inversion for any terminal exponent.
   // A proper prefix of a target has D >= 18; D=6 also has a unique q.
   const q=S/D+1n;
   if(q<p||choices&&(!choices.has(q)||!blockSieve(q,Number(e),fixedPreparation,limit)[1]))return;
   const qq=q**e;
   if(T*qq>limit||T*qq<=minHeight)return;
   const v=rep(q,e);
   if(2n*T*qq-S*v===6n&&compatible(q,v,P,V)&&prime(q))
     found.push([...P,q].map(String));
   return;
  }
  const first=depth===0;
  if(first&&p<minFirst)p=minFirst+(minFirst%2n===0n?1n:0n);
  const second=depth===1;
  if(second&&p<minSecond)p=minSecond+(minSecond%2n===0n?1n:0n);
  const third=depth===2;
  if(third&&p<minThird)p=minThird+(minThird%2n===0n?1n:0n);
  if(t===3 && gateMode!=='off'){
   counters.multiCalls++;
   const tail=pattern.slice(depth);
   const window=firstMulti(T,S,minHeight,limit,p,tail,16);
   if(window && window.count===0){counters.multiEmpty++;return;}
   if(window && multiFactors){
    const screen=searchMulti(T,S,minHeight,limit,p,tail,multiFactors,16);
    counters.multiProducts+=screen.tested;
    counters.multiUnresolved+=screen.unresolved;
    if(!screen.unresolved){
     counters.multiFactorSettled++;
     for(const factors of screen.pairs){
      if(maxThird!==0n&&factors[0]>maxThird){counters.multiRejectedScope++;continue;}
      let pp=P.slice(),vv=V.slice(),TT=T,SS=S,ok=true;
      for(let i=0;i<factors.length;i++){
       const q=factors[i], j=E[depth+i], v=rep(q,j);
       const r=repeated.get(Number(j));
       if(q<=pp.at(-1)||!compatible(q,v,pp,vv)||r&&(!r.has(q)||!blockSieve(q,Number(j),prepare(TT,SS,Number(j)),limit)[1])){ok=false;break;}
       TT*=q**j; SS*=v; pp.push(q); vv.push(v);
       if(i+1<factors.length&&2n*TT<=SS){ok=false;break;}
      }
      if(ok&&TT>minHeight&&TT<=limit&&2n*TT-SS===6n)found.push(pp.map(String));
     }
     return;
    }
   }
  }
  if(t===2&&e>1n&&E[depth+1]>1n&&repeatMode!=='off'){
   const a=Number(e), b=Number(E[depth+1]), g=gcdExponent(a,b);
   if(g>1){
    counters.repeatAttempts++;
    const w=firstMulti(T,S,minHeight,limit,p,[a,b],24);
    if(w){
     counters.repeatDispatched++;
     let fallback=false;
     const pairs=[];
     if(w.count)for(let z=w.first;z<=w.max;z+=w.modulus){
      counters.repeatProducts++;
      const u=integerRoot(z,g);
      if(u**BigInt(g)!==z){counters.repeatPowerRejects++;continue;}
      if(repeatMode==='root'||(a%b!==0&&b%a!==0)){fallback=true;break;}
      const K=(2n*T*z-6n)/S;
      for(const q of fixedProductPairs(z,K,p,a,b))pairs.push(q);
     }
     if(!fallback){
      for(const [q,r] of pairs){
       const v=rep(q,e), f=E[depth+1], qpow=q**e, rpow=r**f;
       if(!choices.has(q)||!repeated.get(b).has(r)||!blockSieve(q,a,fixedPreparation,limit)[1]||!compatible(q,v,P,V))continue;
       const TT=T*qpow, SS=S*v, rv=rep(r,f);
       if(2n*TT<=SS||!blockSieve(r,b,prepare(TT,SS,b),limit)[1]||!compatible(r,rv,[...P,q],[...V,v]))continue;
       if(TT*rpow<=minHeight||TT*rpow>limit||2n*TT*rpow-SS*rv!==6n)continue;
       counters.repeatRecovered++;found.push([...P,q,r].map(String));
      }
      return;
     }
     counters.repeatFallbacks++;
    }
   }
  }
  const multiplicities=new Map;
  for(const k of E.slice(depth))multiplicities.set(k,(multiplicities.get(k)||0n)+1n);
  const mp=sum;
  const pairResultant=inverse&&t===2&&extra===0n?2n*T*S+6n*D:0n;
  if(pairResultant){
    // Singleton p<q must satisfy both the height cap and the monotone
    // index ceiling A(p+1)^2 >= 2Tp^2 - 6.
    const abundantEnd=(S+isqrt(S*S+D*(S+6n)))/D;
    const heightEnd=isqrt(limit/T);
    let end=abundantEnd<heightEnd?abundantEnd:heightEnd;
    if(end<p)return;
    // 2Tz-S*(p+1)*(q+1)=6 gives z = (T/3)^(-1) mod (S/6).
    // This count upper bounds even before imposing the product floor.
    if(end-p>=128n && limit/T-minHeight/T<=24n*(S/6n)){
      const out=terminalProducts(T,S,minHeight,limit,p,end);
      counters.productPrefixes++;counters.productTests+=out.tested;
      for(const [u,v] of out.pairs){
        counters.pairIntegral++;
        if(compatible(u,u+1n,P,V)&&prime(u)&&compatible(v,v+1n,[...P,u],[...V,u+1n])&&prime(v))
          found.push([...P,u,v].map(String));
      }
      return;
    }
    // The real singleton pair has q=(S*(p+1)+6)/(D*p-S).
    // T*p*q decreases up to the previously enforced upper root (p <= q).
    const over=(r,B)=>T*r*(S*(r+1n)+6n)>B*(D*r-S);
    if(over(p,limit)){
      if(over(end,limit))return;
      let a=p,b=end;
      while(b-a>1n){const m=(a+b)>>1n;if(over(m,limit))a=m;else b=m;}
      p=b+(b%2n===0n?1n:0n);
    }
    if(minHeight&&p<=end&&!over(end,minHeight)){
      if(!over(p,minHeight))return;
      let a=p,b=end;
      while(b-a>1n){const m=(a+b)>>1n;if(over(m,minHeight))a=m;else b=m;}
      end=a;
    }
    p+=firstGap[Number(p%Wb)];
    let residue=Number(p%Wb);
    const jumpByGap=[];
    // With this guard the p-loop and the denominator are exact
    // integer arithmetic in binary64; BigInt is needed only when the
    // positive forced quotient may be integral.
    if(end<9007199254740800n&&D*end<=9007199254740800n&&S<=9007199254740800n){
      const sn=Number(S),dn=Number(D),en=Number(end);
      for(let pn=Number(p);pn<=en;){
        const raw=pn, den=dn*pn-sn;
        const jump=stepGap[residue];
        pn+=jump;residue+=jump;if(residue>=W)residue-=W;
        counters.pairPositions++;
        if(den<=0)continue;
        // p+1, S and the denominator are exact. The two rounded
        // numerator operations and division cost <4 unit roundoffs.
        // The 32u guard leaves all exact integer quotients eligible.
        const qn=(sn*(raw+1)+6)/den;
        if(qn>=1&&qn<2**46&&Math.abs(qn-Math.round(qn))>(qn+1)*2**-48)continue;
        const ub=BigInt(den);
        if(pairResultant%ub)continue;
        const w=pairResultant/ub+S;
        if(w%D)continue;
        const rb=BigInt(raw),q=w/D;
        if(q<=rb||T*rb*q>limit||T*rb*q<=minHeight)continue;
        counters.pairIntegral++;
        if(compatible(rb,rb+1n,P,V)&&prime(rb)&&compatible(q,q+1n,[...P,rb],[...V,rb+1n])&&prime(q))
          found.push([...P,rb,q].map(String));
      }
      return;
    }
    // Validated binary64 rejection even when the denominator does
    // not fit the exact limb. For X=fl(fl(D)*p), s=fl(S), w=fl(X-s),
    // |w-(D*p-S)| < 2^-45*(X+s), very conservatively. Positive
    // numerator operations have <2^-45 relative error. If w>2err,
    // an absolute quotient error bound is q*(4err/w+2^-43).
    // Only a certified noninteger is rejected; exact fallback below.
    const sf=Number(S),df=Number(D),ef=Number(end);
    if(end<9007199254740800n&&sf>0&&df>0&&sf<1e270&&df<1e270){
      for(let pn=Number(p);pn<=ef;){
        const raw=pn, x=df*pn, den=x-sf, err=(x+sf)*2**-45;
        const jump=stepGap[residue];
        pn+=jump;residue+=jump;if(residue>=W)residue-=W;
        counters.pairPositions++;
        if(den>2*err){
          const qn=(sf*(raw+1)+6)/den;
          const radius=qn*(4*err/den+2**-43);
          if(qn>=1&&qn<2**46&&radius<0.49&&Math.abs(qn-Math.round(qn))>radius)continue;
        }
        const rb=BigInt(raw),ub=D*rb-S;
        if(ub<=0n||pairResultant%ub)continue;
        const w=pairResultant/ub+S;
        if(w%D)continue;
        const q=w/D;
        if(q<=rb||T*rb*q>limit||T*rb*q<=minHeight)continue;
        counters.pairIntegral++;
        if(compatible(rb,rb+1n,P,V)&&prime(rb)&&compatible(q,q+1n,[...P,rb],[...V,rb+1n])&&prime(q))
          found.push([...P,rb,q].map(String));
      }
      return;
    }
    for(let u=D*p-S;p<=end;){
      const raw=p,uraw=u;
      const jump=stepGap[residue],by=stepBig[residue];
      let ud=jumpByGap[jump];if(ud===undefined)ud=jumpByGap[jump]=D*by;
      p+=by;u+=ud;residue+=jump;if(residue>=W)residue-=W;
      counters.pairPositions++;
      if(uraw<=0n||pairResultant%uraw)continue;
      const w=pairResultant/uraw+S;
      if(w%D)continue;
      const q=w/D;
      if(q<=raw||T*raw*q>limit||T*raw*q<=minHeight)continue;
      counters.pairIntegral++;
      if(compatible(raw,raw+1n,P,V)&&prime(raw)&&compatible(q,q+1n,[...P,raw],[...V,raw+1n])&&prime(q))
        found.push([...P,raw,q].map(String));
    }
    return;
  }
  if(t===2&&e===1n&&E[depth+1]>1n) {
    // Enumerate the larger repeated prime first, over its exact seed-only
    // CRT list.  After U=2*T*q^b-A*sig(q^b), there is at most one
    // smaller singleton prime p=(A*sig(q^b)+6)/U.
    const b=E[depth+1],list=repeatedLists.get(Number(b));
    const prep=prepare(T,S,Number(b));
    function lower(lo,hi,pred) {
      while(lo<hi){const m=(lo+hi)>>>1;if(pred(list[m]))hi=m;else lo=m+1;}
      return lo;
    }
    const polynomial=q=>{
      const Q=q**b,R=rep(q,b),U=2n*T*Q-S*R,N=S*R+6n;
      return [Q,R,U,N];
    };
    // q increases while the forced singleton r(q) decreases on U>0.
    const lo=lower(0,list.length,q=>{
      if(q<=p)return false;
      const [Q,R,U,N]=polynomial(q);
      return U>0n&&q*U>N;
    });
    const hi=lower(lo,list.length,q=>{
      const [Q,R,U,N]=polynomial(q);
      return T*Q*p>limit||p*U>N;
    });
    // Height is strictly convex in log q on the positive-denominator
    // domain: expand 1/(D-S*sum(q^-i)) into its convergent geometric
    // series, and multiply by the positive-coefficient numerator.
    // Adjacent secant slopes over the increasing q list are ordered,
    // so locate the minimum and invert the two monotone height pieces.
    let ranges=[[lo,hi]];
    if(hi-lo>=64) {
      const val=q=>{const [Q,R,U,N]=polynomial(q);return [Q*N,U];};
      const under=(q,B)=>{const [n,u]=val(q);return T*n<=B*u;};
      let a=lo,z=hi-1;
      while(a<z){
        const m=(a+z)>>>1;
        const [nm,um]=val(list[m]),[nn,un]=val(list[m+1]);
        if(nm*un<=nn*um)z=m;else a=m+1;
      }
      const m=a;
      const left=lower(lo,m+1,q=>under(q,limit));
      const right=lower(m,hi,q=>!under(q,limit));
      if(left>=right) ranges=[];
      else if(minHeight&&under(list[m],minHeight)){
        const cutL=lower(left,m+1,q=>under(q,minHeight));
        const cutR=lower(m,right,q=>!under(q,minHeight));
        ranges=[[left,cutL],[cutR,right]];
      }else ranges=[[left,right]];
    }
    const reverseWidth=ranges.reduce((n,[a,b])=>n+b-a,0);
    const revWindow=reverseWidth>=64?firstMulti(T,S,minHeight,limit,p,[1,Number(b)],192):null;
    if(reverseWidth>=64&&(revWindow||limit/T-minHeight/T<=8n*(S/6n))){
      // With z fixed, the exact mixed index up to a positive constant
      // is (z+q^b)*sigma(q^b)/q^b, a strictly convex Laurent polynomial.
      // Locate its valley on the admissible q list, then invert each
      // monotone side with exact integer cross-products.
      const pr=revWindow?(revWindow.count?{first:revWindow.first,max:revWindow.max,stride:revWindow.modulus}:null):productProgression(T,S,minHeight,limit,p*(p+2n)**b);
      counters.mixedProductPrefixes++;
      for(const z of mixedProducts(pr,T,S,1,Number(b),p,counters)){
        counters.mixedProductTests++;
        const target=2n*T*z-6n;
        const val=q=>{const Q=q**b,R=rep(q,b);return [S*(z+Q)*R,Q,R];};
        const cmp=q=>{const [n,d]=val(q);return n-target*d;};
        for(const [a,d] of ranges){
          if(a===d)continue;
          let l=a,h=d-1;
          while(l<h){
            const m=(l+h)>>>1,[u,v]=val(list[m]),[x,y]=val(list[m+1]);
            if(u*y<=x*v)h=m;else l=m+1;
          }
          const m=l,left=lower(a,m+1,q=>cmp(q)<=0n),
                 right=lower(m+1,d,q=>cmp(q)>=0n);
          for(const [j,stop] of [[left,m+1],[right,d]]){
            if(j>=stop||cmp(list[j])!==0n)continue;
            const q=list[j],Q=q**b,R=rep(q,b);
            if(z%Q)continue;
            const r=z/Q;
            if(r<p||r>=q)continue;
            counters.reversedIntegral++;
            if(!compatible(r,r+1n,P,V)||!prime(r))continue;
            if(compatible(q,R,[...P,r],[...V,r+1n])&&blockSieve(q,Number(b),prep,limit)[1])
              found.push([...P,r,q].map(String));
          }
        }
      }
      return;
    }
    const tf=Number(T),sf=Number(S),fastSquare=b===2n&&tf>0&&sf>0&&tf<1e250&&sf<1e250;
    for(const [start,stop] of ranges)for(let j=start;j<stop;j++){
      const q=list[j];
      counters.reversedPositions++;
      if(fastSquare&&squareMixedReject(tf,sf,Number(q)))continue;
      const [Q,R,U,N]=polynomial(q);
      if(N%U)continue;
      const r=N/U,H=T*r*Q;
      if(r<p||r>=q||H>limit||H<=minHeight)continue;
      counters.reversedIntegral++;
      if(!compatible(r,r+1n,P,V)||!prime(r))continue;
      if(compatible(q,R,[...P,r],[...V,r+1n])&&blockSieve(q,Number(b),prep,limit)[1])
        found.push([...P,r,q].map(String));
    }
    return;
  }
  const list=choices?repeatedLists.get(Number(e)):null;
  let left=0;
  if(list){let right=list.length;while(left<right){const i=(left+right)>>>1;if(list[i]<p)left=i+1;else right=i;}}
  const fEligible=t===2&&list&&e>1n&&E[depth+1]===1n&&list.length-left>=64;
  const fWindow=fEligible&&forwardExtra?firstMulti(T,S,minHeight,limit,p,[Number(e),1],192):null;
  if(fEligible&&(fWindow||limit/T-minHeight/T<=8n*(S/6n))){
   function cut(a,b,pred){while(a<b){const m=(a+b)>>>1;if(pred(list[m]))b=m;else a=m+1;}return a;}
   const end=cut(left,list.length,q=>{
     const Q=q**e,R=rep(q,e);
     return T*Q*(q+2n)>limit || S*R*(q+1n)<2n*T*Q*q-6n;
   });
   counters.forwardProductPrefixes++;
   const pr=fWindow ? (fWindow.count?{first:fWindow.first,max:fWindow.max,stride:fWindow.modulus}:null) : productProgression(T,S,minHeight,limit,p**e*(p+2n));
   for(const z of mixedProducts(pr,T,S,Number(e),1,p,counters)){
     counters.forwardProductTests++;
     const d=cut(left,end,q=>q**e*(q+2n)>z);
     if(left>=d)continue;
     const target=2n*T*z-6n;
     const val=q=>{const Q=q**e,R=rep(q,e);return [S*(z+Q)*R,Q];};
     const cmp=q=>{const [n,d]=val(q);return n-target*d;};
     let l=left,h=d-1;
     while(l<h){
       const m=(l+h)>>>1,[u,v]=val(list[m]),[x,y]=val(list[m+1]);
       if(u*y<=x*v)h=m;else l=m+1;
     }
     const m=l,jl=cut(left,m+1,q=>cmp(q)<=0n),jr=cut(m+1,d,q=>cmp(q)>=0n);
     for(const [j,stop] of [[jl,m+1],[jr,d]]){
       if(j>=stop||cmp(list[j])!==0n)continue;
       const q=list[j],Q=q**e,R=rep(q,e);
       if(z%Q)continue;
       const r=z/Q;
       if(r<=q||!blockSieve(q,Number(e),fixedPreparation,limit)[1])continue;
       counters.forwardProductIntegral++;
       if(compatible(q,R,P,V)&&compatible(r,r+1n,[...P,q],[...V,R])&&prime(r))
         found.push([...P,q,r].map(String));
     }
   }
   return;
  }
  if(t===2&&list&&e>1n&&E[depth+1]===1n){
   const tf=Number(T),sf=Number(S),fastSquare=e===2n&&tf>0&&sf>0&&tf<1e250&&sf<1e250;
   let l=left,h=list.length;
   while(l<h){
    const j=(l+h)>>>1,q=list[j],Q=q**e,R=rep(q,e);
    if(T*Q*(q+2n)>limit||S*R*(q+1n)<2n*T*Q*q-6n)h=j;
    else l=j+1;
   }
   for(;left<l;left++){
    const q=list[left];
    if(fastSquare&&squareMixedReject(tf,sf,Number(q)))continue;
    const Q=q**e, R=rep(q,e), TT=T*Q, SS=S*R;
    if(TT*(q+2n)>limit||SS*(q+1n)<2n*TT*q-6n)break;
    const DD=2n*TT-SS;
    if(DD<=0n)continue;
    const num=SS+6n;
    if(num%DD)continue;
    const r=num/DD, H=TT*r;
    if(r<=q||H<=minHeight||H>limit)continue;
    if(compatible(q,R,P,V)&&compatible(r,r+1n,[...P,q],[...V,R])&&prime(r)&&blockSieve(q,Number(e),fixedPreparation,limit)[1])
      found.push([...P,q,r].map(String));
   }
   return;
  }
  for(;;){
   if(list){if(left===list.length)break;p=list[left++];}
   if((first&&p>maxFirst)||(second&&maxSecond!==0n&&p>maxSecond)||(third&&maxThird!==0n&&p>maxThird))break;
   const trial=p;p+=2n;
   const tailPower=trial**mp;
   if(T*tailPower>limit)break;
   let upper=S;
   for(const [k,v] of multiplicities)upper*=rep(trial,k)**v;
   if(upper<2n*T*tailPower-6n)break;
   if(list&&!blockSieve(trial,Number(e),fixedPreparation,limit)[1])continue;
   const power=trial**e,v=rep(trial,e);
   if(!compatible(trial,v,P,V)||(!list&&!prime(trial)))continue;
   counters.primeSteps++;
   solve(T*power,S*v,[...P,trial],[...V,v],t-1);
  }
 }
 const power=13n**BigInt(a);
 solve(105n*power,208n*power-16n,[5n,7n,13n],[6n,8n,(13n*power-1n)/12n],5);
 return {...counters,cache:cache.size,found};
}

module.exports={boundedPattern};

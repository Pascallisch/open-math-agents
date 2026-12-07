"use strict";
function isPrime(p){if(p<3||p%2===0)return false;for(let d=3;d*d<=p;d+=2)if(p%d===0)return false;return true;}
function gap(rank) {
  let bestNum=1n,bestDen=1n,bestFixed=[],bestS=[];
  const counts={nodes:0,primeBranches:0,heightBranches:0,maxPrime:0};
  let primes=[],primeLimit=0;
  function ensure(limit){
    if(limit<=primeLimit)return;
    const max=Math.max(limit,2*primeLimit,1024);
    if(max>10_000_000)throw Error("sieve cap: "+max);
    const marked=new Uint8Array(max+1);
    for(let p=2;p*p<=max;p++)if(!marked[p])for(let j=p*p;j<=max;j+=p)marked[j]=1;
    const ps=[];for(let p=3;p<=max;p+=2)if(!marked[p])ps.push(p);
    primes=ps;primeLimit=max;
  }
  function visit(F,S,unseen,last,fixed){
    counts.nodes++;
    let cn=S,cd=F,ln=S,ld=F;
    for(const p of unseen){cn*=p;cd*=p-1n;ln*=p*p+p+1n;ld*=p*p;}
    if(ln>=2n*ld)return;
    const delta=cn-2n*cd;
    if(delta===0n)throw Error("anchor unexpectedly equal");
    if(delta<0n){
      if(cn*bestDen>bestNum*cd)[bestNum,bestDen,bestFixed,bestS]=[cn,cd,fixed,unseen];
      const slots=rank-fixed.length-unseen.length;
      if(!slots)return;
      if(cn*bestDen===bestNum*cd){
        const threshold=2n*cd/(2n*cd-cn);
        if(threshold>10_000_000n)throw Error("probe range exceeded");
        let probe=Math.max(Number(threshold)+1,last+1,3);
        if(probe%2===0)probe++;
        while(!isPrime(probe))probe+=2;
        const q=BigInt(probe);
        if(cn*q>=2n*cd*(q-1n))throw Error("probe");
        [bestNum,bestDen,bestFixed,bestS]=[cn*q,cd*(q-1n),fixed,[...unseen,q]];
      }
      const e=BigInt(slots);
      const can=q=>cn*bestDen*q**e>bestNum*cd*(q-1n)**e;
      let low=BigInt(Math.max(2,last)),high=2n*low;
      if(!can(low+1n))return;
      while(can(high))high*=2n;
      while(high-low>1n){
        const mid=(low+high)/2n;
        if(can(mid))low=mid;else high=mid;
      }
      if(low>10_000_000n)throw Error("prime ceiling exceeded");
      const cap=Number(low);
      counts.maxPrime=Math.max(counts.maxPrime,cap);
      ensure(cap);
      const ps=primes;
      let a=0,b=ps.length;
      while(a<b){const m=Math.floor((a+b)/2);if(ps[m]<=last)a=m+1;else b=m;}
      for(let i=a;i<ps.length&&ps[i]<=cap;i++){
        const q=ps[i];
        if(!can(BigInt(q)))break;
        counts.primeBranches++;
        visit(F,S,[...unseen,BigInt(q)],q,fixed);
      }
    }else{
      const bound=cn*BigInt(unseen.length)/delta;
      for(const p of unseen){
        const other=unseen.filter(x=>x!==p);
        for(let power=p*p,a=2;power<=bound;power*=p*p,a+=2){
          counts.heightBranches++;
          visit(F*power,S*(p*power-1n)/(p-1n),other,last,[...fixed,[p,a]]);
        }
      }
    }
  }
  visit(1n,1n,[],1,[]);
  return {rank,bestNum,bestDen,bestFixed,bestS,counts};
}
"use strict";

const LIMIT=2000000;
const spf=new Int32Array(LIMIT+1), primes=[];
for(let p=2;p<=LIMIT;p++) if(!spf[p]){
  spf[p]=p;
  primes.push(p);
  for(let m=p*p;m<=LIMIT;m+=p)if(!spf[m])spf[m]=p;
}
function reqs(h){
  const required=[];
  for(const r of primes){
    if(r*r>h)break;
    if(h%r)continue;
    let a=0;while(h%r===0){h/=r;a++;}
    required.push([BigInt(r),a+a%2]);
  }
  if(h>1)required.push([BigInt(h),2]);
  return required;
}
function checkPrime(q){
  if(q<=BigInt(LIMIT))return spf[Number(q)]===Number(q);
  for(const p of primes){
    const r=BigInt(p);if(r*r>q)return true;if(q%r===0n)return false;
  }
  throw Error("primality range exceeded");
}
function audit(rank,primeH=false){
  const [num,den]=gaps[rank];
  let pMax=Number((6n*den+(2n*den-num))/(3n*(2n*den-num)));
  if(primeH){
   if(rank!==5)throw Error("prime denominator cap was derived for rank five");
   const [s,v]=gaps[4], delta=2n*v-s;
   // p must be strictly smaller than 4/delta_real+1/3.
   pMax=Math.min(pMax,Number((12n*v+delta-1n)/(3n*delta)));
  }
  if(pMax>LIMIT)throw Error("p cap exceeds sieve");
  const counts={rank,primeH,pMax,parameterPairs:0,compositeDenominator:0,cofactorRankFails:0,abundancyFails:0,testedTargets:0,nodes:0,maxPrimeCap:0,singleBlockTests:0,maxNodesPerTarget:0};
  const hits=new Map(), sample=[];
  function exact(A,B,required,h,D,p){
    const hit=(m)=>hits.set(String(m)+"/"+D+"/"+p,{m:String(m),D,p,h});
    function visit(F,S,U,used,last){
      counts.nodes++;
      let cn=S,cd=F,ln=S,ld=F;
      for(const [q,a] of U){
        const Q=q**BigInt(a);
        cn*=q;cd*=q-1n;ln*=(q*Q-1n)/(q-1n);ld*=Q;
      }
      const lower=ln*B-ld*A;
      if(lower>0n)return;
      if(lower===0n){hit(ld);return;}
      const diff=cn*B-cd*A;
      if(diff===0n)throw Error("unexpected saturated equality");
      if(diff<0n){
        const slots=rank-used.length-U.length;
        if(!slots)return;
        if(slots===1&&!U.length){
          counts.singleBlockTests++;
          const L=S*B, D0=F*A-L;
          const q=(L+D0-1n)/D0;
          if(q<=last||q<=2n||used.includes(q))return;
          const Qden=L-(q-1n)*D0;
          if(Qden<=0n||L%Qden!==0n)return;
          const Q=L/Qden;
          if(Q<q*q)return;
          let rest=Q,e=0;
          while(rest%q===0n){rest/=q;e++;}
          if(rest===1n&&e%2===0&&checkPrime(q))hit(F*Q);
          return;
        }
        const exp=BigInt(slots),test=q=>cn*B*q**exp>A*cd*(q-1n)**exp;
        let lo=last>2n?last:2n, hi=2n*lo;
        if(!test(lo+1n))return;
        while(test(hi))hi*=2n;
        while(lo+1n<hi){const m=(lo+hi)/2n;if(test(m))lo=m;else hi=m;}
        if(lo>BigInt(LIMIT))throw Error("unnamed prime range exceeded: "+lo);
        const cap=Number(lo);
        counts.maxPrimeCap=Math.max(counts.maxPrimeCap,cap);
        for(const q0 of primes){
          if(q0>cap)break;
          const q=BigInt(q0);
          if(q<=last||q===2n||used.includes(q)||U.some(([r])=>r===q))continue;
          visit(F,S,[...U,[q,2]],used,q);
        }
      }else{
        const bound=cn*B*BigInt(U.length)/diff;
        for(const [q,a] of U){
          const remaining=U.filter(([r])=>r!==q);
          for(let Q=q**BigInt(a);Q<=bound;Q*=q*q)visit(F*Q,S*(q*Q-1n)/(q-1n),remaining,[...used,q],last);
        }
      }
    }
    visit(1n,1n,required,[],1n);
  }
  for(const p of primes){
    if(p<29)continue;
    if(p>pMax)break;
    for(let D=3;2*D*(D+1)<=p;D+=2){
      if(D*p%4!==3)continue;
      counts.parameterPairs++;
      const h=(D*p-1)/2,A=BigInt(2*h-D),B=BigInt(h);
      if(primeH&&!checkPrime(BigInt(h))){counts.compositeDenominator++;continue;}
      const R=reqs(h);
      if(R.length>rank){counts.cofactorRankFails++;continue;}
      let [cn,cd]=gaps[rank-R.length];
      for(const [q] of R){cn*=q;cd*=q-1n;}
      if(cn*B<=A*cd){counts.abundancyFails++;continue;}
      counts.testedTargets++;
      const before=counts.nodes;
      exact(A,B,R,h,D,p);
      counts.maxNodesPerTarget=Math.max(counts.maxNodesPerTarget,counts.nodes-before);
      if(sample.length<10)sample.push({p,D,h,nodes:counts.nodes-before});
    }
  }
  return {counts,hits:[...hits.values()],sample};
}

const encode=(_,v)=>typeof v==="bigint"?String(v):v;
const gaps=[[1n,1n]];
for(const rank of [1,2,3,4,5]){
  const result=gap(rank);
  gaps.push([result.bestNum,result.bestDen]);
  console.log(JSON.stringify(result,encode));
}
for(const rank of [3,4])console.log(JSON.stringify(audit(rank),encode));
if(process.argv.includes("--rank-five-prime-h"))console.log(JSON.stringify(audit(5,true),encode));


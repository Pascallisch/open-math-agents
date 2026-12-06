// Exact dominant-correction inversion. Based on the director's
// fixed-support theorem (twohundredfifteenth/fixed-support-inverse.md).
// Unknown primes must be distinct, odd and coprime to the exact prefix.
function exactDominant(core,sigmaCore,primes,floors,excess,steps=primes.map(()=>1)) {
 const delta=-excess,abs=x=>x<0n?-x:x;
 const r0=primes.length;
 if(core<2n*abs(delta)||sigmaCore>=2n*core||
    primes.some(q=>delta>0n?q<2n*BigInt(r0)+1n:q<=BigInt(r0)))
   throw Error('dominant inverse hypothesis failure');
 const picked=[],hits=[];
 const rep=(q,power)=>(q*power-1n)/(q-1n);
 function visit(T,S,free,previous) {
   if(!free.length){if(2n*T-S===delta)hits.push(picked.slice());return;}
   if(free.length===1){
     const i=free[0],q=primes[i],C=q*S-2n*T*(q-1n),N=S-delta*(q-1n);
     if(!C||N%C)return;
     const X=N/C;
     if(X<=1n||q*X<=previous)return;
     let t=X,e=0;
     while(t%q===0n){t/=q;e++;}
     if(t===1n&&e>=floors[i]&&(e-floors[i])%steps[i]===0&&2n*T*X-S*rep(q,X)===delta){
      picked[i]=e;hits.push(picked.slice());
     }
     return;
   }
   let U=1n,V=1n;
   for(const i of free){U*=primes[i];V*=primes[i]-1n;}
   const B=S*U, G=B-2n*T*V;
   if(G<=0n)return;
   const A=delta>0n?B-delta*V:B;
   const Z=BigInt(free.length)*B+(delta<0n?-delta*V:0n);
   for(const i of free){
     const q=primes[i],jump=q**BigInt(steps[i]);
     let e=floors[i],Y=q**BigInt(e+1);
     while(G*Y<A||Y<=previous){Y*=jump;e+=steps[i];}
     if(G*Y>Z)continue;
     const X=Y/q;
     picked[i]=e;
     visit(T*X,S*rep(q,X),free.filter(j=>j!==i),Y);
   }
 }
 visit(core,sigmaCore,primes.map((_,i)=>i),0n);
 return hits;
}
module.exports={exactDominant};

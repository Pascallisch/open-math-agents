// Exact state-level obstruction: one modulus can reject an entire CRT state.
const fs=require('fs'),rl=require('readline');
const name=process.argv[2]||'early-crt-states-3e32.ndjson';
const p=[8,3,5,7,13,11,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97];
const tables=p.map(m=>{
 const mask=new Uint8Array(m*m);
 const allowed=r=>m===8 ? r%2===1 : r!==0&&(![5,7,13].includes(m)||r!==m-1);
 for(let a=0;a<m;a++)if(allowed(a))for(let b=0;b<m;b++)if(allowed(b))
  mask[((a+b)%m)*m+(a*b)%m]=1;
 return [m,BigInt(m),mask];
});
function mod(a,b){return (a%b+b)%b;}
const w=2196n,x=169n;
async function main(){
 const trace=rl.createInterface({input:fs.createReadStream(name),crlfDelay:Infinity});
 const counts={first:{count:0,deleted:0,kept:0,deletedSlots:0n,keptSlots:0n,tests:{}},second:{count:0,deleted:0,kept:0,deletedSlots:0n,keptSlots:0n,tests:{}}};
 const file=fs.openSync(process.argv[3]||'early-crt-surviving-3e32.ndjson','wx');
 let batch=[],seen=0;
 for await(const line of trace){
  ++seen;
  const a=JSON.parse(line),n=BigInt(a.fine),start=BigInt(a.start),step=BigInt(a.step),m=BigInt(a.m),C=BigInt(a.C);
  const R=(w*start+39n)/m,dR=w*step/m;
  const L=(x*start+3n)/C-R-1n,dL=x*step/C-dR;
  if((w*start+39n)%m||w*step%m||(x*start+3n)%C||x*step%C)throw Error('nonintegral state '+seen);
  const st=counts[a.lane];
  st.count++;
  let loser=0;
  for(const [q,Q,mask] of tables){
   if(Q>=BigInt(a.lo))throw Error('Only small trial moduli with both primes larger are allowed');
   let r=Number(mod(R,Q)),s=Number(mod(L,Q));
   const d=Number(mod(dR,Q)),e=Number(mod(dL,Q));
   const k=n>=Q?q:Number(n);
   let yes=false;
   for(let j=0;j<k;j++){
    if(mask[s*q+r]){yes=true;break;}
    r+=d;if(r>=q)r-=q;
    s+=e;if(s>=q)s-=q;
   }
   if(!yes){loser=q;break;}
  }
  if(loser){
   st.deleted++;st.deletedSlots+=n;
   st.tests[loser]=(st.tests[loser]||0)+1;
  }else{
   st.kept++;st.keptSlots+=n;
   batch.push(line);
   if(batch.length>=1000){fs.writeSync(file,batch.join('\n')+'\n');batch=[];}
  }
 }
 if(batch.length)fs.writeSync(file,batch.join('\n')+'\n');
 fs.closeSync(file);
 console.log(JSON.stringify({seen,counts},(_,v)=>typeof v==='bigint'?String(v):v));
}
main().catch(e=>{console.error(e);process.exitCode=1;});

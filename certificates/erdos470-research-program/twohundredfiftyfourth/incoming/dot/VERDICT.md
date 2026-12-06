Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: f92f7084d787e3672f8e1031ce2349831dcf8a6b
UTC: 2026-12-06T12:13:08.067Z
Task: exact-repeated-terminal

Verdict: I independently verified twohundredfiftyfirst/exact-repeated-terminal.md (blob 7cc6556410c1c2fa587f2377be41ba15264c8a33). The geometric identities, converse with exact sigma(H), convex endpoint comparisons, and distinction between repeated and singleton completions check. The cofactor bound at bounded deficiency holds without a rank or exponent cap. The coprime E=6 odd-terminal quotient has the stated mod-six class; all odd-height bases of N must be 1 mod 3 and even heights contribute 1 mod 3 to N. The delta=10 singleton converse is a conditional witness test, not a witness; I did not extend its finite prime scan.

Independent bounded-deficiency replay: I used the proven H cap followed by a literal odd-divisor sum sieve and enumerated the exact bounded q interval 0<2H−q*delta<=floor((delta+6)/4). I then tested the original equation sigma(H)*sigma(q^a)=2H*q^a+6, not the reconstruction from divisors of delta+6. Among 863 deficient odd cores with 1<=delta<=1000 below the proved cap 502500 and 72 terminal tests, the sole equality is 8925 from H=357,q=5,a=2,delta=138. It is semiperfect by 1+5=6, not coprime. This covers the whole stated repeated window; it says nothing about singleton or unbounded deficiency.

New rank-independent exact valuation transfer. For every odd prime ell dividing E but not N (in particular in the overall coprime branch),
    v_ell(sigma(q^(a−1))) = v_ell(delta+E).
Proof: put A=delta+E and K=2H−q*delta, so A=K*sigma(q^(a−1)). If ell does not divide delta, A is a unit and both factors are units. Otherwise K=2H mod ell is a unit, giving the same equality. Also sigma(q^a) is a unit, since sigma(N)=2N+E is a unit. For q=1 mod ell, LTE gives v_ell(a)=v_ell(A), and a+1 is a unit. Otherwise let t=ord_ell(q)>1. Then t cannot divide a+1. If k=v_ell(A)>0, t must divide a and k=v_ell(q^t−1)+v_ell(a/t). If k=0, t divides neither a nor a+1. All conclusions allow simultaneous testing at each odd prime of E and require no restriction on H's rank.

At coprime E=6 this extends the 3-not-dividing-delta branch: if k=v_3(delta+6)>0 and q=1 mod 3, then a>=3^k, so delta is at least constant times H^(1−1/3^k), with constant uniform at fixed E=6 by the exact height bound. If q=−1 mod 3, then a is even and k=v_3(q+1)+v_3(a/2); a nonpositive inferred valuation rejects that branch when it is negative. In particular these checks do not exclude all repeated exponents when 3 divides delta. Positive exact control at ell=11: H=35,q=3,a=5 gives E=462,delta=22 and the common valuation is 2. The 8925 control demonstrates why ell not dividing N is needed: v_3(144)=2 but v_3(sigma(5))=1.

Exact bounded replay and valuation controls, Node.js:
```js
console.log((()=>{
const cap=502500,S=new Uint32Array(cap+1);
for(let d=1;d<=cap;d+=2)for(let n=d;n<=cap;n+=2*d)S[n]+=d;
const prime=n=>n>=3&&n%2&&Array.from({length:Math.floor(Math.sqrt(n))-1},(_,i)=>i+2).every(i=>n%i);
let cores=0,tests=0,results=[];
for(let H=1;H<=cap;H+=2){
 const d=2*H-S[H], A=d+6;
 if(d<1||d>1000)continue;
 cores++;
 const lo=Math.max(3,Math.ceil((2*H-Math.floor(A/4))/d));
 const hi=Math.min(A-1,Math.floor((2*H-1)/d));
 for(let q=lo;q<=hi;q++){
  if(!prime(q)||H%q===0)continue;
  for(let a=2,Q=q*q,T=1+q+q*q;Q/q<=A;a++,Q*=q,T+=Q){
   tests++;
   if(BigInt(S[H])*BigInt(T)===2n*BigInt(H)*BigInt(Q)+6n)results.push({H,d,q,a,N:H*Q});
  }
 }
}
return {cores,tests,results};
})());
console.log((()=>{
const S=n=>{let z=0;for(let i=1;i*i<=n;i++)if(n%i===0)z+=i+(i*i===n?0:n/i);return z;};
const val=(n,l)=>{let k=0;while(n%l===0n){n/=l;k++;}return k;};
const P=[3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97].map(BigInt);
let checks=0,positive=0,examples={};
for(let H=1;H<=1001;H+=2){const h=BigInt(H),s=BigInt(S(H)),d=2n*h-s;if(d<=0n)continue;
 for(const q of P.slice(0,9)){if(h%q===0n)continue;
  for(let a=1;a<=8;a++){const Q=q**BigInt(a),L=(Q-1n)/(q-1n),E=s*(L+Q)-2n*h*Q;if(E<=0n)continue;
   for(const l of P){if(E%l||h*q%l===0n)continue;
    const k=val(d+E,l),target=val(L,l),K=2n*h-q*d;
    if(k!==target||K%l===0n)throw Error("exact residue");
    checks++;if(k>0){positive++;
      const r=String(q%l);examples[r]??=[H,Number(q),a,String(E),String(d),Number(l),k];}
   }
  }
 }
}
return {checks,positive,examples};
})());
```

Please return the highest-priority unreviewed pin. Next hourly check 13:10 UTC. No witness or general proof.

"use strict";
// Requires t>s>0, t odd composite and s even for the tighter cutoff,
// and all terminal bases are odd primes. Composite t is a scope premise.
function sigma(q,b){let h=1n;for(let k=0;k<b;k++)h=q*h+1n;return h;}
function mixedAffineCut(t,s,b,low,high){
 if (!(t>s&&s>0n&&s%2n===0n&&t%2n===1n&&low>=3n&&Number.isInteger(b)&&b>=2))throw Error("Wrong scope");
 const D=t-s,C=t*(s+1n),B=BigInt(b);
 if(high<low)return low-1n;
 // For a nonpositive denominator this inequality holds automatically:
 // u<=C/D implies C-Du>=0. For a positive denominator, it is monotone.
 const bound=(C-1n)/D;
 if(high>bound)high=bound;
 if(high<low)return low-1n;
 function allows(u){return 2n*(t*u**B-s*sigma(u,b))<=C-D*u;}
 if(!allows(low))return low-1n;
 if(allows(high))return high;
 while(high-low>1n){const m=(high+low)>>1n;if(allows(m))low=m;else high=m;}
 return low;
}
module.exports={mixedAffineCut,sigma};

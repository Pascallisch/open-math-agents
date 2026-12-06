// Necessary integrality filter for N/D. The caller always verifies survivors exactly.
// x and y come from positive exact factors with at most three binary64 roundings.
function squareMixedReject(tf,sf,q){
 const Q=q*q, G=Q+q+1;
 if(!Number.isSafeInteger(G))return false;
 const x=2*tf*Q,y=sf*G,den=x-y,err=(x+y)*2**-45;
 if(!(den>2*err))return false;
 const r=(y+6)/den,radius=r*(4*err/den+2**-43);
 return r>=1&&r<2**46&&radius<0.49&&Math.abs(r-Math.round(r))>radius;
}
module.exports={squareMixedReject};

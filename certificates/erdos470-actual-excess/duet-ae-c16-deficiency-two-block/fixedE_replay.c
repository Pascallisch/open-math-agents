// C16.8 independent replay of the C16.6 census, by a different enumeration and a different sigma routine.
// For each E given, each odd prime q, each b >= 2 and each k >= 1 with M = (k sigma(q^b) - qE)/2 a positive odd integer
// <= X and q not dividing M: compute sigma(M) by smallest-prime-factor factorisation (no divisor-sum sieve) and
// test sigma(M) == k q^b - (q-1)E, which is equivalent to sigma(M q^b) - 2 M q^b = E.  Every odd N = M q^b with excess
// E >= 1 has such a k (k = 2M - q(2M - sigma(M)) >= 1), so no deficiency or Lemma T assumption is used.
// Prints "E M q b k d nq_deficient" with d = 2M - sigma(M) and nq_deficient = [sigma(M) sigma(q^(b-1)) < 2 M q^(b-1)].
// Usage: fixedE_replay X E1 [E2 ...]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef __int128 i128;
static uint32_t *spf; // spf[i] = smallest prime factor of 2i+1 (odd numbers only), 0 for 1
static long X;
static uint64_t sigma_odd(uint64_t n){ uint64_t s=1; while(n>1){ uint64_t p=spf[n>>1]; uint64_t pk=1, t=1; while(n%p==0){ n/=p; pk*=p; t+=pk; } s*=t; } return s; }
int main(int c,char**v){ X=atol(v[1]); int nE=c-2; long Es[8]; for(int i=0;i<nE;i++) Es[i]=atol(v[i+2]);
 long H=X/2+1; spf=calloc(H,4);
 for(long i=3;i*i<=X;i+=2) if(spf[i>>1]==0) for(long j=i*i;j<=X;j+=2*i) if(spf[j>>1]==0) spf[j>>1]=(uint32_t)i;
 for(long i=3;i<=X;i+=2) if(spf[i>>1]==0) spf[i>>1]=(uint32_t)i;
 long ncand=0, nhit=0;
 for(int e=0;e<nE;e++){ long E=Es[e];
  for(long q=3; ; q+=2){ if(q<=X && spf[q>>1]!=(uint32_t)q) continue; if(q>X) break;
   i128 Q=q, sQ=1+q; int b=1; if((i128)q*q+q+1 > (i128)2*X+q*E) break;
   while(1){ Q*=q; sQ+=Q; b++; if(sQ > (i128)2*X + (i128)q*E) break;
    for(long k=1;;k++){ i128 num=(i128)k*sQ-(i128)q*E; if(num<=0) continue; if(num>(i128)2*X) break; if(num&1) continue; long M=(long)(num/2); if(!(M&1)) continue; if(M%q==0) continue;
     ncand++; uint64_t sM=sigma_odd((uint64_t)M); i128 rhs=(i128)k*Q-(i128)(q-1)*E;
     if((i128)sM==rhs){ nhit++; i128 Qm=Q/q, sQm=sQ-Q; int nqdef = ((i128)sM*sQm < (i128)2*M*Qm); printf("%ld %ld %ld %d %ld %ld %d\n",E,M,q,b,k,2*M-(long)sM,nqdef); } } } } }
 fprintf(stderr,"candidates tested %ld, hits %ld\n",ncand,nhit); return 0;}

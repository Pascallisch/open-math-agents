// AE-C16.6: for every odd M <= X with d = 2M - sigma(M) >= 1, let q = floor((2M-1)/d), k = 2M - q d (Lemma T candidate).
// For each E in the list, if (E+d) % k == 0 and t = (E+d)/k equals sigma(q^(b-1)) = 1+q+...+q^(b-1) for some b >= 2,
// print "E M d q k b".  q primality, coprimality and primitivity are checked afterwards in Python.
// Usage: fixedE_sieve X E1 [E2 ...]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int c,char**v){ long X=atol(v[1]); int nE=c-2; long Es[16]; for(int i=0;i<nE;i++) Es[i]=atol(v[i+2]);
 long H=X/2+1; uint64_t *s=calloc(H,8); // s[i] = sigma(2i+1)
 for(long i=1;i<=X;i+=2) for(long j=i;j<=X;j+=2*i) s[j>>1]+=i;
 for(long M=1;M<=X;M+=2){ long d=2*M-(long)s[M>>1]; if(d<1) continue; long q=(2*M-1)/d; long k=2*M-q*d; if(q<3) continue;
  for(int e=0;e<nE;e++){ long E=Es[e]; if((E+d)%k) continue; long t=(E+d)/k; // t = 1+q+...+q^(b-1), b>=2
   __int128 g=1, pw=1; int b=1; while(g<t){ pw*=q; g+=pw; b++; } if(g==t && b>=2) printf("%ld %ld %ld %ld %ld %d\n",E,M,d,q,k,b);} }
 return 0;}

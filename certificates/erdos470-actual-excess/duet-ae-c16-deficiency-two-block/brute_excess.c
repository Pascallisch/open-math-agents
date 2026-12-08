// Third-method control: every odd N <= X with sigma(N) - 2N in a given set, by smallest-prime-factor factorisation.
// Prints "E N squarefree".  Usage: brute_excess X E1 [E2 ...]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static uint32_t *spf;
int main(int c,char**v){ long X=atol(v[1]); int nE=c-2; long Es[8]; for(int i=0;i<nE;i++) Es[i]=atol(v[i+2]);
 long H=X/2+1; spf=calloc(H,4);
 for(long i=3;i*i<=X;i+=2) if(spf[i>>1]==0) for(long j=i*i;j<=X;j+=2*i) if(spf[j>>1]==0) spf[j>>1]=(uint32_t)i;
 long cnt=0;
 for(long N=3;N<=X;N+=2){ uint64_t n=N,s=1; int sqf=1; while(n>1){ uint64_t p=spf[n>>1]?spf[n>>1]:n; uint64_t pk=1,t=1; int e=0; while(n%p==0){n/=p;pk*=p;t+=pk;e++;} if(e>1) sqf=0; s*=t; }
  long ex=(long)s-2*N; for(int i=0;i<nE;i++) if(ex==Es[i]){ printf("%ld %ld %d\n",ex,N,sqf); cnt++; } }
 fprintf(stderr,"odd N <= %ld scanned, hits %ld\n",X,cnt); return 0;}

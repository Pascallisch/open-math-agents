// List odd R <= X with 1 <= d = 2R - sigma(R) <= DMAX.  Usage: sieve_d X DMAX
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int c,char**v){ long X=atol(v[1]); long DM=atol(v[2]);
 uint64_t *s=calloc(X+1,8); for(long i=1;i<=X;i+=2) for(long j=i;j<=X;j+=2*i) s[j]+=i;
 for(long n=1;n<=X;n+=2){ long d=2*n-(long)s[n]; if(d>=1&&d<=DM) printf("%ld %ld\n",n,d);} return 0;}

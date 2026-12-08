// C16.7 controls: odd Q <= X with 0 < c = 104 sigma(Q) - 105 Q <= CMAX. Prints "Q c".
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int a,char**v){ long X=atol(v[1]), CM=atol(v[2]); long H=X/2+1; uint64_t *s=calloc(H,8);
 for(long i=1;i<=X;i+=2) for(long j=i;j<=X;j+=2*i) s[j>>1]+=i;
 for(long Q=1;Q<=X;Q+=2){ long c=104*(long)s[Q>>1]-105*Q; if(c>0&&c<=CM) printf("%ld %ld\n",Q,c);} return 0;}

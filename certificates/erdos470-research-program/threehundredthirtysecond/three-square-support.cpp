// Exact finite forbidden-output sieve for odd weird N=3h^2 with h squarefree.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using U=uint64_t;
using X=__uint128_t;
U powmod(U a,U n,U p){
    U r=1;while(n){if(n&1)r=U(X(r)*a%p);a=U(X(a)*a%p);n>>=1;}return r;
}
int main(int argc,char **argv){
    assert(argc==2);
    U B=std::stoull(argv[1]);assert(B>=13&&B<=100000000);
    std::vector<bool> sieve(B+1),bad(B+1);
    for(U p=2;p*p<=B;++p)if(!sieve[p])for(U j=p*p;j<=B;j+=p)sieve[j]=true;
    U out=0;
    for(U l=7;l<=B;l+=12)if(!sieve[l]){
        ++out;
        U g=2;while(powmod(g,(l-1)/3,l)==1)++g;
        assert(g<l);
        U r=powmod(g,(l-1)/3,l),s=r*r%l;
        assert(r!=s&&(r*r+r+1)%l==0&&(s*s+s+1)%l==0);
        for(U j=r;j<=B;j+=l)bad[j]=true;
        for(U j=s;j<=B;j+=l)bad[j]=true;
    }
    constexpr U scale=1000000000000000ULL;
    U normal=0,exceptional=0,least=0,secondfirst=0,N=0,sum=0,sum13=0,next=0,count13=0;
    for(U p=7;p<=B;p+=2)if(!sieve[p]){
        if(p%12==11){
            ++N;
            if(!bad[p]){
                if(!secondfirst)secondfirst=p;
                ++normal;
                const U k=U((X(scale)*(p+1)+p*p-1)/(p*p));
                sum+=k;
                if(p%13!=3&&p%13!=9){sum13+=k;++count13;}
            }
        }else if(p%12==1&&!bad[p]){
            if(!least)least=p;else if(!next)next=p;
            ++exceptional;
        }
    }
    assert(least==13);
    U exc=(scale*14+169-1)/169;
    U upper=sum+exc;
    // log(3/2)=2 atan h(1/5)>2/5+2/375=152/375.
    bool closed=X(375)*upper<X(152)*scale;
    std::cout<<"bound "<<B<<" bad output primes "<<out<<" input p=11 mod12 "<<N
    <<" admissible normal "<<normal<<" first normal "<<secondfirst<<" exceptional "<<exceptional
    <<" first exceptional "<<least<<" exact log upper "<<upper<<"/"<<scale<<" below 152/375 "<<closed<<'\n';
    if(next){
        U allowOther=U((X(scale)*(next+1)+next*next-1)/(next*next));
        std::cout<<"q=13 "<<count13<<" compatible normals log upper "<<sum13+exc<<"/"<<scale
                 <<" q>13 minimum "<<next<<" log upper "<<sum+allowOther<<"/"<<scale<<'\n';
    }
}

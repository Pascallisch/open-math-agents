// Independent prime table and harmonic mass replay for Duet checkpoint 27.
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <vector>
using I=std::uint64_t;
I power(I a,I n,I p){I r=1;for(;n;n>>=1,a=a*a%p)if(n&1)r=r*a%p;return r;}
int main(){
    constexpr int X=2000000,L=100000000;
    std::vector<bool> prime(L,true),blocked(X,false);prime[0]=prime[1]=false;
    for(int p=2;p<=9999;++p)if(prime[p])for(int j=p*p;j<L;j+=p)prime[j]=false;
    std::vector<int> pool; for(int p=71;p<X;++p)if(prime[p]&&p!=313&&p!=17047&&p%313!=1)pool.push_back(p);
    assert(pool.size()==148425);
    std::vector<int> cut={1000000,10000000,100000000};int i=0,count=0,bad=0;
    auto report=[&](int c){int alive=0;long double mass=0;for(int p:pool)if(!blocked[p]){++alive;mass+=std::log1p(1.0L/(p-1));}
        std::cout<<c<<' '<<count<<' '<<bad<<' '<<alive<<' '<<std::setprecision(11)<<mass<<'\n';};
    for(int ell=627;ell<L;ell+=626){
        while(i<3&&ell>=cut[i])report(cut[i++]);
        if(!prime[ell])continue;
        ++count;
        I B=9*313*power(17047,4,ell)%ell*power(2159636974787ULL%ell,2,ell)%ell;
        assert(B);
        I g=std::gcd(312,ell-1);
        if(power(4,(ell-1)/g,ell)==power(B,(ell-1)/g,ell))continue;
        ++bad;
        I z=1;for(int a=2;z==1;++a)z=power(a,(ell-1)/313,ell);
        I r=z;
        for(int k=1;k<313;++k,r=r*z%ell){for(I j=r;j<X;j+=ell)blocked[j]=true;}
        assert(r==1);
    }
    while(i<3)report(cut[i++]);
}

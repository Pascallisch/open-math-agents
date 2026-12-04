// Directly compute sigma(x-1)*sigma(x+1) throughout conservative prime and exponent bounds.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
using I = std::int64_t;
using Wide = __int128_t;

std::vector<int> primes() {
    const int top=1000000;
    std::vector<bool> composite(top+1);
    std::vector<int> result;
    for (int p=2;p<=top;++p) {
        if (composite[p]) continue;
        result.push_back(p);
        if (I(p)*p<=top)
            for (int k=p*p;k<=top;k+=p) composite[k]=true;
    }
    return result;
}

I sigma(I n,const std::vector<int>& ps) {
    assert(n>=1 && n<=1000000000000LL);
    I total=1;
    for (const I p:ps) {
        if (p*p>n) break;
        if (n%p) continue;
        I sum=1;
        do {n/=p;sum=1+sum*p;} while (n%p==0);
        total*=sum;
    }
    return n==1?total:total*(n+1);
}

I isqrt(I n) {
    I s=static_cast<I>(std::sqrt(static_cast<long double>(n)));
    while ((s+1)*(s+1)<=n) ++s;
    while (s*s>n) --s;
    return s;
}

I resultant(I a,I sign,I excess) {
    I u=excess+4*sign*a,v=2*a*a-excess;
    return u*u+u*v+v*v;
}

int main() {
    const auto ps=primes();
    const I max_e=1386;
    I total=0;
    for (I a=1;a<=99;a+=2) for (I sign:{-1,1}) {
        const I linear=2*(a+sign)*(a+sign)+max_e-2;
        const I quadratic=isqrt(std::max(resultant(a,sign,2),resultant(a,sign,max_e)));
        const I high=max_e+4*a+2*a*a;
        for (const I p:ps) {
            if (p>std::max({linear,quadratic,high})) break;
            if (p==2 || a%p==0) continue;
            const I bound=max_e*p*p+4*a*p+2*a*a;
            I power=p,sp=1+p;
            for (I e=1;;++e) {
                if (e>=3 && power>=bound) break;
                if ((e>1 || p<linear) && (e!=2 || p<=quadratic)) {
                    I x=a*power-sign;
                    Wide true_sigma=Wide(sigma(a,ps))*sp*sigma(x-sign,ps);
                    Wide excess=true_sigma-2*(Wide(x)*x-1);
                    ++total;
                    bool target=(excess>=2 && excess<=128 && excess%2==0)
                                 || excess==354 || excess==546 || excess==1386;
                    if (target && !(e==1 && a==1 && sign==-1 && excess==2))
                        std::cout<<a<<' '<<sign<<' '<<p<<' '<<e<<' '<<x<<' '<<I(excess)<<'\n';
                }
                // Compare the next power against its bound without overflowing.
                if (e>=2 && power>=(bound+p-1)/p) break;
                power*=p; sp=1+sp*p;
            }
        }
    }
    std::cerr<<"Direct divisor-sum evaluations "<<total<<'\n';
}

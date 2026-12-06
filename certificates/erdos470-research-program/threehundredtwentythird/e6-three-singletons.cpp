// Independent weird-only replay. Exact 128-bit linear quotient, no q-factor sieve.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using U=uint64_t; using W=__uint128_t;
constexpr U PT=20'000'000, DEFAULT_M=10'000'000, MAX_M=100'000'000;

std::string str(W n){
    if(!n)return "0";
    std::string s;
    for(;n;n/=10)s.push_back('0'+(n%10));
    std::reverse(s.begin(),s.end());
    return s;
}
U pow_mod(U a,U b,U p){
    U c=1;
    for(;b;b>>=1,a=W(a)*a%p)if(b&1)c=W(c)*a%p;
    return c;
}
bool prime64(U p){
    if(p<2)return false;
    for(U r:{2,3,5,7,11,13,17,19,23,29,31,37})if(p%r==0)return p==r;
    U d=p-1;
    int v=0;
    while(!(d&1)){d>>=1;++v;}
    for(U r:{2ULL,325ULL,9375ULL,28178ULL,450775ULL,9780504ULL,1795265022ULL}){
        r%=p;
        if(!r)continue;
        U x=pow_mod(r,d,p);
        if(x==1||x==p-1)continue;
        int j=1;
        for(;j<v;++j){x=W(x)*x%p;if(x==p-1)break;}
        if(j==v)return false;
    }
    return true;
}
struct Count {
    U odd=0,five_free=0,deficient=0,core_gcd=0,p_positions=0,p_fresh=0,cpositive=0,p_gcd=0;
    U p_table=0,wide=0,direct=0,q_positions=0,quotients=0,open=0,hits=0,p_max=0;
};
int main(int argc,char** argv){
    const U lo=argc>1?std::stoull(argv[1]):1,hi=argc>2?std::stoull(argv[2]):DEFAULT_M;
    assert(1<=lo&&lo<=hi&&hi<=MAX_M);
    std::vector<uint32_t> spf(hi/2+1,0);
    for(U p=3;p*p<=hi;p+=2)if(!spf[p/2])
        for(U n=p*p;n<=hi;n+=2*p)if(!spf[n/2])spf[n/2]=p;
    std::vector<bool> composite(PT/2+1,false);
    for(U p=3;p*p<=PT;p+=2)if(!composite[p/2])
        for(U n=p*p;n<=PT;n+=2*p)composite[n/2]=true;
    std::vector<uint32_t> primes;
    for(U p=3;p<=PT;p+=2)if(p!=5&&!composite[p/2])primes.push_back(p);
    Count n;
    for(U m=(lo|1);m<=hi;m+=2){
        ++n.odd;
        if(m%5==0)continue;
        ++n.five_free;
        U rem=m;
        W ss=1;
        while(rem>1){
            U p=spf[rem/2]?spf[rem/2]:rem;
            W term=1,z=1;
            do{rem/=p;z*=p;term+=z;z*=p;term+=z;}while(rem%p==0);
            ss*=term;
        }
        const U M=m*m;
        if(ss>=W(2)*M)continue;
        ++n.deficient;
        const U s=ss,d=2*M-s;
        if(6%std::gcd(s,2*M))continue;
        ++n.core_gcd;
        auto pvalid=[&](U p){return W(s)*(p+1)*(p+1)*(p+1)>W(2)*M*p*p*p;};
        if(pvalid(PT+1)){
            ++n.p_table;
            std::cout<<"OPEN p_table "<<m<<'\n';
        }
        for(U p:primes){
            if(!pvalid(p))break;
            ++n.p_positions;
            if(m%p==0)continue;
            ++n.p_fresh;
            n.p_max=std::max(n.p_max,p);
            if(W(d)*p<=s)continue;  // would give nondeficient proper m^2 p
            ++n.cpositive;
            const W A=W(s)*(p+1), cw=W(d)*p-s;
            assert(cw<W(4)*s&&cw==U(cw));
            const U c=cw,g=std::gcd(U(A%c),c);
            if(6%g)continue;
            ++n.p_gcd;
            const W qlo=std::max(W(p+1),A/c+1);
            auto qvalid=[&](U q){return W(c)*q*q+6<A*(2*q+1);};
            if(qlo>PT||qvalid(PT+1)){
                ++n.wide;
                std::cout<<"WIDE "<<m<<' '<<p<<'\n';
                continue;
            }
            if(!qvalid(U(qlo)))continue;
            ++n.direct;
            U a=qlo,b=PT+1; // a allowed, b excluded, both are right of the pole
            while(b-a>1){
                U t=a+(b-a)/2;
                if(qvalid(t))a=t;else b=t;
            }
            auto it=std::lower_bound(primes.begin(),primes.end(),qlo);
            for(;it!=primes.end()&&*it<=a;++it){
                ++n.q_positions;
                const U q=*it;
                if(m%q==0)continue;
                const W num=A*(q+1)-6, den=W(c)*q-A;
                assert(den>0&&num>den*q);
                if(num%den)continue;
                ++n.quotients;
                const W rw=num/den;
                if(rw%2==0||rw%5==0||W(m)%rw==0)continue;
                if(rw!=U(rw)){
                    ++n.open;
                    std::cout<<"OPEN r_prime "<<m<<' '<<p<<' '<<q<<' '<<str(rw)<<'\n';
                    continue;
                }
                const U r=rw;
                if(!prime64(r))continue;
                ++n.hits;
                std::cout<<"HIT "<<m<<' '<<p<<' '<<q<<' '<<r<<'\n';
            }
        }
    }
    std::cout<<"SUMMARY "<<lo<<' '<<hi
        <<" odd="<<n.odd<<" five_free="<<n.five_free<<" deficient="<<n.deficient<<" core_gcd="<<n.core_gcd
        <<" p_positions="<<n.p_positions<<" p_fresh="<<n.p_fresh<<" cpositive="<<n.cpositive
        <<" p_gcd="<<n.p_gcd<<" p_max="<<n.p_max<<" direct_windows="<<n.direct
        <<" q_positions="<<n.q_positions<<" integral_quotients="<<n.quotients
        <<" wide="<<n.wide<<" p_table="<<n.p_table<<" open_r="<<n.open<<" hits="<<n.hits<<'\n';
    return n.p_table||n.open||n.hits;
}

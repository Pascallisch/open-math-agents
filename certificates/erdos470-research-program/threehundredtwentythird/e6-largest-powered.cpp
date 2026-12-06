// Test N=m^2 p q r^a, p<q<r, odd a>=3. Use the bounded terminal inverse.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using U=uint64_t; using W=__uint128_t;
constexpr U PT=20'000'000,MAX=100'000'000;
W gcdw(W u,W v){for(;v;){W z=u%v;u=v;v=z;}return u;}
U root(W z){
    U l=0,h=1;
    while(W(h)*h<=z){assert(h<(U(1)<<63));h*=2;}
    while(h-l>1){U m=l+(h-l)/2;if(W(m)*m<=z)l=m;else h=m;}
    return l;
}
int main(int argc,char** argv){
    const U limit=argc>1?std::stoull(argv[1]):10'000'000;
    assert(limit<=MAX&&limit>0);
    std::vector<uint32_t> spf(limit/2+1);
    for(U p=3;p*p<=limit;p+=2)if(!spf[p/2])
        for(U n=p*p;n<=limit;n+=2*p)if(!spf[n/2])spf[n/2]=p;
    std::vector<bool> comp(PT/2+1);
    for(U p=3;p*p<=PT;p+=2)if(!comp[p/2])
        for(U n=p*p;n<=PT;n+=2*p)comp[n/2]=true;
    std::vector<uint32_t> primes;
    for(U p=3;p<=PT;p+=2)if(p!=5&&!comp[p/2])primes.push_back(p);
    U cores=0,first=0,gcdfits=0,windows=0,qtests=0,wide=0,wide_odd=0,chosen=0,popen=0,qopen=0,hits=0;
    for(U m=1;m<=limit;m+=2){
        if(m%5==0)continue;
        const U M=m*m;
        U x=m;
        W S0=1;
        while(x>1){
            const U p=spf[x/2]?spf[x/2]:x;
            W t=1,s=1;
            do{x/=p;t*=p;s+=t;t*=p;s+=t;}while(x%p==0);
            S0*=s;
        }
        if(S0>=W(2)*M||6%std::gcd(U(S0),2*M))continue;
        ++cores;
        auto pgate=[&](U p){return S0*(p+1)*(p+4)>W(2)*M*p*(p+2);};
        if(pgate(PT+1)){++popen;std::cout<<"OPEN p_table "<<m<<'\n';}
        for(U p:primes){
            if(!pgate(p))break;
            if(m%p==0)continue;
            ++first;
            const W B=W(M)*p,S=S0*(p+1),B2=2*B;
            if(B2<=S)continue;
            const W d=B2-S,g=gcdw(B2,S);
            if(6%g)continue;
            ++gcdfits;
            const U rm=root((S+5)/g);
            if(rm<p+4)continue;  // r>=p+4
            const W low=std::max(W(p+2),S/d+1);
            const U hi=std::min(W(rm-2),(2*S-1)/d);
            if(low>hi)continue;
            const U lo=low;
            auto qgate=[&](U q) {return g*(W(q)*q+5*W(q)+7)+S<=d*q+6;};
            const W center=(d>5*g?(d-5*g)/(2*g):0);
            const U mid=std::clamp(center,W(lo),W(hi));
            if(!qgate(mid))continue;
            U l=lo,h=mid;
            while(l<h){U t=l+(h-l)/2;if(qgate(t))h=t;else l=t+1;}
            const U left=l;
            l=mid;h=hi;
            while(l<h){U t=l+(h-l+1)/2;if(qgate(t))l=t;else h=t-1;}
            const U right=l;
            if(right>1'000'000'000){
                ++qopen;
                std::cout<<"OPEN q_table "<<m<<' '<<p<<' '<<left<<' '<<right<<'\n';
                continue;
            }
            ++windows;
            auto test=[&](U q){
                ++qtests;
                if(m%q==0||q%5==0)return;
                const W D=d*q-S,Bq2=B2*q;
                assert(D>0&&D<S);
                const W rw=Bq2/D,j=Bq2%D;
                if(rw<=q||rw>rm||rw%2==0||rw%5==0||!j||W(m)%rw==0)return;
                const U r=rw;
                if(g*(W(r)*r+r+1)>D+6||(D+6)%j)return;
                ++chosen;
                W z=(D+6)/j;
                U digits=0;
                while(z&&z%r==1){++digits;z/=r;}
                if(z||digits<3||digits%2==0)return;
                // Even composite q or r is retained for independent primality.
                ++hits;
                std::cout<<"HIT_OR_CONTROL "<<m<<' '<<p<<' '<<q<<' '<<r<<' '<<digits<<'\n';
            };
            if(right>PT){
                ++wide;
                const U prior=qtests;
                for(U q=left|1;q<=right;q+=2)test(q);
                wide_odd+=qtests-prior;
                std::cout<<"WIDE_DONE "<<m<<' '<<p<<' '<<(left|1)<<' '<<right<<' '<<qtests-prior<<'\n';
            }else{
                for(auto it=std::lower_bound(primes.begin(),primes.end(),left);
                    it!=primes.end()&&*it<=right;++it)test(*it);
            }
        }
    }
    std::cout<<"SUMMARY "<<limit<<" core_gcd="<<cores<<" first_primes="<<first<<" prefix_gcd="<<gcdfits
             <<" windows="<<windows<<" q_tests="<<qtests<<" wide_windows="<<wide<<" wide_odd="<<wide_odd<<" exact_quotients="<<chosen
             <<" p_open="<<popen<<" q_open="<<qopen<<" hits_or_controls="<<hits<<'\n';
    return popen||qopen||hits;
}

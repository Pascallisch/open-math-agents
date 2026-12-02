// Build with g++ -O3 -std=c++17 check.cpp -o check
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using U64 = std::uint64_t;
using U32 = std::uint32_t;
using U128 = unsigned __int128;
using Seed = std::pair<U64, U64>;
constexpr U64 lower_seed = 2000001, upper_seed = 40000000;

std::vector<U32> primes_through(U64 high) {
    std::vector<bool> composite(high/2+1);
    for (U64 p=3; p*p<=high; p+=2) {
        if (composite[p/2]) continue;
        for (U64 k=p*p; k<=high; k+=2*p) composite[k/2]=true;
    }
    std::vector<U32> primes;
    for (U64 p=3; p<=high; p+=2)
        if (!composite[p/2]) primes.push_back(static_cast<U32>(p));
    return primes;
}

bool eligible(U64 m, U64 s) {
    return s<2*m && s>=120*(2*m-s) && std::gcd(m,s)==1;
}

std::vector<Seed> additive_seeds() {
    // sigma(m) <= m*(1+log(m)) < 2^32 in this range.
    std::vector<U32> sums(upper_seed/2+1,1);
    for (U64 d=3; d<=upper_seed; d+=2)
        for (U64 m=d; m<=upper_seed; m+=2*d) sums[m/2]+=d;
    std::vector<Seed> result;
    for (U64 m=lower_seed; m<=upper_seed; m+=2)
        if (eligible(m,sums[m/2])) result.emplace_back(m,sums[m/2]);
    return result;
}

std::vector<Seed> multiplicative_seeds() {
    const auto primes=primes_through(6325);
    std::vector<Seed> result;
    for (U64 start=lower_seed; start<=upper_seed; start+=200000) {
        U64 stop=std::min(upper_seed,start+199999);
        U64 length=(stop-start)/2+1;
        std::vector<U64> remainder(length), sigma(length,1);
        for (U64 i=0; i<length; ++i) remainder[i]=start+2*i;
        for (U64 p:primes) {
            if (p*p>stop) break;
            U64 first=(start+p-1)/p*p;
            if (first%2==0) first+=p;
            for (U64 k=first; k<=stop; k+=2*p) {
                U64 i=(k-start)/2, block=1;
                do {
                    remainder[i]/=p;
                    block=block*p+1;
                } while (remainder[i]%p==0);
                sigma[i]*=block;
            }
        }
        for (U64 i=0; i<length; ++i) {
            U64 m=start+2*i;
            if (remainder[i]>1) sigma[i]*=remainder[i]+1;
            if (eligible(m,sigma[i])) result.emplace_back(m,sigma[i]);
        }
    }
    return result;
}

struct Window { U64 m,s,low,high; };

void add_window(std::vector<Window>& jobs,U64 m,U64 s,U64 last) {
    U64 d=2*m-s;
    U64 low=std::max(last,s/d)+1;
    // For q>p to satisfy the exact equation, S*(2p+1)-D*p^2>2.
    auto allowed=[&](U64 p) { return U128(s)*(2*p+1)>U128(d)*p*p+2; };
    if (!allowed(low)) return;
    U64 a=low,b=2*(s/d+1)+2;
    assert(!allowed(b));
    while (a+1<b) {
        U64 mid=a+(b-a)/2;
        if (allowed(mid)) a=mid; else b=mid;
    }
    jobs.push_back({m,s,low,a});
}

int main(int argc,char** argv) {
#ifdef NDEBUG
    throw std::runtime_error("Enable assertions");
#endif
    auto seeds=additive_seeds();
    assert(seeds==multiplicative_seeds() && seeds.size()==72);
    if (argc==2 && std::string(argv[1])=="--seeds") {
        for (auto [m,s]:seeds) std::cout<<m<<' '<<s<<'\n';
        return 0;
    }
    if (argc!=1) return 2;
    U64 largest_first=0;
    for (auto [m,s]:seeds) largest_first=std::max(largest_first,(6*m-1)/(2*m-s));
    auto first_primes=primes_through(largest_first);
    std::vector<Window> jobs;
    U64 first_count=0,singles=0;
    for (auto [m,s]:seeds) {
        U64 d=2*m-s;
        if ((s-2)%d==0) ++singles;
        add_window(jobs,m,s,1);
        for (auto it=std::upper_bound(first_primes.begin(),first_primes.end(),s/d); it!=first_primes.end(); ++it) {
            U64 p=*it;
            if (U128(s)*(p+1)*(p+1)*(p+1)<=U128(2*m)*p*p*p) break;
            if (m%p==0 || s%p==0 || std::gcd(p+1,m)!=1) continue;
            ++first_count;
            add_window(jobs,m*p,s*(p+1),p);
        }
    }
    U64 highest=0;
    for (const auto& job:jobs) highest=std::max(highest,job.high);
    assert(highest<UINT32_MAX);
    const auto primes=primes_through(highest);
    U64 checked=0,answers=0,coordinates=0;
    for (auto [m,s,lo,hi]:jobs) {
        coordinates+=hi-lo+1;
        const U64 d=2*m-s;
        assert(U128(d)*hi<=UINT64_MAX);
        auto stop=std::upper_bound(primes.begin(),primes.end(),hi);
        for (auto it=std::lower_bound(primes.begin(),stop,lo); it!=stop; ++it) {
            U64 p=*it,denom=d*p-s;
            U128 num=U128(s)*(p+1)-2;
            ++checked;
            if (num%denom==0) {
                ++answers;
                std::cout<<"integral final factor at seed-prefix "<<m<<" and p="<<p<<'\n';
            }
        }
    }
    std::cout<<"seeds "<<seeds.size()<<" first-prime extensions "<<first_count<<" windows "<<jobs.size()
             <<"\ninteger first coordinates "<<coordinates<<" prime coordinates "<<checked<<" largest upper endpoint "<<highest
             <<"\nintegral singleton completions "<<singles<<" integral pair completions with prime first coordinate "<<answers<<'\n';
    assert(singles==0 && answers==0);
}

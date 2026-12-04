#include <gmpxx.h>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

using Integer = mpz_class;
struct Tally { unsigned long tested=0, eligible=0, large=0, hit=0; };

void accept(const Integer& h, const Integer& sigma, const Integer& excess,
            const Integer& middle, const Integer& first, const Integer& last,
            unsigned long lower, unsigned long upper, Tally& tally) {
    if (first<=lower || first>=upper || first>=middle || last<=middle) return;
    if (sigma*(first+1)*(last+1)-2*h*first*last!=excess)
        throw std::runtime_error("divisor equation failed");
    ++tally.hit;
    std::cout<<"pair "<<first<<" "<<middle<<" "<<last<<std::endl;
}

void inspect(const Integer& h,const Integer& sigma,const Integer& excess,
             const Integer& middle,unsigned long lower,unsigned long upper,Tally& tally) {
    ++tally.tested;
    Integer delta=2*h-sigma, common;
    if(delta<=0)throw std::runtime_error("nondeficient input");
    mpz_gcd(common.get_mpz_t(),sigma.get_mpz_t(),delta.get_mpz_t());
    if(excess%common!=0)return;
    ++tally.eligible;
    Integer period=delta/common, unit=sigma/common, inverse;
    if(!mpz_invert(inverse.get_mpz_t(),unit.get_mpz_t(),period.get_mpz_t()))
        throw std::runtime_error("bad inverse");
    Integer total=((excess/common)*inverse)%period;
    if(total>1) {
        Integer product=(sigma*total-excess)/delta, sum=total-1;
        Integer discriminant=sum*sum-4*product;
        if(product>0 && discriminant>0) {
            Integer root, rem;
            mpz_sqrtrem(root.get_mpz_t(),rem.get_mpz_t(),discriminant.get_mpz_t());
            if(rem==0 && (sum+root)%2==0)
                accept(h,sigma,excess,middle,(sum-root)/2,(sum+root)/2,lower,upper,tally);
        }
    }
    // For total >= period, last >= period - upper - 1. The candidate
    // first is uniquely determined provided its positive remainder is < delta.
    if(period<=upper+1 || delta*(period-upper-1)<=sigma*(upper+1))
        throw std::runtime_error("large-total inequality failed");
    Integer first=sigma/delta+1;
    if(first<=lower || first>=upper || first>=middle)return;
    Integer numerator=sigma*(first+1)-excess, denominator=delta*first-sigma;
    if(numerator<=0 || numerator%denominator!=0)return;
    Integer last=numerator/denominator;
    if(first+last+1>=period) {
        ++tally.large;
        accept(h,sigma,excess,middle,first,last,lower,upper,tally);
    }
}

int main() {
    Tally small,large;
    inspect(7203,11204,14358,7,3,6,small);
    inspect(2999,4998,27970,7,3,6,large);
    if(small.hit!=1 || large.hit!=1 || large.large!=1)return 2;
    const unsigned long low=1205258, limit=250669916, block=250000;
    const Integer H("146952546135759"), S("293904846080000");
    std::vector<unsigned long> small_primes;
    for(unsigned long n=2;n*n<=limit;++n) {
        bool prime=true;
        for(auto q:small_primes) { if(q*q>n)break; if(n%q==0){prime=false;break;} }
        if(prime)small_primes.push_back(n);
    }
    Tally counts[5];
    for(unsigned long start=low;start<=limit;start+=block) {
        unsigned long end=std::min(limit+1,start+block);
        std::vector<bool> valid(end-start,true);
        for(auto q:small_primes)
            for(unsigned long i=std::max(q*q,((start+q-1)/q)*q);i<end;i+=q)valid[i-start]=false;
        for(unsigned long p=start;p<end;++p)if(valid[p-start]) {
            Integer power=p, local_sum=p+1;
            for(unsigned b=2;b<=4;++b) {
                power*=p;local_sum+=power;
                inspect(H*power,S*local_sum,2,p,1205257,3600000,counts[b]);
                if(counts[b].hit) {
                    std::ofstream("ALERT-sum.txt")<<p<<" "<<b<<std::endl;return 3;
                }
            }
        }
    }
    for(unsigned b=2;b<=4;++b)
        std::cout<<"b "<<b<<" primes "<<counts[b].tested<<" eligible "<<counts[b].eligible
                 <<" large_integral "<<counts[b].large<<" hits "<<counts[b].hit<<std::endl;
}

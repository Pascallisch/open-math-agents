// Check all prime-power extensions of each admissible cofactor up to the given bound.
// Integer bounds are valid for 1 <= lo <= hi <= 1,000,000,000.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using Integer = std::int64_t;
struct Extension { Integer prime; unsigned exponent; };
std::vector<int> trial_primes;

bool prime(Integer n) {
    if (n < 2) return false;
    for (Integer p : trial_primes) {
        if (p*p > n) break;
        if (n%p == 0) return n == p;
    }
    return true;
}

bool admissible(Integer n) {
    for (int p : {2,3,5,7,11,29}) if (n%p==0) return false;
    return n%(13*17)!=0;
}

std::vector<Extension> extensions(Integer h, Integer s, int target, bool check_menu) {
    std::vector<Extension> solutions;
    const Integer d = 5*h-4*s;
    if (d <= 0) return solutions;
    if (d == target) {
        // The only relevant case is d=target=1: p=5h; the only prime
        // choice is 5 at h=1, forbidden in both actual searches.
        assert(target==1 && check_menu);
        return solutions;
    }
    const Integer budget = d-target;
    assert(budget > 0);
    const Integer lo = std::max<Integer>(check_menu ? 13 : 3,(4*s+target+d-1)/d);
    const Integer hi = (5*h-1)/d;
    for (Integer p=lo+(lo%2==0); p<=hi; p+=2) {
        if (h%p==0) continue;
        if (check_menu && (!admissible(p) || (p==13 && h%17==0) || (p==17 && h%13==0))) continue;
        const Integer rem = 5*h-d*p;
        if (budget%rem) continue;
        Integer series = budget/rem;
        unsigned exponent=1;
        // 1+p+...+p^(a-1) reduces to 1 after exactly a-1 inversions.
        while (series>1 && (series-1)%p==0) {
            series=(series-1)/p;
            ++exponent;
        }
        if (series==1 && prime(p)) solutions.push_back({p,exponent});
    }
    return solutions;
}

void control(Integer h,Integer s,int target,Integer p,unsigned a) {
    auto result=extensions(h,s,target,false);
    assert(std::any_of(result.begin(),result.end(),[&](auto e){return e.prime==p && e.exponent==a;}));
}

int main(int argc, char** argv) {
    if (argc!=3) return 2;
    Integer lo=std::stoll(argv[1]),hi=std::stoll(argv[2]);
    if (lo<1 || hi<lo || hi>1000000000) return 2;
    for (int n=2;n<=70711;++n) if (prime(n)) trial_primes.push_back(n);
    control(7,8,1,11,1);                // H=77
    control(77,96,-5,379,1);            // Q=29183
    control(619,620,-5,5,3);             // Q=77375
    constexpr int block=1<<18;
    std::uint64_t accepted=0,checksum=0,odd=0,solutions=0;
    for (Integer first=lo+(lo%2==0);first<=hi;first+=2*block) {
        int length=static_cast<int>(std::min<Integer>(block,(hi-first)/2+1));
        Integer last=first+2*(length-1);
        std::vector<std::uint32_t> rem(length);
        std::vector<Integer> sig(length,1);
        for (int i=0;i<length;++i) rem[i]=first+2*i;
        for (Integer p:trial_primes) {
            if (p*p>last) break;
            if (p==2 || p==3 || p==5 || p==7 || p==11 || p==29) continue;
            Integer multiple=(first+p-1)/p;
            if (multiple%2==0) ++multiple;
            for (Integer j=(multiple*p-first)/2;j<length;j+=p) {
                Integer geom=1;
                do { rem[j]/=p;geom=geom*p+1; } while(rem[j]%p==0);
                sig[j]*=geom;
            }
        }
        for (int i=0;i<length;++i) {
            Integer h=first+2*i;
            ++odd;
            if (!admissible(h)) continue;
            ++accepted;
            Integer s=sig[i]*(rem[i]==1 ? 1 : 1+Integer(rem[i]));
            checksum+=s;
            for (int target: {1,-5}) {
                for (auto e:extensions(h,s,target,true)) {
                    std::cout<<"HIT "<<h<<" "<<s<<" "<<target<<" "<<e.prime<<" "<<e.exponent<<std::endl;
                    ++solutions;
                }
            }
        }
    }
    std::cout<<"range "<<lo<<" "<<hi<<" odd "<<odd<<" admissible "<<accepted
             <<" sigma_sum "<<checksum<<" extensions "<<solutions<<std::endl;
}

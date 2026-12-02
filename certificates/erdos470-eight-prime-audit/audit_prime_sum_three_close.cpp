#include <array>
#include <gmpxx.h>
#include <cstdint>
#include <iostream>
#include <vector>

using cpp_int=mpz_class;
using std::uint64_t;

int main() {
    constexpr uint64_t m = 815634435, sigma = 2*m-6;
    constexpr uint64_t first = 2*m+17, last = 3ULL*991200103-1-m;
    // Direct sieve of all odd potential last primes on a single interval.
    constexpr uint64_t lo = first-2, hi = last+8;
    std::vector<bool> prime((hi-lo)/2+1,true);
    for (uint64_t p=3;p*p<=hi;p+=2) {
        bool is_prime=true;
        for (uint64_t q=3;q*q<=p;q+=2) {
            if (p%q==0) {is_prime=false;break;}
        }
        if (!is_prime) continue;
        uint64_t multiple=lo+(p-lo%p)%p;
        if (multiple%2==0) multiple+=p;
        for (uint64_t k=multiple;k<=hi;k+=2*p) prime[(k-lo)/2]=false;
    }
    uint64_t clusters=0, tests=0, integral=0;
    for (uint64_t residue:{3,27}) {
        for (uint64_t a=first+(36+residue-first%36)%36; a<=last; a+=36) {
            std::vector<uint64_t> values;
            for (uint64_t p:{a-2,a+2,a+4,a+8}) if (prime[(p-lo)/2]) values.push_back(p);
            for (auto z:values) for (auto t:values) for (auto w:values) {
                if (!(z<t && t<w)) continue;
                ++clusters;
                cpp_int n=cpp_int(m)*z*t*w;
                cpp_int s=cpp_int(sigma)*(z+1)*(t+1)*(w+1);
                cpp_int d=2*n-s;
                if (d<=0) return 2;
                for (uint64_t sum:{a+1,a+3,a+5}) {
                    ++tests;
                    cpp_int numerator=s*(sum+1)-a-m;
                    cpp_int p=numerator/d;
                    if (p*d!=numerator) continue;
                    ++integral;
                    cpp_int discriminant=cpp_int(sum)*sum-4*p;
                    if (discriminant>=0) {
                        cpp_int root=sqrt(discriminant);
                        if (root*root==discriminant) return 3;
                    }
                }
            }
        }
    }
    std::cout<<"clusters "<<clusters<<" product equations "<<tests<<" integral "<<integral<<"\n";
}

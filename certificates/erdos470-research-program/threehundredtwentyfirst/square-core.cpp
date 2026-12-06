#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using u64 = uint64_t;
using u128 = __uint128_t;
constexpr u64 B = 200000000000000;
constexpr u64 XMAX = 10801234;
constexpr u128 L = (u128)100000000000000ULL * 100000000000000ULL;

int main() {
    assert((u128)12 * XMAX * XMAX <= (u128)7 * B);
    assert((u128)12 * (XMAX+1) * (XMAX+1) > (u128)7 * B);
    std::vector<uint32_t> spf(XMAX + 1, 0);
    for (u64 p = 3; p * p <= XMAX; p += 2) if (spf[p] == 0)
        for (u64 n=p*p; n<=XMAX; n+=2*p) if (!spf[n]) spf[n]=p;
    u64 cores=0, eligible=0, integral=0, bases=0, powers=0, high=0;
    for (u64 x=1; x<=XMAX; x+=2) {
        ++cores;
        const u64 A=x*x;
        u64 s=1, y=x;
        while (y>1) {
            const u64 t=spf[y] ? spf[y] : y;
            u64 z=1, g=1;
            do { y/=t; z*=t; g+=z; z*=t; g+=z; } while (y%t==0);
            s*=g;
        }
        if (s>B || s>=2*A) continue;
        ++eligible;
        const u64 d=2*A-s;
        if ((2*A-1)%d) continue;
        const u64 p=(2*A-1)/d;
        if (p<7 || (p%8!=1 && p%8!=7) || x%p==0) continue;
        ++integral;
        bool prime=true;
        for (u64 t=3; t<=p/t; t+=2) if (p%t==0) { prime=false; break; }
        if (!prime) continue;
        ++bases;
        assert((u128)p*s==(u128)2*A*(p-1)+1);
        for (u64 q=1; q<=B-2;) {
            assert((q% (p-1))==1);
            if (q>=s && (q-s)/(p-1)>=2) {
                assert((q-s)%(p-1)==0);
                const u64 k=(q-s)/(p-1);
                if (k<=B-q) {
                    ++powers;
                    if ((u128)A*q>=L) {
                        ++high;
                        std::cout << "HIT " << x << ' ' << p << ' ' << q << ' ' << k << '\n';
                    }
                }
            }
            if (q>(B-2)/p) break;
            q*=p;
        }
    }
    std::cout << "odd_square_cores=" << cores << " eligible=" << eligible
              << " integral_fresh_bases=" << integral << " prime_bases=" << bases
              << " positive_ancestor_excess_powers=" << powers << " high=" << high << '\n';
    assert(cores==(XMAX+1)/2);
    return high!=0;
}

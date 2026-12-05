// Enumerate prime pairs whose rounded upper abundance index exceeds two by at
// most the proved uniform width. Every final comparison uses exact integers.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using Wide = __int128_t;
constexpr Wide scale = Wide(1) << 70;
constexpr int low_prime = 524309, high_prime = 1719019, small_limit = 803537;
constexpr int width = 49167;
Wide decimal(const std::string &text) {
    Wide n=0;
    for (char c:text) {
        if (c<'0'||c>'9') throw std::runtime_error("invalid decimal");
        n=10*n+(c-'0');
    }
    return n;
}
int main(int argc, char **argv) {
    if (argc!=3) return 2;
    std::ifstream core(argv[1]);
    std::ofstream survivors(argv[2]);
    if (!core || !survivors) return 2;
    std::vector<bool> prime(high_prime+1,true);
    prime[0]=prime[1]=false;
    for (int r=2;r*r<=high_prime;++r)
        if (prime[r]) for (int m=r*r;m<=high_prime;m+=r) prime[m]=false;
    std::vector<int> previous(high_prime+1), small;
    for (int n=2;n<=high_prime;++n) {
        previous[n]=prime[n]?n:previous[n-1];
        if (n>=low_prime && n<small_limit && prime[n]) small.push_back(n);
    }
    std::string text;
    int e[5];
    unsigned long long rows=0,hits=0;
    while (core>>text>>e[0]>>e[1]>>e[2]>>e[3]>>e[4]) {
        const Wide ceiling=decimal(text);
        if (ceiling<=0 || ceiling>=2*scale) return 3;
        for (int p:small) for (int i=1;i<=2;++i) {
            const int up=p+(i==1), vp=p-(i==2);
            const Wide left=ceiling*up, right=2*scale*vp, slope=right-left;
            if (slope<=0) return 4;
            for (int j=1;j<=2;++j) {
                const Wide intercept=j==1?left:right;
                if (intercept<=slope*(p+1)) continue;
                // Floating point supplies a guess. The loops enforce the exact
                // strict inequality and clipping even if that guess is inaccurate.
                int q=std::min(high_prime,int(double(intercept)/double(slope)));
                while (q<high_prime && slope*(q+1)<intercept) ++q;
                while (q>p && slope*q>=intercept) --q;
                for (q=previous[q];q>p;q=previous[q-1]) {
                    const Wide gap=intercept-slope*q;
                    if (gap<=0) return 5;
                    if (gap>Wide(width)*vp*(q-(j==2))) break;
                    for (int exponent:e) survivors<<exponent<<' ';
                    survivors<<p<<' '<<q<<' '<<i<<' '<<j<<'\n';
                    ++hits;
                }
            }
        }
        ++rows;
    }
    if (!core.eof()||!survivors) return 6;
    std::cout<<"cells "<<rows<<" smaller primes "<<small.size()<<" retained "<<hits<<'\n';
}

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>

using U64 = uint64_t;
using Wide = __uint128_t;
constexpr U64 core = 9018009;
constexpr int all_pairs = (1 << 9) - 1;

int mod_power(int base, int exponent, int modulus) {
    int result = 1;
    while (exponent) {
        if (exponent % 2) result = result * base % modulus;
        base = base * base % modulus;
        exponent /= 2;
    }
    return result;
}

std::vector<int> cubic_logs(int modulus) {
    std::vector<int> logs(modulus);
    logs[0] = -1;
    int root = 0;
    for (int x = 1; x < modulus; ++x) {
        int z = mod_power(x, (modulus - 1)/3, modulus);
        if (z == 1) continue;
        if (!root) root = z;
        logs[x] = (z == root) ? 1 : 2;
    }
    return logs;
}

bool prime_above_sieve(U64 number) {
    constexpr int small[] = {2,3,5,7,11,13,17,19,23,29,31,37};
    for (int divisor : small) if (number%divisor==0) return number==U64(divisor);
    U64 odd=number-1;
    int shifts=0;
    while (odd%2==0) { odd/=2; ++shifts; }
    constexpr U64 witnesses[] = {2,325,9375,28178,450775,9780504,1795265022};
    for (U64 witness : witnesses) {
        U64 base=witness%number, power=odd, value=1;
        if (!base) continue;
        while (power) {
            if (power&1) value=U64(Wide(value)*base%number);
            base=U64(Wide(base)*base%number);
            power/=2;
        }
        if (value==1 || value==number-1) continue;
        bool passed=false;
        for (int i=1; i<shifts; ++i) {
            value=U64(Wide(value)*value%number);
            if (value==number-1) { passed=true; break; }
        }
        if (!passed) return false;
    }
    return true;
}

struct Row {
    int prime;
    int coefficient;
    const std::vector<int>* logs;
};

int main() {
    int eligible, windows, cap;
    U64 scale;
    if (!(std::cin >> eligible >> windows >> scale >> cap)) return 1;
    const U64 sieve_limit=cap<20 ? std::min<U64>(40000000,(cap*(core-1))/(20-cap)+200) : 40000000;
    std::vector<int> index(10000001,-1);
    for (int i=0; i<eligible; ++i) {
        int t;
        std::cin >> t;
        index[t]=i;
    }
    std::vector<char> prime(sieve_limit+1,true);
    prime[0]=prime[1]=false;
    for (U64 t=2; t*t<=sieve_limit; ++t)
        if (prime[t])
            for (U64 x=t*t; x<=sieve_limit; x+=t) prime[x]=false;
    std::vector<U64> first_primes;
    for (U64 t=core+1; t<=2*core && t<=sieve_limit; ++t)
        if (prime[t]) first_primes.push_back(t);
    int masks[3][3][3]={};
    for (int a=0; a<3; ++a)
        for (int b=0; b<3; ++b)
            for (int c=0; c<3; ++c)
                for (int e=0; e<3; ++e)
                    for (int f=0; f<3; ++f)
                        if ((a+b*e+c*f)%3==0) masks[a][b][c] |= 1<<(3*e+f);
    std::map<int,std::vector<int>> characters;
    U64 first_trials=0, integer_placements=0, pair_trials=0, survivors=0;
    U64 largest_first=0, largest_second=0, max_width=0;
    U64 planted_first=0, planted_second=0;
    int planted_mask=0;
    for (int window=0; window<windows; ++window) {
        int first,stop,nrows;
        U64 flo,fhi;
        std::cin >> first >> stop >> flo >> fhi >> nrows;
        std::vector<Row> rows;
        for (int i=0; i<nrows; ++i) {
            int l,coefficient;
            std::cin >> l >> coefficient;
            if (!characters.count(l)) characters[l]=cubic_logs(l);
            auto& logs=characters.at(l);
            rows.push_back({l,logs[coefficient],&logs});
        }
        const U64 r_bound=(2*fhi)/scale-1;
        for (U64 r : first_primes) {
            if (r>r_bound) break;
            if (r<index.size() && first<=index[r] && index[r]<stop) continue;
            ++first_trials;
            largest_first=std::max(largest_first,r);
            const Wide lo_den=Wide(scale)*r*r-Wide(flo-scale)*(r+1);
            const U64 hi_den=scale*r-fhi;
            assert(lo_den>0 && hi_den>0);
            U64 lower=U64((Wide(flo)*r*r)/lo_den);
            U64 upper=U64((Wide(fhi)*(r-1))/hi_den);
            lower=std::max(lower,r+1);
            if (upper<lower) continue;
            largest_second=std::max(largest_second,upper);
            integer_placements+=upper-lower+1;
            max_width=std::max(max_width,upper-lower+1);
            for (U64 s=lower|1; s<=upper; s+=2) {
                if (s<index.size() && first<=index[s] && index[s]<stop) continue;
                if (s<=sieve_limit ? !prime[s] : !prime_above_sieve(s)) continue;
                ++pair_trials;
                int live=all_pairs;
                const bool plant=!planted_first;
                int injected=all_pairs;
                for (const auto& row : rows) {
                    int x=(*row.logs)[r%row.prime], y=(*row.logs)[s%row.prime];
                    if (x<0 || y<0) {
                        live=injected=0;
                        break;
                    }
                    live &= masks[row.coefficient][x][y];
                    if (plant) injected &= masks[(6-2*x%3-2*y%3)%3][x][y];
                    if (!live && !plant) break;
                }
                if (plant && injected) {
                    assert(injected & (1<<8));
                    planted_first=r; planted_second=s; planted_mask=injected;
                }
                if (live) {
                    std::cerr << "survivor " << first << ' ' << stop << ' ' << r << ' ' << s << ' ' << live << '\n';
                    ++survivors;
                }
            }
        }
    }
    assert(std::cin && planted_first);
    std::cout << "{\"windows\":" << windows << ",\"first_prime_trials\":" << first_trials
              << ",\"integer_placements\":" << integer_placements << ",\"prime_pairs\":" << pair_trials
              << ",\"largest_first\":" << largest_first << ",\"largest_second\":" << largest_second
              << ",\"maximum_interval_width\":" << max_width << ",\"survivors\":" << survivors
              << ",\"planted\":[" << planted_first << ',' << planted_second << ',' << planted_mask << "]}\n";
}

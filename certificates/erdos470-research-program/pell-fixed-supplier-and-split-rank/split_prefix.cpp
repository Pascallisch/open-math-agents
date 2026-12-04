#include <primesieve.h>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>

int main(int argc,char**argv) {
    using U = std::uint64_t;
    if (argc!=2) return 2;
    const U start=std::stoull(argv[1]);
    if(start!=100000 && start!=10000000) return 2;
    constexpr U stop = 10000000000ULL, scale = 10000000000000000ULL;
    U selected = 0, subtotal = 0, lower = 0, upper = 0;
    primesieve_set_num_threads(1);
    for (U lo=start+1; lo<=stop; lo+=10000000) {
        U hi = std::min(stop, lo+9999999);
        std::size_t size=0;
        auto* ps=static_cast<U*>(primesieve_generate_primes(lo,hi,&size,UINT64_PRIMES));
        if (!ps) throw std::runtime_error("prime enumeration failed");
        subtotal+=size;
        for (std::size_t j=0;j<size;++j) {
            U p=ps[j];
            if (p%5!=1 && p%5!=4) continue;
            ++selected;
            lower+=scale/p;
            upper+=(scale+p-2)/(p-1);
        }
        primesieve_free(ps);
    }
    if (subtotal!=455052511ULL-(start==100000 ? 9592 : 664579)) throw std::runtime_error("prime count mismatch");
    std::cout << "interval " << start << ' ' << stop << "\n"
              << "all " << subtotal << " selected " << selected << "\n"
              << "scale " << scale << " lower " << lower << " upper " << upper << "\n";
}

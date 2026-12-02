#include <gmpxx.h>
#include <cstdint>
#include <iostream>
int main() {
    using Word=unsigned long;
    static_assert(sizeof(Word)>=8);
    mpz_class u, b, K;
    Word x, start, end;
    std::uint64_t rows=0, tested=0, divisors=0, completions=0;
    while (std::cin >> u >> x >> b >> K >> start >> end) {
        if (!x || !start || start>end || end>100000000000000000UL) return 2;
        const Word step=6*x;
        ++rows;
        tested+=(end-start)/step+1;
        for (Word j=start;j<=end;j+=step) {
            if (mpz_fdiv_ui(K.get_mpz_t(),j)!=0) continue;
            ++divisors;
            mpz_class v=(b+j)/x;
            mpz_class z=b+K/j;
            if (!mpz_divisible_ui_p(z.get_mpz_t(),x)) continue;
            mpz_class w=z/x;
            if (v<=u || w<=v || mpz_fdiv_ui(v.get_mpz_t(),6)!=1 || mpz_fdiv_ui(w.get_mpz_t(),6)!=1) continue;
            ++completions;
            std::cout<<"integral completion "<<u<<" "<<v<<" "<<w<<std::endl;
        }
    }
    if (!std::cin.eof()) return 3;
    std::cout<<"prime-u rows "<<rows<<" divisor trials "<<tested<<" divisors "<<divisors<<" integral completions "<<completions<<std::endl;
}

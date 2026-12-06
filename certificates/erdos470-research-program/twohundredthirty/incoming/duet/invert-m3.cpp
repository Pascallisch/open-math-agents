// Independent inversion of the entire signed m=3 output window.
#include <gmpxx.h>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

struct Wheel {
    unsigned mod=1;
    std::vector<char> accept;
    Wheel(std::initializer_list<unsigned> primes) {
        for (unsigned p:primes) mod*=p;
        accept.assign(mod,true);
        for (unsigned p:primes) {
            std::vector<char> squares(p);
            for (unsigned j=0;j<p;++j) squares[j*j%p]=true;
            for (unsigned j=0;j<mod;++j) accept[j]&=squares[(4*j+p-3)%p];
        }
    }
};
struct Entry {
    mpz_class v;
    std::array<unsigned,3> rem;
    unsigned exponent;
};
int main() {
    constexpr unsigned L=50000;
    std::vector<char> prime(L+1,true);
    prime[0]=prime[1]=false;
    for (unsigned p=2;p*p<=L;++p) if (prime[p])
        for (unsigned j=p*p;j<=L;j+=p) prime[j]=false;
    std::vector<unsigned> pp;
    for (unsigned p=314;p<=L;++p) if (prime[p]&&p%6==1) pp.push_back(p);
    const std::array<Wheel,3> wheels={Wheel{5,7,11,13,17},Wheel{19,23,29,31},Wheel{37,41,43}};
    mpz_class cap;
    mpz_ui_pow_ui(cap.get_mpz_t(),10,80);
    std::vector<std::vector<Entry>> pw(pp.size());
    for (unsigned i=0;i<pp.size();++i) {
        mpz_class x=pp[i];
        for (unsigned a=1;x<=cap/pp.front();++a,x*=pp[i]) {
            std::array<unsigned,3> remainders{};
            for (unsigned k=0;k<3;++k) remainders[k]=mpz_fdiv_ui(x.get_mpz_t(),wheels[k].mod);
            pw[i].push_back({x,remainders,a});
        }
    }
    uint64_t tested=0, filtered=0;
    for (unsigned i=0;i<pp.size();++i) {
        for (const Entry &x:pw[i]) {
            const mpz_class limit=cap/x.v;
            for (unsigned j=i+1;j<pp.size() && pp[j]<=limit;++j) {
                for (const Entry &y:pw[j]) {
                    if (y.v>limit) break;
                    ++tested;
                    // A nontrivial geometric sum p²+p+1 for p>=2
                    // is strictly between p² and (p+1)².
                    if ((x.exponent%2)==0 && (y.exponent%2)==0) continue;
                    bool passes=true;
                    for (unsigned k=0;k<3;++k) {
                        const unsigned t=(uint64_t(x.rem[k])*y.rem[k])%wheels[k].mod;
                        if (!wheels[k].accept[t]) { passes=false; break; }
                    }
                    if (!passes) continue;
                    ++filtered;
                    mpz_class disc=4*x.v*y.v-3, root;
                    if (!mpz_perfect_square_p(disc.get_mpz_t())) continue;
                    mpz_sqrt(root.get_mpz_t(),disc.get_mpz_t());
                    if (root<=3 || mpz_even_p(root.get_mpz_t())) continue;
                    const mpz_class b=(root-1)/2;
                    std::cout << b << ' ' << pp[i] << ' ' << x.exponent
                              << ' ' << pp[j] << ' ' << y.exponent << '\n';
                }
            }
        }
    }
    std::cerr << pp.size() << " eligible outputs, " << tested << " products, "
              << filtered << " full discriminant-square tests\n";
    if (pp.size()!=2526 || tested!=523044609) return 3;
}

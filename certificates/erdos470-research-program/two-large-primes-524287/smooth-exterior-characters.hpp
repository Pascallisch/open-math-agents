// Character obstructions for sigma(N)=2N+E at a fixed unitary divisor.
#include <cassert>
#include <map>

struct CharacterBasis {
    std::array<unsigned, 24> pivots{};
    unsigned reduce(unsigned word) const {
        while (word) {
            unsigned head = 31U - __builtin_clz(word);
            if (!pivots[head]) break;
            word ^= pivots[head];
        }
        return word;
    }
    void insert(unsigned word) {
        word = reduce(word);
        if (word) pivots[31U - __builtin_clz(word)] = word;
    }
};

struct ExteriorCharacters {
    static constexpr int targets[4] = {6, 10, 18, 30};
    std::vector<unsigned> moduli, small_moduli;
    std::map<unsigned, std::vector<unsigned char>> legendre;
    std::array<unsigned, 11> prime_words{};
    std::array<unsigned, 1024> subset_words{};
    std::array<CharacterBasis, 1024> bases{};
    std::array<unsigned, 4> forced{}, target_words{};
    std::array<std::vector<unsigned>, 4> excluded_divisors;
    bool use_eight = false;
    unsigned root_active = 0;

    ExteriorCharacters() {
        for (unsigned ell=7; ell<=65521; ell+=2) {
            bool prime = true;
            for (unsigned d=3; d*d<=ell; d+=2) if (ell%d==0) { prime=false; break; }
            if (prime) small_moduli.push_back(ell);
        }
    }
    unsigned word(const Z& input) const {
        unsigned value=0;
        if (use_eight) {
            unsigned u=mpz_fdiv_ui(input.get_mpz_t(),8);
            value=((u>>1)&1) | ((((u>>1)^(u>>2))&1)<<1);
        }
        unsigned i=use_eight?2:0;
        for (auto ell: moduli) {
            const auto& signs=legendre.at(ell);
            value |= unsigned(signs[mpz_fdiv_ui(input.get_mpz_t(),ell)]) << i++;
        }
        return value;
    }
    static bool forced_even(const Z& p, const std::vector<unsigned>& divisors) {
        for (unsigned v: divisors)
            if (mpz_fdiv_ui(p.get_mpz_t(),v)==v-1) return true;
        return false;
    }
    void begin(const Z& fixed_sigma, const std::array<int,10>& es, unsigned active,
               const int *primes) {
        root_active=active|1024;
        use_eight=mpz_divisible_ui_p(fixed_sigma.get_mpz_t(),16);
        moduli.clear();
        for (unsigned ell: small_moduli) {
            if (!mpz_divisible_ui_p(fixed_sigma.get_mpz_t(),ell)) continue;
            moduli.push_back(ell);
            if (!legendre.count(ell)) {
                std::vector<unsigned char> signs(ell,1);
                for (unsigned long u=0;u<ell;++u) signs[u*u%ell]=0;
                legendre.emplace(ell,std::move(signs));
            }
        }
        assert(moduli.size()+2<24);
        for (unsigned i=0;i<10;++i) prime_words[i]=word(Z(primes[i]));
        bases[0]=CharacterBasis{};
        for (unsigned subset=1;subset<1024;++subset) {
            unsigned low=subset & (0U-subset), i=__builtin_ctz(low);
            subset_words[subset]=subset_words[subset^low]^prime_words[i];
            bases[subset]=bases[subset^low];
            bases[subset].insert(prime_words[i]);
        }
        for (unsigned j=0;j<4;++j) {
            int E=targets[j];
            excluded_divisors[j].clear();
            for (unsigned i=0;i<10;++i) if (es[i]) {
                unsigned v=primes[i], e=0, z=E, power=1;
                while (z%v==0) {z/=v;power*=v;++e;}
                if (es[i]>int(e) && mpz_divisible_ui_p(fixed_sigma.get_mpz_t(),power))
                    excluded_divisors[j].push_back(v);
            }
            forced[j]=0;
            for (unsigned i=0;i<10;++i)
                if ((active>>i&1) && forced_even(Z(primes[i]),excluded_divisors[j]))
                    forced[j]|=1U<<i;
            target_words[j]=word(Z(-E/2));
        }
    }
    void begin_smaller_prime(unsigned q) {
        prime_words[10]=word(Z(q));
        for (unsigned j=0;j<4;++j)
            forced[j]=(forced[j]&1023U) | (forced_even(Z(q),excluded_divisors[j])?1024U:0U);
    }
    std::array<uint64_t,2> allowed(const Z& r, unsigned active, unsigned parity,
                                    uint64_t target_mask) const {
        std::array<uint64_t,2> out{};
        unsigned rword=word(r);
        for (unsigned k=0;k<4;++k) {
            uint64_t bit=1ULL<<targets[k];
            if (!(target_mask&bit)) continue;
            if ((forced[k] & ~active & parity)) continue;
            unsigned variable=active & ~forced[k];
            unsigned fixed_parity=parity & ~active;
            unsigned needed=target_words[k] ^ subset_words[fixed_parity&1023];
            if (fixed_parity&1024) needed^=prime_words[10];
            const auto& B=bases[variable&1023];
            bool q_variable=variable&1024;
            for (unsigned b=0;b<2;++b) {
                if (b && forced_even(r,excluded_divisors[k])) continue;
                unsigned value=needed ^ (b?rword:0);
                if (!B.reduce(value) || (q_variable && !B.reduce(value^prime_words[10])))
                    out[b]|=bit;
            }
        }
        return out;
    }
};

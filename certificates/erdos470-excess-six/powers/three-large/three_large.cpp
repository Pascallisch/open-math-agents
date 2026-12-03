// Independently enumerate the small core and first large prime, then fix the power of 3 first.
#define ERDOS470_LIBRARY
#include "../large-bases/by_exponent.cpp"

struct Ratio { Z num, den; };

Ratio bound(const Z& B, const Z& V) {
    if(3*V<4*B) return {3*V,2*B};
    // 3 does not divide B, hence equality is impossible.
    Z xmax=(V-1)/(3*V-4*B), x=9;
    assert(x<=xmax);
    while(x<=xmax/3) x*=3;
    return {(3*x-1)*V,2*x*B};
}

struct Core { Z B,V; U rmax; };

int main() {
#ifdef NDEBUG
    return 2;
#endif
    auto small=primes(97);
    small.erase(small.begin(),std::lower_bound(small.begin(),small.end(),7UL));
    assert(small.size()<32);
    const U end=1UL<<small.size();
    std::vector<Core> cores;
    U largest_r=0;
    for(U mask=1;mask<end;++mask) {
        const auto length=__builtin_popcountl(mask)+3;
        if(length<10) continue;
        Z B=1, V=1;
        std::vector<U> chosen;
        // Exactly one prime in the full cofactor is 2 mod 3. Its residue mod 9
        // is 2 for even length and 5 for odd length, by sigma(m) == 6 mod 9.
        U special=0;
        bool admissible=true;
        for(U j=0;j<small.size();++j) if(mask & (1UL<<j)) {
            U p=small[j];
            if(p%3==2 && (++special>1 || p%9!=(length%2?5UL:2UL))) {admissible=false;break;}
            if(mpz_divisible_ui_p(V.get_mpz_t(),p) ||
               std::gcd(p+1,mpz_fdiv_ui(B.get_mpz_t(),p+1))>1) {admissible=false;break;}
            chosen.push_back(p);B*=p;V*=p+1;
        }
        if(!admissible || 13*V>=18*B) continue;
        if(length==10 && (chosen[0]!=7 ||
           !((chosen[1]==11 && (chosen[2]==19 || chosen[2]==31)) ||
             (chosen[1]==19 && chosen[2]==29 && chosen[3]==31)))) continue;
        auto u=bound(B,V);
        Z gap=2*u.den-u.num;
        assert(gap>0);
        // (1+1/r)^3 <= 1+4/r for r >= 4.
        Z cap=(4*u.num)/gap;
        if(cap<223) continue;
        assert(cap.fits_ulong_p());
        cores.push_back({B,V,cap.get_ui()});
        largest_r=std::max(largest_r,cap.get_ui());
    }
    auto firsts=primes(largest_r);
    Search test(0,0);
    U largest_p=0;
    for(const auto& core:cores) {
        for(auto it=std::lower_bound(firsts.begin(),firsts.end(),223UL);it!=firsts.end() && *it<=core.rmax;++it) {
            U r=*it;
            Z B=core.B*r,V=core.V*(r+1);
            if(V%9==0 || gcd_z(B,V)!=1 || 13*V>=18*B) continue;
            auto u=bound(B,V);
            Z cap=(3*u.num)/(2*u.den-u.num);
            if(cap<=r) continue;
            assert(cap.fits_ulong_p());
            largest_p=std::max(largest_p,cap.get_ui());
            test.rows.push_back({B,V,r,cap.get_ui()});
        }
    }
    test.table=primes(largest_p);
    for(const Row& row:test.rows) test.check(row);
    std::cout<<"cutoff 97 coarse small cores "<<cores.size()<<" coarse extended cores "<<test.rows.size()
             <<" largest penultimate bound "<<largest_p<<"\n";
    std::cout<<"exponent contexts "<<test.exponent_count<<" penultimate prime trials "<<test.prime_trials
             <<" integral terminals "<<test.integral<<"\n";
}

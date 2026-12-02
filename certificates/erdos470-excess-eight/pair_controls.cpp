// Positive constructed equations and independent GMP checks of the pair sieve.
#define main search_entry_point
#include "pair_e8.cpp"
#undef main
#include <random>

Big block(Word p,unsigned e) {
    Big geometric=1;
    for(unsigned i=0;i<e;i++) geometric=geometric*p+1;
    return geometric;
}

int main() {
    unsigned positives=0, rejects=0, checks=0;
    // Construct exact solutions to the two-tail endpoint before imposing the
    // independent requirement that S be the divisor sum of the cofactor m.
    for(Word p:{65537UL,149903UL,989813UL,1000081UL}) {
        for(Word q=p+2;q<p+100;q+=2) {
            for(unsigned a:{1,2,4})for(unsigned b:{1,2,4}) {
                Big A=block(p,a)*block(q,b), B=2*Search::power(Big(p),a)*Search::power(Big(q),b);
                Big g;mpz_gcd(g.get_mpz_t(),A.get_mpz_t(),B.get_mpz_t());
                if(Big(8)%g!=0) continue;
                Big x=A/g, modulus=B/g, inverse;
                assert(mpz_invert(inverse.get_mpz_t(),x.get_mpz_t(),modulus.get_mpz_t()));
                Big S=(inverse*(8/g))%modulus+modulus, m=(A*S-8)/B;
                Big D=2*m-S, T=S*block(p,a), terminal_d=2*m*Search::power(Big(p),a)-T;
                assert(D>0 && terminal_d>8*p && S*A==m*B+8);
                Word floor=Search::as_word((S*Search::scale)/D);
                assert(Search::might_reach_integer(p,a==1,floor,1UL<<62));
                ++positives;
            }
        }
    }
    // Probe a broad spread of near- and far-pole parameters for each exponent,
    // and check every rejected case against the original exact rational ratio.
    std::mt19937_64 rng(47008);
    for(unsigned i=0;i<35000;i++) {
        Word p=(rng()%(1UL<<33))+65536, gap;
        if(i%3==0)gap=1+rng()%1000;
        else gap=1+rng()%(p/2);
        Big D=2*(1+rng()%1000000), S=D*(p-gap)+2*(rng()%(D.get_ui()/2));
        Big m=(S+D)/2;
        Word floor=Search::as_word((S*Search::scale)/D);
        for(unsigned a:{1,2,4,6}) {
            Big pw=Search::power(Big(p),a), T=S*block(p,a), d=2*m*pw-T;
            if(d<=0)continue;
            Big cut=(m-1)/4;
            Word cutoff=cut>(1UL<<62)?(1UL<<62):Search::as_word(cut);
            ++checks;
            if(Search::might_reach_integer(p,a==1,floor,cutoff))continue;
            assert(d>8*p);
            Big numer=2*m*pw, rem=numer%d;
            assert(rem*p>2*d);
            ++rejects;
        }
    }
    assert(positives>500 && rejects>50000);
    std::cout<<"Exact constructed positive endpoints "<<positives
             <<"; GMP interval cross-checks "<<checks<<"; certified rejections "<<rejects<<std::endl;
}

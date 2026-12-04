// Screen for fixed supplier factors on the whole retained index progression.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

using U=std::uint64_t;
constexpr U seed=21339984, field=seed*seed-5;
using Point=std::array<U,2>;
Point multiply(Point a,Point b,U p) {
    U yy=(a[1]*b[1])%p;
    return {(a[0]*b[0]+(field%p)*yy)%p,(a[0]*b[1]+a[1]*b[0])%p};
}
Point power(Point b,U n,U p) {
    Point a{1,0};
    while(n) {
        if(n&1) a=multiply(a,b,p);
        b=multiply(b,b,p);
        n>>=1;
    }
    return a;
}

struct Tree {
    std::vector<U> primes;
    std::vector<mpz_class> nodes;
    mpz_class n,period;
    bool check_enlarged=false;
    std::size_t unit_count=0, frozen_count=0, y_count=0, rejected_count=0;
    void build(std::size_t index,std::size_t lo,std::size_t hi) {
        if(hi-lo==1) {nodes[index]=primes[lo];return;}
        auto mid=(lo+hi)/2;
        build(2*index,lo,mid);
        build(2*index+1,mid,hi);
        nodes[index]=nodes[2*index]*nodes[2*index+1];
    }
    void inspect(U p,U da,U fb) {
        U t=field%p;
        Point eta{(da*da+1)%p,(da*fb)%p};
        if((da*da+p-(t*((fb*fb)%p))%p)%p!=p-2)
            throw std::runtime_error("wrong half-unit");
        mpz_class fld=field,prime=p;
        int chi=mpz_legendre(fld.get_mpz_t(),prime.get_mpz_t());
        U group=p-chi;
        Point point=multiply({seed%p,1},power(eta,mpz_fdiv_ui(n.get_mpz_t(),group),p),p);
        ++unit_count;
        auto X=point[0],Y=point[1];
        if((X*X+p-(t*((Y*Y)%p))%p)%p!=5%p)
            throw std::runtime_error("wrong orbit norm");
        if(check_enlarged) {
            if((X+2)%p==0 || (X+1)%p==0 || (3*X+5)%p==0)
                throw std::runtime_error("unexpected supplier divisor");
            if(Y==0) {++y_count;std::cout<<"input "<<p<<'\n';}
            return;
        }
        if(power(eta,mpz_fdiv_ui(period.get_mpz_t(),group),p)!=Point{1,0}) return;
        ++frozen_count;
        if(Y==0) {++y_count;std::cout<<"fixed y divisor "<<p<<' '<<X<<'\n';}
        const U suppliers[]={X+2,X+1,3*X+5};
        for(unsigned j=0;j<3;++j) if(suppliers[j]%p==0) {
            ++rejected_count;
            std::cout<<"fixed supplier "<<p<<' '<<j<<' '<<X<<' '<<Y<<' '<<eta[0]<<' '<<eta[1]<<std::endl;
        }
    }
    void visit(std::size_t index,std::size_t lo,std::size_t hi,const mpz_class& d,const mpz_class& f) {
        mpz_class da=d%nodes[index],fb=f%nodes[index];
        if(hi-lo==1) {inspect(primes[lo],da.get_ui(),fb.get_ui());return;}
        auto mid=(lo+hi)/2;
        visit(2*index,lo,mid,da,fb);
        visit(2*index+1,mid,hi,da,fb);
    }
};

int main(int argc,char**argv) {
    if(argc<4 || argc>5) return 2;
    const U bound=std::stoull(argv[3]);
    if(bound<100003 || bound>1000000000ULL) return 2;
    auto *in=std::fopen(argv[1],"rb");
    mpz_class d,f;
    if(!in || !mpz_inp_raw(d.get_mpz_t(),in) || !mpz_inp_raw(f.get_mpz_t(),in))
        throw std::runtime_error("half-unit input");
    std::fclose(in);
    if(d*d-field*f*f!=-2) throw std::runtime_error("exact half norm");
    Tree tree;
    tree.check_enlarged=argc==5 && std::string(argv[4])=="enlarged";
    std::ifstream indices(argv[2]);
    if(!(indices>>tree.n>>tree.period)) throw std::runtime_error("indices");
    std::vector<bool> prime(bound+1,true);
    for(U p=2;p*p<=bound;++p) if(prime[p])
        for(U a=p*p;a<=bound;a+=p) prime[a]=false;
    for(U p=(tree.check_enlarged?7:100001);p<=bound;++p) if(prime[p]) tree.primes.push_back(p);
    tree.nodes.resize(4*tree.primes.size()+2);
    tree.build(1,0,tree.primes.size());
    tree.visit(1,0,tree.primes.size(),d,f);
    if(tree.check_enlarged) {
        if(tree.y_count!=8) throw std::runtime_error("incorrect low support");
        std::cout<<"verified primes "<<tree.unit_count<<" supplier exceptions 0"<<"\n";return 0;
    }
    std::cout<<"tested "<<tree.unit_count<<" fixed orbit "<<tree.frozen_count
             <<" fixed y "<<tree.y_count<<" fixed supplier "<<tree.rejected_count<<'\n';
}

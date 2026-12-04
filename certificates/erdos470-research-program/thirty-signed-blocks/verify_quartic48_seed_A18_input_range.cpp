// Independent full-positive-unit and Lucas-trace input coverage up to the sharp A-18 minimum.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
#include <gmpxx.h>
using W=std::uint64_t;
constexpr W u=21339984,t=u*u-5,lo=10000000,B=10000001;
W power(W z,W k,W p) {
    W a=1;
    while(k) {if(k&1) a=a*z%p;z=z*z%p;k>>=1;}
    return a;
}
std::pair<W,W> lucas(W n,W tr,W det,W p) {
    W f=0,g=1,bit=1;
    while(bit<=n/2) bit*=2;
    for(;bit;bit>>=1) {
        const W even=f*((2*g+2*p-tr*f%p)%p)%p;
        const W odd=(g*g%p+p-det*(f*f%p)%p)%p;
        if(n&bit) {f=odd;g=(tr*odd%p+p-det*even%p)%p;}
        else {f=even;g=odd;}
    }
    return {f,g};
}
W scalar_y(W n,W a,W b,W p) {
    auto [f,g]=lucas(n,2*a%p,1,p);
    return (g+f*((u*b%p+p-a)%p))%p;
}
int main(int argc,char** argv) {
    if(argc<2 || argc>3) return 2;
    const W hi=argc==3?std::stoull(argv[2]):32690699;
    if(hi<=lo || hi>100000000) return 2;
    std::FILE* unit=std::fopen(argv[1],"rb");
    mpz_class a,b,n,D,old;
    if(!unit||!mpz_inp_raw(a.get_mpz_t(),unit)||!mpz_inp_raw(b.get_mpz_t(),unit))
        throw std::runtime_error("full exact unit");
    std::fclose(unit);
    if(a*a-t*b*b!=1) throw std::runtime_error("full unit norm");
    std::string tag;
    std::ifstream row("quartic48-seed-A18-row.tsv"),df("quartic48-seed-nine-index.gp");
    if(!(row>>tag>>n)||!(df>>old>>D)) throw std::runtime_error("class");
    D*=309671;
    std::vector<bool> composite(hi+2);
    for(W p=2;p*p<=hi+1;++p) if(!composite[p])
        for(W z=p*p;z<=hi+1;z+=p) composite[z]=true;
    std::vector<unsigned> residual((hi-lo+4)/2,1);
    for(W q=2;q<=(hi+1)/2;++q) if(!composite[q]) {
        W z=q;
        while(z<=B && z<=(hi+1)/q) z*=q;
        if(z<=B || z>hi+1) continue;
        W div=z;
        mpz_class copy;
        if(mpz_divisible_ui_p(D.get_mpz_t(),q)) {
            copy=D;
            while(mpz_divisible_ui_p(copy.get_mpz_t(),q) && div<=(hi+1)/q) {
                mpz_divexact_ui(copy.get_mpz_t(),copy.get_mpz_t(),q);
                div*=q;
            }
            if(mpz_divisible_ui_p(copy.get_mpz_t(),q)) continue;
        }
        for(;div<=hi+1;) {
            W stride=div%2?2*div:div;
            W start=((lo+stride-1)/stride)*stride;
            for(W z=start;z<=hi+1;z+=stride) residual[(z-lo)/2]*=q;
            if(div>(hi+1)/q) break;
            div*=q;
        }
    }
    std::vector<unsigned> primes;
    for(W p=lo+1;p<=hi;++p) if(!composite[p]&&(p%5==1||p%5==4)) primes.push_back(p);
    std::size_t leaves=1,group=192;
    while(leaves*group<primes.size()) leaves*=2;
    std::vector<mpz_class> tree(2*leaves,1);
    for(std::size_t i=0;i<primes.size();++i) tree[leaves+i/group]*=primes[i];
    for(std::size_t i=leaves;i-->1;) tree[i]=tree[2*i]*tree[2*i+1];
    W kept=0,fixed=0,structural=0,small=0;
    auto descend=[&](auto&& self,std::size_t node,const mpz_class& aa,const mpz_class& bb)->void {
        if(node<leaves) {
            for(auto child:{2*node,2*node+1}) if(tree[child]!=1) self(self,child,aa%tree[child],bb%tree[child]);
            return;
        }
        const auto start=(node-leaves)*group;
        for(std::size_t i=start;i<std::min(start+group,primes.size());++i) {
            W p=primes[i],av=mpz_fdiv_ui(aa.get_mpz_t(),p),bv=mpz_fdiv_ui(bb.get_mpz_t(),p);
            W o=power(t%p,(p-1)/2,p)==1?p-1:p+1,k=residual[(o-lo)/2];
            W nn=mpz_fdiv_ui(n.get_mpz_t(),o);
            bool yes=false;
            if(k==1) {++fixed;yes=scalar_y(nn,av,bv,p)==0;}
            else if(k>B) {
                if(composite[k]) throw std::runtime_error("composite large step");
                ++structural;
                const W c=o/k;
                if(c==2) yes=bv!=0;
                else {
                    auto [fc,gc]=lucas(c,2*av%p,1,p);
                    bool constant=(gc+p-av*fc%p)%p==1 && bv*fc%p==0;
                    auto [fn,gn]=lucas(nn,2*av%p,1,p);
                    const W yn=(gn+fn*((u*bv%p+p-av)%p))%p;
                    const W xn=(gn*(u%p)%p+fn*((t%p*bv%p+p-u*av%p)%p))%p;
                    yes=yn==0 || (!constant && lucas(k,2*xn%p,5,p).first==0);
                }
            } else {
                ++small;
                if(k>10000) throw std::runtime_error("unexpected small-step size");
                for(W j=0;j<k&&!yes;++j) yes=scalar_y((nn+j*(o/k))%o,av,bv,p)==0;
            }
            if(yes) {++kept;std::cout<<p<<'\n';}
        }
    };
    descend(descend,1,a%tree[1],b%tree[1]);
    std::cerr<<"split "<<primes.size()<<" fixed "<<fixed<<" large_prime "<<structural
             <<" explicit_cycles "<<small<<" attainable "<<kept<<'\n';
}

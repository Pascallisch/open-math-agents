#include <algorithm>
#include <array>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <vector>
using Z=mpz_class;
using I=uint64_t;
constexpr I M=815634435, S=2*M-6, YHI=S-23;
struct Counts {I pairs=0,sieves=0,ranges=0,products=0,direct=0,hits=0,max_progressions=0;};

std::vector<bool> prime_interval(I lo,I hi) {
    std::vector<bool> primes((hi-lo)/2+1,true);
    for (I p=3;p*p<=hi;p+=2) {
        bool prime=true;
        for(I d=3;d*d<=p;d+=2) if(p%d==0){prime=false;break;}
        if(!prime)continue;
        I start=lo+(p-lo%p)%p;
        if(start%2==0)start+=p;
        for(I n=start;n<=hi;n+=2*p)primes[(n-lo)/2]=false;
    }
    return primes;
}

void test(I a,I z,I t,I q,Counts &counts) {
    ++counts.pairs;
    I e=M+a;
    Z core=Z(M)*z*t, total=Z(S)*(z+1)*(t+1), d=2*core-total;
    Z denominator=8*total, coefficient=2*core, g=gcd(coefficient,denominator);
    if(e%g!=0)return;
    ++counts.sieves;
    // The unknown x is below y and E<3x; bound its product with y=q-x.
    I low=std::max({M-4,e/3+1,q-YHI});
    I high=(q-1)/2;
    if(low>high)return;
    Z small=Z(low)*(q-low), large=Z(high)*(q-high);
    Z c=total*(q+1);
    Z lowerden=d*small-c, upperden=d*large-c;
    if(upperden<=0)return;
    Z hlow=small*(e+1), hhigh, stride=denominator/g, first;
    bool do_direct=lowerden<=0;
    if(!do_direct) {
        Z loose_lower=small*(total*small+c-e)/upperden;
        if(loose_lower>hlow)hlow=loose_lower;
        hhigh=large*(total*large+c-e)/lowerden;
        if(hhigh<hlow)return;
        Z inverse;
        if(!mpz_invert(inverse.get_mpz_t(),Z(coefficient/g).get_mpz_t(),stride.get_mpz_t()))std::abort();
        first=hlow+(Z(-Z(e)/g*inverse-hlow)%stride+stride)%stride;
        if(first>hhigh)return;
        Z length=(hhigh-first)/stride+1;
        do_direct=(length>high-low+1);
        if(!do_direct)counts.max_progressions=std::max(counts.max_progressions,length.get_ui());
    }
    if(do_direct){
        for(I x=low;x<=high;++x) {
            Z p=Z(x)*(q-x), div=d*p-c, rhs=total*p+c-e;
            if(div<=0)continue;
            ++counts.direct;
            if(rhs%div==0&&rhs/div>e){std::cerr<<"integer witness "<<a<<" "<<x<<" "<<z<<" "<<t<<" "<<rhs/div<<"\n";std::exit(3);}
        }
        return;
    }
    ++counts.ranges;
    for(Z h=first;h<=hhigh;h+=stride) {
        ++counts.products;
        Z sum=(d*h+e)/total-(q+1);
        Z discr=sum*sum-4*(q+1)*h;
        if(discr<0||!mpz_perfect_square_p(discr.get_mpz_t()))continue;
        Z root;
        mpz_sqrt(root.get_mpz_t(),discr.get_mpz_t());
        for (int sign:{-1,1}) {
            Z twice=sum+sign*root;
            if(twice%2!=0)continue;
            Z p=twice/2;
            if(p<small||p>large||p==0||h%p!=0||h/p<=e)continue;
            Z xy_disc=Z(q)*q-4*p;
            if(xy_disc>=0 && mpz_perfect_square_p(xy_disc.get_mpz_t())){
                ++counts.hits;std::cerr<<"integer witness "<<a<<" "<<q<<" "<<z<<" "<<t<<" "<<p<<" "<<h/p<<"\n";std::exit(3);
            }
        }
    }
}

int main(int argc,char**argv) {
    I first=2*M+17,last=3ULL*991200103-1-M;
    if(argc>1)last=std::min(last,first+std::stoul(argv[1]));
    I lo=first-2;
    auto prime=prime_interval(lo,last+8);
    Counts counts;
    for(I residue:{3,27}){
     for(I a=first+(36+residue-first%36)%36;a<=last;a+=36){
        std::array<I,4> available={a-2,a+2,a+4,a+8};
        for(I z:available){
            if(!prime[(z-lo)/2])continue;
            for(I t:available)if(t>z&&prime[(t-lo)/2]){
                for(I q:{a+1,a+3,a+5})test(a,z,t,q,counts);
            }
        }
     }
    }
    std::cout<<"upper a "<<last<<" pairs "<<counts.pairs<<" gcd "<<counts.sieves<<" nonempty projected ranges "<<counts.ranges
             <<" projected products "<<counts.products<<" direct "<<counts.direct<<" max progression length "<<counts.max_progressions
             <<" integral roots "<<counts.hits<<"\n";
}

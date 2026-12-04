// Recompute the positive unit modulo a single prime from the regular continued fraction.
#include <cstdint>
#include <iostream>
#include <stdexcept>

int main() {
    using U=std::uint64_t;
    constexpr U root=21339983, field=(root+1)*(root+1)-5, p=1751821;
    for(U d=2;d*d<=p;++d) if(p%d==0) return 1;
    U m=0,den=1,a=root,terms=0;
    U h_prev=1,h_prevprev=0,k_prev=0,k_prevprev=1;
    for(;;) {
        U h=(a*h_prev+h_prevprev)%p, k=(a*k_prev+k_prevprev)%p;
        h_prevprev=h_prev; h_prev=h;
        k_prevprev=k_prev; k_prev=k;
        ++terms;
        m=den*a-m;
        den=(field-m*m)/den;
        if(den==1) break;
        a=(root+m)/den;
    }
    if(terms!=36606346||h_prev!=714008||k_prev!=1723335)
        throw std::runtime_error("independent continued fraction disagrees");
    std::cout<<"prime "<<p<<" terms "<<terms<<" eta "<<h_prev<<' '<<k_prev<<'\n';
}

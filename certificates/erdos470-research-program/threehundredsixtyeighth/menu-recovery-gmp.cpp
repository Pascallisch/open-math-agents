// Independent arithmetic replay: exact floors and the nonlinear repeat inequality.
// The prime-menu coverage is separately reproduced from independent prime sieves.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <gmpxx.h>

using Z=mpz_class;
using row=std::array<Z,4>;

std::array<row,5> slots(unsigned long p) {
    std::array<row,5> ret;
    Z v=1,s=1;
    for(int i=0;i<5;++i) {
        v*=p;s+=v;
        ret[i]={v,s,i==4?Z(p-1):v,i==4?Z(p):s};
    }
    return ret;
}
void demand(bool that) {if(!that) throw std::runtime_error("arithmetic or input invariant");}

int main(int argc,char** argv) {
    demand(argc==2);
    std::ifstream in(argv[1]);
    demand(bool(in));
    unsigned long a,k,p,q,r;
    std::uint64_t menus=0,boxes=0,single=0,repeat=0,range_width_max=0;
    std::array<unsigned long,5> previous{};
    while(in>>a>>k>>p>>q>>r) {
        std::array<unsigned long,5> current{a,k,p,q,r};
        demand(current>previous);
        previous=current;
        const auto P=slots(p),Q=slots(q),R=slots(r);
        const Z A=a,H=a+k/2, E=2*H;
        ++menus;
        for(int i=0;i<5;++i)for(int j=0;j<5;++j)for(int l=0;l<5;++l){
            ++boxes;
            const auto &x=P[i], &y=Q[j], &z=R[l];
            const bool ranged=i==4||j==4||l==4;
            const Z L=A*x[0]*y[0]*z[0];
            const Z D=L-(A-3)*x[1]*y[1]*z[1];
            const Z U=A*x[2]*y[2]*z[2];
            const Z V=U-(A-3)*x[3]*y[3]*z[3];
            demand(L>H && D>0 && V>0 && L*V<=U*D);

            // X=t+1 even. Check its necessary two endpoint inequalities.
            Z X=(L-H+D-1)/D;
            if(X<E+2)X=E+2;
            if(mpz_odd_p(X.get_mpz_t()))++X;
            if(ranged ? X*V<=U : X*D==L-H) {
                std::cout<<"UNSETTLED singleton "<<a<<' '<<k<<' '<<p<<' '<<q<<' '<<r<<' '
                         <<i+1<<' '<<j+1<<' '<<l+1<<' '<<X-1<<'\n';
                ++single;
            }
            // t=floor(T0) when the height repeats. Enforce the directly
            // multiplied necessary (T0-t)(t+1) <= 1 + H/Dactual.
            Z from=L/D,to=U/V;
            demand(to>=from);
            Z span=to-from;
            demand(span.fits_ulong_p());
            range_width_max=std::max(range_width_max, std::uint64_t(span.get_ui()));
            if(from<E+1)from=E+1;
            if(mpz_even_p(from.get_mpz_t()))++from;
            for(Z t=from;t<=to;t+=2){
                if(t*V>=U)continue;  // T0>t, even in a saturated outer box.
                const Z numerator=(L-D*t)*(t+1)*V*L;
                const Z denominator=D*(V*L+H*U);
                if(numerator>denominator)continue;
                if(!ranged){
                    const Z gap=L-D*t, rhs=D+H;
                    if(gap<=0 || rhs%gap!=0)continue;
                    Z w=(rhs/gap)*(t-1)+1;
                    int e=0;
                    while(w>1&&w%t==0){w/=t;++e;}
                    if(w!=1||e<2)continue;
                }
                std::cout<<"UNSETTLED repeated "<<a<<' '<<k<<' '<<p<<' '<<q<<' '<<r<<' '
                         <<i+1<<' '<<j+1<<' '<<l+1<<' '<<t<<'\n';
                ++repeat;
            }
        }
    }
    demand(in.eof());
    std::cout<<menus<<" menus, "<<boxes<<" all-height boxes, maximal floor difference "<<range_width_max
             <<", unsettled singleton "<<single<<", unsettled repeat "<<repeat<<'\n';
    return (single||repeat) ? 1 : 0;
}

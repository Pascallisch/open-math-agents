#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using U=uint64_t;
using W=__uint128_t;
constexpr U WHEEL=510510;
bool keep(U u){
    return u%2 && u%3 && u%5 && u%7 && u%11 && u%13 && u%17
        && (u+1)%5 && (u+1)%7 && (u+1)%13;
}
int main(){
    constexpr U x=137858491849ULL; // 169^5
    assert(W(x)==W(169)*169*169*169*169);
    std::vector<U> step(WHEEL);
    U j=1;while(!keep(j))++j;
    U next=WHEEL+j;
    for(U i=WHEEL;i>0;){
        --i;
        if(keep(i)){step[i]=next-i;next=i;}
    }
    for(auto row : {std::array<U,5>{107,3761,828557,21314937681,21571496809},
                                     {107,3797,268297,122559250389,131555872075}}){
        const auto [p,q,r,lo,hi]=row;
        const W M=W(105)*p*q*r*x,S=(W(208)*x-16)*(p+1)*(q+1)*(r+1);
        assert(2*M>S && (2*M-S)%6==0 && S%6==0 && lo>r && r>WHEEL/2);
        const W D=(2*M-S)/6,s=S/6;
        const W top=~W(0);
        assert((top-s)/(hi+2*WHEEL)>D && (top-1)/(hi+2*WHEEL)>s);
        U u=lo;while(!keep(u))++u;
        assert(D*u>s);
        U positions=0,divides=0,ordered=0;
        W den=D*u-s,num=s*(u+1)+1;
        std::vector<W> dd(WHEEL),ds(WHEEL);
        U residue=u%WHEEL;
        while(u<=hi){
            ++positions;
            if(num%den==0){
                ++divides;
                W v=num/den;
                if(v>u && v%2){++ordered;std::cout<<"PAIR u "<<u<<'\n';}
            }
            U d=step[residue];
            assert(d>0 && d<WHEEL);
            if(dd[d]==0){dd[d]=D*d;ds[d]=s*d;}
            u+=d;den+=dd[d];num+=ds[d];
            residue+=d;if(residue>=WHEEL)residue-=WHEEL;
        }
        std::cout<<"branch "<<p<<' '<<q<<' '<<r<<" interval "<<lo<<' '<<hi
                 <<" positions "<<positions<<" integral "<<divides<<" ordered "<<ordered<<std::endl;
        assert(ordered==0);
    }
}

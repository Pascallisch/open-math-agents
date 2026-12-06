// Independently generate the two E98 exponent-minimum classes by trial division.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using I=std::uint64_t;
int chi14(I p){assert(p>2);if(p==7)return 0;
    int a=(p%8==1||p%8==7)?1:-1;
    int z=p%7;int b=(z==1||z==2||z==4)?1:-1;
    return a*b*(p%4==1?1:-1);
}
int main(){
    constexpr I cap=125000, need=480;
    std::vector<bool> prime(cap+1,true);prime[0]=prime[1]=false;
    for(I p=2;p*p<=cap;++p)if(prime[p])for(I j=p*p;j<=cap;j+=p)prime[j]=false;
    std::vector<I> ps,A,B;
    for(I j=2;j<=cap;++j)if(prime[j])ps.push_back(j);
    for(I p:ps){
        if(p%8!=1&&p%8!=7)continue;
        bool bad=p%3==1;I n=p*p+p+1;
        if(n%49==0)bad=true;
        if(!bad){
            for(I r:ps){
                if(r*r>n)break;
                if(n%r)continue;
                if(chi14(r)<0){bad=true;break;}
                while(n%r==0)n/=r;
            }
            if(!bad&&n>1&&chi14(n)<0)bad=true;
        }
        auto &group=bad?A:B;
        if(group.size()<need) group.push_back(p);
        if(A.size()==need&&B.size()==need)break;
    }
    assert(A.size()==need&&B.size()==need);
    for(I p:A)std::cout<<p<<' ';
    std::cout<<'\n';
    for(I p:B)std::cout<<p<<' ';
    std::cout<<'\n';
}

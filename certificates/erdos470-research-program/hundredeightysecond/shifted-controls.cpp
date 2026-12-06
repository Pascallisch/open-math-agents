// Small exact controls for the two near-triple core equations, not a global search.
#include <cstdint>
#include <iostream>
#include <vector>
int main(){
    constexpr int L=20000000;
    std::vector<uint32_t> sig(L/2+1);
    for(int d=1;d<=L;d+=2)
        for(int j=d;j<L;j+=2*d)sig[j/2]+=d;
    for(int n=1;n<L;n+=2){
        uint32_t e=3*n-2*sig[n/2];
        if(e==1||e==3){
            int v=n; while(v%3==0)v/=3;
            std::cout<<"deficit "<<e<<" n "<<n<<" sigma "<<sig[n/2]<<" 3-free-part "<<v<<"\n";
        }
    }
}

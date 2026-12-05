#include <iostream>
#include <vector>
#include <cstdint>
#include <iterator>
#include <fstream>
#include <algorithm>
using U=std::uint64_t;
int power(int a, int e, int p) {
    int k=1;
    while(e) {
        if(e&1) k=(U)k*a%p;
        a=(U)a*a%p; e>>=1;
    }
    return k;
}
int main(int argc,char** argv) {
    if(argc!=2) return 1;
    int n=10000000;
    std::vector<bool> seen(n+1);
    std::vector<int> top(n+1,1),bot(n+1,1);
    for(int l=2;l<=n;l++) if(!seen[l]) {
        int v=l%3==1 && power(283%l,(l-1)/2,l)==l-1 ? 3 : 1;
        for(int k=l;k<=n;k+=l) {
            seen[k]=true;
            if(3396%l==0 || k/l%l==0) top[k]=0;
            else {top[k]*=v;bot[k]*=l-v;}
        }
    }
    std::ifstream table(argv[1]);
    int R,last=0,entries=0;
    U lower, total=0;
    while(table>>R>>lower) {
        if(R<=last||R>n) return 2;
        while(last<R) {
            ++last;
            total+=(U)1000000000000000ULL*top[last]/bot[last];
        }
        if(lower>total) return 3;
        ++entries;
    }
    if(last!=n) return 4;
    std::cout<<"verified "<<entries<<" denominator lower bounds; final unrecurred floor sum "<<total<<"\n";
}

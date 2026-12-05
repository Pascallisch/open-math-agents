// Independent scan, fixing each right-hand run first and using atanh intervals.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

using Int=__int128;
constexpr int bottom=9018009,top=18034354;
constexpr Int scale=Int(1000000000000000LL)*10000000000LL;
std::string digits(Int n) {
    if (!n) return "0";
    std::string s;
    while(n) {s.push_back('0'+n%10);n/=10;}
    return {s.rbegin(),s.rend()};
}

struct Independent {
    std::vector<Int> g{0};
    std::vector<long> errors{0};
    Int target,cells=0,supports=0,near=0;

    Independent() {
        // Segmented sieve. Ordinary sieve supplies the trial prime list below sqrt(top).
        std::vector<bool> small(4301,true), prime(top-bottom,true);
        for (int d=2;d*d<=4300;++d) if(small[d])
            for (int t=d*d;t<=4300;t+=d) small[t]=false;
        for (int d=2;d*d<=top;++d) if(small[d]) {
            int f=(bottom/d+1)*d;
            for (int j=f;j<=top;j+=d) prime[j-bottom-1]=false;
        }
        for (int i=0;i<int(prime.size());i++) if(prime[i]) {
            Int p=bottom+1+i, u=2*p-1;
            Int value=2*scale/u + 2*scale/(3*u*u*u);
            g.push_back(g.back()+value);
            errors.push_back(errors.back()+long(scale/(p*p*p))+2);
        }
        assert(g.size()==549831);
        Int u=44043,u2=u*u;
        target=2*scale/u + 2*scale/(3*u*u2) + 2*scale/(5*u*u2*u2);
    }
    Int block(int start,int size) const { return g[start+size]-g[start]; }
    template<class Test> int boundary(int l,int r,Test yes) const {
        while(l<r) { int mid=(l+r)/2; if(yes(mid)) r=mid; else l=mid+1; }
        return l;
    }
    void row(int a,int b) {
        int n=g.size()-1,k=a+b;
        ++cells; supports+=Int(n-k)*(n-k-1)/2;
        // -log(1-1/p) differs from the two independently rounded atanh terms by <3/scale.
        // log(X/K) differs from the three independently rounded target terms by <4/scale.
        Int lo=target-3*k-2,hi=target+4+k*(long(scale/(Int(bottom)*bottom*bottom))+2);
        int first=boundary(a+2,n-b+1,[&](int j){return block(j-a-2,a)+block(j,b)<=hi;});
        int after=boundary(first,n-b+1,[&](int j){return block(0,a)+block(j,b)<lo;});
        if(first==after) return;
        int left=boundary(0,n-a+1,[&](int i){return block(i,a)+block(first,b)<lo;})-1;
        for(int j=first;j<after;++j) {
            Int need=lo-block(j,b);
            if(block(left,a)<need) {
                int step=1;
                while(left-step>=0 && block(left-step,a)<need) step*=2;
                int l=std::max(0,left-step),r=left-(step/2);
                left=boundary(l,r,[&](int i){return block(i,a)<need;})-1;
            }
            int i=std::min(left,j-a-2);
            assert(i>=0 && i+a+2<=j);
            Int value=block(i,a)+block(j,b);
            assert(value>=lo);
            long cap=errors[i+a]-errors[i]+errors[j+b]-errors[j];
            if(value<=target+4+cap) {
                ++near; std::cout<<i<<' '<<a<<' '<<j<<' '<<b<<'\n';
            }
        }
    }
};

int main(int argc,char** argv) {
    if(argc!=3) return 2;
    Independent s;
    for(int b=std::atoi(argv[1]);b<=std::atoi(argv[2]);++b)
        for(int k=std::max(410,b+3);k<=818;k++) s.row(k-b,b);
    std::cout<<"totals "<<digits(s.cells)<<' '<<digits(s.supports)<<' '<<digits(s.near)<<'\n';
}

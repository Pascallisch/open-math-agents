// Exact support traversal. Scoped to 7 primes including 631, or 8 without.
#include <cassert>
#include <iostream>
#include <vector>
using I=__int128_t;
std::vector<int> p, chosen;
long long viable=0, shells=0, root_pass=0;
bool filter_root=false;
int need;
bool prime(int n) {
    for (int i=2;i*i<=n;++i) if (n%i==0) return false;
    return n>=2;
}
void run(int start,int remaining,I n,I d) {
    if (remaining==0) {
        if (104*n<=105*d) return;
        ++viable;
        if (10400000*n>10500104*d) return;
        ++shells;
        if (filter_root) {
            // Optional extra cut (only the 8-prime lane).
            const I scale=1000000000000LL;
            I gn=104*n-105*d, gd=104*n;
            I required=(gd+gn-1)/gn;
            I upper=1; // entire shifted surplus contributes less than one scaled unit
            const auto add=[&](int q) {
                int e=q==317?4:(q%3==2?2:1);
                I P=1;
                for(int j=0;j<=e;++j) P*=q;
                while(P<required) { P*=q; if(q%3==2) P*=q; }
                upper+=(scale+P-1)/P;
            };
            add(317);
            for(int q:chosen) add(q);
            if (gn*scale>upper*gd) return;
        }
        ++root_pass;
        for (int q:chosen) std::cout<<q<<' ';
        std::cout<<'\n';
        return;
    }
    for (int i=start;i+remaining<=int(p.size());++i) {
        I N=n,D=d;
        for (int j=i;j<i+remaining;++j) { N*=p[j]; D*=p[j]-1; }
        if (104*N<=105*D) break;
        if (remaining==1 && 10400000*N>10500104*D) {
            // Current increase from the last prime is too large; later decreases may help.
            ++viable;
            continue;
        }
        chosen.push_back(p[i]);
        run(i+1,remaining-1,n*p[i],d*(p[i]-1));
        chosen.pop_back();
    }
}
int main(int argc,char**) {
    bool special=argc==1;
    filter_root=argc>2;
    assert(!filter_root || !special);
    int cap=special?1533:5087;
    for (int q=943;q<=cap;++q) if (prime(q)) p.push_back(q);
    run(0,special?5:7,317*(special?631:1),316*(special?630:1));
    std::cerr<<"cap="<<cap<<" primes="<<p.size()<<" upper_pass="<<viable
             <<" shell_rows="<<shells<<" root_pass="<<root_pass<<'\n';
}

// Exact fixed-point envelopes for a support consisting of two separate prime runs.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

using I = __int128_t;
using U = unsigned long long;
constexpr int V=9018009,Y=18034354,K=22021,X=22022;
const I SCALE=I(1)<<85;
const I ORIGINAL_TARGET=(I(95)<<64)+4280073813880416755ULL;

std::string dec(I x) {
    if (x<0) return "-"+dec(-x);
    std::string s;
    do { s+=char('0'+x%10); x/=10; } while (x);
    std::reverse(s.begin(),s.end()); return s;
}
I read_int(const char* s) { I value=0; while (*s) value=10*value+(*s++-'0'); return value; }
int chi(U d) {
    if (std::gcd(d,182ULL)>1) return 0;
    int sign=(d%8==1||d%8==7)?1:-1;
    if (d%4==3) sign=-sign;
    if (!(d%7==1||d%7==2||d%7==4)) sign=-sign;
    int r=d%13;
    if (!(r==1||r==3||r==4||r==9||r==10||r==12)) sign=-sign;
    return sign;
}
U power_mod(U a,U n,U m) {
    U value=1;
    while (n) { if (n&1) value=value*a%m; a=a*a%m; n/=2; }
    return value;
}

struct Search {
    std::vector<int> primes;
    std::vector<I> cumulative{0};
    std::vector<U> defect{0};
    int first,last,gap;
    I target, placements=0, close=0, survivors=0,starts=0,cells=0;

    Search(int a,int b,int h,I goal):first(a),last(b),gap(h),target(goal) {
        std::vector<bool> prime(Y+1,true), eligible(Y-V,true);
        for (int p=2;p*p<=Y;++p) if (prime[p])
            for (int j=p*p;j<=Y;j+=p) prime[j]=false;
        for (int l=7;l<=50000;l+=6) if (prime[l] && (chi(l)!=1 || X%l==0)) {
            int base=2, root;
            while ((root=power_mod(base,(l-1)/3,l))==1) ++base;
            for (int a:{root,l-1-root}) {
                int offset=(a-((V+1)%l)+l)%l;
                for (int j=offset;j<int(eligible.size());j+=l) eligible[j]=false;
            }
        }
        for (int x=V+1;x<=Y;++x) if (prime[x]) {
            const U p=x, q=p*p+p+1;
            bool ok=eligible[x-V-1] && x%3==2 && std::gcd(q,U(X))==1 && chi(q)==1;
            I square=I(x)*x, cube=square*x;
            I g=SCALE/x+SCALE/(2*square)+SCALE/(3*cube);
            U err=ok ? U(SCALE/cube)+2 : 1;
            primes.push_back(x); cumulative.push_back(cumulative.back()+g);
            defect.push_back(defect.back()+err);
        }
        assert(primes.size()==549830);
    }

    template<class Pred> int first_true(int low,int high,Pred test) {
        while (low<high) {
            int mid=low+(high-low)/2;
            if (test(mid)) high=mid; else low=mid+1;
        }
        return low;
    }

    void run(int a,int b) {
        int k=a+b,n=primes.size(),jmax=n-b,imax=n-k-gap;
        if (k<first || k>last || std::min(a,b)<3) return;
        ++cells;
        placements+=I(imax+1)*(imax+2)/2;
        const I low=target-4*k-2;
        const I high=target+2+k*(SCALE/(I(V)*V*V)+2);
        auto span=[&](int i,int length){return cumulative[i+length]-cumulative[i];};
        assert(SCALE*2/(I(Y)*Y)-1>high-low);
        int begin=first_true(0,imax+1,[&](int i){return span(i,a)+span(jmax,b)<=high;});
        int end=first_true(begin,imax+1,[&](int i){return span(i,a)+span(i+a+gap,b)<low;});
        if (begin==end) return;
        starts+=end-begin;
        int j=jmax;
        for (int i=begin;i<end;++i) {
            I need=low-span(i,a);
            int jmin=i+a+gap;
            if (span(j,b)<need) {
                if (span(std::max(jmin,j-24),b)<need) {
                    int stop=first_true(jmin,j,[&](int u){return span(u,b)<need;});
                    j=stop-1;
                } else while (j>=jmin && span(j,b)<need) --j;
            }
            assert(j>=jmin && span(j,b)>=need);
            I sum=low-need+span(j,b);
            if (sum>high) continue;
            ++close;
            U cap=defect[i+a]-defect[i]+defect[j+b]-defect[j];
            bool pass=sum<=target+2+cap;
            survivors+=pass;
            std::cout<<(pass?"hit ":"wide ")<<i<<' '<<a<<' '<<j<<' '<<b<<' '<<dec(sum-target)<<' '<<cap
                     <<' '<<primes[i]<<' '<<primes[i+a-1]<<' '<<primes[j]<<' '<<primes[j+b-1]<<'\n';
        }
    }
};

int main(int argc,char** argv) {
    if (argc<6) return 2;
    // rank_min rank_max first_run_length_min first_run_length_max minimum_gap [target]
    int k0=std::atoi(argv[1]),k1=std::atoi(argv[2]),a0=std::atoi(argv[3]),a1=std::atoi(argv[4]);
    Search s(k0,k1,std::atoi(argv[5]),argc>6?read_int(argv[6]):ORIGINAL_TARGET);
    for (int a=a0;a<=a1;++a) for (int k=k0;k<=k1;++k) s.run(a,k-a);
    std::cout<<"summary "<<k0<<' '<<k1<<' '<<a0<<' '<<a1<<' '<<s.gap<<' '<<dec(s.cells)<<' '
             <<dec(s.placements)<<' '<<dec(s.starts)<<' '<<dec(s.close)<<' '<<dec(s.survivors)<<'\n';
}

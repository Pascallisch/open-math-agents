// Direct modular checking of both divisor-sum identities at every eligible base.
// The input consists solely of a prime bound. No exclusions or lists are imported.
#include <array>
#include <bitset>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <vector>

constexpr int period = 5040;
constexpr int step = 16;
using Mask=std::bitset<period/step>;
struct Local {
    int q;
    std::vector<Mask> allowed;
};
std::vector<bool> prime_table(int limit) {
    std::vector<bool> prime(limit+1,true);
    prime[0]=prime[1]=false;
    for (int d=2; d<=limit/d; ++d)
        if (prime[d])
            for (int j=d*d; j<=limit; j+=d) prime[j]=false;
    return prime;
}
int main(int argc,char** argv) {
    if (argc!=2) return 1;
    const int bound=std::atoi(argv[1]);
    if(bound<1201 || bound>100000001) return 1;
    const auto prime=prime_table(bound);
    Mask initial;
    for(int k=0;k<period/step;++k) if((step*k)%3!=2) initial.set(k);
    std::vector<Local> tables;
    for(int q=3;q<=1201;q+=2) {
        if (!prime[q]) continue;
        std::vector<bool> square(q,false);
        for(int y=0;y<q;++y) square[(y*y)%q]=true;
        Local table{q,std::vector<Mask>(q,initial)};
        for(int b=1;b<q;++b) {
            // Advance (b^n,S_n) by a block of sixteen once per exponent class.
            int s16=0,b16=1;
            for(int j=0;j<step;++j) {s16=(s16+b16)%q;b16=b16*b%q;}
            int power=1,sum=0;
            Mask acceptable;
            for(int k=0;k<period/step;++k) {
                // A multiple of q in sigma(m)=p^(n-1)+2(p-1) requires p to be a square mod q.
                const int second_times_b=(power+2*b*(b-1))%q;
                const int twice_y2=(sum+2*b)%q;
                if(initial.test(k) && square[twice_y2*((q+1)/2)%q] &&
                   (second_times_b!=0 || square[b])) acceptable.set(k);
                sum=(sum+power*s16)%q;
                power=power*b16%q;
            }
            // Use the complete periodic mask only after verifying its return to its start.
            if(power==1 && sum==0) table.allowed[b]=acceptable;
        }
        tables.push_back(std::move(table));
    }
    int input=0,left=0;
    for(int p=1;p<=bound;p+=24) {
        if(!prime[p]) continue;
        ++input;
        Mask viable=initial;
        for(const auto& table:tables) {
            viable &= table.allowed[p%table.q];
            if(viable.none()) break;
        }
        if(viable.any()) {
            std::cout<<"surviving base "<<p<<" exponent classes "<<viable.count()<<"\n";
            ++left;
        }
    }
    std::cout<<"prime bound "<<bound<<" primes 1 mod 24 "<<input<<" periodic survivors "<<left<<"\n";
}

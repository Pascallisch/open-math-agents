#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>

constexpr int modulus = 5040;
constexpr int words = (modulus / 2 + 63) / 64;
using Row = std::array<std::uint64_t, words>;

int main(int argc, char **argv) {
    const int cap = argc > 1 ? std::stoi(argv[1]) : 100000;
    const int max_n = std::max(cap,modulus+1);
    std::vector<bool> prime(max_n+1,true);
    prime[0]=prime[1]=false;
    for (int d=2;d*d<=max_n;++d) if (prime[d])
        for (int k=d*d;k<=max_n;k+=d) prime[k]=false;
    std::vector<int> divisors;
    for (int t=3;t<=modulus+1;++t)
        if (t==16 || (prime[t] && modulus%(t-1)==0)) divisors.push_back(t);
    std::vector<std::vector<Row>> table;
    for (int t:divisors) {
        std::vector<bool> qr(t,false);
        for (int x=0;x<t;++x) if(t!=16 || x%2==1) qr[2*x*x%t]=true;
        std::vector<Row> local(t);
        for (int residue=0;residue<t;++residue) {
            const bool use=t==16 || residue!=1 || modulus%t==0;
            int sigma=1;
            for(int e=0;e<modulus;++e) {
                const int diff=(sigma-2*residue+2*t)%t;
                if (e%2 && (!use || qr[diff]))
                    local[residue][(e/2)/64]|=std::uint64_t(1)<<((e/2)%64);
                sigma=(residue*sigma+1)%t;
            }
            if (use && (t!=16 || residue%2) && sigma!=1) return 2;
        }
        table.push_back(std::move(local));
    }
    int rejected_character=0,rejected_square=0,rejected_cycle=0,survived=0;
    for(int q=3;q<=cap;q+=2) {
        if(!prime[q])continue;
        if(q%8!=1 && q%8!=7){++rejected_character;continue;}
        const long long d=std::llround(std::sqrt(2.0*(q-1)));
        if(d*d==2LL*(q-1)){++rejected_square;continue;}
        Row live;live.fill(~std::uint64_t(0));bool any=true;
        for (std::size_t j=0;j<divisors.size() && any;++j) {
            const auto &record=table[j][q%divisors[j]];
            std::uint64_t acc=0;
            for (int w=0;w<words;++w){live[w]&=record[w];acc|=live[w];}
            any=acc!=0;
        }
        if (!any) ++rejected_cycle;
        else {++survived;std::cout<<q<<"\n";}
    }
    std::cout<<"counts "<<rejected_character<<" "<<rejected_square<<" "<<rejected_cycle<<" "<<survived<<"\n";
}

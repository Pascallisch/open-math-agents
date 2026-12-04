#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using value_t = std::int64_t;

// Generate every odd integer from its least prime and enumerate its divisors
// directly. Compute the excess of a candidate gap over the last gap in integers.
int main(int argc,char **args) {
    int stop = argc > 1 ? std::stoi(args[1]) : 1000000;
    std::vector<int> least(stop+1);
    for (int p=3;p<=stop;p+=2) if (!least[p])
        for (int n=p;n<=stop;n+=2*p) if (!least[n]) least[n]=p;
    value_t bodies=0, pure=0, mixed=0, violations=0;
    for (int n=3;n<=stop;n+=2) {
        int rest=n;
        std::vector<int> divs{1};
        while (rest>1) {
            int p=least[rest], pw=1;
            auto len=divs.size();
            while (rest%p==0) {
                rest/=p; pw*=p;
                for (size_t j=0;j<len;j++) divs.push_back(pw*divs[j]);
            }
        }
        std::sort(divs.begin(),divs.end());
        value_t sigma=0;for (int c:divs) sigma+=c;
        if (sigma>=2LL*n) continue;
        bodies++;
        value_t before=0;
        for (int c:divs) {
            int k=n/c;
            if (k!=1) {
                int d=k;while (d%least[k]==0) d/=least[k];
                value_t diff=c-before-(2LL*n-sigma);
                if (d==1) {
                    pure++;
                    if (diff>=0) {std::cout<<"failed "<<n<<" "<<k<<" "<<diff<<"\n";return 1;}
                } else {
                    mixed++;
                    if (diff>0) {
                        if (++violations==1) std::cout<<"first mixed excess gap "<<n<<" "<<k<<" "<<diff<<"\n";
                    }
                }
            }
            before+=c;
        }
    }
    std::cout<<"bound "<<stop<<" deficient odd bodies >1 "<<bodies<<" prime-power denominators "<<pure<<" mixed "<<mixed<<" strict mixed violations "<<violations<<"\n";
}

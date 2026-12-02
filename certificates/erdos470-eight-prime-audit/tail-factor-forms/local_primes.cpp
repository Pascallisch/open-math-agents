// Exact fixed-(x,y) congruence sieve for the six exceptional close-prime pairs.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>
using Word = std::uint64_t;
using Wide = __uint128_t;
constexpr Word core = 815634435, sum = 2 * core - 6;
constexpr Word x_lo = core - 4, x_hi = 1359390724, y_hi = sum - 23;
struct Row { int gap, offset; Word prime_pairs=0, congruent=0, survive=0, first_x=0; };
Wide gcd(Wide a, Wide b) {while (b) {Wide r=a%b;a=b;b=r;}return a;}
int main() {
    std::array<Row,6> rows{{{4,-4},{2,-2},{6,-2},{6,2},{10,2},{4,2}}};
    std::vector<Word> small;
    for (Word q=3;q*q<=x_hi+10;q+=2) {
        bool prime=true;
        for (Word r:small) {if(r*r>q)break;if(q%r==0){prime=false;break;}}
        if(prime)small.push_back(q);
    }
    constexpr Word step=1ul<<20;
    for(Word lo=x_lo;lo<=x_hi;lo+=step) {
        Word last=std::min(x_hi,lo+step-1), hi=last+10;
        // lo is odd and the second prime is in the same odd-coordinate lattice.
        std::vector<unsigned char> prime((hi-lo)/2+1,1);
        for(Word q:small) {
            Word first=std::max(q*q, ((lo+q-1)/q)*q);
            if((first&1)==0)first+=q;
            for(Word n=first;n<=hi;n+=2*q)prime[(n-lo)/2]=0;
        }
        for(Word x=lo;x<=last;x+=2) {
            if(!prime[(x-lo)/2])continue;
            for(Row& row:rows) {
                Word y=x+row.gap;
                if(y>y_hi || !prime[(y-lo)/2]) continue;
                ++row.prime_pairs;
                Word E=core+x+row.offset;
                if(E<1631269518 || (E%36!=6 && E%36!=30))continue;
                ++row.congruent;
                Wide B=2*Wide(core)*x*y, C=Wide(sum)*(x+1)*(y+1), g=gcd(B,C);
                if(E%g!=0 || gcd(E/g,C/g)!=1)continue;
                if(!row.first_x)row.first_x=x;
                ++row.survive;
            }
        }
    }
    for(auto row:rows)std::cout<<row.gap<<' '<<row.offset<<' '<<row.prime_pairs<<' '<<row.congruent<<' '<<row.survive<<' '<<row.first_x<<'\n';
}

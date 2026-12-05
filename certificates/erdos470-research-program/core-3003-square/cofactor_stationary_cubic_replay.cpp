#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <unordered_map>
#include <vector>

using U64 = uint64_t;
using Wide = __uint128_t;
constexpr int V=9018009, Y=18034354;

U64 power(U64 a,U64 n,U64 l) {
    U64 out=1;
    while(n) {
        if(n&1) out=Wide(out)*a%l;
        a=Wide(a)*a%l;
        n/=2;
    }
    return out;
}

bool prime(U64 n) {
    for(U64 d=2; d*d<=n; ++d) if(n%d==0) return false;
    return n>=2;
}

std::vector<int> old={9534869,9642263,9116663,9258959,9061571,9098447};
std::vector<std::vector<int>> phi={
    {43,43,103,337,643,2203},{37,211,1297,1987,4621},
    {19,157,409,1489,45751},{61,109,367,4549,7723},
    {73,199,577,9796147},{769,1087,1231,80449}};

struct Entry {
    std::array<U64,2> value={0,0}, needed={0,0};
    bool allowed=true;
};

void run(int size,const std::vector<int>& inputs,bool planted,bool extended=false) {
    std::set<int> outputs={19,61};
    for(int i=0; i<size; ++i) {
        U64 norm=1;
        for(int l:phi[i]) { assert(prime(l)); norm*=l; outputs.insert(l); }
        assert(norm==U64(old[i])*old[i]+old[i]+1);
    }
    std::vector<Entry> entries(inputs.size());
    U64 place=1,target_code=0;
    for(int l:outputs) {
        int degree=(l-1)/3;
        U64 root=1;
        for(int g=2; root==1; ++g) root=power(g,degree,l);
        auto digit=[&](int value) {
            U64 m=power(value,degree,l);
            return m==1 ? 0 : m==root ? 1 : 2;
        };
        U64 target=22022%l;
        for(int i=0; i<size; ++i) target=Wide(target)*power(old[i],2,l)%l;
        int need=(3-digit(target))%3;
        if(planted) need=(2*digit(inputs[0]%l)+digit(inputs[1]%l))%3;
        target_code+=place*need;
        std::vector<int> table;
        if(l<100000) {
            table.resize(l);
            for(int i=1; i<l; ++i) table[i]=digit(i);
        }
        for(size_t i=0; i<inputs.size(); ++i) {
            int r=inputs[i]%l;
            if(!r) {entries[i].allowed=false; continue;}
            int z=table.empty() ? digit(r) : table[r];
            for(int a=1;a<=2;++a) {
                entries[i].value[a-1]+=place*((z*a)%3);
                entries[i].needed[a-1]+=place*((6+need-z*a)%3);
            }
        }
        place*=3;
    }
    std::unordered_multimap<U64,std::pair<int,int>> by_value;
    by_value.reserve(2*entries.size());
    size_t single=0;
    for(size_t i=0;i<inputs.size();++i) {
        if(std::find(old.begin(),old.begin()+size,inputs[i])!=old.begin()+size)
            entries[i].allowed=false;
        if(!entries[i].allowed) continue;
        for(int e=1;e<=2;++e) {
            by_value.emplace(entries[i].value[e-1],std::pair<int,int>{inputs[i],e});
            single+=entries[i].value[e-1]==target_code;
        }
    }
    std::vector<std::array<int,4>> hits;
    for(size_t i=0;i<inputs.size();++i) {
        if(!entries[i].allowed) continue;
        for(int e=1;e<=2;++e) {
            auto [begin,end]=by_value.equal_range(entries[i].needed[e-1]);
            for(auto it=begin;it!=end;++it) {
                auto [r,f]=it->second;
                if(inputs[i]<r) hits.push_back({inputs[i],e,r,f});
            }
        }
    }
    std::sort(hits.begin(),hits.end());
    if(extended) {
        assert(!planted && !single && target_code!=0 && hits.size()==11);
        const std::unordered_map<int,int> bad={{16404989,13},{9424201,3},{10856347,3},
            {11520923,1801},{13001533,3},{13041143,97441},{14884147,3},
            {10424173,3},{13578049,3}};
        int geometric=0,mod3=0;
        for(auto [q,a,r,b]:hits) {
            bool fails=false;
            for(auto [t,e]:{std::pair{q,a},std::pair{r,b}}) {
                if(e!=2 || !bad.count(t))continue;
                const int l=bad.at(t);
                assert(prime(l) && (U64(t)*t+t+1)%l==0);
                U64 value=22022%l;
                for(int g:old)value=Wide(value)*power(g,2,l)%l;
                value=Wide(value)*power(q,a,l)%l;
                value=Wide(value)*power(r,b,l)%l;
                if(power(182,(l-1)/2,l)!=1 || (l%3==1 && power(value,(l-1)/3,l)!=1)) fails=true;
            }
            if (fails) ++geometric;
            else {
               assert(((a==1 && q%3==1)+(b==1 && r%3==1))%2);
               ++mod3;
            }
        }
        assert(geometric==9 && mod3==2);
        std::cout << "geometric or residue " << geometric << ' ' << mod3 << '\n';
    } else if(!planted) {
        assert(!single && target_code!=0);
        if(size==4) assert(hits.size()==183);
        if(size==5) {
            assert((hits==std::vector<std::array<int,4>>{{9460391,1,17175947,2},{14726821,2,15346343,1}}));
            assert((U64(17175947)*17175947+17175947+1)%13==0);
            assert((U64(14726821)*14726821+14726821+1)%3==0);
            assert(22022%13==0 && power(182,1,3)==2);
        }
        if(size==6) assert(hits.empty());
    } else {
        assert((hits==std::vector<std::array<int,4>>{{inputs[0],2,inputs[1],1}}));
    }
    std::cout<<size<<' '<<planted<<' '<<outputs.size()<<' '<<single<<' '<<hits.size()<<'\n';
}

int main() {
    std::vector<char> sieve(Y+1,true);
    sieve[0]=sieve[1]=false;
    for(int d=2;d*d<=Y;++d)
        if(sieve[d]) for(int x=d*d;x<=Y;x+=d) sieve[x]=false;
    std::vector<int> inputs;
    for(int n=V+1;n<=Y;++n) if(sieve[n])inputs.push_back(n);
    assert(inputs.size()==549830 && inputs.back()==18034351);
    std::cout<<inputs.size()<<' '<<inputs.front()<<' '<<inputs.back()<<'\n';
    run(4,inputs,false); run(5,inputs,false); run(6,inputs,false); run(6,inputs,true);
    old={11603411,9534869,10113869,13181633};
    phi={{37,151,157,241,613,1039},{43,43,103,337,643,2203},
         {181,199,367,577,13411},{109,631,673,1489,2521}};
    run(4,inputs,false,true);
}

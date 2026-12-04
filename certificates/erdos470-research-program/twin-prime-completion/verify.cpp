// Substitute affine expressions over F_13, branching in the omitted inputs.
// At small remaining dimension, enumerate binary free coordinates directly.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using std::array;
using std::vector;
constexpr int mod=13, width=79;
using Line=array<unsigned char,width>;
struct Rule {int rhs; Line coef{};};
struct Space {
    int dim;
    array<Line,width> expr{};
};
int n;
vector<Rule> rules[width],always;
array<int,width> prime{};
array<std::int64_t,width> cost{};
std::int64_t budget,nodes=0,leaves=0,hits=0;
unsigned char submod[13][13][13],inverse[13];
bool constrain(Space& s,Line a,int target) {
    int col=0;
    while(col<s.dim && !a[col]) ++col;
    if(col==s.dim) return (target==0);
    int last=s.dim-1;
    int inv=inverse[a[col]];
    for(int j=0;j<s.dim;++j)a[j]=a[j]*inv%mod;
    target=target*inv%mod;
    for(int i=0;i<n;++i) {
        Line& line=s.expr[i];
        const int x=line[col];
        if(x) {
            line[width-1]=(line[width-1]+x*target)%mod;
            for(int j=0;j<s.dim;++j) line[j]=submod[x][a[j]][line[j]];
        }
        line[col]=line[last];
    }
    s.dim=last;
    return true;
}
bool rule(Space& s,const Rule& r) {
    array<int,width> a{};
    int constant=0;
    for(int i=0;i<n;++i) {
        int k=r.coef[i];
        if(!k)continue;
        constant+=k*s.expr[i][width-1];
        for(int j=0;j<s.dim;++j)a[j]+=k*s.expr[i][j];
    }
    Line terms{};
    for(int j=0;j<s.dim;++j)terms[j]=a[j]%mod;
    return constrain(s,terms,(r.rhs+mod-constant%mod)%mod);
}
int encoded(const Line& row,int d,int bits) {
    int sum=row[width-1];
    for(int j=0;j<d;++j) if(bits>>j&1) sum+=row[j];
    return sum%mod;
}
void leaf(const Space& s) {
    ++leaves;
    // Mark all binary free assignments at once, pruning the most mixed
    // expressions first. A surviving assignment is checked against every rule.
    unsigned slots=1u<<s.dim;
    array<int,width> order{};
    array<int,width> scores{};
    for(int i=0;i<n;++i) {
        order[i]=i;
        for(int j=0;j<s.dim;++j) scores[i]+=(s.expr[i][j]!=0);
    }
    std::sort(order.begin(),order.begin()+n,[&](int a,int b){return scores[a]>scores[b];});
    vector<unsigned> live(slots);
    for(unsigned k=0;k<slots;++k)live[k]=k;
    for(int row=0;row<n && !live.empty();++row) {
        int i=order[row];
        std::size_t keep=0;
        for(unsigned bits:live) if(encoded(s.expr[i],s.dim,bits)<2) live[keep++]=bits;
        live.resize(keep);
    }
    for(unsigned bits:live) {
        bool valid=true;
        std::int64_t spend=0;
        array<int,width> values{};
        for(int i=0;i<n;++i) {
            values[i]=encoded(s.expr[i],s.dim,bits);
            spend+=cost[i]*values[i];
        }
        if(spend>budget)continue;
        auto matches=[&](const Rule& r) {
            int sum=0;
            for(int j=0;j<n;++j)sum+=r.coef[j]*values[j];
            return sum%mod==r.rhs;
        };
        for(const Rule& r:always) valid&=matches(r);
        for(int i=0;i<n && valid;++i) if(!values[i])
            for(const Rule& r:rules[i]) if(!matches(r)) {valid=false;break;}
        if(valid) {
            ++hits;
            std::cout<<"omitted";
            for(int i=0;i<n;++i)if(values[i])std::cout<<' '<<prime[i];
            std::cout<<'\n';
        }
    }
}
void search(const Space& space,int i,std::int64_t spend) {
    ++nodes;
    if(space.dim<=7 || i==n) {leaf(space);return;}
    const auto& v=space.expr[i];
    for(int omitted=0;omitted<2;++omitted) {
        if(spend+omitted*cost[i]>budget)continue;
        Space next=space;
        if(!constrain(next,v,(omitted+mod-v[width-1])%mod))continue;
        bool consistent=true;
        if(!omitted) for(const Rule& r:rules[i]) if(!rule(next,r)) {consistent=false;break;}
        if(consistent)search(next,i+1,spend+omitted*cost[i]);
    }
}
int main() {
    std::cin>>n>>budget;
    assert(n>0 && n<width-1 && budget>0);
    for(int i=0;i<n;++i)std::cin>>prime[i]>>cost[i];
    for(int a=0;a<mod;++a)for(int b=0;b<mod;++b) {
        if(a*b%mod==1)inverse[a]=b;
        for(int c=0;c<mod;++c)submod[a][b][c]=(c+mod-(a*b)%mod)%mod;
    }
    int i,target;
    while(std::cin>>i>>target) {
        assert(i>=-1 && i<n && target>=0 && target<mod);
        Rule r;r.rhs=target;
        for(int j=0;j<n;++j){int t;std::cin>>t;assert(t>=0 && t<mod);r.coef[j]=t;}
        if(i<0)always.push_back(r);else rules[i].push_back(r);
    }
    Space full{};full.dim=n;
    for(int j=0;j<n;++j)full.expr[j][j]=1;
    for(const Rule& r:always) if(!rule(full,r)){std::cout<<"initial inconsistency\n";return 0;}
    search(full,0,0);
    std::cout<<"nodes "<<nodes<<" leaves "<<leaves<<" solutions "<<hits<<'\n';
}

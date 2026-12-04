// Conditional order-thirteen constraints for a finite binary menu.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
using U=std::uint64_t;
constexpr int cap=80,field=13;
using Row=std::array<unsigned char,cap+1>;
int n, rank_now=0;
U budget, branches=0, leaves=0, emitted=0;
std::array<int,cap> pval{},value{};
std::array<U,cap> cost{};
std::array<Row,cap> basis{};
std::array<bool,cap> occupied{};
std::array<std::vector<Row>,cap> rules{};
std::vector<int> insertions;
int minus_product[13][13][13], inv[13];
bool insert(Row r){
    for(int i=0;i<n;++i)if(r[i]){
        int v=r[i];
        if(occupied[i]){
            const Row &b=basis[i];
            for(int j=i;j<=n;++j)r[j]=minus_product[v][b[j]][r[j]];
        }else{
            for(int j=i;j<=n;++j)r[j]=r[j]*inv[v]%field;
            basis[i]=r;occupied[i]=true;insertions.push_back(i);++rank_now;
            return true;
        }
    }
    return r[n]==0;
}
void restore(std::size_t mark){
    while(insertions.size()>mark){
        occupied[insertions.back()]=false;insertions.pop_back();--rank_now;
    }
}
bool pin(int i,int x){
    Row r{};r[i]=1;r[n]=x;
    if(!insert(r))return false;
    if(x)for(const Row &v:rules[i])if(!insert(v))return false;
    return true;
}
void test(){
    U removed=0;
    for(int i=0;i<n;++i){
        if(!value[i]){removed+=cost[i];if(removed>budget)return;continue;}
        for(const auto &row:rules[i]){
            int v=0;for(int j=0;j<n;++j)v+=row[j]*value[j];
            if(v%field!=row[n])return;
        }
    }
    ++emitted;std::cout<<"solution";
    for(int i=0;i<n;++i)if(value[i])std::cout<<" "<<pval[i];
    std::cout<<"\n";
}
void recover(int i){
    if(i<0){test();return;}
    if(!occupied[i]){
        value[i]=0;recover(i-1);value[i]=1;recover(i-1);return;
    }
    const auto &row=basis[i];
    int s=0;
    for(int j=i+1;j<n;++j)s+=row[j]*value[j];
    int x=(row[n]+field-s%field)%field;
    if(x<2){value[i]=x;recover(i-1);}
}
void search(int i,U used){
    ++branches;
    if(n-rank_now<=11 || i<0){++leaves;recover(n-1);return;}
    auto mark=insertions.size();
    if(pin(i,1))search(i-1,used);
    restore(mark);
    if(used+cost[i]<=budget && pin(i,0))search(i-1,used+cost[i]);
    restore(mark);
}
int main(){
    if(!(std::cin>>n>>budget) || n<1 || n>cap)return 1;
    for(int i=0;i<n;++i)std::cin>>pval[i]>>cost[i];
    for(int a=0;a<field;++a)for(int b=0;b<field;++b){
        if(a*b%field==1)inv[a]=b;
        for(int c=0;c<field;++c)minus_product[a][b][c]=(c+field-(a*b)%field)%field;
    }
    int owner;std::vector<Row> start;
    while(std::cin>>owner){
        Row r{};for(int i=0;i<=n;++i){int x;std::cin>>x;r[i]=x;}
        if(owner<0)start.push_back(r);else rules[owner].push_back(r);
    }
    for(const auto &r:start)if(!insert(r))return 2;
    search(n-1,0);
    std::cout<<"counts "<<branches<<" "<<leaves<<" "<<emitted<<"\n";
}

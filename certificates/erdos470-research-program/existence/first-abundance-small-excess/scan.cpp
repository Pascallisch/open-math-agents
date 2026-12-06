#include <iostream>
#include <vector>
using namespace std;
int main(){int N=8000000;vector<unsigned> s(N/2+1);for(int d=1;d<=N;d+=2)for(int j=d;j<=N;j+=2*d)s[j/2]+=d;for(int n=3;n<=N;n+=2){int E=(int)s[n/2]-2*n;if(E<=0)continue;int t=n;vector<int>p;for(int d=3;d*d<=t;d+=2)if(t%d==0){p.push_back(d);while(t%d==0)t/=d;}if(t>1)p.push_back(t);bool ok=true;for(int d:p)if(s[(n/d)/2]>=2*(n/d)){ok=false;break;}if(ok)cout<<n<<' '<<E<<'\n';}}

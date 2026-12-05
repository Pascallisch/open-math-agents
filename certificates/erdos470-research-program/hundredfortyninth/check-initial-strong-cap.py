from math import isqrt
M=2050987
s=bytearray(b'\1')*(M+1);s[0:2]=b'\0\0'
for p in range(2,isqrt(M)+1):
 if s[p]:s[p*p::p]=b'\0'*(((M-p*p)//p)+1)
qs=[i for i in range(786793,M+1,2) if s[i]]
assert len(qs)==89488 and qs[-1]==2050987
def prodtree(a):
 while len(a)>1:
  a=[a[i]*a[i+1] if i+1<len(a) else a[i] for i in range(0,len(a),2)]
 return a[0]
a=1693440*prodtree(qs[:-1]);b=1812930*prodtree([q-1 for q in qs[:-1]])
print('count',len(qs),'last',qs[-1],'previous',qs[-2], 'first',qs[0]);print('89487 below 2',a<b,'89488 above 2',a*qs[-1]>b*(qs[-1]-1))

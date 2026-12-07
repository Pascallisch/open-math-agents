from math import gcd
for ell in (5,7,13):
 period=ell*(ell-1)
 for n in range(1,2*period+1):
  allzero=all(sum(pow(x,j,ell) for j in range(n))%ell==0 for x in range(1,ell))
  assert allzero==(n%period==0)
 print('ell=',ell,'unit_zero_criterion_verified_through=',2*period)
for a in range(6):
 output={sum(pow(x,j,3) for j in range(a+1))%3 for x in (1,2)}-{0}
 assert output==({1},{2},{1},{1},{1,2},set())[a]
 print('a_mod6=',a,'nonzero_output_classes=',sorted(output))

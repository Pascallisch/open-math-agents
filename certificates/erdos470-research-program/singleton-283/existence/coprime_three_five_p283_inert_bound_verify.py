"""PARI-rebuild the finite sieve and independently check exact product bound."""
import argparse,json,subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--gp',default='gp');a=p.parse_args();j=json.loads((Path(__file__).parent/'coprime-three-five-p283-inert-bound.json').read_text());L=j['cutoff']
def gp(code):
 r=subprocess.run([a.gp,'-s','512M','-fq'],input=code+'\n',text=True,capture_output=True,check=True);assert not r.stderr,r.stderr;return r.stdout.splitlines()
I=list(map(int,gp('forprime(z=7,9999,if(z%3==1&&z!=283&&kronecker(283,z)==-1,print(z)));')));assert I==j['inert_primes']
code='Z='+str(I)+'; forprime(q=7,1000000,if(q%3!=2||q==71,next);f=q^2+q+1;if(f%283==0,next);bad=0;for(i=1,#Z,if(f%Z[i]==0,bad=1;break));if(bad||kronecker(283,f)!=1,next);print(q));'
Q=list(map(int,gp(code)));assert Q==j['retained_square_bases'] and len(Q)==8429
code='Q='+str(Q)+';N=284;D=283;for(i=1,#Q,N*=Q[i]^2+Q[i]+1;D*=Q[i]^2);print(500*N<613*D);'
assert gp(code)==['1'];assert 2*(L-387000)*500==613*L
print(json.dumps({'pari_inert_primes':len(I),'pari_retained':len(Q),'exact_product_upper':'613/500','retained_list_matches':True}))

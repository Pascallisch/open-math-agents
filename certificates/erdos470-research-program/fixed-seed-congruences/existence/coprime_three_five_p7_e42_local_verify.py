import argparse,json,math,subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--gp',default='gp');a=p.parse_args();D=Path(__file__).parent;j=json.loads((D/'coprime-three-five-p7-e42-local-control.json').read_text());q=j['q'];r=j['r'];f=lambda z:z*z+z+1;G=lambda x,y:4*f(x)*f(y)-7*x*x*y*y-21;X=3628804273278072907021;Y=7**4*313*11197*1049551879261
assert f(q)==X and f(r)==Y;B=7*q*q*r*r;S=8*f(q)*f(r);M=j['modulus'];assert B==j['seed'] and S==j['sigma_seed'] and S<2*B and math.gcd(B,S)==7 and (S-2*B-42)%(2*M)==0
for z in j['local']:
 m=z['prime']**z['power'];assert G(z['x'],z['y'])%m==0 and math.gcd(z['x']*z['y'],m)==1
primes=[q,r,X,7,313,11197,1049551879261,2539];cmd='P='+str(primes)+';for(i=1,#P,if(!isprime(P[i]),error("composite")));for(i=3,7,if(kronecker(-3,P[i])!=1,error("not split")));print(#P);\n';o=subprocess.run([a.gp,'-fq'],input=cmd,text=True,capture_output=True,check=True);assert not o.stderr and o.stdout.strip()==str(len(primes))
print(json.dumps({'input_and_output_primes_proved':len(primes),'odd_output_factors_split':True,'seed_deficient':True,'seed_gcd':7,'target_difference_mod_2M':0}))

"""Compare the separately reconstructed tree to the personally returned Posca object."""
from pathlib import Path
from math import prod,isqrt
import subprocess,re,hashlib,json
root=Path(__file__).resolve().parent
gitdir=root
sha='de2de6d6c37cc4a4df44d14d2f1461979c862e57'
path='certificates/erdos470-kernel-posca/runs/'
def obj(name):return subprocess.check_output(['git','-C',str(gitdir),'show',sha+':'+path+name])
def read_tsv(k):
    name=Path('/tmp/erdos470-existence-posca-k8-branches-'+str(k)+'.tsv')
    raws=name.read_bytes();data={}
    for row in raws.splitlines():
        a,b,c,l,p,t=map(int,row.split());assert (a,b,c) not in data;data[(a,b,c)]=(l,p,t)
    return data,hashlib.sha256(raws).hexdigest()
original=obj('k8_branches.log');reported={}
for line in original.decode().splitlines():
    m=re.fullmatch(r'DONE \((\d+), (\d+), (\d+)\) prefixes=(\d+) pen=(\d+) sols=(\d+) sec=[\d.]+',line)
    if m:
        a,b,c,x,y,z=map(int,m.groups());assert (a,b,c) not in reported;reported[(a,b,c)]=(x,y,z)
    else:assert line.startswith(('START ','END '))
allr,d=read_tsv(0)
assert allr==reported and len(allr)==6396
sums=tuple(map(sum,zip(*allr.values())))
assert sums==(21923372,629277184,0)
control=obj('control8.txt');sols=[];observed=[]
C=None
for row in control.decode().splitlines():
    if row.startswith('START '):C=int(re.search(r' C=(\d+) ',row).group(1))
    if row.startswith('SOLUTION '):
        p=list(map(int,re.findall(r'\d+',row)))
        assert p==sorted(set(p)) and all(q>630 and all(q%i for i in range(2,isqrt(q)+1)) for q in p)
        assert 104*prod(q+1 for q in p)-105*prod(p)==C
        sols.append((C,p))
    if row.startswith('DONE '):observed.append(tuple(map(int,re.search(r'prefixes=(\d+) pen=(\d+) sols=(\d+)',row).groups())))
assert len(sols)==len(observed)==2
for k in range(2):
    my,_=read_tsv(1+k);assert list(my.values())==[observed[k]]
stdout=(root/'audit-posca-315-eight.txt').read_bytes()
our=[[int(v) for v in row.split()[1:]] for row in stdout.splitlines() if row.startswith(b'INTEGER ')]
assert our==[v for _,v in sols]
out=dict(sha=sha,signed_log_sha256=hashlib.sha256(original).hexdigest(),external_control_log_sha256=hashlib.sha256(control).hexdigest(),matched_depth3=len(allr),real_counts=sums,our_ordered_branches_sha256=d,actual_integer_final=[],control_solutions=sols,control_counts=observed,external_k8_result=obj('k8.txt').decode().strip(),audit_stdout_sha256=hashlib.sha256(stdout).hexdigest())
(root/'audit-posca-315-eight.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))

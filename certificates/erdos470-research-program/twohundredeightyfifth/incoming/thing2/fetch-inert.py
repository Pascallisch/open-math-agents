"""Retrieve exact Thing 2 evidence and decode data without executing it."""
import ast,base64,gzip,hashlib,io,json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen, Request

root=Path(__file__).resolve().parent
common='certificates/erdos470-research-program/coordination/returns/'
groups={
    'cap211':('bc625f7818dd49f898871b00c41b591f1274f2e4','163200Z',
       ('gmp-code','gmp-receipts','high-code','high-receipts-a','high-receipts-b','ordinary-code','ordinary-receipts')),
    'height1e31':('090878556aa7472c96059d85c8d5069204585862','163000Z',
       ('code-a','code-b','code-alt','receipts-a','receipts-b','receipts-c')),
}
jobs=[(group,commit,time,part) for group,(commit,time,parts) in groups.items() for part in parts]
def parse(t):
    group,commit,time,part=t
    path=common+f'thing2-20261206T{time}-{group}-{part}/unpack-bundle.py'
    stored=root/f'{group}-{part}.pydata'
    if not stored.exists():
        url=f'https://raw.githubusercontent.com/Pascallisch/open-math-agents/{commit}/{path}'
        with urlopen(Request(url,headers={'User-Agent':'Erdos470-evidence-review'}),timeout=15) as f:
            raw=f.read(4_000_001)
        assert len(raw)<=4_000_000
        with stored.open('xb') as f:f.write(raw)
    else:
        raw=stored.read_bytes()
    vals=[ast.literal_eval(i.value) for i in ast.parse(raw).body if isinstance(i,ast.Assign) and len(i.targets)==1 and isinstance(i.targets[0],ast.Name) and i.targets[0].id=='PAYLOAD']
    assert len(vals)==1 and isinstance(vals[0],str)
    with gzip.GzipFile(fileobj=io.BytesIO(base64.b64decode(''.join(vals[0].split()),validate=True))) as f:
        data=f.read(8_000_001)
    assert len(data)<=8_000_000
    payload=json.loads(data)
    return group,commit,part,raw,payload.get('files',payload)
records=[]
errors=[]
with ThreadPoolExecutor(max_workers=6) as ex:
    fs=[ex.submit(parse,j) for j in jobs]
    for job,f in zip(jobs,fs):
        try: group,commit,part,raw,files=f.result()
        except Exception as e:
            errors.append((job[-1],str(e)));continue
        target=root/group
        target.mkdir(exist_ok=True)
        for name,val in files.items():
            assert name and not name.startswith('.') and Path(name).name==name and isinstance(val,str)
            p=target/name
            if p.exists(): assert not p.is_symlink() and p.read_text()==val
            else:
                with p.open('x') as h:h.write(val)
        records.append(f'{hashlib.sha256(raw).hexdigest()}  {group}-{part}.pydata  {commit}')
        print(group,part,len(files))
(root/'archive-sha256.txt').write_text('\n'.join(records)+'\n')
for e in errors: print('bundle unavailable',*e)
assert not errors

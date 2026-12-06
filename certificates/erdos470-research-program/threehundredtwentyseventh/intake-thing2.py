"""Fetch pinned raw source and decode only literal archive payloads, as data."""
import ast,base64,gzip,json,re
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
here=Path(__file__).resolve().parent
route='https://raw.githubusercontent.com/Pascallisch/open-math-agents/'
root='/certificates/erdos470-research-program/coordination/returns/'
modes={'height':('a538b52926e1a101b052b14ae3b551807bd2056e','thing2-20261206T213600Z', [f'height1e33-{s}/unpack-bundle.py' for s in ['code-a','code-b','code-c','code-singleton-a','code-singleton-b','code-split','receipts-a','receipts-b','receipts-c','receipts-d','receipts-e']]+['result.md']),
'b2':('f436f9742079f7ff3121ae9168ae2ca36cbb88e9','thing2-20261206T213800Z-crt-b2',['code.py','early-receipts.py','factors-early.py','factors-late.py','late-receipts.py','result.md']),
'b1late':('95471af4214ccc27f599634c932a4844068410a1','thing2-20261206T214200Z-crt-b1-late',['replay.py','result.md'])}
jobs=[(mode,*v[:2],fname) for mode,v in modes.items() for fname in v[2]]
def get(job):
    mode,sha,prefix,fname=job
    name=prefix+'-'+fname
    raw=here/'incoming/thing2'/mode/'raw'/name
    raw.parent.mkdir(parents=True,exist_ok=True)
    with urlopen(route+sha+root+name,timeout=18) as resp:
        content=resp.read(8_000_001)
    assert len(content)<8_000_001
    raw.write_bytes(content)
    return mode,name,sha256(content).hexdigest(),content
with ThreadPoolExecutor(8) as pool:
    delivered=list(pool.map(get,jobs))
for mode,name,digest,data in delivered:
    if not name.endswith('.py'): continue
    # Capture the literal only and never import or invoke the wrapper.
    choices=[n.value.value for n in ast.parse(data).body
             if isinstance(n,ast.Assign) and isinstance(n.value,ast.Constant)
             and isinstance(n.value.value,str) and len(n.value.value)>100
             and re.fullmatch(r'[A-Za-z0-9+\s/=]+',n.value.value)]
    assert len(choices)==1,(mode,name)
    z=base64.b64decode(''.join(choices[0].split()),validate=True)
    values=json.loads(gzip.decompress(z))
    listed=values['files'] if 'files' in values else values
    assert len(listed)<5000
    out=here/'incoming/thing2'/mode/'decoded'
    out.mkdir(parents=True,exist_ok=True)
    for key,val in listed.items():
        path=Path(key)
        assert isinstance(val,str) and path.parts and all(re.fullmatch(r'[a-zA-Z0-9._-]+',p) and p not in {'.','..'} for p in path.parts)
        dst=out/path
        dst.parent.mkdir(parents=True,exist_ok=True)
        if dst.exists(): assert dst.read_text()==val,(name,key)
        else: dst.write_text(val)
    print(mode,name,len(listed),digest)

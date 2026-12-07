from pathlib import Path
import base64,gzip,io,json,re
from hashlib import sha256
base=Path(__file__).resolve().parent
for q,n,digest in (
 (5801,9,'8f264e9836812a8a75d95780f8fdc90b6bffbf7627e567f347878437b4f464b2'),
 (5807,1,'abfe137a5e4c7661a8e2cba657fa4507a95e90754cda5946d2e609b585e2a1e7'),
):
    src=base/f'q{q}-split'
    paths=sorted(src.glob(f'data-{q}-*.b64'))
    assert len(paths)==n
    c=base64.b64decode(''.join(p.read_text().strip() for p in paths),validate=True)
    assert sha256(c).hexdigest()==digest
    with gzip.GzipFile(fileobj=io.BytesIO(c)) as f: raw=f.read(32_000_001)
    assert len(raw)<=32_000_000
    collection=json.loads(raw)
    dst=base/f'q{q}-decoded'
    dst.mkdir(exist_ok=True)
    for name,val in collection.items():
        assert re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9.-]*',name) and isinstance(val,str)
        binary=val.encode()
        loc=dst/name
        if loc.exists(): assert loc.read_bytes()==binary
        else: loc.write_bytes(binary)
        print(q,name,len(binary),sha256(binary).hexdigest())

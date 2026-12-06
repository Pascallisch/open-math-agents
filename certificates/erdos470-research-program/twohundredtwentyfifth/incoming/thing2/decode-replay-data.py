"""Extract the pinned Thing 2 payload as data, without executing the source."""
import ast,base64,gzip,hashlib,io,json
from pathlib import Path

directory=Path(__file__).resolve().parent
raw=(directory/'unpack-bundle.py').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='ee73135e5c1fa383d8ed7c148fd7f812b93cb3f017f3503cd3222d7b22ac7c90'
tree=ast.parse(raw)
payload=[node.value.value for node in tree.body if isinstance(node,ast.Assign)
         and len(node.targets)==1 and isinstance(node.targets[0],ast.Name)
         and node.targets[0].id=='PAYLOAD' and isinstance(node.value,ast.Constant)]
assert len(payload)==1 and isinstance(payload[0],str)
compressed=base64.b64decode(''.join(payload[0].split()),validate=True)
with gzip.GzipFile(fileobj=io.BytesIO(compressed)) as stream:
    decoded=stream.read(2_000_001)
assert len(decoded)<=2_000_000
data=json.loads(decoded)['files']
assert isinstance(data,dict) and len(data)==464
out=directory/'decoded-evidence';out.mkdir(exist_ok=True)
for name,value in data.items():
    assert isinstance(name,str) and Path(name).name==name and not name.startswith('.')
    assert isinstance(value,str)
    dest=out/name
    if dest.exists():
        assert not dest.is_symlink() and dest.read_text()==value
    else:
        with dest.open('x') as handle:
            handle.write(value)
print(len(data),'verified files; transport not executed')

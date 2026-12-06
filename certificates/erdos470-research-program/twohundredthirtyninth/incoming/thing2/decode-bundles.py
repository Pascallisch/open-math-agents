"""Hash-check and extract literal text payloads without executing incoming code."""
import ast,base64,gzip,hashlib,io,json
from pathlib import Path

roots=(
 ('height-bundle.py','92b5310ecf6d14499c7238e5b276a87f9972d684a7cb7fa1c8d76d45681d7ba5','height-data'),
 ('primary229-bundle.py','5755ad67d007129213d7bf2fbe979410f3049e86b59ec1471e5b5a92271ad841','primary-data'),
 ('alt229-code-bundle.py','8171672133f9b4abc2bab013354773e8b8605597c71dfae5c8cb8f0bf8dd003f','alt-data'),
 ('alt229-low-bundle.py','1ded8ef9917403ae219676bad974f4ebadbda2da38317c8e69a8004cbed311b4','alt-data'),
 ('alt229-high-bundle.py','4b98713b9ece6a776d762b0e4254d53d370b6c0d600cfa6b6bd2c6263d335d0c','alt-data'),
)
here=Path(__file__).resolve().parent
for name,digest,directory in roots:
    raw=(here/name).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    xs=[s.value.value for s in ast.parse(raw).body if isinstance(s,ast.Assign) and len(s.targets)==1
        and isinstance(s.targets[0],ast.Name) and s.targets[0].id=='PAYLOAD' and isinstance(s.value,ast.Constant)]
    assert len(xs)==1 and isinstance(xs[0],str)
    with gzip.GzipFile(fileobj=io.BytesIO(base64.b64decode(''.join(xs[0].split()),validate=True))) as f: data=f.read(2000001)
    assert len(data)<=2000000
    payload=json.loads(data); files=payload.get('files',payload)
    assert isinstance(files,dict)
    p=here/directory;p.mkdir(exist_ok=True)
    for filename,value in files.items():
        assert filename not in ('.','..') and Path(filename).name==filename and not filename.startswith('.') and isinstance(value,str)
        d=p/filename
        if d.exists():assert not d.is_symlink() and d.read_text()==value
        else:
            with d.open('x') as out:out.write(value)
    print(f'{name}: {len(files)} inert files hash-checked')

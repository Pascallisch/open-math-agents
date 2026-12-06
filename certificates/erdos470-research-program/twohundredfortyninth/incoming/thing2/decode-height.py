"""Hash-check and extract literal text payloads without executing incoming code."""
import ast,base64,gzip,hashlib,io,json
from pathlib import Path

roots=(('incoming-bundle.py','6ccb4f06d69ced16332ba9064a63b415f3a52e9038d5b17789183ed0937e491d',"height-data"),)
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

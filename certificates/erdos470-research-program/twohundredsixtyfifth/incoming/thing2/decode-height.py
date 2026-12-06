"""Hash-check and extract literal text payloads without executing incoming code."""
import ast,base64,gzip,hashlib,io,json
from pathlib import Path

roots=(('bundle-replay1.py', 'a7c480f6db04080d017703d134d26938f1d15860c0521904f0961bbc70e5801a', 'height-data'), ('bundle-replay2.py', '15742f2f80f85d75d779ff41e0ee82db6b776c3c35d684fc71d6caca8490f15a', 'height-data'), ('bundle-receipts.py', 'b233faa9b17a1e2f493e51caa059a3325b073aef3943fe10637020396d423c85', 'height-data'))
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

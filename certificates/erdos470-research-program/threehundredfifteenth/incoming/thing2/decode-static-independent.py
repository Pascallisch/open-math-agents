from pathlib import Path
import ast,base64,gzip,io,json,hashlib
D=Path(__file__).parent; out=D/'height3e32';out.mkdir(exist_ok=True)
for b in sorted(D.glob('*.pydata')):
 raw=b.read_bytes();tree=ast.parse(raw)
 X=[ast.literal_eval(v.value) for v in tree.body if isinstance(v,ast.Assign) and len(v.targets)==1 and isinstance(v.targets[0],ast.Name) and v.targets[0].id=='PAYLOAD']
 assert len(X)==1 and isinstance(X[0],str)
 z=base64.b64decode(''.join(X[0].split()),validate=True)
 with gzip.GzipFile(fileobj=io.BytesIO(z)) as g: payload=g.read(8000001)
 assert len(payload)<=8000000
 obj=json.loads(payload); files=obj.get('files',obj);assert isinstance(files,dict)
 for name,text in files.items():
  assert isinstance(name,str) and name and Path(name).name==name and not name.startswith('.') and isinstance(text,str)
  p=out/name
  if p.exists():assert not p.is_symlink() and p.read_bytes()==text.encode()
  else:p.write_bytes(text.encode())
 print(b.name,hashlib.sha256(raw).hexdigest(),len(files))

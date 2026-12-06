from pathlib import Path
import ast,base64,gzip,json,hashlib,io
root=Path(__file__).resolve().parent
out=root/'height1e32'
out.mkdir(exist_ok=True)
checks=[]
for part in sorted(root.glob('*.pydata')):
 raw=part.read_bytes()
 found=[ast.literal_eval(n.value) for n in ast.parse(raw).body
        if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)
        and n.targets[0].id=='PAYLOAD']
 assert len(found)==1 and isinstance(found[0],str)
 packed=base64.b64decode(''.join(found[0].split()),validate=True)
 with gzip.GzipFile(fileobj=io.BytesIO(packed)) as f:
  plain=f.read(8_000_001)
 assert len(plain)<=8_000_000
 data=json.loads(plain)
 for name,v in data.get('files',data).items():
  assert name and not name.startswith('.') and Path(name).name==name and isinstance(v,str)
  p=out/name
  if p.exists(): assert not p.is_symlink() and p.read_text()==v
  else:
   with p.open('x') as f:f.write(v)
 checks.append(hashlib.sha256(raw).hexdigest()+'  '+part.name)
 print(part.name,len(data.get('files',data)))
(root/'archive-sha256.txt').write_text('\n'.join(checks)+'\n')

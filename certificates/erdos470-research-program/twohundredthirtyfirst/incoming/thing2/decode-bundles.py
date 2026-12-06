"""Read the two pinned transport literals as bounded inert data."""
import ast
import base64
import gzip
import hashlib
import io
import json
from pathlib import Path

here=Path(__file__).resolve().parent
for name,h,n,out in (
    ('height-bundle.py','7aedd7eb4d26af6a137177634d5a06be432484df50f3aff0f1a073f1c490e9c8',483,'height-data'),
    ('primary227-bundle.py','14eda5d83f3823f002bf64b0946065a7dc28ae9a2774bd3d63bfa498306145ce',225,'primary227-data'),
):
    raw=(here/name).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==h
    assign=[s.value.value for s in ast.parse(raw).body if isinstance(s,ast.Assign)
            and len(s.targets)==1 and isinstance(s.targets[0],ast.Name)
            and s.targets[0].id=='PAYLOAD' and isinstance(s.value,ast.Constant)]
    assert len(assign)==1 and isinstance(assign[0],str)
    with gzip.GzipFile(fileobj=io.BytesIO(base64.b64decode(''.join(assign[0].split()),validate=True))) as src:
        data=src.read(2000001)
    assert len(data)<=2000000
    val=json.loads(data)
    files=val.get('files',val)
    assert isinstance(files,dict) and len(files)==n
    directory=here/out;directory.mkdir(exist_ok=True)
    for f,v in files.items():
        assert f not in ('.','..') and Path(f).name==f and not f.startswith('.')
        assert isinstance(v,str)
        target=directory/f
        if target.exists():
            assert not target.is_symlink() and target.read_text()==v
        else:
            with target.open('x') as outstream:outstream.write(v)
    print(name,n,'inert files verified')

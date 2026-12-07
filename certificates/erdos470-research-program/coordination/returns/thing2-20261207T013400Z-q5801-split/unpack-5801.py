# Thing 2 replay. Run this file from an empty directory.
from pathlib import Path
import gzip,base64,hashlib,json
d=Path(__file__).resolve().parent
files=sorted(d.glob('data-5801-*.b64'))
assert len(files)==9
c=base64.b64decode(''.join(f.read_text().strip() for f in files),validate=True)
assert hashlib.sha256(c).hexdigest()=='8f264e9836812a8a75d95780f8fdc90b6bffbf7627e567f347878437b4f464b2'
for name,text in json.loads(gzip.decompress(c)).items():
    assert Path(name).name==name
    with open(name,'x',encoding='utf-8') as f:f.write(text)

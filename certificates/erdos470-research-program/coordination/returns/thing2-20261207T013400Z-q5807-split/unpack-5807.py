# Thing 2 replay. Run this file from an empty directory.
from pathlib import Path
import gzip,base64,hashlib,json
d=Path(__file__).resolve().parent
files=sorted(d.glob('data-5807-*.b64'))
assert len(files)==1
c=base64.b64decode(''.join(f.read_text().strip() for f in files),validate=True)
assert hashlib.sha256(c).hexdigest()=='abfe137a5e4c7661a8e2cba657fa4507a95e90754cda5946d2e609b585e2a1e7'
for name,text in json.loads(gzip.decompress(c)).items():
    assert Path(name).name==name
    with open(name,'x',encoding='utf-8') as f:f.write(text)

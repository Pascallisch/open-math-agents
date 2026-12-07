# Thing 2 signed certificate bundle. Run from the directory with the data files.
from pathlib import Path
import base64,gzip,hashlib,json
files=sorted(Path(__file__).resolve().parent.glob('data-5813-*.b64'))
assert len(files)==12
payload=base64.b64decode(''.join(f.read_text().strip() for f in files),validate=True)
assert hashlib.sha256(payload).hexdigest()=='954e4db3f21caff96f3cb10d6564916a917539897136f31bdffea79165413ec7'
for name,text in json.loads(gzip.decompress(payload)).items():
    assert Path(name).name==name
    with open(name,'x',encoding='utf-8') as f:
        f.write(text)

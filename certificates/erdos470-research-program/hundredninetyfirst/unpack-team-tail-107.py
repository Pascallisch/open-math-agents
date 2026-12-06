"""Verify each text chunk and reproduce precisely the pinned team JSON bytes."""
import base64, gzip, hashlib, json, sys
from pathlib import Path
base=Path(__file__).resolve().parent
m=json.loads((base/'team-tail-107-manifest.json').read_text())
parts=[]
for row in m['parts']:
    g=(base/row['name']).read_bytes().strip()
    assert len(g)==row['size'] and hashlib.sha256(g).hexdigest()==row['sha256']
    parts.append(g)
z=base64.b64decode(b''.join(parts),validate=True)
assert len(z)==m['gzip_size'] and hashlib.sha256(z).hexdigest()==m['gzip_sha256']
b=gzip.decompress(z)
assert len(b)==m['raw_size'] and hashlib.sha256(b).hexdigest()==m['raw_sha256']
assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==m['git_blob_sha1']
assert hashlib.sha256((base/m['caps_name']).read_bytes()).hexdigest()==m['caps_sha256']
assert len(sys.argv)==2, 'pass the output JSON path'
p=Path(sys.argv[1]);p.write_bytes(b)
print(m['git_blob_sha1'],len(b),m['raw_sha256'])

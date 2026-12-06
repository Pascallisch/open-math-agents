"""Fetch and parse Thing 2's pinned literal archives without running unpackers."""
import ast,base64,gzip,hashlib,io,json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request,urlopen
root=Path(__file__).resolve().parent
target=root/"height-data"
target.mkdir(exist_ok=True)
rows=json.loads((root/"pinned-bundle-paths.json").read_text())
def fetch(row):
    sha=row["commit"]
    (p,)=row["files"]
    name=p.split("/")[-2].split("-height3e30-")[1]
    assert name in {"code-a","code-b","code-alt","receipts-a","receipts-b","receipts-c"}
    saved=root/(name+".pydata")
    if not saved.exists():
        url=f"https://raw.githubusercontent.com/Pascallisch/open-math-agents/{sha}/{p}"
        with urlopen(Request(url,headers={"User-Agent":"Erdos470-evidence-review"}),timeout=10) as f:
            raw=f.read(4_000_001)
        assert len(raw)<=4_000_000
        saved.write_bytes(raw)
    else:
        raw=saved.read_bytes()
    vals=[ast.literal_eval(i.value) for i in ast.parse(raw).body if isinstance(i,ast.Assign) and len(i.targets)==1 and isinstance(i.targets[0],ast.Name) and i.targets[0].id=="PAYLOAD"]
    assert len(vals)==1 and isinstance(vals[0],str)
    with gzip.GzipFile(fileobj=io.BytesIO(base64.b64decode("".join(vals[0].split()),validate=True))) as f:
        data=f.read(8_000_001)
    assert len(data)<=8_000_000
    payload=json.loads(data)
    return name,sha,raw,payload.get("files",payload)
man=[]
with ThreadPoolExecutor(max_workers=6) as ex:
    for part,sha,raw,files in ex.map(fetch,rows):
        man.append(f"{hashlib.sha256(raw).hexdigest()}  {part}.pydata  {sha}")
        for name,val in files.items():
            assert Path(name).name==name and name and not name.startswith(".") and isinstance(val,str)
            dst=target/name
            if dst.exists():
                assert not dst.is_symlink() and dst.read_text()==val
            else:
                with dst.open("x") as f:f.write(val)
        print(f"{part} {len(files)} inert files")
(root/"local-bundle-sha256.txt").write_text("\n".join(man)+"\n")

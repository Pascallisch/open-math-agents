# Thing 2 signed replay bundle, 2026-12-06. Run in an empty scratch directory.
import base64,gzip,json,pathlib

PAYLOAD = """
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
"""

if __name__ == "__main__":
    contents=json.loads(gzip.decompress(base64.b64decode(PAYLOAD)))
    for name,text in contents["files"].items():
        if pathlib.Path(name).name != name:
            raise ValueError(name)
        with open(name,"x",encoding="utf-8") as f:
            f.write(text)
    print("Extracted",len(contents["files"]),"Thing 2 replay files.")

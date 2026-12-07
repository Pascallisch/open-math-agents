# Thing 2 signed replay bundle, 2026-12-06. Run in an empty scratch directory.
import base64,gzip,json,pathlib

PAYLOAD = """
H4sIAAAAAAACA+2TwW6DMAyG3yXnMhHaXbhN2yrtMKlqt9PYIQO3zRoISky7qeq7L2kBQbqicVslOJnf/h1D/
O3JkgvQJNwTxbINHXtr4Ks1jmF869GJR80TeNSnXkCp53v+TSIzICHxo4yM/uqRBRrLPiIsIiGdjCKSmyAix8
qImHdhEz41UWEi47OaSYW+laogkwnoMs4VT2GBkFeCYBqrHONqJjVHLjPd0J4yhJViom4hkyLGmYIl/2o0Pqo
voLGSUpNOZt2602Up1Y6p30ztTKfNmVfBFpQ2JzqfVulOeVoI5PdMCN0UHtMcv5vClMUo1QIQBSTNRDlEy/2a
KdBSbNuVc/iEGCFZxDKHeqgcGN4hgjlQt8QHrnOG8bpucpKd80pR7kCd+rcTU/NhHyzetNU5xNL8jLqzvfVnp
jfuHZdyNXgpx8wMVd9EkVn97f3QueoB7Y+H4+nAI6ADHgMe14uHXfG+eLiey3iYigGPAY+rxcNsam88zjwX8b
CVAx4DHteKh93fvnicey7hcawc8Bjw+Pd4HA4/Y2nZ2qYPAAA=
"""

if __name__ == "__main__":
    contents=json.loads(gzip.decompress(base64.b64decode(PAYLOAD)))
    for name,text in contents["files"].items():
        if pathlib.Path(name).name != name:
            raise ValueError(name)
        with open(name,"x",encoding="utf-8") as f:
            f.write(text)
    print("Extracted",len(contents["files"]),"Thing 2 replay files.")

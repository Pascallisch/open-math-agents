# Thing 2 signed replay bundle, 2026-12-06. Run in an empty scratch directory.
import base64,gzip,json,pathlib

PAYLOAD = """
H4sIAAAAAAACA72a3W4cNwyF32WvM4VEUn95lW4v3NhFjRo2YLsFCsPvXllbz1CkgCxHxtwEMSN6z0dSmqPZv
J3+uH+4ezl9fzs93zz+5XF5Rp+X32G5u3l++Hf58fy6eOd8Wbyvf/5y+/R4d/p+cufH07frMp7+fq0Jb+fTw9
P59L39y7fz6c/7jx/85YeXh6fXl/rz+RSjQzifauyf+5f717tbEX1+uqx09e8/bh5v729vXu8+Ar/+9v4zSVU
RWBA+10uATT9I+b5QTgWzIkjoioc4y+AXD9fqb2uFdr9WHjrdOYdQIGdXlHLIrorHTjntUN4GwlJ/liEp+Aip
HgSfMyqMLTpRflg8Xiu/rRXCYVWN/dQ78OAxJ63bEzrA3E8O4g7trZxoaADLkBy8ASgbQD6QVyBbdKIBuHi6V
n5bK4Tjqpr6mQkBINYWRH325EzFl0455B3SWzXJUH+WITF4/UnWH3FU/y06UX9afLhWflsrhNOqOvQjU7wv2b
lIgw0QKRVHnfSQdmhv5QyGBrAMycEbEGQDIKWgB2mLTjQgLD5eK7+tFcLDqjr2M5OTo0ze6UdXJJ+DT9MHUGj
VjIb6swyJwesfVf0RSJ+kW3Si/nHx6Vr5ba0QHlfVSdTfUQroSG+A6L1P0M9/2aG8FTMZys8yJAUvf9ImKA58
xBadKH9afL5WflsrhKdVde7Ln7A+ZoPL+tz0GKr9DP38A+zQ3sqZDQ1gGZKDNyCrBsQEAyexRicakJfr5be1Q
nheVYstW+oZUznywIDWZ0PIvf3fcfzkVsxiKD/LkBS8/EWVn2hwA9iiE+Uvi+US9v9qIX5TroxboghQIgz8c6
q/3mXqt4EvYQfD5WJl4dgyJEt3GVONqDt6YCjW6P5GtM9awNAMntFDAL8Rg2qKd/Xg1BBrdAaiKkILwud6CbD
pV5cBLBld1NuBxycQLrd0w7WSZwiM7mavrpUlFH02rcEJhFZWsPSBZQgE3gpQvajbNyiENTiB0G4qYLjb8AyB
wO82oO42iUrSZ9NncAKheX0w3A54hkDgtwMI+hVX8YM3XGX2ctY+aQGDweYZAoEbbFAGOzqnj6Q1OIHQLCcYT
CrPEAjcpIIyqfW+r/fCGpxAaKYNDDaPZwgEbvNA2bww6kL4gi404wMGq8QzBAK3SqCsEgEO3hR9BicQyuVZZU
BgGQKhdM83hTDqAs13oX3SggaLwTN6BOQWA5XFwBT164o1OINQ9ZAF4HO9lL+pV08EH+DDDGmHxOITCM0uoMF
g8AyBwQ0GKoOBo0HCLxiki28zGAyeIRA6r4eHIbTJQMsosQyBwKcJ6TCEZhfQYDB4hkDgBgP168cIg7ePcfrb
p/ZJCxoMBs8QCNxgoH6DN+oCfEEXml1Ag8HgGQKBGwxMhyE0u4AGg8EzBAI3GJgPQ2h2AQ0Gg2cIBG4wsByGU
C7PKgMCyxAIpXu+HYXQPmkhg8HgGT0CcYNBfvCMDqMHdJhGqHqCBeBzvZS/qVfHafIlDt7AsPAEQDMLZLAXPE
NAcHtB+r8mjMbIf8EYNbNABnvBMwQCtxeEhyFcjKfBXvAMgdCZVToMoY02WfYCyxAIfDtQOAyhmQUy2AueIRC
4vaB4GEIzC2SwFzxDIHB7QekwhGYWyGAveIZA4PaC8mEI+SKIytUILEMg5A6hLugv/3lw98+zAG2sDftgW9+L
55sg6vcW1Trh4M3FGt4P0IbasAu29T0A3wLaYAeHoL9YYOH9AG2kDXtgW98D8A0w+Jo2pjT4onAL7wdoA20w2
Nv6HoCPv/6i08cyeJfNwvsBmlv2Bn/NEnoE7q69ctc5usEQbdGfELy//wddvPRyQSsAAA==
"""

if __name__ == "__main__":
    contents=json.loads(gzip.decompress(base64.b64decode(PAYLOAD)))
    for name,text in contents["files"].items():
        if pathlib.Path(name).name != name:
            raise ValueError(name)
        with open(name,"x",encoding="utf-8") as f:
            f.write(text)
    print("Extracted",len(contents["files"]),"Thing 2 replay files.")

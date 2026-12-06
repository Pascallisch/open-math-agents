# Thing 2 signed replay bundle, 2026-12-06. Run in an empty scratch directory.
import base64,gzip,json,pathlib

PAYLOAD = """
H4sIAAAAAAACA+2bS2/jNhCA/4vOm4IcPkTmVrS7QA8FFsn2VPegtZnEjSMZkrzbIsh/LyU/IosWa0pcwIDHS
QBmKFGKlE/Db0y/Jg/LlamS29ekzPJnym6ezPLxqaak87qh9rt52Yb9sRsR+1Ut88eVqYucavhpUeQmuU3ILE
8+TBup2NR2oNdZks2SW0o+zJK1bcySdrdZYn9ftR3UtjZNi7ImBrbZbLzZN/JiYSrb1qluxiiXL+a+NuttSDW
7ZFW923adLcvPRbWsl0VedWK/5bV5LLPVLnQ4zy/NH/bxZV3/2+/5PauezeJzaR6W/5jqdO/9qqgHuu6K9651
WSw287o31i76xVSHDV9stz2kN94b5aEov2flqZ2Oe7y79a5Oab6ZsrJH7F3Ifby3+ctmVS9/yVarZjul9T60v
6yd0KdsXhflvanrlVl0d9+dSNWN/ZGXpipW3463vDN/m3ltr/28WJvDia1NVv9c18YesjoK/rqs1lk9fzoMsg
33jrcLFt9NuR3/uOOT/eO+ZvPn4+idmRf2ghxGbv7Pmpvfv8+78P7Ed+F5Zk/Ktjlo2t6QTd50/fnX2/nkUX5
DuY7B8NBIZzJM+Z5hrr0MM6H6DDORIsMXxTATvM9wJ4QMOwxLko5FWNiWojEQHhrpTIQF2SOsqB9h4iJMEOEL
Q5iAg/B7CBF2EGaCjUVYwQ3QKAgPjXQmwgp2CNtBvAgDY32EgQEifFEIA6R9hDshRNhBGJgIRBiiyTCEyTBMl
mFos/QxwoogwpeFcPucPUb4PYQIOwhT4DCW4ckyDGEyDCjDVzGT5u5MmuNMOqYMQzQZhjAZBpThq0jDWjlp+D
2ECEeQYYgmwxAmw4AyfB0yLF0ZlohwRBnm0WSYh8kwnyzDLsCI70XhS/rwEkR3OPuOBXeyAfMwA+aTDXj7DD9
GFwTCe1HwUuJMnzshBNgBWAAZi/BkA+ZhBszRgK9i+iydIlYnhAhHMGAezYB5mAFzNOCrQNjNwoBZ2GvAPAzh
aEk4LAdHSMGp0M7S6Cb4P4uj7RMiBdk+Js5GmTHZPhqHcaaqTf8DRCul+TDU8uqWaTE044CJtU65HAn11LQcl
pUjJOUUWOqkZRuUfqiZ0mkI0EB4K+HDQAsq+TDQQgo5DDTHRVsI9DDQyia5wCwtY5WpZVCVWk4uUiueCuGUu9
pozIqXSCmB1As0CKXb59AQ0jjr3vNsEw7yHPBhJi6ISkcCPbV8LYOq13Jy8VoSzp3aVxOMWf0SnEnlpZlJ4kn
PlCHMns81IcwegQYFdCTLUxVaBim0nK7QmrcVr2OFtkEakWUG22VHwyxzrTzuDFgOQ3Mex3JKt5+eH8PyVHOW
QeYsJ5szo6lwzLkJyogsA1AlvCynqQBk+TxpVshywIckbFqjgW9PqVjWrIKsWU22ZsqUkKJPcxvlfpxTGsKzl
PIUrp07I6li+FbVWdIsncWaiuJiTU8ZbCd5Y4Ceas0qyJrVZGsWmkvHmptgTGvmUip/DYwSLjTSPM6aOUWYfd
rM6EiYp2qzCtJmFUObxSltFjG1GTQo7Z9qcyKQ5XHWjCh7rBnI6Lw81ZpVkDWrGNasyAlrbssGvvebdQjLlBP
qZ5kCTQFhRm3+AdrMiLsw++3tP+XpfPo6UwAA
"""

if __name__ == "__main__":
    contents=json.loads(gzip.decompress(base64.b64decode(PAYLOAD)))
    for name,text in contents["files"].items():
        if pathlib.Path(name).name != name:
            raise ValueError(name)
        with open(name,"x",encoding="utf-8") as f:
            f.write(text)
    print("Extracted",len(contents["files"]),"Thing 2 replay files.")
